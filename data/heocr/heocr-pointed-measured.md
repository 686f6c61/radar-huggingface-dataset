# HeOCR/heocr-pointed-measured

## Resumen

HeOCR/heocr-pointed-measured (publicado como heocr-tess-pointed v1.1) es un modelo de reconocimiento optico de caracteres (OCR) basado en Tesseract, especializado en hebreo con marcas vocales (hebreo "pointed") impreso en formato literario. Lo desarrolla HeOCR y deriva de Rivok/tesseract-heb-rivok mediante un reentrenamiento propio de la familia HeOCR, con 60.000 pasos de entrenamiento y un peso int8 distribuido como fichero `heocr_pointed.traineddata`.

El modelo resuelve la transcripcion de texto hebreo vocalizado en libros y publicaciones impresas, un caso donde los motores OCR genericos suelen perder los signos diacriticos. Su relevancia es acotada pero practica: se trata de un modelo pequeno de OCR, no de un modelo de lenguaje, con licencia Apache-2.0 y un pipeline de entrenamiento documentado con controles de descontaminacion frente a los conjuntos de evaluacion.

La ficha refleja un modelo de nicho con cero descargas y sin resultados de evaluacion publicados en el momento de la consulta; las cifras de rendimiento estan pendientes segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tesseract (OCR, red neuronal LSTM de Tesseract; no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR por lineas, no generativo) |
| Tipos de cuantizacion | int8 (fichero `heocr_pointed.traineddata`) |
| Idiomas soportados | hebreo (he), con marcas vocales |
| Licencia | Apache-2.0 |
| Formato de pesos | Tesseract `.traineddata` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de un modelo Tesseract, es decir, un motor OCR con reconocimiento de lineas basado en redes LSTM, no un modelo de lenguaje autorregresivo. El fichero distribuido es un `.traineddata` en int8 obtenido del checkpoint a 60.000 pasos de entrenamiento. El modelo base declarado es Rivok/tesseract-heb-rivok ("Rivok Full"), con el mismo proceso de limpieza de datos que la familia HeOCR.

El conjunto de entrenamiento combina una base de 28.000 lineas con la misma mezcla de cohortes que la version v1.0 y 12.001 lineas reales escaneadas de obras vocalizadas de dominio publico (dataset hebrew-print-line-pairs, parte p4b, CC0). Respecto a v1.0 se eliminaron todas las lineas de entrenamiento recortadas de las paginas escaneadas que componen el benchmark de Rivok, para que el modelo no haya visto esas paginas, y tambien lineas de un libro cuyo estatus de dominio publico en Israel no se pudo confirmar; las lineas eliminadas se sustituyeron por lineas de las mismas fuentes publicas y de la misma cohorte. Todos los conjuntos de entrenamiento pasaron la comprobacion de descontaminacion de HeOCR contra sus conjuntos de evaluacion reservados, sin descartes: ninguna imagen de pagina de un conjunto reservado esta en los datos de entrenamiento. Antes de la publicacion se comprobo que el fichero no fuera peor que v1.0 en un conjunto de desarrollo, aunque las cifras de desarrollo son internas y no se publican.

## Capacidades

- Reconocimiento de texto hebreo impreso con marcas vocales (pointed Hebrew) en formato literario.
- Procesamiento de lineas escaneadas procedentes de libros y publicaciones impresas de dominio publico.
- Salida de texto plano mediante el motor Tesseract estandar; no genera texto libre ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hebreo (etiqueta de idioma `he`).
- No dispone de modo de razonamiento (thinking), vision generativa ni audio; la "vision" se limita al reconocimiento OCR de imagenes de texto.

## Casos de uso

- Digitalizacion de libros hebreos vocalizados de dominio publico: el modelo transcribe lineas escaneadas conservando los signos diacriticos, algo que los motores OCR genericos suelen omitir; es adecuado por su entrenamiento especifico en impresion literaria vocalizada.
- Creacion de corpus para investigacion linguistica: permite convertir ediciones impresas vocalizadas en texto plano alineado por lineas, util para estudios de vocalizacion y morfologia hebrea.
- Preservacion digital de archivos y bibliotecas: integrado en un pipeline Tesseract, procesa lotes de paginas escaneadas de fondos antiguos o de dominio publico con licencia Apache-2.0 sin coste de licencia.
- Extraccion de texto para busqueda full-text en repositorios documentales: al generar lineas de texto indexables, habilita busqueda sobre colecciones hebreas escaneadas.
- Preprocesamiento para modelos de lenguaje en hebreo: sirve como etapa previa de OCR para construir datasets de entrenamiento o evaluacion a partir de fuentes impresas.
- Verificacion de calidad de digitalizaciones: al comparar la salida del modelo con transcripciones existentes se pueden detectar paginas mal escaneadas o mal transcritas en proyectos de digitalizacion.
- Uso en entornos sin GPU: al ser un modelo Tesseract int8 de peso reducido, puede ejecutarse en CPU dentro de servidores modestos o incluso en equipos de escritorio, lo que lo hace adecuado para digitalizacion distribuida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de evaluacion reservada estan pendientes y que las cifras de la tarjeta de v1.0 pertenecen solo al fichero v1.0 y no son trasladables a esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo Tesseract int8, la inferencia se ejecuta tipicamente en CPU sin necesidad de GPU.
- GPU recomendadas: no aplica; no se requiere GPU para Tesseract.
- Cabe en GPU consumer: si, aunque no es necesario; puede ejecutarse en CPU.
- Opciones de despliegue: Tesseract (con el fichero `heocr_pointed.traineddata` instalado en el directorio de tessdata), y envoltorios habituales como pytesseract o tesserocr.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| HeOCR/heocr-pointed-measured (v1.1) | OCR Tesseract int8 | hebreo vocalizado | Apache-2.0 | Hugging Face (0 descargas al consultar) |
| HeOCR/heocr-tess-pointed v1.0 | OCR Tesseract | hebreo vocalizado | Apache-2.0 | Hugging Face (version anterior) |
| Rivok/tesseract-heb-rivok | OCR Tesseract | hebreo | no disponible en la informacion | Hugging Face (modelo base) |
| Tesseract heb estandar | OCR Tesseract | hebreo | Apache-2.0 | Distribucion oficial de Tesseract |

Los parametros, la longitud de contexto y el rendimiento comparado no estan disponibles para ninguno de los modelos en la informacion proporcionada; la comparativa se limita a tipo, idioma, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se limita a fuentes de dominio publico y a un cohorte concreto de impresion literaria vocalizada.
- Riesgo de alucinacion: en OCR el riesgo se manifiesta como errores de transcripcion (caracteres o marcas vocales incorrectas) en lugar de texto inventado; no hay cifras publicadas de tasa de error.
- Limitaciones de contexto o idioma: solo hebreo con marcas vocales en impresion literaria; no se declara soporte para otros idiomas ni para escritura manuscrita.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los creditos y licencias de las fuentes indicados en el fichero NOTICE del repositorio.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no hay evaluacion reservada publicada y las cifras de desarrollo son internas; conviene validarlo en un conjunto propio antes de usarlo en produccion. El tamano del repositorio aparece como 0.0 GB, lo que puede indicar que el peso no esta subido o que la medicion no se ha actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-pointed-measured
- Modelo base: https://huggingface.co/Rivok/tesseract-heb-rivok
- Version v1.0: https://huggingface.co/HeOCR/heocr-tess-pointed/tree/v1.0
- Dataset de lineas escaneadas: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Fichero NOTICE del repositorio: NOTICE (en el propio repositorio de Hugging Face)
