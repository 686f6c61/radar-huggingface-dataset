# bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es la versión cuantizada en formato NVFP4 del modelo ThinkingCap-Qwen4-35B-A3B, un ajuste fino (finetune) desarrollado por BottleCap AI sobre el modelo base Qwen4-35B-A3B del equipo Qwen (2026). El modelo original está diseñado para razonar empleando menos tokens que sus competidores, una optimización relevante para reducir costes de inferencia en cargas de trabajo de razonamiento y agentes. Esta variante cuantizada reduce el peso de los pesos de 113,7 GB en bf16 a 45,7 GB, manteniendo la precisión prácticamente intacta según las mediciones del autor.

La arquitectura es un transformer de tipo mezcla de expertos (MoE) denominado `qwen4_moe`, con capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`). El checkpoint safetensors declara 56.823.261.843 parámetros totales, aunque la nomenclatura del modelo indica 35B de parámetros con 3B activos por token. Incorpora mecanismos destacables como atención lineal, hiper-conexiones, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La relevancia de esta ficha radica en que combina tres tendencias actuales: cuantización de precisión ultrabaja (FP4) para GPUs Blackwell, razonamiento eficiente en tokens y decodificación especulativa integrada. Está publicada bajo licencia Apache 2.0 y verificada para su despliegue con vLLM en hardware NVIDIA Blackwell (B300 y RTX PRO 6000).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención lineal, hiper-conexiones, tabla de embeddings n-gram y cabeza MTP |
| Parámetros totales | 56.823.261.843 (según safetensors); nomenclatura del modelo: 35B totales, 3B activos |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1, 4 bits) para expertos enrutados; FP8 (E4M3) para tabla n-gram; bf16 para el resto. Esquema weight-only NVFP4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención lineal, hiper-conexiones y una tabla de embeddings n-gram de gran tamaño (41,0 GB en bf16, 20,5 GB en FP8). Dispone de una cabeza MTP (multi-token prediction) que habilita decodificación especulativa con `num_speculative_tokens` configurable, lo que acelera la generación. El ajuste fino de BottleCap AI se orienta a un razonamiento más eficiente en tokens ("efficient-thinking"), con niveles de esfuerzo de razonamiento configurables (`low`, `high`, `xhigh`).

Esta variante concreta es una cuantización, no un reentrenamiento. Los expertos enrutados de todas las capas y de la cabeza MTP se almacenan en NVFP4 (valores de 4 bits E2M1 con escala FP8 por cada 16 pesos y una escala FP32 por proyección de experto); las proyecciones gate y up comparten una única escala FP32 por experto porque vLLM las ejecuta como una sola multiplicación de matrices. La tabla n-gram se guarda en FP8 con una escala por tensor. Permanecen en bf16 la atención y la atención lineal, los expertos compartidos y el router, los pesos de hiper-conexión, la torre de visión (0,9 GB), los embeddings y el `lm_head`. Las activaciones se mantienen en bf16 (weight-only). No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Razonamiento matemático (evaluado en AIME 2026) y científico (GPQA-Diamond).
- Comprensión de imágenes (pipeline image-text-to-text; evaluado en RealWorldQA y ERQA), gracias a la torre de visión en bf16.
- Generación de código (evaluado en KodCode).
- Decodificación especulativa mediante cabeza MTP, con aceleraciones de 1,25× a 1,51× según el tipo de prompt.
- Razonamiento eficiente en tokens: el autor indica que el modelo "razona en menos tokens" que el base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente, aunque el razonamiento multi-paso está implícito en los benchmarks.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento científico asistido: el modelo obtiene un 78,85% en GPQA-Diamond en esta cuantización, por lo que es adecuado para responder preguntas de nivel posgrado en física, química y biología con cadenas de razonamiento verificables.
- Resolución de problemas matemáticos competitivos: con un 82,2% en AIME 2026, puede emplearse en tutores automáticos o generadores de problemas con solución paso a paso.
- Análisis de imágenes técnicas: al soportar entrada imagen-texto y obtener 81,73% en RealWorldQA y 61,92% en ERQA, sirve para inspección visual, descripción de diagramas o respuesta a preguntas sobre capturas y fotografías.
- Generación de código en pipelines: evaluado en KodCode y con decodificación acelerada por MTP (hasta 245 tok/s), encaja en asistentes de programación o revisión automática de parches.
- Despliegue de razonamiento de bajo coste: al ocupar 45,7 GB frente a 113,7 GB en bf16 y decodificar 1,5–1,7× más rápido con 64 peticiones paralelas, permite servir razonamiento a gran escala en una sola GPU Blackwell de 96 GB.
- Servicio con vLLM y API compatible con OpenAI: el tag `endpoints_compatible` y el soporte de vLLM permiten integrarlo como backend en aplicaciones existentes sin reescribir la capa de inferencia.
- Evaluación comparativa de cuantizaciones: útil para investigadores que midan la degradación de precisión de FP4 frente a bf16 en tareas de razonamiento y visión, dado que el autor publica intervalos de confianza por benchmark.

## Benchmarks y rendimiento

Precisión frente al checkpoint bf16 (vLLM, 2 × B300, tensor parallel 2, esfuerzo de razonamiento `low`):

| Benchmark | Preguntas × semillas | bf16 | NVFP4 | Cambio (puntos, IC 95%) | Longitud de salida vs bf16 |
|---|---|---|---|---|---|
| GPQA-Diamond | 198 × 8 | 78,35% | 78,85% | +0,5 [−1,5, +2,6] | +0,6% |
| RealWorldQA | 765 × 8 | 81,67% | 81,73% | +0,1 [−0,6, +0,7] | −0,2% |
| ERQA | 400 × 16 | 61,91% | 61,92% | +0,0 [−1,2, +1,2] | −5,7% |
| AIME 2026 | 30 × 8 | 80,8% | 82,2% | +1,4 [−0,9, +3,8] | −2% |

Velocidad de decodificación (RTX PRO 6000 Blackwell, 96 GB, una GPU por servidor, esfuerzo `low`):

| Conjunto de prompts | Build | tok/s sin MTP | tok/s con MTP | Aceleración MTP |
|---|---|---|---|---|
| Razonamiento (GPQA-Diamond, 128) | NVFP4 | 176 | 232 | 1,36× [1,34, 1,39] |
| Razonamiento (GPQA-Diamond, 128) | bf16 | 155 | 179 | 1,24× [1,21, 1,26] |
| Código (KodCode, 64) | NVFP4 | 177 | 245 | 1,51× [1,48, 1,53] |
| Código (KodCode, 64) | bf16 | 155 | 198 | 1,37× [1,34, 1,39] |
| Prosa (Dolly, 64) | NVFP4 | 178 | 214 | 1,25× [1,22, 1,28] |
| Prosa (Dolly, 64) | bf16 | 156 | 170 | 1,12× [1,11, 1,14] |

Throughput con 64 peticiones paralelas (128 prompts GPQA-Diamond): NVFP4 alcanza 1.378–1.617 tok/s con MTP y 1.226–1.248 sin MTP; bf16 alcanza 886–913 con MTP y 789–834 sin MTP. El autor señala que una ejecución de AIME 2026 varía entre ~77% y ~87% para el mismo modelo, por lo que usa la media de varias ejecuciones.

## Requisitos de hardware

- VRAM estimada: 45,7 GB para el conjunto de pesos NVFP4; sin la tabla n-gram, la torre de visión ni la cabeza MTP, 23,8 GB. El checkpoint bf16 equivalente ocupa 113,7 GB.
- GPU validadas por el autor: NVIDIA B300 (2 × B300 con tensor parallel 2 para evaluación) y RTX PRO 6000 Blackwell Server Edition (96 GB, una GPU por servidor). Requiere hardware Blackwell para NVFP4.
- GPU de consumo: no disponible; el autor no reporta pruebas en RTX 4090 ni en GPUs no Blackwell. Dado el tamaño (45,7 GB) y el requisito de formato FP4, no se confirma su funcionamiento en GPUs de consumo.
- Despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, digest `63a160da`), con soporte de `num_speculative_tokens` 3 para MTP. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 176–178 tok/s en decodificación de una petición (NVFP4, sin MTP) y 214–245 tok/s con MTP; 1.226–1.617 tok/s con 64 peticiones paralelas. El autor advierte que los resultados en otras GPUs pueden diferir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face (274 descargas) | Cuantización NVFP4, 45,7 GB, validada en Blackwell |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face (modelo base) | 113,7 GB, referencia de precisión |
| Qwen4-35B-A3B (Qwen Team, 2026) | 35B (3B activos) | no disponible | no disponible | Hugging Face | Modelo base sin el ajuste ThinkingCap |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell para aprovechar NVFP4; no se ha validado en GPUs Ampere, Ada ni en GPUs de consumo.
- El autor no publica datos sobre sesgos, idiomas soportados ni contexto máximo, lo que dificulta evaluar su idoneidad multilingüe o para documentos largos.
- Riesgo de alucinación inherente a los modelos de razonamiento; no se han publicado evaluaciones de factualidad.
- La variabilidad en AIME 2026 (~77%–87% entre ejecuciones) implica que las comparaciones puntuales de precisión deben tratarse con cautela.
- El rendimiento medido corresponde a vLLM sobre B300 y RTX PRO 6000; en otros entornos puede degradarse.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la información disponible.
- El repositorio tiene pocas descargas (274) y likes (8), por lo que la validación por la comunidad es todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de BottleCap AI: https://www.bottlecapai.com/
- Blog de NVIDIA sobre NVFP4: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
