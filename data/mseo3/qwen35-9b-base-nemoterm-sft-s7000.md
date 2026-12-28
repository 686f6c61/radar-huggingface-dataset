# mseo3/qwen35-9b-base-nemoterm-sft-s7000

## Resumen

`qwen35-9b-base-nemoterm-sft-s7000` es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. Se trata del paso 7000 de un SFT a gran escala realizado sobre el corpus nvidia/Nemotron-Terminal-Corpus (licencia CC-BY-4.0), orientado a mejorar el comportamiento del modelo en tareas de terminal, agentes de línea de comandos e interacciones multiturno.

El modelo base Qwen3.5-9B-Base es una arquitectura híbrida de tipo transformer con capas de atención lineal Gated DeltaNet, según se deduce de los pesos F32 preservados en el repositorio (`linear_attn.A_log` y `linear_attn.norm.weight` en 24 capas). No se trata de un MoE: los pesos completos suman 9.409.813.744 parámetros.

Es relevante por su enfoque experimental de entrenamiento en contexto largo (hasta 65.536 tokens) con decodificación parecida a MTP desactivada (`mtp_num_hidden_layers = 0`) y datos etiquetados con etiquetas think preservadas en cada turno del asistente. El repositorio ocupa 18,8 GB y está publicado bajo licencia Apache 2.0, lo que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal Gated DeltaNet (deducido de los tensores `linear_attn.*` en 24 capas); configuración exacta no disponible |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima usada durante el SFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16, con 48 tensores en F32); no se mencionan versiones GGUF/quantizadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, algunos tensores en F32); sin cabeza MTP |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B-Base. A partir de los metadatos de pesos se identifican 24 capas con atención lineal Gated DeltaNet cuyos tensores `linear_attn.A_log` y `linear_attn.norm.weight` se conservan en F32 desde el modelo base; el resto de pesos se fusionaron a bf16 desde los fragmentos FSDP en fp32. El config no fija `attn_implementation`, y la cabeza MTP está desactivada (`text_config.mtp_num_hidden_layers = 0`).

El entrenamiento consistió en un SFT completo (receta `verl sft_trainer_ray`, proyecto `mopdRL nemoterm-q35`) sobre `mseo3/nemotron-terminal-sft-qwen35-le64k`, un dataset de 365.856 filas multiturno y 6,45 B de tokens con secuencias de hasta 65.536 tokens, que conserva etiquetas think en cada turno del asistente y usa el tokenizador `sfttok-preserve`. Hiperparámetros: 10 épocas planificadas (28.580 pasos), batch 128, tasa de aprendizaje 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup 100, weight decay 0,01, gradient clipping 1,0, batch dinámico de 65.536 tokens por GPU y gradient checkpointing. Del paso 1 al 5000 se usaron 4× H200 con FSDP/DP4, Liger RMSNorm/SwiGLU, FlashAttention-3 y pérdida CE fusionada de verl en Triton; desde el paso 5001 se cambió a 4× B200 con FlashAttention-2 y cross-entropy estándar, reanudando optimizador, planificador y orden de datos del paso 5000. No se reporta RLHF ni DPO.

## Capacidades

