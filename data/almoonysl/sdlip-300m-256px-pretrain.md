# almoonysl/SdLIP-300M-256px-pretrain

## Resumen

SdLIP (Side-Decoupled Language-Image Pre-Training) es un codificador visual (vision encoder) desarrollado por investigadores de la Universidad de Hong Kong, con Jinghua Hou y Zhe Liu como autores principales y Hengshuang Zhao como autor de correspondencia. El modelo resuelve un problema concreto en modelos multimodales: los encoders tipo CLIP estan optimizados para alineacion semantica ("que" hay en la imagen), pero pierden informacion espacial ("donde" esta), algo critico para inteligencia fisica, robótica y razonamiento espacial.

La innovacion de SdLIP consiste en desacoplar ambas capacidades en un unico encoder mediante dos conjuntos de tokens que interactuan: un conjunto completo de patch tokens, preservado mediante alineacion espacial con un backbone SSL preentrenado (DINOv3), y un pequeno conjunto de composer tokens, alineado al lenguaje mediante supervision de captioning. Ambos conjuntos intercambian informacion a traves de self-attention compartida, evitando el tipico compromiso entre semantica y estructura espacial.

Esta ficha corresponde al checkpoint de 256 px de resolucion y 303 millones de parametros (aproximadamente 300M) en fase de preentrenamiento, con licencia Apache 2.0. La familia SdLIP incluye variantes mayores (hasta 8B con backbone Qwen3-8B) orientadas a tareas de inteligencia espacial y manipulacion robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con doble flujo de tokens (patch tokens + composer tokens) y self-attention compartida |
| Parametros totales | 303.162.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagenes; resolucion de entrada 256 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el encoder se alinea con un caption head linguistico, pero no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SdLIP parte de un transformer visual con dos vias de tokens. Los patch tokens cubren la totalidad de la imagen y se mantienen alineados espacialmente con un profesor SSL congelado (DINOv3) mediante un proyector superficial. Los composer tokens, inicializados por clase, se concatenan al final de la secuencia de patches y se proyectan hacia una cabeza de captioning congelada, recibiendo supervision linguistica densa y composicional. La self-attention compartida permite que ambos conjuntos intercambien informacion en cada capa, de modo que la semantica y la estructura espacial se refuerzan mutuamente en lugar de competir.

El resultado es un encoder que se puede mantener congelado (frozen) y transferir a multiples tareas sin reentrenamiento: prediccion densa, comprension multimodal, inteligencia espacial y manipulacion robotica. La model card menciona comparaciones controladas sobre 32 benchmarks con el mismo recetario de evaluacion, lo que sugiere un protocolo de entrenamiento reproducible. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en un encoder visual).

## Capacidades

- Extraccion de caracteristicas visuales (image-feature-extraction) para uso como encoder en pipelines multimodales.
- Representacion semantica ("what") mediante composer tokens alineados con lenguaje a traves de captioning.
- Representacion espacial ("where") mediante patch tokens preservados con alineacion SSL (DINOv3).
- Transferencia a prediccion densa (segmentacion semantica, estimacion de profundidad) manteniendo el encoder congelado.
- Soporte para comprension multimodal cuando se integra con un LLM (la familia incluye variantes tipo SdLIP-8B con Qwen3-8B).
- Capacidades de inteligencia espacial en variantes mayores: VSI-Bench, MindCube, ViewSpatial, 3DSRBench.
- Uso en manipulacion robotica (la model card reporta resultados en el eje robotic con media de 85.3 en variantes mayores).
- No se documenta soporte de tool calling, function calling ni modo thinking: es un encoder visual, no un modelo generativo de texto.

## Casos de uso

- Vision encoder en un VLM propio: usar SdLIP-300M como extractor de caracteristicas congelado delante de un LLM para tareas de captioning, VQA o grounding, aprovechando que mantiene tanto semantica como estructura espacial.
- Segmentacion semantica y estimacion de profundidad: al conservar patch tokens alineados con DINOv3, el encoder transfiere bien a cabezas densas sin fine-tuning del backbone.
- Robótica de manipulacion: las representaciones espaciales robustas permiten alimentar politicas de agarre y navegacion que requieren localizacion precisa de objetos, no solo reconocimiento.
- Razonamiento espacial en agentes: integrado en un VLM, sirve para tareas como estimar distancias, orientaciones relativas o relaciones 3D entre objetos en escenas.
- Busqueda y recuperacion multimodal: los composer tokens alineados con lenguaje permiten indexar imagenes por descripcion textual en sistemas de retrieval.
- Preprocesado en pipelines de datos visuales: extraccion de embeddings para deduplicacion, clustering o filtrado de datasets de imagenes a gran escala.
- Base para fine-tuning ligero: al ser un encoder de 300M con licencia Apache 2.0, es viable ajustarlo en una sola GPU para dominios especificos (medico, industrial, satelital).

## Benchmarks y rendimiento

