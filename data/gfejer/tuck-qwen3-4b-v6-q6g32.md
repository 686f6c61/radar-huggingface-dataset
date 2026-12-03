# gfejer/tuck-qwen3-4b-v6-q6g32

## Resumen

Tuck naming model es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba, desarrollado por el autor independiente gfejer como motor por defecto de Tuck, una aplicacion de barra de menu para macOS que renombra y archiva documentos descargados segun su contenido, ejecutandose integramente en local. El modelo recibe un nombre de fichero, una URL de origen, metadatos y hasta 2.000 caracteres del texto del documento, y devuelve un objeto JSON con tres campos: tipo de documento, titulo e emisor.

La relevancia de este modelo no reside en su rendimiento generalista, sino en su especializacion extrema: es un clasificador de documentos destilado de un modelo profesor (DeepSeek V4.1-Flash) y empaquetado en formato MLX de 6 bits (group size 32) para inferencia eficiente en Apple Silicon. Con 4.022.468.096 parametros y un tamano de repositorio de 3,5 GB, ocupa 4,4 GB de memoria en pico y procesa un documento en aproximadamente 0,83 segundos de mediana en un chip M5 Pro.

El modelo solo funciona con el prompt exacto con el que fue entrenado, descrito en el fichero `tuck-model.json` del repositorio, e incluye un bloque think vacio en la plantilla. Esta disenado para hungaro e ingles, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA sobre base de 4 bits |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a 2.000 caracteres de texto por diseno) |
| Tipos de cuantizacion | 6 bits, group size 32 (forma distribuida); base entrenada en 4 bits |
| Idiomas soportados | hungaro (hu), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,5 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo con QLoRA mediante mlx-lm sobre la version de 4 bits del modelo base, con rango 16, aplicado a las 36 capas y a todas las proyecciones de atencion y MLP, durante aproximadamente 2 epocas sobre 5.451 ejemplos. La perdida se calcula unicamente sobre la respuesta. Los hiperparametros incluyen learning rate de 5e-5, decaimiento coseno, 80 pasos de warm-up, batch de 8 y 1.360 pasos totales. Posteriormente el adaptador se fusiono y se recuantizo a 6 bits con group size 32.

Los datos de entrenamiento comprenden unos 5.500 documentos: PDFs reales del corpus CC-MAIN-2021-31 (Digital Corpora) y ficheros Office de Common Crawl, mayoritariamente de sitios hungaros y educativos; documentos sinteticos generados por el modelo profesor (facturas, recibos, extractos, billetes, reservas, cartas, contratos, formularios y material de curso), algunos simulando escaneos y fotografias; y capturas de paginas web publicas. Aproximadamente el 60% es hungaro y un tercio ingles. Parte de los datos paso por OCR de Apple Vision, de modo que el modelo ha visto ruido OCR real. Las etiquetas se destilaron de DeepSeek V4.1-Flash con tres ejecuciones por documento y voto mayoritario. No se usaron datos personales del autor para entrenamiento ni etiquetado.

## Capacidades

- Clasificacion de documentos en 27 categorias predefinidas (invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image, other).
- Extraccion de titulo descriptivo (maximo 80 caracteres) y emisor (maximo 60 caracteres) en formato JSON estricto.
- Generacion de JSON conforme a esquema, con decodificacion restringida en la aplicacion.
- Procesamiento de entradas multimodales a nivel de metadatos: nombre de fichero, URL de origen, tipo y numero de paginas, metadatos del documento y hasta 2.000 caracteres de texto.
- Tolerancia a ruido OCR procedente de escaneos y fotografias.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no es un chat generalista).
- Capacidades multilingues limitadas a hungaro e ingles; los titulos se mantienen en el idioma del documento.
- Modo thinking: la plantilla incluye etiquetas think vacias, sin razonamiento explicito.

## Casos de uso

