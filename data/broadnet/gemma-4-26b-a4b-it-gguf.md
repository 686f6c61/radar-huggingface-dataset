# Broadnet/gemma-4-26B-A4B-it-GGUF

## Resumen
Gemma 4 26B-A4B IT es un modelo multimodal de arquitectura Mixture of Experts (MoE) desarrollado por Google, con 26B parámetros totales y aproximadamente 4B activos por token. Acepta entradas de texto e imagen (pipeline `image-text-to-text`) y está afinado para instrucciones y conversación. Esta ficha se centra en la cuantización GGUF Q4_K_M publicada por Broadnet el 30 de diciembre de 2026, orientada a su ejecución con llama.cpp y llama-server, con la torre de visión incluida como fichero separado.

La cuantización reduce el modelo base a un fichero principal de 15,78 GiB más un fichero `mmproj-BF16.gguf` de 1,11 GiB para la visión. Broadnet ha aplicado su propia matriz de importancia (imatrix) calibrada con una mezcla de chat, código, razonamiento, llamadas a herramientas, documentos largos y texto en 100 idiomas, y afirma que mantiene un rendimiento a la par del Q4_K_M habitual del modelo en las pruebas evaluadas. Es relevante ahora por su tamaño manejable en GPUs de 24 GB, su soporte de contexto largo agregado y su licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen y texto); detalles exactos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B; el autor se refiere a él como 26B) |
| Parametros activos | ~4B (implícitos en el nombre A4B; cifra exacta no disponible) |
| Longitud de contexto | No especificada en la model card; la configuración de ejemplo sugiere caches de hasta 131.072 tokens entre 8 usuarios |
| Tipos de cuantizacion | GGUF Q4_K_M (expertos en 4 y 5 bits, atención, capas feed-forward compartidas y embeddings en 8 bits); torre de visión en BF16 |
| Idiomas soportados | No disponibles oficialmente; la imatrix se calibró con texto en 100 idiomas y se evaluó traducción a 12 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento
El modelo base es un Transformer Mixture of Experts multimodal diseñado por Google, con ~25,2B parámetros totales y enrutado a aproximadamente 4B parámetros activos por token. La model card no detalla componentes internos como el número exacto de expertos, la configuración de atención ni si existe alguna innovación específica (decodificación especulativa, attention linear u otras). Se desconoce el proceso de entrenamiento (número de tokens, mezcla del dataset, RLHF o DPO), el modelo se presenta como versión instruct (IT).

La cuantización de Broadnet aplica formatos mixtos: los expertos se cuantizan a 4 y 5 bits, mientras que la atención, las capas feed-forward compartidas y los embeddings se mantienen en 8 bits, replicando el esquema del Q4_K_M de Unsloth. La imatrix se construyó con datos propios de chat, código, razonamiento, llamadas a herramientas, documentos largos y 100 idiomas. La torre de visión se mantiene en 16 bits (BF16) en un fichero separado, y el tokenizador y la plantilla de chat de Google no se han modificado.

## Capacidades
- Generación de texto e imagen-texto (pipeline `image-text-to-text`) mediante la torre de visión en `mmproj-BF16.gguf`.
- Razonamiento, generación de código y matemáticas elementales, evaluados en la tabla de resultados.
- Salida de JSON estricto cuando se envía un esquema con la petición.
- Traducción multilingüe: evaluado en 12 idiomas y dialectos con COMET-22.
- Procesamiento de documentos largos (evaluado con documentos de 20.000 y 49.000 tokens).
- Llamadas a herramientas (tool calling) mencionadas como parte de la calibración de la imatrix.
- Respuestas con citación de líneas mediante marcas tipo ⟦#12⟧ (Capacidad evaluada en la ficha de Broadnet).
- Modo conversacional con plantilla Jinja (`--jinja`).
- No se documentan capacidades de audio, vídeo ni agentes multi-paso en la información disponible.

## Casos de uso
- Autocompletado y generación de código en IDE: el modelo resuelve 563 de 582 problemas de programación en la evaluación del autor con una RTX 3090, lo que lo hace apto para asistencia de código en local.
- Análisis de documentos largos (contratos, informes, expedientes): con soporte de documentos de hasta 49.000 tokens en la evaluación y caches configurables de 131.072 tokens, permite resumir y preguntar sobre textos extensos en una única pasada.
- Atención al cliente en local: la combinación de 8 usuarios con 131.072 tokens de cache compartida permite servir sesiones multi-turno sin salir del servidor propio.
- Extracción de datos estructurados: la capacidad de devolver JSON estricto con 240 de 240 aciertos en la evaluación facilita integrar el modelo en pipelines ETL donde la salida debe parsearse sin errores.
- Procesamiento de imágenes con preguntas en lenguaje natural: el fichero de visión de 1,11 GiB permite puntuar, describir o extraer información de imágenes (capturas, facturas, fotografías) en el mismo servidor que el texto.
- Traducción automática: con COMET-22 de 82,74 en 2.400 pasajes y 12 idiomas y dialectos evaluados, sirve para traducción de apoyo en contenidos internos.
- Razonamiento y matemáticas con citas: para entornos educativos o de análisis donde las respuestas deben referenciar líneas concretas de un texto fuente, gracias a la evaluación de citas limpias en 304 de 318 casos.
- Despliegue en estaciones de trabajo sin nube: con 15,78 GiB de pesos cabe en una GPU de 24 GB y se ejecuta con llama.cpp sin conexión externa.