La model card proporciona resultados de la familia SdLIP en variantes mayores (SdLIP-8B) y comparaciones controladas de encoders congelados. Los datos disponibles en la informacion proporcionada son parciales.

Inteligencia espacial tras SFT espacial (SdLIP-8B con Qwen3-8B):

| Benchmark | SdLIP-8B | SenseNova-SI-Qwen3-VL-8B | Cambrian-S-7B |
|---|---:|---:|---:|
| VSI-Bench | 71.4 | 64.8 | 62.9 |
| 3DSRBench | 54.9 | 53.2 | 45.0 |
| EmbSpatial | 71.6 | 72.5 | 72.8 |
| MMSI | 38.2 | 38.1 | 27.1 |
| MindCube | 92.9 | 73.8 | 37.9 |
| ViewSpatial | 59.6 | 51.2 | 41.3 |
| BLINK | 54.1 | 61.9 | 37.9 |
| SITE | 33.0 | 49.6 | 36.1 |

Comparacion controlada de encoders congelados (extracto disponible):

| Benchmark | SigLIP2 | DINOv3 | WebSSL | SdLIP |
|---|---:|---:|---:|---:|
| VSI-Bench | 51.2 | 54.9 | 53.7 | 61.1 |

La model card indica ademas que SdLIP iguala a SigLIP2 en comprension multimodal (59.0 vs. 59.3 de media), supera a SigLIP2, DINOv3 y WebSSL en el eje espacial (media 53.6) y en el eje robotico (media 85.3), y mantiene el nivel de DINOv3 en prediccion densa. No se han publicado en la informacion disponible resultados especificos del checkpoint de 300M ni cifras detalladas de MMLU, HumanEval o GSM8K (no aplicables a un encoder visual).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 para los 303M de parametros; en FP16 alrededor de 0,6 GB incluyendo overhead, y en FP32 con activaciones de imagen 256 px por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es sobrada para inferencia; para fine-tuning completo se recomienda A100 40 GB o H100 para lotes grandes, aunque un ajuste ligero cabe en RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa), exportacion a ONNX/TensorRT para produccion, integracion en pipelines de vLLM/TGI como encoder de un VLM (no como LLM independiente), y llama.cpp no aplica por ser un encoder visual.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un encoder de 300M a 256 px se espera un throughput alto (cientos de imagenes por segundo en A100), pero no se confirma con datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SdLIP-300M | 303M | 256 px | Semantica + espacial desacopladas | Apache 2.0 | Hugging Face |
| SigLIP2 | no disponible en esta ficha | no disponible | Alineacion imagen-texto CLIP-style | no disponible | Hugging Face |
| DINOv3 | no disponible en esta ficha | no disponible | SSL puro, representacion espacial | no disponible | Hugging Face |
| WebSSL | no disponible en esta ficha | no disponible | SSL a escala web | no disponible | Hugging Face |

Segun la model card, SdLIP iguala a SigLIP2 en comprension multimodal y supera a SigLIP2, DINOv3 y WebSSL en tareas espaciales y roboticas, manteniendo el rendimiento de DINOv3 en prediccion densa. Los detalles de parametros y contexto de los competidores no figuran en la informacion disponible.

## Limitaciones y advertencias

- Es un encoder visual, no un modelo generativo: no produce texto, codigo ni respuestas; requiere un LLM o cabezas especificas para tareas downstream.
- El checkpoint publicado es de 256 px y 300M de parametros; los resultados destacados de la model card corresponden a variantes mayores (8B), por lo que el rendimiento real de este checkpoint puede ser inferior.
- No se documentan sesgos especificos, pero al entrenarse con datos web y captioning hereda los sesgos de esos datasets.
- Riesgo de alucinacion no aplica directamente al encoder; si se integra en un VLM, el riesgo recae en el LLM.
- Idiomas soportados no documentados: la alineacion linguistica depende del caption head usado en el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento y del profesor DINOv3 subyacente.
- No hay informacion sobre cuantizaciones oficiales ni sobre estabilidad en produccion a gran escala.
- El modelo se publico en diciembre de 2026 y tiene pocas descargas (90) y likes (4), por lo que la validacion por la comunidad es todavia limitada.

## Enlaces

- Hugging Face: https://huggingface.co/almoonysl/SdLIP-300M-256px-pretrain
- Paper (arXiv): https://arxiv.org/abs/2612.02243
- Pagina del proyecto: https://almoonysl.github.io/projects/sdlip
- Perfil del autor principal: https://almoonysl.github.io
- Perfil de Zhe Liu: https://happinesslz.github.io/
- Perfil de Yuxiang Lu: https://innovator-zero.github.io/
- Perfil de Zhenya Yang: https://huster-yzy.github.io/
- Perfil de Hengshuang Zhao: https://i.cs.hku.hk/~hszhao/
- Coleccion de modelos SdLIP en Hugging Face: https://huggingface.co/almoonysl/collections
