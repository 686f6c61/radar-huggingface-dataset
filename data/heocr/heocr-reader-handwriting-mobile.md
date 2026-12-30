# HeOCR/heocr-reader-handwriting-mobile

## Resumen

HeOCR reader handwriting mobile v1.0 es un modelo de reconocimiento optico de caracteres (OCR) para escritura manuscrita en hebreo sin puntuacion (unpointed), desarrollado por HeOCR. Se trata de un modelo compacto destilado de HeOCR handwriting reader v1.2, pensado para inferencia en dispositivo (on-device) en aplicaciones moviles.

El modelo procesa recortes de una sola linea de texto manuscrito y devuelve log-probabilidades CTC sobre un alfabeto de 55 clases. Su grafo ONNX ocupa 7,93 MB (7.933.178 bytes) con cuantizacion INT8 calibrada en convoluciones y pesos lineales, lo que permite ejecutarlo dentro de aplicaciones iOS y Android con ONNX Runtime.

Es relevante porque demuestra un flujo completo de destilacion, cuantizacion INT8 y despliegue movil con licencia Apache-2.0, usando el mismo alfabeto, preprocesado y decodificador en todas las variantes de plataforma publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con front end visual y bloques de transformer visual, cabeza CTC (detalle de capas no disponible) |
| Parametros totales | no disponible (tamano del grafo ONNX: 7.933.178 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen `[1, 1, 64, width]` con altura 64 y anchura divisible por cuatro, maximo 2.048 |
| Tipos de cuantizacion | INT8 con calibracion (convoluciones con INT8 con signo calibrado; pesos lineales INT8 con signo) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-mobile-v1.0.onnx`) |

## Arquitectura y entrenamiento

El modelo es un lector de lineas basado en una red convolucional con bloques de transformer visual y decodificacion CTC. La entrada es un tensor float32 `pixels` de forma `[1, 1, 64, width]`: la linea en escala de grises se redimensiona a altura 64, con anchura divisible por cuatro y un maximo de 2.048, y los pixeles se escalan como `1 - pixel/255`. La salida `logprobs` tiene 55 clases CTC, incluida la clase blank. El repositorio incluye el alfabeto v1.2 y los priors del decodificador (prior de caracteres de seis gramos y prior de palabra). El propio ONNX procesa un unico recorte de linea, por lo que la segmentacion de pagina debe hacerse aguas arriba.

El estudiante se entreno con las mismas fuentes TRAIN que la version v1.2 (con un subconjunto historico filtrado): 24.000 lineas generadas, 177 lineas TRAIN de Pinkas procedentes de cinco paginas elegibles y 261 lineas TRAIN modernas reales. Aprendio a partir de las posteriores por frame del profesor y de las etiquetas TRAIN. La calibracion de cuantizacion uso 128 recortes TRAIN. El SHA-256 del ONNX es `522e1cbad6f2c6501ba20c24e6717812b679bae66bd9db546d615b3d61f351f9`.

El autor documenta ademas variantes derivadas para Android: un estudiante INT8 reducido (6.752.378 bytes en ONNX, 6.874.224 bytes en grafo ORT ARM) y, desde HeOCR desktop v0.4.17, un estudiante QAT INT8 v1.4A (7.666.426 bytes en ONNX, 7.788.280 bytes en grafo ORT ARM, dentro del limite de 8.000.000 bytes de la app). Ese estudiante QAT entrena 2.000 pasos simulando el redondeo de activaciones y pesos con el front end convolucional fijo, mantiene el mismo decodificador CTC beam y parte de un front end convolucional de stride regular y cuatro bloques de transformer visual destilados del lector v1.4A. El grafo de Android no forma parte de este repositorio.

## Capacidades

- Reconocimiento de escritura manuscrita en hebreo sin puntuacion a partir de recortes de una linea.
- Salida de log-probabilidades CTC sobre 55 clases, compatible con decodificacion CTC beam y priors de caracteres de seis gramos y de palabra.
- Preprocesado y decodificador comunes entre todas las variantes de plataforma del autor (mismo alfabeto `d00ffb52…`).
- Inferencia en dispositivo con ONNX Runtime 1.32.0 (commit `fab30a46`) y conversion ORT para ARM.
- Integracion como segunda pasada en aplicaciones de escritorio: en Android desde v0.4.17 se usa como segundo paso tras lectura de imprenta (opcion "Print first") para lineas debiles.
- No incluye deteccion ni segmentacion de pagina: requiere segmentacion de lineas aguas arriba.
- No hay capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision general.

## Casos de uso

- Digitalizacion de manuscritos historicos en hebreo en movil: con un grafo de 7,93 MB y licencia Apache-2.0, la aplicacion puede empaquetar el ONNX y ejecutar reconocimiento local sin enviar imagenes a un servidor.
- Escaneo de notas personales y cuadernos en dispositivo: tras segmentar cada linea, el modelo procesa recortes a altura 64 y anchura hasta 2.048, adecuado para lineas largas de escritura manual.
- Segunda pasada en lineas de imprenta mal reconocidas: en el flujo documentado para Android (opcion "Print first"), el modelo actua como repaso posterior cuando la lectura de imprenta obtiene baja confianza.
- Archivado y consulta de documentos historicos hebraicos: el uso de priors de palabra y de seis gramos reduce errores en vocabulario conocido y permite busqueda por texto sobre corpus antiguos.
- Aplicaciones de aprendizaje y apoyo a la lectura de hebreo manuscrito: con latencia de decodificacion local, se puede ofrecer transcripcion asistida en tiempo de captura de camara.
- Integracion en herramientas de escritorio multiplataforma: el paquete de terceros puede fijar el SHA-256 del grafo ONNX y ejecutarlo con ONNX Runtime 1.32.0 para despliegue reproducible en iOS, Android, Linux o macOS.
- Despliegue en entornos sin GPU: la cuantizacion INT8 calibrada reduce el peso del modelo y permite ejecucion CPU/ARM en dispositivos con memoria limitada.

## Benchmarks y rendimiento

La informacion disponible solo incluye una tabla de resultados de desarrollo parcialmente truncada, con columnas CER agregada por caracteres de referencia sobre recortes identicos y decodificador comun:

| Panel de desarrollo | Lineas | v1.2 INT8 CER | Mobile INT8 CER | Cambio |
|---|---|---|---|---|
| mdev, escritura moderna sintetica (fila truncada en la model card) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks completos en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de CER final sobre el panel TEST.

## Requisitos de hardware

- VRAM/RAM estimada: el grafo ONNX pesa 7,93 MB (8.054.968 bytes en el grafo ORT ARM de iOS); la memoria necesaria es del orden de decenas de MB, pero no se publica una cifra exacta.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU/ARM en moviles con ONNX Runtime 1.32.0.
- Cabe en cualquier GPU de consumo, incluso CPU, por el tamano del grafo.
- Opciones de despliegue: ONNX Runtime (1.32.0 con conversion ARM ORT) es la ruta oficial; otras herramientas no estan documentadas.
- Latencia: en un emulador ARM64 de API 35 con dos CPUs virtuales, el estudiante QAT de Android tardo 4,47 s de mediana y 6,73 s p95 por linea (tres vistas de anchura, sin preprocesado ni decodificacion); no hay mediciones en dispositivo fisico.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR reader handwriting mobile v1.0 | 7,93 MB ONNX | linea de 64 px de alto, anchura hasta 2.048 | CNN + transformer visual + CTC INT8 | Apache-2.0 | Hugging Face, app iOS |
| HeOCR handwriting reader v1.2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (tag v1.2) |
| Estudiante INT8 regular-stride (Android v0.4.16) | 6,75 MB ONNX / 6,87 MB ORT | misma entrada | reduccion de canales en bloques finales y FFN, stride 4 | Apache-2.0 segun el autor | dentro de la app |
| Estudiante QAT INT8 v1.4A (Android v0.4.17) | 7,67 MB ONNX / 7,79 MB ORT | misma entrada | front end convolucional + 4 bloques transformer, 2.000 pasos QAT | no disponible en detalle | dentro de la app |

No se dispone de informacion sobre alternativas externas de OCR manuscrito en hebreo comparables.

## Limitaciones y advertencias

- Solo cubre hebreo sin puntuacion; no reconoce otros idiomas ni vocalizacion.
- Procesa un unico recorte de linea: no segmenta paginas ni parrafos, y la calidad depende de la segmentacion previa.
- Entrada restringida: altura fija de 64 px, anchura divisible por cuatro y maximo 2.048, con escala de pixeles `1 - pixel/255`.
- El modelo es una destilacion cuantizada: la tabla de resultados de desarrollo esta truncada en la informacion disponible, por lo que no se puede verificar el impacto exacto de la cuantizacion respecto a v1.2.
- No hay resultados sobre TEST publicados y no se midio latencia en un dispositivo fisico, solo en emulador.
- La variante QAT de Android no esta incluida en este repositorio y no se listan resultados de desarrollo para ella.
- Riesgo de confusion en escritura muy cursiva o con vocabulario fuera de los priors: los priors de caracteres y de palabra estan incluidos en el repositorio y deben usarse para reproducir el comportamiento documentado.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos y atribuciones; las fuentes de datos y creditos figuran en el fichero NOTICE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano de repo listado como 0.0 GB, por lo que conviene verificar la integridad de los ficheros mediante los SHA-256 publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile
- Modelo base (etiqueta v1.2): https://huggingface.co/HeOCR/heocr-reader-handwriting/tree/v1.2
- Pins Android v0.4.17: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/android/handwriting/pins.json
- Pins iOS v0.4.17: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/ios/handwriting/pins.json
- Pins Android v0.4.16: https://github.com/HeOCR/heocr-desktop/blob/v0.4.16/android/handwriting/pins.json
- Pins iOS v0.4.16: https://github.com/HeOCR/heocr-desktop/blob/v0.4.16/ios/handwriting/pins.json
- Guia del modelo Android: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/android/handwriting/README.md
- Receta de construccion y seleccion del estudiante movil: https://github.com/HeOCR/heocr-compute/tree/1ce8abaee4b34167e4cdbddee6b8e262d87bd213/experiments/handwriting/mobile_ladder
