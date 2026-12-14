# fabiendupont/Qwen4-35B-A3B-W4A4

## Resumen

Qwen4-35B-A3B-W4A4 es un checkpoint cuantizado del modelo Qwen4-35B-A3B-FP8, desarrollado por el usuario fabiendupont y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una compresión a NVFP4 (pesos de 4 bits en coma flotante y activaciones dinámicas de 4 bits, W4A4) generada con LLM Compressor 0.15.0 mediante la receta `model_free_ptq`, sin datos de calibración. El modelo base es un Mixture-of-Experts de Qwen con 35B parámetros totales y 3B activos por token, orientado a tareas multimodales (pipeline image-text-to-text).

La relevancia de esta ficha reside en que reduce el checkpoint original de 57 GB (FP8) a 44 GB, un 23% menos, manteniendo la calidad prácticamente intacta: recupera el 101,0% en GSM8K-Platinum y el 98,5% en MMLU-Pro respecto al modelo base. Además, incorpora una corrección del cargador de shards de vLLM para el "engram" (tabla de n-gramas de 20B parámetros usada en decodificación especulativa MTP-3), que de otro modo se decodifica como basura.

La cuantización solo afecta a los expertos enrutados; los 1.923 módulos protegidos (embeddings, lm_head, engram, gates del router, expertos compartidos, proyecciones de atención, hyper-connection y normalizaciones) se mantienen en su precisión original. El checkpoint está pensado para servirse con vLLM ≥ 0.34 y `--trust-remote-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text), con engram de n-gramas para decodificación especulativa MTP-3 |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos 4-bit float, group size 16, escalas FP8E4M3, simétrico, estrategia tensor-group; activaciones de entrada 4-bit dinámicas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); tamaño del repo 46,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer MoE con 35B parámetros totales y 3B activos por token, con capacidades multimodales (procesa imagen y texto). Incluye un componente singular denominado "engram": una tabla de n-gramas de 20B parámetros utilizada para decodificación especulativa MTP-3, que en el checkpoint original se almacena en FP8 con escala global de cuantización. También incorpora módulos de atención lineal (`linear_attn`), un indexer de atención (`self_attn.indexer`), hyper-connection y expertos compartidos.

Esta versión no reentrena el modelo: aplica una compresión post-entrenamiento con LLM Compressor 0.15.0 mediante `model_free_ptq`, que dequantiza los expertos enrutados desde el formato FP8 con bloques 128×128 del checkpoint original y los recuantiza a NVFP4. Las activaciones son completamente dinámicas (escala por tensor calculada en carga), lo que elimina la necesidad de calibración. El pipeline añade una pasada de post-procesado que restaura la lista de 1.923 módulos ignorados en `config.json` y añade los tensores de escala global de entrada `w13/w2` que espera el kernel W4A4 MoE de vLLM. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta entradas de imagen y texto.
- Razonamiento matemático: validado con GSM8K-Platinum (5-shot) y MMLU-Pro (5-shot CoT).
- Decodificación especulativa MTP-3: soportada gracias al engram incluido, con aceleración de throughput.
- Servicio en vLLM ≥ 0.34 con `--trust-remote-code`, despachando a `CompressedTensorsW4A4Nvfp4MoEMethod` (FlashInferExperts con `[w=nvfp4, a=nvfp4]`).
- Capacidades de tool calling, function calling, agentes y multilingüismo: no disponibles en la información proporcionada (el modelo base Qwen4 probablemente las soporte, pero no se confirma en la model card).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de alto throughput en hardware con soporte NVFP4: el checkpoint alcanza 371 tok/s a saturación con 512 streams en una única GB10, un 29% más que la ruta de recuantización MXFP4 en carga, lo que lo hace adecuado para servir cargas concurrentes en producción.
- Servicio en nodos compactos tipo DGX Spark (GB10): con 44 GB en disco y TP=1, cabe en un único nodo sin necesidad de particionar el modelo entre GPUs.
- Razonamiento matemático en producción: con recuperación del 101,0% en GSM8K-Platinum respecto al FP8 base, es apto para pipelines de resolución de problemas aritméticos y verificación de cálculos.
- Evaluación de conocimiento general y multidisciplinar: el 98,5% de recuperación en MMLU-Pro permite usarlo en tareas de QA experto donde se requiere fidelidad respecto al modelo original.
- Aplicaciones multimodales: al ser un modelo image-text-to-text, puede emplearse en descripción de imágenes, extracción de información de documentos escaneados y respuesta a preguntas sobre contenido visual.
- Generación asistida con decodificación especulativa: el engram MTP-3 incluido y corregido permite acelerar la generación en escenarios de baja latencia, como asistentes conversacionales.
- Sustitución de checkpoints FP8 en infraestructura vLLM existente: al mantener el formato `compressed-tensors` y requerir solo vLLM ≥ 0.34, se integra en despliegues ya operativos reduciendo el tamaño un 23%.

## Benchmarks y rendimiento

Calidad (evaluado con lm-evaluation-harness v0.4.13 contra servidor vLLM 0.34 en NVIDIA GB10):

| Benchmark | Base (FP8 stock) | NVFP4 (este checkpoint) | Recuperación |
|---|---|---|---|
| GSM8K-Platinum, 5-shot, 1.209 preguntas | 89,00 | 89,91 | 101,0% |
| MMLU-Pro, 5-shot CoT, 1.400 preguntas | 67,00 | 66,00 | 98,5% |

Rendimiento (GuideLLM 0.8.1, GB10, vLLM 0.34, TP=1, MTP-3):

| Métrica | NVFP4 (en disco) | MXFP4 (recuantización en carga) |
|---|---|---|
| Texto real, single-stream | 52,9 tok/s | 54,6 tok/s |
| Saturación a 512 streams | 371 tok/s | 288 tok/s |

El checkpoint NVFP4 en disco es un 29% más rápido a saturación que la ruta MXFP4 del proveedor, con un coste del 3% en single-stream y un archivo un 23% más pequeño.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repo es 46,9 GB y el checkpoint en disco son 44 GB, por lo que se requiere al menos esa capacidad de memoria para cargar los pesos completos.
- GPU recomendadas: NVIDIA GB10 (DGX Spark), validada por el autor; se requiere hardware con soporte de kernels NVFP4 (FlashInferExperts).
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPUs consumer.
- Despliegue: vLLM ≥ 0.34 con `--trust-remote-code`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,9 tok/s en single-stream y 371 tok/s a saturación con 512 streams en una GB10 con TP=1 y MTP-3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A4 (este) | 35B totales / 3B activos | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face, 40 descargas |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | FP8 bloque 128×128 | Apache 2.0 | Hugging Face |
| Re-cuantización MXFP4 en carga (proveedor) | 35B totales / 3B activos | no disponible | MXFP4 (solo pesos) | Apache 2.0 | Ruta de carga en vLLM |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización W4A4 solo cubre los expertos enrutados; el resto de módulos permanece en FP8, por lo que el ahorro de memoria es parcial (23% frente al stock).
- Requiere vLLM ≥ 0.34 con `--trust-remote-code`; sin la corrección del engram incluida, el cargador de shards decodifica basura en todos los backends.
- Sin la pasada de post-procesado que añade los tensores de escala global `w13/w2`, los kernels W4A4 leen escalas no inicializadas y el checkpoint sirve basura.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos datos deben consultarse en la model card del modelo base Qwen4-35B-A3B-FP8.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes derivados.
- Solo 40 descargas y 0 likes en el momento de la ficha: es un checkpoint reciente y poco validado por la comunidad.
- Los benchmarks de calidad se limitan a dos tareas (GSM8K-Platinum y MMLU-Pro); no hay datos de HumanEval, MMLU completo ni otras evaluaciones.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/fabiendupont/Qwen4-35B-A3B-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- GuideLLM: https://github.com/vllm-project/guidellm
