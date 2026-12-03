# gfejer/tuck-qwen3-1.7b-v7s-q4

## Resumen

Tuck qwen3 1.7B v7s q4 es un modelo derivado de Qwen/Qwen3-1.7B, afinado por el desarrollador gfejer para una tarea muy concreta: clasificar documentos descargados y proponer un tipo, un titulo y un emisor a partir de la informacion legible del archivo (nombre, URL de origen, metadatos y los primeros 2000 caracteres de texto). Forma parte de Tuck, una aplicacion de barra de menus para macOS que renombra y archiva documentos localmente, sin enviar datos a la nube.

El modelo no es un asistente general, sino un componente especializado que responde con un objeto JSON de tres campos. Se distribuye en formato MLX cuantizado a 4 bits (0,97 GB), pensado para Macs con 8 GB de memoria, y actua como la variante rapida del modelo principal de 4B del mismo proyecto. La licencia es Apache 2.0 y los idiomas de trabajo son hungaro e ingles.

Su relevancia radica en el enfoque: destilacion de etiquetas desde un modelo mayor (DeepSeek V4.1-Flash) sobre unos 7500 documentos reales y sinteticos, con QLoRA sobre la base cuantizada, para obtener una precision del 47% en el conjunto de validacion retenido con una latencia de unos 0,3 segundos por documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), afinado con QLoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la entrada se limita a los primeros 2000 caracteres de texto) |
| Tipos de cuantizacion | 4 bits (MLX), adaptador fusionado |
| Idiomas soportados | hungaro (hu) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y se afina mediante QLoRA con mlx-lm sobre la base ya cuantizada a 4 bits. La configuracion del adaptador es rango 16, aplicado a las 28 capas y a todas las proyecciones de atencion y MLP, durante aproximadamente 2 epocas sobre 7506 ejemplos. El ajuste usa tasa de aprendizaje 1e-4, decaimiento coseno, 80 pasos de calentamiento, tamano de lote 8 y 1880 pasos, con la perdida calculada solo sobre la respuesta.

Los datos de entrenamiento combinan documentos publicos reales (PDFs del corpus CC-MAIN-2021-31 de Digital Corpora y archivos de Office de Common Crawl, mayoritariamente sitios hungaros y educativos), documentos sinteticos generados por el modelo profesor (facturas, recibos, extractos, billetes, reservas, cartas, contratos, formularios y material de curso, algunos simulando escaneos y fotos), capturas de paginas web publicas y algunas fotos de Wikimedia Commons. Aproximadamente el 60% es hungaro y un tercio ingles; parte de los datos paso por OCR de Apple Vision para que el modelo viera ruido real de OCR. Las etiquetas se destilaron de DeepSeek V4.1-Flash, con voto mayoritario de tres ejecuciones en parte de los documentos, y se excluyeron las etiquetas con titulos de mas de 60 caracteres (salvo articulos, libros y papers) para evitar que el modelo copiara titulos-frase del profesor. No se usaron datos personales del autor en el entrenamiento.

## Capacidades

- Clasificacion de documentos en 27 tipos predefinidos (invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image, other).
- Extraccion de un titulo descriptivo y de un emisor a partir del contenido, con salida JSON de tres campos.
- Procesamiento de entradas multimodales en forma textual: nombre de archivo, URL de origen, tipo de archivo con numero de paginas, metadatos del documento y hasta 2000 caracteres de texto.
- Robustez ante ruido de OCR, al haber sido entrenado con texto pasado por Apple Vision OCR.
- Generacion de titulos cortos (la mayoria por debajo de 50 caracteres), adecuados para nombres de archivo.
- Soporte de documentos en hungaro e ingles; los titulos se mantienen en el idioma del documento.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision real; no es un modelo de chat general.

## Casos de uso

