# nectec/Pathumma-vision-3.1.0-Granite-Docling

## Resumen

Pathumma-vision-3.1.0-Granite-Docling es un modelo experimental de OCR y parseo de documentos tailandeses desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia). Se trata de un fine-tuning completo del modelo IBM Granite-Docling v2 de 500 millones de parametros, adaptado para leer imagenes de paginas en tailandes (con ingles mezclado) y producir DocLang, el formato de salida estructurado de Granite-Docling que incluye cajas delimitadoras por bloque y tablas en formato OTSL, convertible posteriormente a Markdown.

El modelo resuelve un problema concreto: la digitalizacion estructurada de documentos tailandeses con preservacion de layout y tablas, una tarea donde los modelos genericos multilingues rinden peor. Sin embargo, el propio autor lo posiciona explicitamente como el mas debil de sus tres modelos de OCR tailandes y lo publica principalmente para comparacion e investigacion, recomendando sus hermanos Pathumma-vision-3.1.0 y Pathumma-vision-3.1.0-LightOnOCR para uso real.

Con 543,5 millones de parametros y un tamano de repositorio de 2,2 GB, es un modelo pequeno orientado a despliegue en entornos con recursos limitados, aunque su latencia reportada (25-45 segundos por pagina en una A100) resulta alta para su tamano. Su licencia Apache-2.0, heredada del modelo base, facilita su uso comercial y su experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de Granite-Docling v2) |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Tailandes (con ingles mezclado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-docling-v2-500m`, un modelo multimodal de tipo image-text-to-text especializado en parseo de documentos que genera DocLang: bloques con cajas delimitadoras en una rejilla de 0-511 y tablas codificadas en OTSL. Sobre esta base se realizo un fine-tuning completo (no LoRA) durante 3 epocas con learning rate 2e-5.

El conjunto de entrenamiento consta de 39.955 paginas: aproximadamente 15.700 paginas de documentos tailandeses con cajas, unas 11.500 paginas sinteticas con cajas y unas 12.600 paginas en modo texto a nivel de linea. Un detalle tecnico relevante es que las etiquetas tailandesas originales tenian texto pero no cajas delimitadoras; estas se obtuvieron ejecutando `nvidia/Nemotron-3.5-Parse` sobre cada pagina y emparejandolas con los bloques etiquetados, conservando siempre el texto de la etiqueta original. Solo se usaron en modo cajas las paginas donde todos los bloques recibieron una caja.

Los pesos publicados son una media simple del 70% de los pesos fine-tuneados y el 30% de los pesos base. Segun el autor, los pesos fine-tuneados solos entran en bucles de repeticion con mas frecuencia y obtienen puntuaciones inferiores. El script `thai_ocr.py` implementa el prompt `<doclang>`, la eleccion automatica entre ruta de imagen normal y alta resolucion, decodificacion greedy y un guardia contra bucles de repeticion.

## Capacidades

- OCR de documentos tailandeses a partir de una imagen de pagina, con salida estructurada en DocLang.
- Deteccion de bloques con cajas delimitadoras en rejilla 0-511.
- Reconocimiento de tablas en formato OTSL, convertibles a tablas HTML dentro del Markdown.
- Conversion integrada de DocLang a Markdown mediante el script `thai_ocr.py`.
- Manejo de texto mixto tailandes-ingles.
- Seleccion automatica entre ruta de imagen normal y alta resolucion.
- Decodificacion greedy con guardia contra repeticion infinita.
- Procesamiento por lotes via linea de comandos (`python thai_ocr.py page1.png page2.jpg --out-dir out/`).
- Salida programatica con metadatos: `markdown`, `doclang`, `seconds`, `truncated`, `loop_guard_hits` y `convert_error`.
- No soporta tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos administrativos tailandeses: el modelo convierte imagenes de paginas escaneadas en Markdown estructurado con tablas, adecuado para pipelines de ingestion documental donde se prioriza coste bajo sobre precision maxima.
- Extraccion de tablas de informes financieros o gubernamentales en tailandes: la salida OTSL permite reconstruir tablas HTML, util para sistemas de contabilidad o analisis de datos que necesitan estructura tabular.
- Prototipado e investigacion en OCR tailandes: al ser un modelo experimental con pesos abiertos y licencia Apache-2.0, sirve como punto de partida para fine-tunings posteriores o para estudiar el comportamiento de Granite-Docling en idiomas de bajos recursos.
- Comparacion de baselines: el autor lo publica explicitamente para comparar contra sus modelos hermanos, por lo que es util en articulos o evaluaciones internas que necesiten un punto de referencia debil.
- Procesamiento de documentos mixtos tailandes-ingles: مناسب para entornos donde conviven ambos idiomas, como documentacion tecnica o contratos bilingues.
- Extraccion de texto de formularios y documentos escaneados en entornos con GPU limitada: con 543 millones de parametros, el modelo cabe en GPUs de gama media, aunque la latencia reportada limita su uso a procesamiento por lotes mas que a tiempo real.
- Generacion de corpus estructurados para entrenar otros modelos: la salida DocLang con cajas puede usarse como dato de entrenamiento o para validar anotaciones.

## Benchmarks y rendimiento

Resultados segun los scripts de evaluacion del propio equipo (texto: 100 x (1 - distancia de edicion / caracteres de referencia), tablas eliminadas; tablas: TEDS ponderado por celdas; una pagina corrupta de Pathumma DocBench excluida). No son puntuaciones oficiales de benchmark y no se calcularon intervalos de confianza.

| Conjunto de prueba | Metrica | Este modelo | Granite-Docling v2 (base) | Pathumma-vision-3.1.0 | OpenThai2.2-OCR-Markdown |
|---|---|---|---|---|---|
| SEA-DocBench (tailandes) | texto | 88,0 | 83,2 | 89,6 | 88,7 |
| ThaiOCRBench, parseo de documentos | texto | 84,4 | 77,3 | 91,3 | 88,8 |
| Pathumma DocBench | texto | 94,2 | 87,3 | 95,4 | 95,0 |
| ThaiOCRBench, parseo de documentos | tabla | 72,7 | 69,2 | 78,2 | 73,9 |
| ThaiOCRBench, tablas | tabla | 61,8 | 63,5 | 74,3 | 70,8 |
| Pathumma TableBench | tabla | 74,6 | 75,6 | 83,9 | 79,4 |

Lectura de los datos: el fine-tuning mejora la lectura de texto tailandes entre 5 y 7 puntos respecto al modelo base, pero no mejora las tablas (dos de las tres puntuaciones de tabla estan ligeramente por debajo del base). El modelo queda por debajo de Pathumma-vision-3.1.0 y de OpenThai2.2 en todas las filas. La proporcion del 30% de pesos base se eligio observando estos mismos conjuntos de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 543 millones de parametros en safetensors (2,2 GB de repositorio), la inferencia en precision nativa requiere del orden de 2-3 GB de VRAM, y en cuantizaciones de 8 o 4 bits cabria en menos de 1-2 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: el autor reporta evaluacion en una A100, con 25-45 segundos por pagina.
- Cabe en GPU consumer: si, por tamano de pesos; el autor no publica pruebas en GPUs consumer concretas.
- Opciones de despliegue: `transformers>=5.23` con `docling-core`, `pillow` y `huggingface_hub`; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 25-45 segundos por pagina en una A100 segun el autor, lo que supone un throughput bajo (del orden de 1,3-2,4 paginas por minuto por GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Texto (ThaiOCRBench) | Tablas (ThaiOCRBench) | Licencia | Estado |
|---|---|---|---|---|---|---|
| Pathumma-vision-3.1.0-Granite-Docling (este) | 543 M | th, en | 84,4 | 61,8 | Apache-2.0 | Experimental |
| Pathumma-vision-3.1.0 | no disponible | th, en | 91,3 | 74,3 | no disponible | Recomendado por el autor |
| Pathumma-vision-3.1.0-LightOnOCR | no disponible | th, en | no disponible | no disponible | no disponible | Recomendado por el autor |
| Granite-Docling v2 (base) | 500 M aprox. | multilingue | 77,3 | 63,5 | Apache-2.0 | Base |
| OpenThai2.2-OCR-Markdown | no disponible | th, en | 88,8 | 70,8 | no disponible | Alternativa |

El modelo solo supera a su base Granite-Docling v2 en lectura de texto tailandes, y queda por detras de sus dos hermanos y de OpenThai2.2 en todas las metricas evaluadas.

## Limitaciones y advertencias

- Es el modelo con menor precision de los tres hermanos de la familia, especialmente en tablas.
- En algunas paginas de cada cien la salida no es DocLang valido; en ese caso se devuelve el texto sin estructura y se activa `convert_error`.
- Latencia alta para su tamano: 25-45 segundos por pagina en una A100.
- Sin el guardia contra bucles, algunas paginas repiten texto hasta alcanzar el limite de tokens.
- Como cualquier modelo OCR, puede leer mal caracteres o producir texto fluido pero incorrecto; se recomienda revisar la salida en aplicaciones donde los errores importan.
- Los datos de entrenamiento incluyen paginas sinteticas y cajas derivadas de otro modelo (Nemotron-3.5-Parse), lo que puede introducir sesgos o errores sistematicos en la localizacion de bloques.
- El alcance linguistico se limita a tailandes con ingles mezclado; no se documenta soporte para otros idiomas.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de los conjuntos de prueba del equipo.
- Licencia Apache-2.0 permite uso comercial, pero el caracter experimental y las advertencias del autor desaconsejan su uso en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-vision-3.1.0-Granite-Docling
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Modelo hermano recomendado (mejores puntuaciones): https://huggingface.co/nectec/Pathumma-vision-3.1.0
- Modelo hermano alternativo: https://huggingface.co/nectec/Pathumma-vision-3.1.0-LightOnOCR
- Modelo usado para generar cajas de entrenamiento: https://huggingface.co/nvidia/Nemotron-3.5-Parse
