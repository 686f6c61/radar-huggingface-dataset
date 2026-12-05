# almoonysl/SdLIP-256px-Qwen3-8B-SI

## Resumen

SdLIP-256px-Qwen3-8B-SI es un modelo multimodal imagen-texto desarrollado por el grupo HKU-SAIL de la Universidad de Hong Kong (Jinghua Hou, Zhe Liu, Yuxiang Lu, Zhenya Yang y Hengshuang Zhao). Se construye sobre un codificador visual SdLIP congelado (resolucion de 256 px) acoplado a un modelo de lenguaje Qwen3-8B, y ha sido afinado especificamente para tareas de inteligencia espacial sobre el dataset SenseNova-SI-8M.

La innovacion central de SdLIP es la descomposicion del espacio de representacion visual en dos vias de tokens diferenciadas: tokens "composer" que capturan informacion semantica (el "que") y tokens "patch" que preservan informacion espacial (el "donde"). Esta separacion busca mejorar la comprension de relaciones espaciales, una debilidad recurrente en los modelos vision-language convencionales.

Con 8.514.877.440 parametros totales y un repositorio de 17 GB en safetensors, el modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto condicionada por imagen. Su relevancia actual reside en que aborda benchmarks de razonamiento espacial (VSI-Bench, MindCube, ViewSpatial) donde supera a alternativas como SenseNova-SI-Qwen3-VL-8B y Cambrian-S-7B, aunque con 44 descargas y 2 likes su adopcion practica es todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SdLIP (congelado) + LLM Qwen3-8B |
| Parametros totales | 8.514.877.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un codificador visual SdLIP congelado que opera a 256 px y un modelo de lenguaje Qwen3-8B. La particularidad del codificador SdLIP es la decodificacion de la representacion visual en dos rutas de tokens: composer tokens para informacion semantica y patch tokens para informacion espacial. Segun la model card, esta es la variante "SI" (spatial intelligence) del modelo base SdLIP-256px-Qwen3-8B, afinada sobre el dataset SenseNova-SI-8M.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la estrategia de alineacion entre el codificador visual y el LLM, ni si el entrenamiento congela el LLM o solo el encoder. El paper asociado (arXiv:2612.02243) es la referencia para los detalles tecnicos completos.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Razonamiento espacial: comprension de relaciones 3D, perspectiva y posiciones relativas entre objetos.
- Comprension de escenas y descripcion visual.
- Razonamiento visual multi-paso en tareas de orientacion y navegacion.
- Capacidad conversacional multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- Idiomas soportados: no disponible.

## Casos de uso

- Robotica y navegacion asistida: el modelo puede interpretar imagenes de un entorno y razonar sobre posiciones relativas de objetos, aprovechando su rendimiento en VSI-Bench (71.4) para tareas de estimacion espacial.
- Analisis de imagenes medicas o tecnicas: la separacion entre informacion semantica y espacial permite describir hallazgos y su localizacion en la imagen en un mismo paso.
- Asistentes de accesibilidad: descripcion de escenas con enfasis en la disposicion espacial de los elementos, util para personas con discapacidad visual.
- Verificacion de montaje o inspeccion industrial: el modelo puede evaluar si los componentes de una imagen estan correctamente posicionados segun relaciones espaciales.
- Educacion STEM: resolucion de problemas de geometria y visualizacion 3D a partir de diagramas, apoyandose en su rendimiento en 3DSRBench (54.9).
- Analisis de imagenes satelitales o mapas: interpretacion de distribuciones espaciales y relaciones entre regiones.
- Prototipado de agentes visuales: integracion via transformers para pipelines experimentales de razonamiento multimodal.

## Benchmarks y rendimiento

Resultados de inteligencia espacial publicados en la model card:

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

El modelo lidera en VSI-Bench, 3DSRBench, MMSI, MindCube y ViewSpatial, pero queda por detras de SenseNova-SI-Qwen3-VL-8B en EmbSpatial, BLINK y SITE. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 17 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits: en torno a 5 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) viable en fp16 con margen ajustado.
- Consumer GPU: posible en RTX 4090 en fp16; en RTX 3090 (24 GB) tambien con margen limitado; GPUs de 16 GB requeririan cuantizacion.
- Opciones de despliegue: transformers (libreria oficial declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VSI-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SdLIP-256px-Qwen3-8B-SI | 8.5 B | no disponible | 71.4 | Apache 2.0 | Hugging Face |
| SenseNova-SI-Qwen3-VL-8B | ~8 B | no disponible | 64.8 | no disponible | no disponible |
| Cambrian-S-7B | ~7 B | no disponible | 62.9 | no disponible | no disponible |

SdLIP-8B destaca en razonamiento espacial puro (MindCube 92.9 frente a 73.8 y 37.9), mientras que SenseNova-SI-Qwen3-VL-8B rinde mejor en tareas visuales generales como BLINK y SITE.

## Limitaciones y advertencias

- Modelo con adopcion muy baja (44 descargas, 2 likes): escasa validacion comunitaria y pocos reportes de uso real.
- Rendimiento inferior a SenseNova-SI-Qwen3-VL-8B en BLINK (54.1 frente a 61.9) y SITE (33.0 frente a 49.6), lo que sugiere menor robustez en tareas visuales generales.
- Resultados en MMSI bajos en terminos absolutos (38.2), lo que indica margen de mejora en razonamiento espacial complejo.
- No se documentan idiomas soportados ni evaluacion multilingue.
- No se especifica la longitud de contexto, dato critico para planificar despliegues.
- Riesgo de alucinacion no cuantificado; al ser un modelo afinado sobre un dataset especifico (SenseNova-SI-8M), puede degradarse fuera de ese dominio.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del codificador SdLIP y del LLM Qwen3 subyacente.
- No hay informacion sobre sesgos, filtros de seguridad ni moderacion de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almoonysl/SdLIP-256px-Qwen3-8B-SI
- Paper: https://arxiv.org/abs/2612.02243
- Pagina del proyecto: https://almoonysl.github.io/projects/sdlip
- Repositorio GitHub: https://github.com/hku-sail/SdLIP
- Coleccion de modelos SdLIP: https://huggingface.co/almoonysl/collections
- Perfil del autor principal: https://almoonysl.github.io
