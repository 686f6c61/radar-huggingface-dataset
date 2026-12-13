# HeOCR/heocr-reader-handwriting-mobile-full

## Resumen

heocr-reader-handwriting-mobile-full es un modelo OCR compacto para el reconocimiento de lineas de escritura manuscrita en hebreo sin puntuacion vocal (unpointed Hebrew), disenado para inferencia en dispositivo (incluido Android). Lo desarrolla HeOCR y se distribuye como un unico fichero ONNX de 7.933.196 bytes con cuantizacion INT8, lo que lo situa en la categoria de modelos ligeros para OCR movil. Su pipeline es image-to-text y su unico idioma declarado es el hebreo.

El modelo es la variante "full" de heocr-reader-handwriting-mobile v1.0: emplea la misma receta de destilacion y los mismos ajustes, sin nuevo afinado, partiendo del modelo profesor heocr-reader-handwriting-full v1.2. La diferencia clave es que su conjunto de entrenamiento incorpora las paginas DEV y TEST publicas del benchmark Pinkas, por lo que el autor lo declara explicitamente "unmeasured": no ha sido evaluado en ningun conjunto y nunca lo sera, y no debe compararse con el en los benchmarks de HeOCR.

Su relevancia es acotada pero concreta: ofrece un lector de lineas de 55 clases CTC (incluido el blank) que cabe en un fichero de menos de 8 MB, adecuado para digitalizacion de documentos hebreos en movil. La advertencia del autor es central: las cifras publicadas de mobile v1.0 y de su profesor v1.2 son la estimacion esperada (probablemente conservadora) para este modelo, pero ninguna cifra medida en otro modelo es propia de este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con convoluciones y capas lineales, salida CTC (55 clases incluido blank) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen `[1, 1, 64, width]` con ancho divisible por cuatro y maximo 2.048 |
| Tipos de cuantizacion | INT8 con signo en convoluciones (calibrada) y en pesos lineales |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `heocr-reader-handwriting-mobile-full-v1.0.onnx`) |

## Arquitectura y entrenamiento

El modelo es un lector de lineas que recibe una imagen en escala de grises redimensionada a altura 64 y ancho variable (divisible por cuatro, maximo 2.048), con valores normalizados como `1 - pixel/255`, y produce log-probabilidades sobre 55 clases CTC. Las convoluciones usan cuantizacion INT8 con signo calibrada y los pesos lineales tambien son INT8 con signo. El modelo se acompana de los ficheros de decodificacion `heocr_lines_handwriting.alphabet.json` y `heocr_lines_handwriting.priors.json.gz`, identicos a los de heocr-reader-handwriting-full v1.2.

El entrenamiento consistio en una destilacion de 6.500 pasos (misma semilla y planificacion que mobile v1.0) a partir de las posteriores por frame del profesor y las etiquetas TRAIN. El conjunto de datos combino 24.000 lineas generadas (70% de las extracciones), 977 lineas de Pinkas (24%: 557 de paginas TRAIN de HeOCR, 154 de sus paginas DEV y 266 de las paginas TEST oficiales del editor; a diferencia de mobile v1.0, no se descarto ninguna pagina de Pinkas) y 261 lineas modernas reales de TRAIN (6%). La calibracion de cuantizacion uso 128 recortes de TRAIN. No se emplearon HHD ni matan, ni BiblIA, ni el benchmark de escritura manuscrita de ivrit.ai, ni las lineas del conjunto infantil F, ni el benchmark Rivok, ni obras con derechos reservados, ni datos de socios o privados.

## Capacidades