- Renombrado automatico de descargas: el modelo recibe nombre, URL, metadatos y texto del archivo y devuelve tipo, titulo y emisor; la aplicacion construye con codigo el nombre de archivo y la carpeta, lo que permite clasificar cientos de descargas sin intervencion manual.
- Archivo local con privacidad: al ejecutarse en MLX sobre el Mac del usuario, permite organizar facturas, contratos y recibos sin enviar contenido sensible a servicios externos.
- Procesamiento por lotes en equipos de 8 GB: con 0,3 s por documento y 1,8 GB de pico de memoria, es viable clasificar bibliotecas de documentos en portatiles modestos.
- Digitalizacion de facturas y extractos: la clasificacion por tipo y emisor facilita separar documentos financieros de otro material descargado y alimentar flujos de contabilidad.
- Organizacion de material academico: distingue apuntes, ejercicios, examenes, presentaciones y articulos, util para estudiantes e investigadores que acumulan PDFs de cursos y papers.
- Preprocesado para pipelines de gestion documental: la salida JSON estructurada se puede validar contra un esquema y usar como primer paso antes de un modelo mayor o de una revision humana.
- Filtrado de ruido en carpetas de descargas: identifica capturas, fotos e imagenes frente a documentos con contenido textual, lo que ayuda a descartar archivos irrelevantes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision exacta en conjunto retenido (tipo, titulo y emisor correctos) | 47% |
| Precision en archivos personales y publicos | 50% |
| Titulos de mas de 50 caracteres en archivos personales | 8% (modelo anterior: 15%; etiquetas revisadas: 6%) |
| Latencia mediana por documento (M5 Pro) | ~0,3 s |
| Memoria pico | 1,8 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Como referencia interna del proyecto, el modelo de 4B alcanza un 58% y el modelo profesor un 64% en la misma tarea.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX; el modelo esta pensado para Macs con 8 GB de memoria unificada.
- Memoria pico medida de 1,8 GB, con un peso en disco de 0,97 GB.
- GPU recomendadas: cualquier chip Apple Silicon (el autor reporta tiempos en M5 Pro); no hay datos para GPU NVIDIA o AMD.
- No se distribuyen pesos GGUF ni versiones para llama.cpp, Ollama, vLLM o TGI; el unico runtime documentado es mlx-lm.
- Latencia mediana de aproximadamente 0,3 segundos por documento en M5 Pro; no se dispone de datos de throughput agregado.
- La decodificacion en la aplicacion es greedy y restringida al esquema JSON (titulo de hasta 80 caracteres, emisor de hasta 60).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuck-qwen3-1.7b-v7s-q4 | 1,72B | no disponible | 47% (retenido), 50% (personal/publico) | Apache 2.0 | Hugging Face, MLX 4 bits |
| tuck-qwen3-4b-v6-q6g32 | ~4B | no disponible | 58% | Apache 2.0 | Hugging Face, MLX 6 bits |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | no evaluado en esta tarea | Apache 2.0 | Hugging Face |
| DeepSeek V4.1-Flash (profesor) | no disponible | no disponible | 64% | terminos que permiten destilacion | servicio propietario |

La comparacion con modelos genericos de proposito general no es significativa: este modelo solo funciona con el prompt y el formato de entrada para los que fue entrenado.

## Limitaciones y advertencias

- Disenado exclusivamente para el prompt y el formato de entrada de Tuck; no es un modelo de chat general y su uso fuera de ese esquema degrada la calidad.
- Entrenado principalmente con documentos hungaros e ingleses; otros idiomas funcionan peor.
- Menos preciso que el modelo de 4B, sobre todo en el campo emisor, que a veces corresponde al sitio de origen en lugar de a la organizacion que emitio el documento.
- Los titulos pueden ser demasiado genericos o demasiado detallados; la aplicacion descarta un emisor que el documento no menciona.
- Los tipos screenshot, photo e image siguen en el vocabulario, aunque la informacion disponible no detalla su comportamiento actual.
- Riesgo de alucinacion en campos no presentes en el texto de entrada, especialmente cuando el contenido esta truncado a 2000 caracteres o ausente.
- La aplicacion Tuck y su codigo fuente no se han publicado todavia, por lo que la integracion practica depende de reproducir manualmente el formato de prompt.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- Modelo principal de 4B: https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Modelo anterior reemplazado: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v2-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Digital Corpora: https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
- Wikimedia Commons: https://commons.wikimedia.org
