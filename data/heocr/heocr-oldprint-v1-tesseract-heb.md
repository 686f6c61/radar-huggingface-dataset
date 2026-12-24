# HeOCR/heocr-oldprint-v1-tesseract-heb

## Resumen

`HeOCR/heocr-oldprint-v1-tesseract-heb` es un modelo de reconocimiento de texto (OCR) para Tesseract 4/5 especializado en hebreo impreso antiguo en escritura cuadrada: libros del siglo XIX y principios del XX y ediciones rabínicas. Lo desarrolla HeOCR y se distribuye como un fichero `.traineddata` de 3.628.595 bytes, entrenado con Tesseract 5.5.3 en modo LSTM/CTC a nivel de linea; el analisis de maquetacion de pagina lo sigue haciendo Tesseract.

El modelo se obtiene por ajuste fino (fine-tune) de HeOCR R7, a su vez derivado del `heb.traineddata` de `tessdata_best`, y supone una pasada adicional de entrenamiento sobre 76.946 lineas etiquetadas con transcripciones humanas o editoriales, no con salidas de OCR. Resuelve un nicho concreto: el OCR de impresos hebreos historicos y rabinicos, donde los modelos genericos de Tesseract rinden peor, y actua como paso de "impreso antiguo" dentro del pipeline documental `heocr`.

