# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-5-stage02

## Resumen

El modelo `micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-5-stage02` es un checkpoint intermedio (stage 2 de 10 planificados) de un experimento de destilación on-policy entre tokenizadores distintos (cross-tokenizer OPD). El autor es `micdun` y parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un Qwen2.5-7B-Instruct destilado, que actúa como estudiante; el profesor es `Qwen/Qwen3.5-27B`, congelado, que solo puntúa el texto generado por el estudiante.

El objetivo del experimento es transferir la distribución next-token del profesor (top-16) al estudiante alineando ambas tokenizaciones por bytes, sin usar recompensa de tarea ni verificador. Es relevante como material de diagnóstico sobre OPD cross-tokenizer y sobre un fallo conocido: el estudiante deja de cerrar su razonamiento (etiquetas think) y agota el límite de 8.192 tokens. El propio autor recomienda tratar estos checkpoints como diagnósticos, no como modelos de producción.

Arquitectura Qwen2 (transformer decoder-only), 7.615.616.512 parámetros en pesos completos según los metadatos del Hub, guardado en bf16 con `transformers` 5.5.3 (compatible con 4.x por la configuración de `rope_theta`). Licencia e idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, familia Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunca rollouts a 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento

El estudiante es un Qwen2.5-7B-Instruct destilado (`micdun/deepseekv3_2-code-qwen2.5-7b`). El entrenamiento es una destilación on-policy cross-tokenizer en la que el profesor `Qwen/Qwen3.5-27B` (congelado) puntúa el texto generado por el estudiante. En cada etapa, el estudiante genera una respuesta por prompt, el profesor devuelve su distribución top-16 en cada posición, ambas tokenizaciones se alinean por bytes y el estudiante se entrena durante una época con actualización de todos los parámetros.

La pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 del profesor y del estudiante. El optimizador es AdamW con lr 1e-5 constante, sin warmup, con DeepSpeed ZeRO-2 en precisión mixta (modelo bf16, pesos maestros y estado del optimizador en fp32, arrastrados entre etapas). El batch efectivo es de 8 secuencias, con gradient clip 1,0 y una época por etapa; los momentos de AdamW se reinicializan al inicio de cada etapa. El muestreo de rollouts usa temperatura 1,0 y top-p 1,0 sin penalizaciones, semilla 0, generación única de hasta 8.192 tokens tras el primer `think` sin parada en la etiqueta de cierre. Los tokens especiales think del profesor, ausentes del vocabulario del estudiante, se mapean a la primera pieza de cada marcador (`<th`, `</`), sin máscara de pérdida en el cierre.

El conjunto de prompts son las filas 0-199 del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding`, en orden de dataset, 100 por etapa. No se emplea recompensa de tarea ni verificador. Esta etapa 2 ejecutó 13 pasos de optimizador con los 100 prompts; la pérdida media pasó de 0,0497 (primer 10% de pasos) a 0,0397 (último 10%).

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con etiquetas think: el estudiante espera que el razonamiento se abra con `think` seguido de salto de línea tras el prompt de generación de la plantilla de chat.
- Destilación orientada a código competitivo por la procedencia de los prompts (dataset de coding competitivo), aunque no se reportan métricas de exactitud de tarea.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible como capacidad verificada; el razonamiento con etiquetas think es el único mecanismo documentado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en destilación cross-tokenizer: el checkpoint sirve para reproducir y depurar el pipeline OPD (alineamiento por bytes, divergencia JS generalizada, mapeo de tokens think) antes de escalar a más etapas.
- Diagnóstico de fallos de razonamiento: permite estudiar por qué el estudiante deja de cerrar las etiquetas think y agota el cap de 8.192 tokens, comparando la curva de pérdida con el comportamiento de cierre.
- Evaluación de mapeo de tokens especiales: útil para validar la estrategia de mapear los marcadores del profesor a piezas del vocabulario del estudiante sin máscara de pérdida.
- Análisis de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl` y `opd/train_summary.json` permiten inspeccionar pérdida por paso, norma de gradiente y diagnósticos de masa/overlap del profesor.
- Pruebas de carga con `transformers`: el checkpoint carga en bf16 con `AutoModelForCausalLM` y `AutoTokenizer`, y es compatible con transformers 4.x y 5.5.3, lo que facilita integrarlo en entornos de evaluación existentes.
- Referencia negativa en benchmarks internos: como el autor no reporta exactitud de tarea, puede usarse como línea base de un estudiante que no cierra razonamiento frente a checkpoints posteriores o a la destilación de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reportan números de exactitud de tarea para estos checkpoints. Como dato de entrenamiento, la pérdida media de la etapa 2 pasó de 0,0497 a 0,0397, y la proporción de rollouts que cerraron su razonamiento fue del 37% en la destilación de partida, 0% tras la etapa 1 y 0% tras la etapa 2.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB para los 7,6 mil millones de parámetros más overhead de activaciones y KV cache; el repositorio ocupa 15,2 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs de 16 GB en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 16 GB o menos con cuantización.
- Opciones de despliegue: `transformers` (probado con 5.5.3, compatible con 4.x), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (stage 2 OPD) | 7,6 B | no disponible (cap de entrenamiento 8.192 tokens) | sin métricas de tarea; 0% de cierres de razonamiento | no disponible | Hugging Face, 0 descargas, 0 likes |
| `micdun/deepseekv3_2-code-qwen2.5-7b` (destilación de partida) | 7,6 B (misma familia) | no disponible | 37% de cierres de razonamiento | no disponible | Hugging Face |
| `Qwen/Qwen3.5-27B` (profesor) | 27 B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct (base de la familia) | 7,6 B | 32.768 tokens (dato estándar de la familia, no verificado en esta ficha) | no disponible en esta información | no disponible en esta información | Hugging Face |

## Limitaciones y advertencias

- Fallo conocido de razonamiento: la proporción de rollouts que cierran las etiquetas think cae del 37% en la destilación de partida a 0% tras la etapa 1 y sigue en 0% tras la etapa 2; el modelo razona de forma coherente pero no termina dentro de 8.192 tokens. Ocurrió con actualizaciones exactas (maestro fp32), muestreo plano y el mapeo de tokens think descrito, tanto a lr 1e-5 como a lr 1e-6 (la tasa menor solo lo ralentizó).
- El autor recomienda tratar estos checkpoints como diagnósticos, no como modelos listos para producción.
- No hay métricas de exactitud de tarea, por lo que no se puede afirmar mejora alguna frente a la destilación de partida.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Idiomas no disponibles: no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible: el único límite documentado es el cap de 8.192 tokens durante el entrenamiento, no necesariamente el contexto máximo del modelo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El checkpoint corresponde a una etapa intermedia de un plan de 10 etapas detenido tras la etapa 2, con 200 prompts vistos en total y 13 pasos de optimizador en esta etapa; la cobertura de datos es muy limitada.
- Los momentos del optimizador se reinicializan en cada etapa, lo que puede afectar la estabilidad de la continuación del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-5-stage02
- Modelo base (estudiante de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
