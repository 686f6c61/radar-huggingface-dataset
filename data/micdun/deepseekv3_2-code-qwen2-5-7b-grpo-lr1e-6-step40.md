# micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40

## Resumen

`micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40` es un checkpoint intermedio (paso 40 de 76) de un entrenamiento con GRPO sobre un modelo base derivado de Qwen2.5-7B-Instruct. Lo publica el usuario `micdun` en Hugging Face como parte de una serie de checkpoints (pasos 20, 40, 60 y 76) destinada a estudiar el efecto del refuerzo con recompensas basadas en tests unitarios sobre coding competitivo.

El problema que aborda es el ajuste fino por refuerzo (RL) en tareas de programación competitiva: se generan 4 rollouts por prompt, se evalúan contra los tests unitarios de cada problema y se otorga recompensa 1 si la respuesta tras las etiquetas think pasa todos los tests (hasta 64 pruebas por problema, 10 s cada una); si la respuesta se corta a 16.384 tokens, la recompensa es 0. El dataset empleado es `nvidia/Nemotron-RL-coding-competitive_coding`, con 9.783 problemas barajados en una pasada; este checkpoint ha visto aproximadamente 5.120.

Es relevante ahora como **checkpoint de investigación**, no como modelo para producción: su propia model card indica que la tasa de acierto medida en 128 problemas de LiveCodeBench está dentro del ruido de muestreo (21,7 % frente al 21,3 % del modelo de partida). La mejora observada es en la finalización de respuestas (42,2 % frente a 35,5 %) y en la reducción de tokens medios de respuesta (11.460 frente a 11.952).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-7B-Instruct, destilado de DeepSeek-V3.2 según el base model) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento limita las respuestas a 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; `config.json` indica bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 30,5 GB, pesos en fp32) |

## Arquitectura y entrenamiento

El modelo parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct. Sobre esa base se ejecutó un entrenamiento GRPO (implementación verl 0.5) con 4 rollouts por prompt, sin término KL y sin bonus de entropía, clipping 0.2 / 0.28 y pérdida token-mean. El lote es de 128 prompts por paso con 2 actualizaciones por paso, optimizador AdamW con lr 1e-6, warmup de 10 pasos y tasa constante después. La precisión de entrenamiento es fp32 con FSDP y autocast en bf16. Muestreo a temperatura 1,0 y top-p 1,0, máximo 16.384 tokens de respuesta y sin forzado de etiquetas think de cierre.

La recompensa es binaria: 1 si la respuesta posterior a las etiquetas think supera todos los tests unitarios del problema (hasta 64 tests, 10 s cada uno), 0 en caso contrario. Las respuestas truncadas a 16.384 tokens obtienen 0. El entrenamiento cubre una única pasada barajada sobre 9.783 problemas de `nvidia/Nemotron-RL-coding-competitive_coding`; este checkpoint ha procesado unos 5.120. No se emplea RLHF ni DPO, y no se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y resolución de problemas de programación competitiva.
- Razonamiento en modo think: genera razonamiento antes de la etiqueta de cierre think (no se fuerza el cierre, de ahí las respuestas truncadas).
- Generación de código para problemas algorítmicos con requisitos de corrección frente a tests unitarios.
- Formato conversacional con la plantilla de Qwen2.5-Instruct.
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Capacidades multilingües y de tool calling: no documentadas en la información disponible.
- Agentes multi-paso y visión/audio: no documentadas.

## Casos de uso

- Investigación sobre RL para generación de código: este checkpoint sirve como referencia intermedia para analizar la evolución de la tasa de finalización y de los tokens de razonamiento entre pasos del entrenamiento GRPO.
- Evaluación comparativa de checkpoints: comparar los pasos 20, 40, 60 y 76 sobre el mismo conjunto de validación de 128 problemas de LiveCodeBench con 4 muestras y temperatura 1.
- Análisis de truncamiento en razonamiento largo: su tasa de finalización (42,2 %) permite estudiar el impacto del límite de 16.384 tokens en tareas de razonamiento extendido.
- Reproducción de entornos de research: cargar el modelo con `transformers` y `torch_dtype` para reproducir las métricas publicadas del paso 40.
- Estudio de recompensas binarias con tests unitarios: valorar cómo una señal de recompensa 0/1 afecta a la longitud del razonamiento y a la corrección.
- Base para continuar el entrenamiento: al ser un checkpoint intermedio, se puede retomar el run desde el paso 40 si se dispone de los datos y la configuración de verl.
- Generación de código competitivo experimental en un entorno de evaluación aislado: solo como referencia de investigación, no como herramienta productiva.

## Benchmarks y rendimiento

Validación sobre 128 problemas de LiveCodeBench, 4 muestras por problema y temperatura 1:

| Paso | Tasa de acierto | Finalizadas en 16.384 tokens | Tokens medios de respuesta |
|---|---|---|---|
| 0 (modelo de partida) | 21,3 % | 35,5 % | 11.952 |
| 20 | 22,5 % | 38,5 % | 11.789 |
| 40 (este checkpoint) | 21,7 % | 42,2 % | 11.460 |
| 60 | 23,4 % | 44,5 % | 10.867 |
| 76 | 24,0 % | 52,7 % | 10.223 |

La model card indica que la variación en tasa de acierto está dentro del ruido de muestreo y que la mayoría de las respuestas adicionales finalizadas son incorrectas.

## Requisitos de hardware

- VRAM en fp32: aproximadamente 30,5 GB de pesos, más memoria de activaciones y KV cache; requiere GPUs de 40 GB o superior.
- VRAM en bf16: alrededor de 15,2 GB de pesos, alcanzable en GPUs de 24 GB (RTX 4090, RTX 3090, A10G) con margen limitado para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp32; RTX 4090/3090 para bf16.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en bf16; en tarjetas de 16 GB no está documentada una cuantización compatible.
- Despliegue: transformers (indicado en la model card), text-generation-inference (tag `text-generation-inference`); vLLM, llama.cpp y Ollama no constan como compatibles en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40` | 7,6 mil millones | no disponible (límite de entrenamiento: 16.384 tokens de respuesta) | no disponible | Hugging Face, comunidad, 0 descargas |
| `micdun/deepseekv3_2-code-qwen2.5-7b` (base) | ~7,6 mil millones | no disponible | no disponible | Hugging Face, comunidad |
| Qwen2.5-7B-Instruct (modelo origen) | ~7,6 mil millones | 128K tokens (según documentación pública de Qwen2.5) | Qwen2.5 (no disponible en la información proporcionada) | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada para una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo mejorado: la tasa de acierto en LiveCodeBench (21,7 %) no mejora de forma significativa la del modelo de partida (21,3 %).
- Riesgo de alucinación y de respuestas incorrectas: la propia model card señala que la mayoría de las respuestas adicionales que se finalizan son incorrectas.
- Truncamiento: las respuestas que superan 16.384 tokens obtienen recompensa 0 y un porcentaje relevante de las respuestas del modelo no llega a finalizar (57,8 % no finalizadas en este paso).
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; no usar en producción sin verificar la licencia.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Pesos en fp32 con `config.json` en bf16: `torch_dtype="auto"` carga en bf16; para pesos exactos hay que pasar `torch_dtype=torch.float32` y disponer de ~30 GB de VRAM.
- Repositorio con 0 descargas y 0 likes: sin evidencia de adopción ni de producción.
- Sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40
- Modelo base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Checkpoint paso 20: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step20
- Checkpoint paso 60: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step60
- Checkpoint paso 76: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
