# HeOCR/heocr-modern-v1-tesseract-heb

## Resumen

HeOCR modern-v1 (identificador `heocr-modern-v1-tesseract-heb`) es un modelo de reconocimiento de texto para Tesseract, distribuido como fichero `.traineddata`, especializado en hebreo impreso moderno: documentos de oficina, formularios, tablas, secciones numeradas y gacetas oficiales. Lo desarrolla HeOCR y se obtiene afinando el modelo `heb` de `tessdata_best` (Apache-2.0) sobre una pasada de 255.143 lineas de entrenamiento con etiquetas que no proceden de salidas OCR, sino de capas de texto nativas, texto sintetico renderizado y transcripciones de Wikisource.

El modelo ocupa 3.704.077 bytes y es un reconocedor de linea LSTM con CTC (`--oem 1`), sin motor legacy; el analisis de maquetacion de pagina lo sigue haciendo Tesseract. Su relevancia practica es que sustituye directamente a `heb` en cualquier instalacion de Tesseract 4/5 para reconocimiento de impresion moderna en hebreo, sin cambios en la tuberia ni cirugia de capas en el conjunto de caracteres.

La model card es explicitamente conservadora con el rendimiento: en las ejecuciones held-out registradas por HeOCR no se observa ganancia frente a `heb` en fotos reales de movil de paginas impresas (PS-v1) y no hay puntuacion held-out publicada sobre documentos de oficina reales. El propio autor recomienda revision manual, especialmente de cifras, y remite a oldprint-v1 para impresion antigua y rabinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de linea LSTM con CTC para Tesseract (Maquina 1); el layout de pagina lo resuelve Tesseract |
| Parametros totales | No disponible (fichero traineddata de 3.704.077 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (reconocimiento linea a linea; la ventana depende de la imagen de entrada) |
| Tipos de cuantizacion | No disponible (traineddata binario de Tesseract) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0, Copyright (c) 2026 HeOCR maintainers |
| Formato de pesos | Tesseract 4/5 LSTM `traineddata`, solo LSTM (`--oem 1`); fichero `heocr_modern_v1.traineddata` |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de linea LSTM entrenado con perdida CTC dentro del motor Tesseract, afinado sobre `heb.traineddata` de `tessdata_best` (commit `e12c65a`, sha256 `dbaa827aea6bc21215638447f17783a1004987c2d0bf5573d111fee397abdae5`). El entrenamiento se realizo con Tesseract 5.5.3, compilado desde su etiqueta upstream, y se selecciono el snapshot `snap_0160m_222700`, rebautizado en los registros del experimento como office-print v0, arm A. No hubo modificaciones en el conjunto de caracteres del modelo base.

El conjunto de entrenamiento consta de 255.143 lineas en una lista barajada con semilla 20261122 (`lists_v2/arm_a.list`, sha256 `79c92cf2f92e763d1febd3a9e1778fe4a342053a25eab3f6a7e1acaaa67006c5`; etiquetas sha256 `27dd590ea0d55f9ed7392f512cbd475b5442386e604332ae75db8427d674a298`). Se compone de: 117.317 lineas y celdas de tabla de oficina sinteticas (46,0%), renderizadas con 12 tipografias abiertas SIL OFL 1.1 y degradadas como escaneos de oficina, fotocopias y fotos de movil; 44.951 lineas renderizadas desde folletos nacidos digitales de las leyes y reglamentos de Israel (Reshumot), etiquetadas con la capa de texto del editor; 34.217 lineas adicionales de esas mismas fuentes degradadas del mismo modo; y 58.658 lineas reales escaneadas de Reshumot etiquetadas con el texto equivalente del Open Law Book de la Wikisource hebrea. La composicion completa de esa ultima parte queda truncada en la informacion disponible. Ninguna etiqueta es salida de un OCR previo. El checkpoint se eligio por el CER de linea mas bajo en `office_val` (recortes sinteticos de una tipografia no vista y de folletos no vistos) entre 11 candidatos, y despues un estudio preregistrado de modelo por defecto (2026-11-19) lo selecciono como modelo predeterminado de heocr para impresion moderna.

## Capacidades

- OCR de texto impreso moderno en hebreo a nivel de linea, con Tesseract gestionando la deteccion de lineas y el layout de pagina.
- Reconocimiento de documentos de oficina: cartas, formularios, licitaciones, informes, tablas y secciones numeradas, tanto escaneados como fotocopiados o fotografiados.
- Procesamiento de imagenes de linea sueltas mediante `--psm 7`.
- Integracion como paso OCR dentro de la tuberia documental `heocr` (`heocr --download-model heocr_modern_v1`).
- Uso combinado con otro idioma de Tesseract (`-l heocr_modern_v1+eng`), aunque esa combinacion no fue evaluada.
- No soporta niqqud (puntos vocales) ni cantilacion: el texto vocalizado se devuelve sin vocalizar.
- No soporta escritura manuscrita, escritura Rashi ni otros alfabetos no cuadrados.
- No escribe determinados caracteres ausentes en el juego de caracteres de `heb`: maqaf `־`, geresh `׳`, gershayim `״`, raya corta `–`, raya larga `—` ni raya horizontal `―`; las etiquetas con esos caracteres se entrenaron como `-`.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales mas alla de la lectura de imagen.

## Casos de uso

- Digitalizacion de archivo administrativo: procesar lotes de cartas, actas y expedientes escaneados en hebreo sustituyendo `heb` por `heocr_modern_v1` en la llamada a Tesseract, ya que el modelo se entreno especificamente con degradaciones de escaneo de oficina y fotocopia.
- Extraccion de campos de formularios y tablas: al estar entrenado con recortes de celdas de tabla y secciones numeradas, permite recuperar estructura de formularios y tablas de licitaciones antes de aplicar reglas de validacion posteriores.
- Procesado de boletines oficiales (Reshumot): el modelo se afino con 137.826 lineas procedentes de leyes y reglamentos israelies, por lo que es adecuado para digitalizar gacetas y normativa con maquetacion densa.
- Tuberia documental con `heocr`: usar el modelo como paso OCR por defecto en paginas que la tuberia decide leer por OCR, con descarga gestionada mediante `heocr --download-model heocr_modern_v1`.
- Reconocimiento de lineas sueltas en pipelines de vision: clasificacion y transcripcion de recortes de linea con `--psm 7` para tareas de indexacion o busqueda sobre imagenes previamente segmentadas.
- Escaneo movil de documentos con revision humana: el modelo funciona sobre fotos de movil de paginas impresas, pero como no hay ganancia medida frente a `heb` en PS-v1, debe colocarse en un flujo con correccion manual y control de calidad sobre cifras.
- Base para fine-tuning adicional: al mantener el juego de caracteres y el formato de `tessdata_best`, sirve como punto de partida para ajustes sobre dominios concretos con Tesseract 5.5.3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que, en las ejecuciones held-out registradas por HeOCR, no hay ganancia frente al `heb` de serie en fotos reales de movil de paginas impresas (PS-v1), que no hay salida de niqqud (NQ1) y que todavia no existe puntuacion held-out sobre documentos de oficina reales. Tampoco se ha medido en ejecuciones held-out la precision de lectura de cifras en documentos de oficina reales. Los conjuntos que decidieron la seleccion del checkpoint (`office_val`, conjuntos sinteticos abiertos y conjuntos de desarrollo de impresion real) no se reportan en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el fichero `.traineddata` pesa 3.704.077 bytes (unos 3,7 MB), por lo que el modelo cabe holgadamente en memoria en cualquier equipo.
- GPU recomendadas: no se especifican; Tesseract con LSTM puede ejecutarse en CPU, y la model card no documenta requisitos de GPU ni aceleracion concreta.
- Encaje en GPU de consumo: si, por el tamano del fichero, cualquier GPU de consumo es suficiente; no hay datos de rendimiento por GPU.
- Opciones de despliegue: Tesseract 4 o 5 (entrenado con 5.5.3) mediante `tesseract page.png out -l heocr_modern_v1 --tessdata-dir DIR --psm 3`, y la tuberia `heocr` con `heocr --download-model heocr_modern_v1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos en safetensors o GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: `--tessdata-dir` sustituye el directorio de datos de Tesseract, por lo que los formatos de salida distintos de texto plano necesitan que `DIR/configs` enlace con la carpeta `configs` de la instalacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| HeOCR modern-v1 | Tesseract LSTM, hebreo moderno | No disponible (fichero de 3,7 MB) | No disponible | Sin ganancia medida frente a `heb` en fotos reales (PS-v1); sin puntuacion held-out en oficina real | Apache-2.0 |
| Tesseract `tessdata_best` `heb` (`e12c65a`) | Tesseract LSTM, hebreo | No disponible | No disponible | Modelo base del afinado; referencia de comparacion en las ejecuciones de HeOCR | Apache-2.0 |
| HeOCR oldprint-v1 | Tesseract LSTM, hebreo de impresion antigua y rabinica | No disponible | No disponible | Recomendado por el autor para impresion antigua | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sin ganancia demostrada frente a `heb` en fotos reales de movil de paginas impresas (PS-v1) y sin puntuacion held-out en documentos de oficina reales; el rendimiento en ese dominio no esta verificado.
- El propio autor advierte que no se ha medido la lectura de cifras en documentos de oficina reales; hay que revisar los numeros en cualquier salida.
- Riesgo de alucinacion y errores de sustitucion propios de un reconocedor CTC: no se recomienda transcripcion sin supervision.
- No produce niqqud ni cantilacion; el texto vocalizado se devuelve sin vocales.
- Fuera de alcance: impresion antigua y rabinica (usar oldprint-v1), manuscrito y escritura Rashi.
- Limitacion del juego de caracteres: no puede emitir maqaf, geresh, gershayim, raya corta, raya larga ni raya horizontal; se sustituyen por `-` en el entrenamiento.
- El modelo fue entrenado y evaluado principalmente sobre hebreo israeli moderno (documentos de oficina y normativa estatal); no hay datos de rendimiento en otros usos del hebreo.
- La combinacion `-l heocr_modern_v1+eng` funciona pero no fue evaluada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; el aviso de licencia y el fichero NOTICE deben conservarse. Las tipografias SIL OFL 1.1 usadas en la generacion sintetica no se distribuyen con el modelo. Las fuentes de datos son PD-IL y CC0 segun la model card.
- Al sustituir `--tessdata-dir` se pierde el acceso a la configuracion por defecto de la instalacion; si se usan formatos de salida no textuales hay que enlazar el directorio `configs`.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-modern-v1-tesseract-heb
- Repositorio del motor: https://github.com/HeOCR/heocr-engine
- Experimento de generacion y entrenamiento: https://github.com/HeOCR/hocrsyngen/tree/main/experiments/office_print_v0
- Tesseract: https://github.com/tesseract-ocr/tesseract
- Modelo base `heb` de tessdata_best: https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
