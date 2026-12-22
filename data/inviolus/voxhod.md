# inviolus/VoxHOD

## Resumen

VoxHOD es un detector de personas en imágenes aéreas de tamano muy reducido, disenado para ejecutarse en microcontroladores de la clase ESP32-S3. Lo desarrolla el autor de Hugging Face inviolus y se distribuye bajo licencia CC BY 4.0. Su proposito es permitir que un dron con camara cenital senale zonas donde hay personas, de modo que un operador o un sistema de busqueda y rescate pueda priorizar la inspeccion.

El modelo parte de un tile RGB de 160x160 y devuelve una rejilla de 40x40 con un mapa de calor de centros de persona y, en las variantes completas, canales de log(ancho) y log(alto) de la caja. La variante principal tiene 136.547 parametros y un fichero TensorFlow Lite int8 de 197 KB; la variante nano baja a 37.363 parametros y 75 KB. Es relevante porque demuestra que la deteccion de personas en imagen aerea es viable en el extremo TinyML, con modelos entrenados desde cero y cuantizacion int8 completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet-style, anchor-free, backbone depthwise-separable con FPN hasta stride 4 |
| Parametros totales | 136.547 (variante principal); 37.363 (nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 160x160 RGB) |
| Tipos de cuantizacion | int8 completa (TensorFlow Lite); entrenamiento en float y QAT |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Keras (.keras/.h5) y TensorFlow Lite (.tflite) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CenterNet sin anclas, similar a PP-PicoDet. Un backbone con convoluciones depthwise-separable baja hasta stride 16 y una FPN ligera vuelve a subir hasta stride 4. Las operaciones empleadas son Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling por vecino mas cercano, todas compatibles con TFLite Micro y con cuantizacion limpia. La salida es una rejilla de 40x40x3: canal 0 con el mapa de calor de centros (sigmoid), canales 1 y 2 con log(ancho) y log(alto) en celdas. Las variantes heat-only devuelven solo 40x40x1.

El entrenamiento usa el conjunto HERIDAL (fotos aereas de 4000x3000 de terreno croata, split oficial 1391/155/101). Los tiles se cortan a 320, 480 y 640 px y se redimensionan a 160 para simular distintas alturas de vuelo; se combinan tiles centrados en personas, tiles aleatorios mayoritariamente vacios y tiles CopyPaste con personas pegadas sobre otros fondos. La perdida es focal loss sobre el mapa de calor mas 0,1 x L1 sobre el log del tamano en los centros. Las aumentaciones incluyen volteos, giros de 90 grados, cambios de color, contraste, neblina, desenfoque y ruido de sensor. El entrenamiento es en float con decaimiento coseno del learning rate y despues QAT. Existen variantes con perdida balanceada de negativos, self-distillation con ensamblado de tres modelos (HSD) y Model Soup.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales, con personas de unos 10 a 28 px de altura en el tile.
- Salida de mapa de calor de centros y, en variantes completas, regresion de caja (log ancho y log alto).
- Inferencia int8 completa apta para microcontroladores (ESP32-S3, ESP32-P4).
- Ejecucion en navegador mediante demo en Hugging Face Space con WASM.
- Variantes heat-only (40x40x1) mas ligeras para placas con menos memoria.
- No procesa texto ni realiza tool calling, razonamiento o tareas de agentes.
- No tiene capacidades multilingues ni de audio.

## Casos de uso