- Generación de texto multiturno con manejo de etiquetas think (pensamiento interno) preservadas durante el entrenamiento.
- Razonamiento y resolución de tareas secuenciales en contexto largo, hasta 65.536 tokens.
- Orientación específica a tareas de terminal, línea de comandos y agentes de sistemas operativos, gracias al corpus Nemotron-Terminal.
- Soporte de conversaciones multiturno prolongadas con mantenimiento de contexto.
- Capacidades generales heredadas del modelo base Qwen3.5-9B-Base (lenguaje, matemáticas, código): no verificadas ni documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado; depende de las capacidades del modelo base y no se confirma en la model card.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede recibir comandos, observar salidas y proponer acciones siguientes en un bucle multiturno, dado que fue entrenado sobre el corpus Nemotron-Terminal con secuencias de hasta 65.536 tokens.
- Agentes de administración de sistemas: uso en flujos de diagnóstico donde el modelo encadena comandos (`ls`, `grep`, `systemctl`, etc.) y mantiene el historial de la sesión para razonar sobre el estado del sistema.
- Asistentes de desarrollo integrados en CLI: generación de scripts de shell y depuración de errores de ejecución aprovechando la capacidad de razonamiento con etiquetas think.
- Evaluación de agentes en pipelines de DevOps: servir como checkpoint intermedio de un proceso de SFT para comparar pasos (por ejemplo, paso 7000 frente a experimentos anteriores) en tareas de resolución de problemas terminales.
- Investigación sobre entrenamiento en contexto largo: el modelo conserva hasta 65.536 tokens de contexto, útil para estudiar degradación de rendimiento con la longitud de secuencia o el efecto de conservar etiquetas think.
- Generación de documentación y explicaciones de comandos: transcripción y explicación de sesiones de terminal almacenadas, aprovechando la ventana de 65K tokens para procesar logs extensos.
- Fine-tuning posterior y destilación: al estar bajo Apache 2.0 y con los tensores F32 originales de las capas Gated DeltaNet preservados, es adecuado como punto de partida para nuevos ajustes o comparaciones con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones sobre benchmarks de terminal (TerminalBench u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB de pesos más memoria para KV cache; con 65.536 tokens de contexto la memoria adicional puede ser considerable.
- En cuantización de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits: alrededor de 5-6 GB (estimación habitual, no verificada para esta arquitectura híbrida).
- GPU recomendadas: A100 (40/80 GB), H100, B200; el entrenamiento se realizó en 4× H200 y 4× B200.
- ¿Cabe en consumer GPU? En bf16 cabe en RTX 4090 (24 GB) solo para contextos cortos; en cuantización de 4/8 bits puede caber en GPUs de 16-24 GB, aunque la arquitectura Gated DeltaNet puede no tener soporte optimizado en todos los kernels.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas); no se confirma compatibilidad nativa con todos ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s7000 | 9,41B | 65.536 | No disponibles | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base (modelo base) | ~9,4B | No disponible | No disponibles | No especificada en la información | Hugging Face |
| Qwen/Qwen3.5-9B-Base (paso 5000 del mismo SFT) | 9,41B | 65.536 | No disponibles | Apache 2.0 | Checkpoint intermedio, no publicado en el repo citado |

Alternativas de la misma categoría (modelos abiertos de alrededor de 9B orientados a agentes o terminales) no se han podido contrastar con datos verificables en la información disponible.

## Limitaciones y advertencias

- Modelo experimental: paso 7000 de un SFT en curso, sin evaluaciones publicadas que avalen su rendimiento.
- Riesgo de sobreajuste al dominio de terminal: el entrenamiento se centró en el corpus Nemotron-Terminal; capacidades generales pueden haberse degradado respecto al modelo base.
- Sesgos: no se documenta análisis de sesgos; el corpus de terminal puede contener sesgos propios de contenido técnico.
- Riesgo de alucinación en comandos y salidas de terminal: como en cualquier modelo de su tamaño, pueden generarse comandos peligrosos o inexistentes.
- Licencia Apache 2.0 en el modelo, pero el corpus de entrenamiento es CC-BY-4.0 (Nemotron-Terminal-Corpus), por lo que conviene verificar las condiciones de atribución del dataset.
- Idiomas no documentados; el comportamiento multilingüe no está verificado.
- Sin cabeza MTP: no es compatible con decodificación especulativa basada en MTP si se espera esa función.
- Los tensores F32 de atención lineal deben respetarse en el pipeline de carga; algunas herramientas de cuantización pueden no lidiar bien con esta mezcla de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s7000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Dataset de SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Corpus de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Proyecto de entrenamiento (mencionado): mopdRL nemoterm-q35 (commit `cb5ee536`, sin URL pública disponible en la información)
