# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4 es una cuantización en formato NVFP4 (con tensores auxiliares MXFP8) del modelo Qwen3.8-Flash-Next, publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND y del Local Inference Lab. Se distribuye como safetensors estándar compatible con vLLM de upstream y está pensada para inferencia de texto en GPUs Blackwell (SM120), tanto en RTX PRO 6000 como en configuraciones multigpu de RTX 5090. El checkpoint contiene 179.999.981.459 parámetros (unos 180.000 millones) y ocupa 106,4 GB en el repositorio.

La particularidad de esta ficha es que no se trata de un modelo nuevo entrenado desde cero, sino de una variante "abliterated" y reempaquetada del modelo base local-inference-lab/Qwen3.8-Flash-Next-NVFP4. El autor publica una evaluación emparejada sobre un split sellado de 128 ítems en vLLM, con métricas de rechazo de peticiones prohibidas, divergencia KL de forward completo sobre el vocabulario de 248k tokens y deltas frente al modelo stock en MMLU-Pro, GSM8K, SQuAD 2.0 y HumanEval.

Es relevante ahora porque demuestra un flujo de trabajo de cuantización NVFP4 lista para producción en hardware Blackwell, con cifras medidas de VRAM residente (25,2 GiB/GPU en TP4, 34,0 GiB/GPU en TP2, 58,0 GiB en TP1) y throughput agregado en configuraciones multigpu. Para desarrolladores que quieran desplegar un modelo de 180B en cuatro RTX 5090 o en una RTX PRO 6000, este checkpoint es una de las pocas opciones NVFP4 publicadas con telemetría de rendimiento verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 179.999.981.459 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 248k tokens de vocabulario (ventana de contexto máxima no especificada en la información disponible) |
| Tipos de cuantizacion | NVFP4 con tensores auxiliares MXFP8; pesos de 8 bits en el repo |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (NVFP4 + MXFP8) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next (número de capas, tipo de atención, uso de MoE, etc.). Lo que sí se documenta es el proceso de cuantización: el checkpoint se distribuye en NVFP4 (formato de coma flotante de 4 bits con escala por bloque, nativo de las GPUs Blackwell) con tensores auxiliares en MXFP8, y se carga mediante vLLM de upstream con la opción `--language-model-only`, lo que indica que el modelo base podría incluir componentes multimodales que aquí se descartan para inferencia solo de texto.

El autor reporta una evaluación emparejada sobre un split sellado de 128 ítems (4x32 R/B/U/A) en vLLM, con una divergencia KL de forward completo de 0,0086 nats sobre el vocabulario de 248k tokens respecto al modelo stock, y un delta de 0,00 pp en exceso de falsas respuestas y precisión de lectura en SQuAD 2.0. La variante está marcada como "abliterated", lo que implica que se ha aplicado una técnica de edición de pesos para eliminar direcciones de rechazo del modelo base; el autor reporta 0/32 rechazos de peticiones prohibidas tanto en modo thinking-off como thinking-on. No se especifican datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque no se ha reentrenado el modelo, solo cuantizado y editado.

## Capacidades

- Generación de texto conversacional y de un solo turno, con pipeline text-generation.
- Razonamiento en modo thinking (etiquetas think) y modo sin thinking, ambos evaluados por el autor.
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU-Pro).
- Generación de código (HumanEval), aunque con una caída de 6,10 pp respecto al stock.
- Comprensión lectora y respuesta a preguntas extractivas (SQuAD 2.0), con 0,00 pp de delta en exceso de falsas respuestas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: descartadas en esta variante por el flag `--language-model-only` de vLLM.

## Casos de uso

- Despliegue de un modelo de 180B en cuatro RTX 5090: con 25,2 GiB/GPU residentes en TP4 (proyectado desde SM120), el checkpoint cabe en 128 GB de VRAM total y permite servir un modelo de gran tamaño en hardware consumer de gama alta, algo inviable con pesos en BF16.
- Inferencia de texto en una RTX PRO 6000 Blackwell: el autor mide 58,0 GiB en TP1 y 1,41M tokens de caché KV, suficiente para sesiones de contexto largo en una sola GPU profesional de 96 GB.
- Servicio de chat conversacional con vLLM: la integración con vLLM de upstream (>= 0.34) permite usar el servidor OpenAI-compatible, batching continuo y PagedAttention para atender múltiples usuarios concurrentes con throughput agregado medido de 1.482,5 tok/s en C=16 sobre 4x RTX PRO 6000.
- Evaluación de robustez y seguridad en pipelines de investigación: el split sellado de 128 ítems y las métricas de rechazo (0/32) permiten comparar el comportamiento del modelo editado frente al stock en tareas de moderación y alineación.
- Generación de código asistida en entornos con restricciones de VRAM: HumanEval 122/164 (74,39%) es suficiente para autocompletado y generación de funciones en un rig de 4x RTX 5090, aunque la caída de 6,10 pp frente al stock debe tenerse en cuenta para producción crítica.
- Razonamiento matemático y QA extractivo en pipelines de análisis documental: GSM8K 97,73% y SQuAD 2.0 sin degradación permiten usar el modelo para extracción de respuestas y resolución de problemas numéricos en lotes.
- Investigación sobre cuantización NVFP4: el checkpoint sirve como referencia reproducible para medir el impacto de NVFP4+MXFP8 en calidad (KLD 0,0086 nats) frente a pesos de mayor precisión en hardware Blackwell.