- Busqueda y rescate con dron: el modelo procesa tiles de 160x160 de la camara cenital y marca posiciones con personas para que el operador priorice zonas; su tamano permite ejecutarlo a bordo sin enlace de video.
- Vigilancia de zonas remotas con ESP32-S3: al caber en 197 KB (o 75 KB en nano) se puede desplegar en un microcontrolador con camara para deteccion local de personas sin nube.
- Demo en navegador: la Space con WASM permite probar la deteccion sobre imagenes aereas sin instalar nada, util para validar umbrales antes de desplegar.
- Filtrado previo en pipelines de analisis aereo: como primera etapa que descarta tiles vacios (validado sobre 4.000 tiles vacios de NOMAD) antes de pasar a un modelo mayor como VoxScout.
- Investigacion en TinyML: referencia reproducible con scripts de preparacion de datos, entrenamiento, QAT, poda y comparacion de umbrales para experimentar con deteccion aerea en microcontroladores.
- Monitorizacion de aforo en espacios abiertos con camara fija elevada: el modelo puede contar personas en tiles sucesivos si la altura de camara produce personas del rango de 10 a 28 px.
- Integracion en placas ESP32-P4 con seguimiento espacial: los datos publicados (155,1 ms por tile en FN_HSD, 211,9 KB de arena; 335,7 ms en FV_HSD, 323,4 KB) permiten planificar presupuestos de tiempo y memoria en aplicaciones de seguimiento.

## Benchmarks y rendimiento

La model card indica que el modelo se ha medido en el conjunto de test de HERIDAL y en comprobaciones externas (un clip de WiSARD y 4.000 tiles vacios de NOMAD), pero no se han publicado resultados numericos de benchmarks (mAP, precision/recall) en la informacion disponible. Los unicos datos numericos publicados son de rendimiento en ESP32-P4:

| Metrica | Valor |
|---|---|
| FN_HSD (heat-only nano) | 155,1 ms por tile, 211,9 KB de arena |
| FV_HSD (heat-only v4) | 335,7 ms por tile, 323,4 KB de arena |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para microcontroladores, no para GPU.
- GPU recomendadas: no aplica; el entrenamiento se realizo en equipos de desarrollo no especificados.
- Cabe en consumer GPU y en microcontroladores: si, en ESP32-S3 (197 KB int8) y ESP32-P4 (verificado con los tiempos anteriores).
- Opciones de despliegue: TensorFlow Lite y TFLite Micro, Keras, y demo en navegador via WASM en Hugging Face Space.
- Latencia y throughput: 155,1 ms por tile (FN_HSD) y 335,7 ms por tile (FV_HSD) en ESP32-P4 rev v1.3; no se han publicado datos de latencia en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxHOD (principal) | 136.547 | 160x160 RGB | CC BY 4.0 | Hugging Face |
| VoxHOD nano | 37.363 | 160x160 RGB | CC BY 4.0 | Hugging Face |
| VoxScout | no disponible | no disponible | no disponible | GitHub (proyecto separado basado en EfficientNet-B0) |

No se dispone de datos de otros detectores TinyML de personas aereas en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado solo con HERIDAL (terreno croata); el rendimiento en otros entornos o camaras no esta garantizado, aunque hay comprobaciones externas con WiSARD y NOMAD.
- No se ha probado en vuelo; solo en banco con ESP32-P4 y en tiles reales.
- Las personas deben aparecer con un tamano aproximado de 10 a 28 px en el tile; alturas de vuelo muy distintas pueden degradar la deteccion.
- La licencia CC BY 4.0 exige atribucion; es compatible con uso comercial si se cumple la atribucion.
- Riesgo de falsos positivos y negativos en escenas con vegetacion densa, rocas u objetos similares a personas; los umbrales deben calibrarse por escenario (la model card incluye scripts de barrido de umbrales).
- No lee texto; para OCR existe un modelo hermano separado (InviolusOCR).
- No procesa idiomas ni texto, por lo que no es adecuado para tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/VoxHOD
- Demo en navegador (Space): https://huggingface.co/spaces/inviolus/voxhod-demo
- Variante Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- Variante Subsea (alpha): https://huggingface.co/inviolus/VoxHOD-Subsea
- Modelo hermano InviolusOCR: https://github.com/ErdemWilkinson/InviolusOCR
- Proyecto hermano VoxScout: https://github.com/ErdemWilkinson/VoxScout
- Conjunto de datos HERIDAL: https://zenodo.org/records/5662351