- Renombrado automatico de documentos descargados: el modelo genera un titulo y un tipo a partir del contenido, y la aplicacion construye el nombre de fichero con codigo plano, usando la fecha de descarga y nunca la del modelo. Es el caso de uso principal para el que fue entrenado.
- Archivado en carpetas por tipo de documento: la clasificacion en 27 categorias permite enrutar facturas, contratos, billetes o apuntes a carpetas distintas de forma automatica.
- Gestion de facturas y recibos personales: con entradas como "Invoice no. EE-2026-104233" y "Total amount due", el modelo identifica el emisor y el concepto para organizar el archivo fiscal.
- Procesamiento de material academico: los tipos lecture, notes, exercise, exam, homework y essay cubren documentos educativos hungaros e ingleses, utiles para estudiantes que descargan apuntes y examenes.
- Extraccion de emisor para conciliacion documental: el campo issuer permite agrupar documentos por organizacion emisora, aunque la aplicacion descarta emisores que el documento no menciona.
- Digitalizacion de documentos escaneados: al haberse entrenado con ruido OCR de Apple Vision, el modelo tolera texto imperfecto de escaneos y fotografias de documentos.
- Clasificacion por lotes en macOS: con 0,83 segundos por documento y 4,4 GB de pico de memoria en M5 Pro, es viable procesar colas de descargas en segundo plano en un portatil.

## Benchmarks y rendimiento

| Metrica | Tuck Qwen3-4B v6 | Modelo profesor (DeepSeek V4.1-Flash) |
|---|---|---|
| Precision en conjunto held-out (137 documentos publicos) | 58% | 64% |
| Precision en ficheros personales y publicos | 54% | no disponible |
| Propuestas usables sin cambios (conjunto publico) | ~70% | no disponible |
| Latencia mediana por documento (M5 Pro) | 0,83 s | no disponible |
| Memoria pico (M5 Pro) | 4,4 GB | no disponible |

Un documento se considera correcto cuando coinciden tipo, titulo (con criterio flexible) e emisor. La evaluacion se realizo sobre 290 documentos reales con etiquetas revisadas manualmente.

## Requisitos de hardware

- Inferencia exclusivamente en Apple Silicon mediante MLX; no hay soporte documentado para CUDA ni CPU x86.
- Memoria pico de 4,4 GB durante la inferencia; el repositorio ocupa 3,5 GB en disco.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; el rendimiento medido corresponde a un M5 Pro.
- Despliegue mediante mlx-lm (funciones `load` y `generate`) y huggingface_hub para descarga del snapshot.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX y la dependencia del prompt especifico.
- Throughput aproximado de 1,2 documentos por segundo en M5 Pro (mediana de 0,83 s por documento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Tuck Qwen3-4B v6 (este) | 4.022 M | no disponible (entrada de 2.000 caracteres) | Clasificacion y nombrado de documentos, hu/en | Apache 2.0 | MLX 6 bits |
| tuck-qwen3-1.7b-v7s-q4 (mismo autor) | ~1.700 M | no disponible | Misma tarea, variante mas rapida | Apache 2.0 | MLX 4 bits |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | Chat generalista multilingue | Apache 2.0 | safetensors, GGUF |
| DeepSeek V4.1-Flash (profesor) | no disponible | no disponible | Modelo generalista usado para destilacion | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo funciona con el prompt y el formato de entrada exactos con los que fue entrenado; no es un modelo de chat generalista.
- Entrenado principalmente con documentos hungaros e ingleses; otros idiomas funcionan peor.
- Precision limitada: 58% en el conjunto held-out y 54% en ficheros personales y publicos, con etiquetas estrictas.
- Los titulos pueden resultar demasiado genericos o demasiado detallados.
- El emisor puede ser el sitio web de origen en lugar de la organizacion que emitio el documento; la aplicacion descarta emisores no mencionados en el texto.
- Riesgo de alucinacion en campos JSON: el modelo puede proponer titulos o emisores no presentes en el documento, por lo que la aplicacion aplica validacion y decodificacion restringida al esquema.
- Los tipos screenshot, photo e image siguen en el vocabulario, pero la aplicacion no procesa imagenes.
- La entrada de texto esta limitada a 2.000 caracteres, lo que puede perder informacion en documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ha publicado la aplicacion Tuck ni su codigo fuente.
- No se han documentado sesgos especificos mas alla de la sobrerrepresentacion de documentos hungaros y educativos en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Variante menor: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Digital Corpora: https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