## Benchmarks y rendimiento

Resultados publicados por Broadnet, comparando esta cuantización con el Q4_K_M habitual del modelo, ambos en llama.cpp sobre una RTX 3090 (350 W):

| Test | Esta cuantización (15,78 GiB) | Q4_K_M habitual |
|---|---:|---:|
| Problemas de código resueltos (de 582) | 563 | 563 |
| Matemáticas escolares (de 250) | 240 | 243 |
| Instrucciones con JSON estricto (de 240) | 240 | 240 |
| Preguntas sobre documentos de 20.000 y 49.000 tokens, correctas (de 280) | 226 | 226 |
| Mismos documentos, respuestas que no terminan (de 280) | 12 | 17 |
| Respuestas de compra que citan líneas con marcas ⟦#12⟧, marcas limpias (de 318) | 304 | 306 |
| Respuestas evaluadas a ciegas, 72 tareas (0-100) | 78,3 | 76,7 |
| Traducción a 12 idiomas y dialectos, COMET-22, 2.400 pasajes | 82,74 | 82,69 |

Velocidad: tokens por segundo con 2.048 tokens de entrada y 256 de salida.

| Escenario | Esta cuantización | Q4_K_M habitual |
|---|---:|---:|
| Escritura, una petición | 134 | 134 |
| Escritura, ocho peticiones simultáneas | 309 | 312 |
| Lectura del prompt | 4.024 | 3.923 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 15,78 GiB (texto) más 1,11 GiB (visión BF16). Con caches KV y overhead de runtime, el modelo cabe razonablemente en GPUs de 24 GB; la configuración de ejemplo con 131.072 tokens de cache repartidos entre 8 usuarios asume una tarjeta de 24 GB.
- GPU recomendadas: RTX 3090 (utilizada por el autor para las mediciones), y por extensión RTX 4090, A100, H100 o cualquier GPU con 24 GB o más de VRAM.
- Consumer GPU: cabe en RTX 3090, RTX 4090 y tarjetas A6000/similares. En GPUs de 16 GB no hay margen para los pesos completos; en 12 GB sería necesario un cuantizado menor, no disponible en este repositorio.
- Opciones de despliegue: llama.cpp y llama-server (probado); GGUF es compatible con Ollama y otros front-ends de llama.cpp. La model card indica que una versión reciente de llama.cpp carga el fichero de visión automáticamente.
- Latencia y throughput estimados: 134 tokens/s con una petición y 309 tokens/s con ocho concurrentes (2.048 de entrada, 256 de salida) en RTX 3090; lectura del prompt a 4.024 tokens/s.
- Parámetros recomendados de muestreo: temperatura 1,0, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B IT (Q4_K_M Broadnet, este) | ~25,2B totales, ~4B activos | No especificado en card; configurable a 131k agregados | Tabla de benchmarks del autor (no benchmarks estándar) | Apache 2.0 | GGUF + mmproj BF16 |
| Gemma 4 26B-A4B IT (Q4_K_M habitual) | ~25,2B totales, ~4B activos | No especificado | Prácticamente idéntico al anterior en todos los tests | Apache 2.0 | GGUF |
| Gemma 4 26B-A4B IT (base de Google) | ~25,2B totales, ~4B activos | No disponible | No disponible | Apache 2.0 | Pesos originales del modelo base |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de otras familias con datos verificables (parámetros, contexto, benchmarks y licencia) para contrastar.

## Limitaciones y advertencias
- No se han publicado benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K): los resultados proceden de evaluaciones internas de Broadnet y no son directamente comparables con otras publicaciones.
- Sesgos: no hay información sobre sesgos de género, raza, idioma o dominio; el entrenamiento base es de Google y no se documentan estudios de alineamiento o sesgo.
- Alucinación: como todo modelo generativo, puede producir información inventada; la model card recomienda enviar un esquema JSON cuando se requiere salida estructurada, lo que no elimina el riesgo de contenido incorrecto dentro de los campos.
- Contexto: el contexto máximo nominal del modelo no se especifica en la card; la configuración de ejemplo de 131.072 tokens es agregada entre usuarios y depende de llama.cpp.
- Idiomas: no se detalla la lista oficial de idiomas soportados; la imatrix se calibró en 100 idiomas, pero no se garantiza calidad uniforme en todos ellos.
- Cuantización agresiva: los expertos están en 4 y 5 bits y algunos tensores en 8 bits; las tareas que requieran precisión numérica fina (matemáticas complejas, cálculos extensos) pueden degradarse respecto al modelo en BF16.
- Licencia: Apache 2.0 permite uso comercial sin restricciones documentadas, heredando las condiciones del lanzamiento de Google; consultar los términos exactos del modelo base si se redistribuye.
- Validación de despliegue: las medidas de velocidad y calidad corresponden a una RTX 3090 con llama.cpp y configuración concreta; otros backends, GPUs o versiones de llama.cpp pueden alterar los resultados.
- Uso de visión: requiere cargar `mmproj-BF16.gguf`; la calidad de visión de este fichero no se mide en la ficha del autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