- Reconocimiento de texto (OCR) de lineas de escritura manuscrita en hebreo sin puntuacion vocal.
- Entrada de imagen en escala de grises con altura fija de 64 y ancho variable hasta 2.048.
- Salida CTC con 55 clases, decodificable mediante los ficheros de alfabeto y priors incluidos.
- Inferencia en dispositivo, incluido Android, gracias al formato ONNX cuantizado INT8 y al tamano inferior a 8 MB.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hebreo.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de documentos manuscritos hebreos en movil: el modelo procesa lineas individuales de una imagen con altura 64 y ancho variable, lo que permite integrarlo en una app Android que recorte lineas y las transcriba en el dispositivo sin conexion.
- Archivado de correspondencia y formularios manuscritos: al ser un lector de lineas, se puede encadenar tras un detector de lineas para transcribir documentos escaneados de archivos historicos o administrativos en hebreo.
- Procesamiento por lotes en servidor ligero: el fichero ONNX de menos de 8 MB se puede servir con ONNX Runtime en CPU, adecuado para pipelines de digitalizacion masiva con requisitos de memoria muy bajos.
- Integracion en aplicaciones de accesibilidad: transcripcion de notas manuscritas en hebreo capturadas con la camara del telefono, ejecutando el modelo localmente para preservar la privacidad del contenido.
- Extraccion de texto en herramientas de estudio de hebreo: transcripcion de ejercicios manuscritos para su correccion o busqueda posterior, aprovechando la salida CTC y el alfabeto incluido.
- Prototipado e investigacion en OCR de escritura manuscrita hebrea: el modelo sirve como referencia ligera para comparar recetas de destilacion y cuantizacion, siempre teniendo en cuenta que es "unmeasured" y no debe usarse para comparar en benchmarks HeOCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el modelo es "unmeasured": no ha sido puntuado en ningun conjunto, ni en el sitio de HeOCR ni en ninguna clasificacion, y nunca lo sera. Las cifras publicadas de mobile v1.0 y de su profesor v1.2 son la estimacion esperada (probablemente conservadora) para este modelo, pero no son cifras propias de el.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero ONNX ocupa 7.933.196 bytes (unos 7,9 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo esta pensado para inferencia en dispositivo y ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, por su tamano minimo; cualquier GPU consumer puede alojarlo, aunque no es su escenario objetivo.
- Opciones de despliegue: ONNX Runtime (incluido Android), con los ficheros de decodificacion `heocr_lines_handwriting.alphabet.json` y `heocr_lines_handwriting.priors.json.gz`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-handwriting-mobile-full (este) | no disponible (ONNX de 7,9 MB) | imagen `[1, 1, 64, width]`, ancho max. 2.048 | no medido (declarado "unmeasured") | Apache 2.0 | Hugging Face, ONNX |
| heocr-reader-handwriting-mobile v1.0 | no disponible | misma entrada | cifras publicadas por el autor; estimacion para este modelo | no disponible en la informacion | Hugging Face |
| heocr-reader-handwriting-full v1.2 (profesor) | no disponible | misma familia de entrada | cifras publicadas por el autor; estimacion para este modelo | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo declarado "unmeasured": no ha sido evaluado en ningun conjunto y no debe compararse con el en los benchmarks de HeOCR.
- Entrenado con las paginas DEV y TEST publicas de Pinkas, por lo que es permanentemente inelegible para Pinkas DEV, Pinkas TEST, CHURRO-DS, filas de METATR derivadas de Pinkas, conjuntos de escritura manuscrita del personal de HeOCR y cualquier otro conjunto que contenga paginas o lineas de los datos de entrenamiento.
- No se han incorporado el benchmark de escritura manuscrita de ivrit.ai ni las lineas del conjunto infantil F, previstos para la proxima version "full".
- Unico idioma soportado: hebreo; no cubre otras lenguas ni hebreo con puntuacion vocal de forma declarada.
- Es un lector de lineas, no un modelo de documento completo: requiere un paso previo de deteccion y recorte de lineas.
- Entrada restringida a imagen en escala de grises con altura 64 y ancho divisible por cuatro y maximo 2.048.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial; deben respetarse las atribuciones y licencias de las fuentes del profesor recogidas en NOTICE y en la model card del profesor.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile-full
- Modelo base (profesor): https://huggingface.co/HeOCR/heocr-reader-handwriting-full
- Modelo mobile v1.0: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile
- Fichero NOTICE: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile-full/NOTICE
- Licencia: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile-full/LICENSE