Es relevante para proyectos de digitalizacion de patrimonio bibliografico hebreo y como linea base de investigacion en OCR historico. Su rendimiento sobre un conjunto de evaluacion reservado de impreso antiguo y rabinico aun no se ha medido publicamente: la model card indica que HeOCR lo puntuara en una ejecucion registrada (P-hist, 22 libros reservados) y publicara el resultado en una nueva version de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM con CTC a nivel de linea (motor de reconocimiento de Tesseract 4/5); la maquetacion de pagina la resuelve Tesseract |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por linea, no hay ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (formato `traineddata` LSTM; no se documentan variantes cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 (Copyright (c) 2026 HeOCR maintainers; ver LICENSE, NOTICE y NOTICE.r7) |
| Formato de pesos | `heocr_oldprint_v1.traineddata` (Tesseract 4/5 LSTM, solo `--oem 1`, sin motor legacy), 3.628.595 bytes, sha256 `f8090760b5b02d09cf4ddb435e7a5e34089f6f17cde9cfb6c67fd06c6f17ec02` |

## Arquitectura y entrenamiento

El modelo es un reconocedor LSTM con funcion de perdida CTC que opera a nivel de linea. No incluye analisis de maquetacion: Tesseract segmenta la pagina y llama al reconocedor. Se entrena con Tesseract 5.5.3 (compilado desde su etiqueta upstream) y solo es compatible con el motor LSTM (`--oem 1`).

El entrenamiento continua desde HeOCR R7 (`heocr_r7.traineddata`, sha256 `95faab81fba6fe57f854f973c1ccad2b0d1059fb951f34b17277385ceea8b303`), que a su vez es un ajuste fino del `heb.traineddata` de `tessdata_best` en el commit `e12c65a`. La pasada de ajuste usa 76.946 lineas en una lista con orden aleatorio fijado (semilla 20261130): 22.910 lineas escaneadas de 4 libros de dominio publico (Internet Archive) etiquetadas con la transcripcion de Project Ben-Yehuda de la misma edicion; 14.036 lineas de 3 ediciones rabinicas etiquetadas con textos de dominio publico de Sefaria y del ebook #43740 de Project Gutenberg; y 40.000 lineas renderizadas a partir de folletos nativos digitales de leyes y reglamentos de Israel (Reshumot) etiquetadas con la capa de texto del editor, reintroducidas para no perder impreso moderno. Ninguna etiqueta procede de salida de OCR. El conjunto de caracteres es el de R7 sin cambios: el de `heb` de `tessdata_best` mas el maqaf (`־`) y la raya media (`–`).

La seleccion del checkpoint se hizo por menor CER de pagina en `audit2`, un conjunto de desarrollo de 38 paginas de impreso antiguo procedentes de 13 libros leidos completos con `psm 3`, entre 20 candidatos (8 instantaneas, el mejor checkpoint de entrenamiento y el modelo final de este brazo y de un segundo brazo partido de `heb` de stock). Las figuras de `audit2` no se publican para no contaminar la evaluacion.

## Capacidades

- Reconocimiento de texto en impresos hebreos antiguos en escritura cuadrada sin niqqud: libros del siglo XIX y principios del XX y ediciones rabinicas en tipo cuadrado.
- OCR de lineas sueltas de hebreo impreso (`--psm 7`) y de paginas completas (`--psm 3`).
- Uso como sustituto de `heb` de Tesseract o de R7 en tareas de impreso antiguo.
- Integracion como paso de impreso antiguo en el pipeline documental `heocr` (que enruta el impreso antiguo a este modelo).
- Linea base de investigacion para OCR de hebreo impreso historico.
- No soporta: documentos de oficina modernos, formularios y tablas modernos (para eso existe `modern-v1`), escritura rashi u otras no cuadradas, escritura manual, niqqud, cantilacion, geresh (`׳`), gershayim (`״`), raya larga (`—`) ni letras latinas.

## Casos de uso

- Digitalizacion de fondo antiguo hebreo: catalogos y bibliotecas digitales que procesan libros escaneados del siglo XIX pueden pasar paginas completas a Tesseract con `-l heocr_oldprint_v1 --psm 3` y obtener texto con formato de escritura cuadrada, sin niqqud, que es la norma en esas ediciones.
- Ediciones rabinicas (Talmud, comentarios, responsa): el modelo se entreno con 14.036 lineas de ediciones rabinicas etiquetadas con textos de Sefaria y Gutenberg, por lo que reconoce el tipo cuadrado rabinico mejor que un `heb` generico.
- Pipeline de patrimonio documental con enrutado por tipo de impreso: `heocr` envia a este modelo las paginas de impreso antiguo y a `modern-v1` las de impreso moderno, evitando forzar un unico modelo para ambas distribuciones tipograficas.
- Alineacion con transcripciones existentes: al estar entrenado con transcripciones de Project Ben-Yehuda y Sefaria, el texto generado se aproxima a las convenciones de esos corpus (con maqaf `־` donde otros textos ponen `-`, plegable si el destino usa ASCII).
- Reconocimiento de lineas aisladas en herramientas de anotacion: con `--psm 7` sirve para etiquetado asistido de lineas sueltas recortadas de escaneos, reduciendo el trabajo manual en la creacion de nuevos corpus de impreso historico.
- Linea base de investigacion: para comparar tecnicas de OCR historico en hebreo, el modelo ofrece un punto de referencia reproducible (fichero con sha256 publicado, lista de entrenamiento con semilla fijada y registro `oldprint_v1_training_run.json`).
- Procesado de actas y reglamentos israelies en hebreo moderno impreso como efecto secundario: las 40.000 lineas renderizadas de Reshumot mantienen cierta cobertura de impreso moderno, aunque la propia ficha desaconseja usarlo para documentos de oficina modernos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que el rendimiento no se ha medido aun sobre un conjunto reservado de impreso antiguo y rabinico. El unico resultado reservado mencionado es una prueba de impreso con puntos vocales (pointed print), que no se detalla numericamente y que muestra que el modelo no emite niqqud. Tampoco se publican las cifras de `audit2`, el conjunto de desarrollo usado para seleccionar el checkpoint.

## Requisitos de hardware

- VRAM: no disponible como dato publicado. El fichero `traineddata` ocupa 3.628.595 bytes (unos 3,6 MB), por lo que el modelo cabe holgadamente en memoria de cualquier maquina.
- GPU recomendadas: no se documentan. Tesseract 5 puede compilarse con soporte de OpenCL para aceleracion en GPU, pero la ficha no especifica requisitos ni configuraciones probadas.
- GPU de consumo: el modelo es lo bastante pequeno para ejecutarse en CPU; no se publican datos de latencia ni de throughput.
- Despliegue: Tesseract 4 o 5 (entrenado con 5.5.3) con `--tessdata-dir DIR -l heocr_oldprint_v1`; el pipeline `heocr` con `heocr --download-model heocr_oldprint_v1` una vez registrado; codigo del motor en `HeOCR/heocr-engine`.
- Caveat de despliegue: `--tessdata-dir` sustituye el directorio de datos de Tesseract, de modo que los formatos de salida distintos de texto plano necesitan que el directorio `configs` de la instalacion este enlazado en `DIR`, o bien colocar el `.traineddata` en el directorio tessdata de la instalacion y omitir `--tessdata-dir`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Cobertura | Licencia | Estado |
|---|---|---|---|---|---|
| HeOCR oldprint-v1 (este modelo) | `traineddata` LSTM de Tesseract | 3.628.595 bytes | Hebreo impreso antiguo, cuadrado (siglos XIX-XX y rabinico) | Apache-2.0 | Publicado; evaluacion reservada pendiente |
| HeOCR R7 (`heocr_r7.tesseract-heb`) | `traineddata` LSTM de Tesseract | no disponible | Hebreo impreso, base del que parte este modelo | no disponible en la informacion | Modelo base de este |
| Tesseract `heb` de `tessdata_best` (commit `e12c65a`) | `traineddata` LSTM de Tesseract | no disponible | Hebreo impreso general | Apache-2.0 | Publico en `tesseract-ocr/tessdata_best` |
| HeOCR `modern-v1` | `traineddata` LSTM de Tesseract | no disponible | Hebreo impreso moderno (oficina) | no disponible en la informacion | Recomendado para impreso moderno |

No se dispone de cifras comparativas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento no verificado en conjunto reservado: la model card advierte de que el modelo aun no se ha puntuado en un set reservado de impreso antiguo y rabinico; la eleccion se baso en `audit2`, un conjunto de desarrollo, y no se publican sus cifras.
- No emite niqqud: el unico resultado reservado mencionado es una prueba de impreso con puntos vocales en la que la salida sale sin niqqud. Las etiquetas no contienen puntos vocales ni cantilacion.
- No usar en documentos de oficina modernos, formularios ni tablas: para ese caso la ficha remite a `modern-v1`. El modelo se entreno y selecciono para impreso antiguo.
- Escritura no cuadrada fuera de alcance: no reconoce escritura rashi ni otras variantes; todas las lineas de entrenamiento son de tipo cuadrado.
- No reconoce escritura manual.
- Caracteres que no puede escribir: geresh (`׳`), gershayim (`״`), raya larga (`—`) y letras latinas. En las etiquetas, `׳ ״` aparecian como `' "` y `—` como `–`.
- Maqaf: escribe maqaf (`־`, U+05BE) donde muchos textos usan `-`; hay que plegarlo si el texto de destino emplea la forma ASCII.
- Transcripcion no supervisada: la propia ficha recomienda revisar la salida.
- Numero de descargas y likes en Hugging Face: 0 en el momento de la consulta; no hay senales de adopcion ni de validacion por terceros.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa publica de mejora frente a R7 o `heb` de Tesseract en el dominio objetivo.
- Contexto y peso de datos: el entrenamiento se limita a 76.946 lineas, con lo que la cobertura de rarezas tipograficas del impreso antiguo puede ser parcial; la lista de entrenamiento y el registro de la ejecucion estan publicados para auditar esa composicion.
- Licencia: Apache-2.0 con ficheros LICENSE, NOTICE y NOTICE.r7; revisar los avisos de terceros (incluido el de R7) antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-oldprint-v1-tesseract-heb
- Modelo base HeOCR R7: https://doi.org/10.5281/zenodo.24126448
- Tesseract: https://github.com/tesseract-ocr/tesseract
- `tessdata_best` (modelo `heb` base, commit `e12c65a`): https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
- Pipeline `heocr`: https://github.com/HeOCR/heocr
- Motor `heocr-engine`: https://github.com/HeOCR/heocr-engine
- Experimento `experiments/phist_v1/`: https://github.com/HeOCR/hocrsyngen/tree/main/experiments/phist_v1
