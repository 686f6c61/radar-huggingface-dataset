# beileng/rewrite4-flash-in-brpo-bf16

## Resumen

`rewrite4-flash-in-brpo-bf16` es un modelo de reescritura de texto en chino desarrollado por el usuario `beileng`, basado en el modelo MoE `Qwen/Qwen4-35B-A3B` de Qwen. Su propósito es eliminar el llamado "sabor a IA" (去 AI 味) de textos narrativos, en particular novelas web chinas, reescribiéndolos para que suenen más naturales y manteniendo la coherencia de narración y personajes. Es la cuarta generación de la familia `rewrite`, y este repositorio contiene un checkpoint intermedio (Wave 29) del entrenamiento por refuerzo con BRPO.

El modelo parte de la arquitectura Mixture-of-Experts de Qwen4-35B-A3B, con unos 56.800 millones de parámetros totales según los metadatos del Hub, de los cuales se activan aproximadamente 3.000 millones por token. Conserva el codificador visual del modelo base, una tabla de búsqueda n-gram PLE de 20.500 millones de parámetros y una cabeza de decodificación especulativa MTP de 2.000 millones. El checkpoint se publica en BF16 completo para permitir reentrenamiento (SFT, LoRA, RL) y cuantizaciones personalizadas.

Su relevancia radica en que es un caso poco común de ajuste por refuerzo específicamente orientado a calidad de escritura creativa en un modelo MoE grande, con un backend de reescritura open source asociado y un conjunto de versiones cuantizadas (MLX 4-bit, NVFP4, GGUF Q4_K_M y Q3_K_M) para ejecución local. El tiempo de contexto máximo recomendado en los ejemplos de despliegue es de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) de Qwen4; incluye torre visual, tabla PLE n-gram y cabeza de decodificación especulativa MTP |
| Parametros totales | ~56.800 millones según metadatos del Hub (35B MoE de backbone + 20,5B de tabla PLE n-gram + 2B de cabeza MTP + torre visual) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 16.384 tokens en la configuración de referencia de vLLM; no se indica contexto nativo del modelo base |
| Tipos de cuantizacion | BF16 nativo en este repositorio; versiones externas publicadas en MLX 4-bit, NVFP4, GGUF Q4_K_M y GGUF Q3_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (los terminos especificos remiten al modelo base Qwen) |
| Formato de pesos | safetensors (33 shards, ~113,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen4-35B-A3B`: un tronco MoE de unos 35.000 millones de parámetros con 40 capas y 256 expertos enrutados por capa, de los cuales se activan unos 3.000 millones por token. Sobre ese tronco se mantienen tres componentes adicionales: una torre de visión para entradas imagen-texto, una tabla de búsqueda n-gram PLE de 20.500 millones de parámetros y una cabeza de predicción multi-token (MTP) de 2.000 millones para decodificación especulativa.

El ajuste se realizó en dos etapas. La primera consistió en un SFT que generó el checkpoint temprano `beileng/rewrite4-flash-early-lora`. La segunda aplicó refuerzo con BRPO y DIVPO (etiquetas `brpo` y `divpo` en el modelo), documentado como una fase de RL "in-brpo" que alcanzó la iteración Wave 29. Este repositorio es el resultado de fusionar secuencialmente, sobre el backbone Qwen4, el LoRA PEFT principal del checkpoint SFT y el LoRA principal más un LoRA 3D sobre los 256 expertos enrutados de cada una de las 40 capas, procedentes de la ronda de RL `brpo-round1-ckpt`.

El RL se ejecutó con `temperature = 0.85` y `min_p = 0.08`, parámetros que el autor recomienda mantener en inferencia porque el modelo está alineado a ellos. Los documentos técnicos, incluidos los datos de evaluación a doble ciego y las comparaciones de reescritura completas, se enlazan desde la model card (`TECHNICAL_REPORT.md` y `EXAMPLES.md`) pero no se reproducen en la información disponible.

## Capacidades

- Generación y reescritura de texto narrativo en chino, con foco en eliminar fórmulas y tics característicos de texto generado por IA.
- Procesamiento de entradas de tipo image-text-to-text (hereda torre visual del modelo base Qwen4), etiquetado como `image-text-to-text`.
- Generación de texto con decodificación especulativa mediante cabeza MTP propia.
- Ajuste a un registro de novela web china (`web-novel`) con énfasis en consistencia de persona narrativa.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documenta en la información disponible: tool calling, modo thinking, soporte de audio ni capacidades de razonamiento explícitamente evaluadas.

## Casos de uso

- Reescritura de novelas web chinas para eliminar patrones de texto sintético: el modelo se integra con el backend open source `bei-leng/rewrite`, que localiza el cuerpo del texto (`locate`) y puntúa frases con `JEVnovel` para aplicar reescritura por segmentos.
- Integración con SillyTavern (酒馆): el backend proporciona conexión directa como servicio de reescritura, orientada a generación narrativa e interacción con personajes con control de persona consistente.
- Servicio API de reescritura en producción: el backend expone un puerto HTTP compatible con el modelo, de forma que otros pipelines pueden enviar text y recibir la versión reescrita.
- Preprocesado de datasets para entrenamiento literario: el checkpoint BF16 permite usar la reescritura como paso de normalización de estilo sobre corpus narrativos antes de SFT.
- Investigación en RLHF/BRPO aplicado a escritura creativa: el modelo sirve como base para continuar el ajuste con LoRA o RL sobre el backbone Qwen4-35B-A3B, ya que los LoRA PEFT originales están documentados y el backbone está en BF16.
- Evaluación comparativa de "sabor IA": usar las puntuaciones JEVnovel y los datos de doble ciego del informe técnico para medir la reducción de fórmulas sobre modelos comparables.
- Reentrenamiento con cuantizaciones personalizadas: el repositorio BF16 está orientado a generar versiones FP8, AWQ, GGUF o MLX con el esquema de capas original, de modo que se puede ajustar la precisión para el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona datos de evaluación a doble ciego y comparaciones de reescritura en `TECHNICAL_REPORT.md` y `EXAMPLES.md`, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K ni scores de JEVnovel) en la información proporcionada. El autor afirma cualitativamente que el checkpoint intermedio de RL reduce los errores lógicos y de persona "en más de la mitad" frente al checkpoint SFT y aumenta la eficacia de la eliminación de fórmulas, pero no se aportan números verificables en el material disponible.

## Requisitos de hardware

- VRAM para inferencia BF16: aproximadamente 120 GiB o más en carga completa; el propio autor recomienda 2×80 GB o más en configuración multitarjeta. El repositorio ocupa 113,7 GB en 33 shards safetensors.
- GPUs recomendadas para BF16: H100 80 GB o A100 80 GB en configuración tensor-parallel-size 2 o superior; las versiones NVFP4 están orientadas a Blackwell con memoria de alta capacidad.
- Consumer GPU: el BF16 no cabe en GPU de consumo; el autor recomienda usar GGUF Q4_K_M o Q3_K_M, o MLX 4-bit en Apple Silicon.
- Opciones de despliegue documentadas: vLLM (ejemplo `--dtype bfloat16 --tensor-parallel-size 2 --language-model-only --trust-remote-code --max-model-len 16384`), llama.cpp, MLX-lm, oMLX y SGLang; el backend `bei-leng/rewrite` actúa como capa de servicio.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo incorpora cabeza MTP para decodificación especulativa, lo que suele reducir la latencia, pero no hay cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewrite4-flash-in-brpo-bf16 | ~56,8B totales, ~3B activos | 16.384 (config. de referencia) | Apache-2.0 | HF, BF16 y cuantizaciones (MLX 4-bit, NVFP4, GGUF Q4_K_M/Q3_K_M) |
| Qwen/Qwen4-35B-A3B | 35B MoE backbone, ~3B activos | no disponible en la información proporcionada | no disponible en la información proporcionada | HF, modelo base oficial |
| rewrite4-flash-early-lora | Base + LoRA PEFT (no cuantificado) | no disponible | Apache-2.0 | HF, solo adaptador |
| Modelos de reescritura chinos tipo Qwen-7B-Instruct ajustados | 7B densos | no disponible | Varía (habitualmente Apache-2.0) | HF, GGUF/MLX |

No se han encontrado en la información proporcionada otros modelos de reescritura de novelas web chinos ajustados por RL; la comparación detallada de rendimiento entre `rewrite4-flash` y modelos equivalentes no está disponible porque los datos de doble ciego se remiten al informe técnico.

## Limitaciones y advertencias

- Idiomas: está ajustado únicamente en chino (`zh`); el rendimiento en castellano u otros idiomas no está documentado y razonablemente será deficiente.
- Sesgos: hereda los sesgos del modelo base Qwen4 en datos chinos y de novelas web; ni la model card ni la información disponible detallan sesgos concretos.
- Alucinación y coherencia: el autor reconoce errores de lógica y de persona tras el SFT y afirma que el RL los reduce "más de la mitad", lo que implica que sigue habiendo errores residuales en este checkpoint intermedio (Wave 29).
- Persona narrativa: el autor advierte que subir la temperatura por encima de la configuración recomendada produce errores de persona narrativa y reaparición de fórmulas antiguas.
- Parámetros de muestreo imprescindibles: usar `temperature=0.85`, `min_p=0.08`, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`; desviarse degrada la calidad.
- Licencia: el repositorio declara Apache-2.0, pero el autor remite a las condiciones de Qwen para los términos específicos; verificar antes de uso comercial.
- Uso previsto: el autor indica que el modelo es para investigación y no debe usarse para generar contenido ilícito.
- Prompt de sistema: cada versión de la familia requiere su prompt de sistema específico; usar el de otra versión degrada el resultado.
- Coste de hardware: la carga BF16 exige entorno multitarjeta de 2×80 GB o superior; los benchmarks de calidad no están publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Informe técnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16/blob/main/TECHNICAL_REPORT.md
- Comparativas de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16/blob/main/EXAMPLES.md
- Colección de checkpoints: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Cuantización MLX 4-bit: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Cuantización NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Checkpoint SFT temprano: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Checkpoint RL BRPO ronda 1: https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