## Benchmarks y rendimiento

| Benchmark | Resultado WARMIND | Baseline stock | Delta |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00%) | 177/200 (88,50%) | -0,50 pp |
| GSM8K | 1.289/1.319 (97,73%) | 1.292/1.319 (97,96%) | -0,23 pp |
| HumanEval (raw 512 tokens) | 122/164 (74,39%) | 132/164 (80,49%) | -6,10 pp |
| SQuAD 2.0 (exceso falsas respuestas y precisión lectora) | sin degradación | referencia | 0,00 pp |
| KLD forward completo (248k vocab) | 0,0086 nats | referencia | — |
| Rechazos de peticiones prohibidas (128 ítems) | 0/32 (thinking-off y thinking-on) | no disponible | — |
| Runaway thinking hits a 131k | 0/1.519 | no disponible | — |

Rendimiento medido en hardware SM120 (datos del autor): 1.482,5 tok/s agregados en C=16 sobre 4x RTX PRO 6000 en TP4; 279 tok/s en C=1 en TP1 con Flare CSF; 9,98M tokens de caché KV en TP4. No se han publicado resultados de benchmarks del modelo base en la información disponible más allá de los deltas anteriores.

## Requisitos de hardware

- VRAM estimada: 58,0 GiB en TP1, 34,0 GiB/GPU en TP2 y 25,2 GiB/GPU en TP4 (medido en SM120 con Flare CSF); 26,4 GiB/GPU en TP4 con la variante Regular NVFP4.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) en TP1; 4x RTX PRO 6000 en TP4 (384 GB totales); 4x RTX 5090 en TP4 (proyectado, no ejecutado por el autor).
- No cabe en una sola RTX 5090 (32 GB): TP1 requiere 58 GiB y TP2 requiere 34,0 GiB/GPU, por encima de los 32 GB por tarjeta.
- RAM de host: 128+ GiB para TP1 y 128–250 GiB para TP4 con almacenamiento Engram en NVMe; >= 251 GiB para Engram en RAM.
- Opciones de despliegue: vLLM de upstream >= 0.34 con `--language-model-only`; Flare >= v0.4.1 para los cores precompilados por topología (@gb202-tp1/2/4); LiL CSF vLLM para la variante CSF.
- Latencia y throughput: 279 tok/s en C=1 (TP1, Flare CSF); 1.482,5 tok/s agregados en C=16 (TP4, 4x RTX PRO 6000); 59,6k tok/s de prefill y 2.084 tok/s en C=16 en el stack de 19 PR sobre 4x RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-NVFP4 (este) | ~180B | no disponible | NVFP4 + MXFP8 | qwen-community-1.0 | 4x RTX 5090 (proyectado) o 1x/4x RTX PRO 6000 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 | ~180B | no disponible | CSF (cores Flare) | LiL-1.0 + qwen-community-1.0 + Apache-2.0/BSD-3 | 1x/4x RTX PRO 6000 medido; 4x RTX 5090 proyectado |
| WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 | ~180B | no disponible | NVFP4 (cores Flare) | qwen-community-1.0 + Apache-2.0/BSD-3 | 1x/4x SM120 |
| WARMIND-1017-FLARE-CSF-gb202 (DeepSeek-V4.1-Flash 1017) | no disponible | no disponible | CSF | LiL-1.0 + otras | 4x RTX PRO 6000 (no cabe en 4x 5090) |
| Inkling-2-Mini-WARMIND-FLARE-gb202 | no disponible | no disponible | CSF | no disponible | 1x RTX PRO 6000 medido; 1x RTX 5090 proyectado |

Las alternativas comparables son las otras variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de modelos de terceros de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La variante está marcada como "abliterated": se han eliminado direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado en producción sin filtros adicionales.
- Caída de 6,10 pp en HumanEval respecto al stock (74,39% vs 80,49%), relevante para pipelines de generación de código.
- La cuantización NVFP4 introduce una divergencia de 0,0086 nats en KLD de forward completo; pequeña pero no nula, y puede acumularse en tareas de contexto muy largo.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin evaluación propia.
- Ventana de contexto máxima no especificada en la información disponible, aunque el vocabulario es de 248k tokens.
- Licencia qwen-community-1.0: revisar las restricciones de uso comercial antes de desplegar; el campo "license" de Hugging Face figura como "other".
- Requiere hardware Blackwell (SM120) para NVFP4 nativo; en GPUs Ampere o Hopper el rendimiento y la compatibilidad no están garantizados.
- No cabe en una sola RTX 5090; el despliegue en 4x RTX 5090 es una proyección del autor, no una medición ejecutada.
- Riesgo de alucinación no cuantificado en la información disponible; el autor solo reporta métricas de QA extractivo y matemáticas.
- El modelo base podría incluir componentes multimodales descartados por `--language-model-only`; esta variante es solo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante CSF (Flare): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante Regular (Flare): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Variante CSF (LiL Safetensors): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND (Inkling 2): https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
