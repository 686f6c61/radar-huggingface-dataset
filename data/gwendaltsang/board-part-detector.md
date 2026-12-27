# GwendalTsang/board-part-detector

## Resumen

Board part detector es un modelo de deteccion de objetos basado en RT-DETRv2 con backbone ResNet-50, afinado por GwendalTsang para localizar componentes electronicos de gran tamano y conectores en fotografias o escaneos planos de placas de circuito impreso desnudas (principalmente placas base de portatil, algunas tarjetas graficas y placas de sobremesa). Detecta diez clases: bga, ic, transistor de potencia, bobina, condensador grande, conector, ranura de memoria, cristal, interruptor y diodo o fusible. El modelo tiene 42,88 millones de parametros y un tamano de repositorio de 0,2 GB en formato safetensors.

Su relevancia tecnica radica en el metodo de etiquetado: las cajas del conjunto de entrenamiento se derivan automaticamente de los datos de diseno de la propia placa tras un proceso de alineacion, en lugar de dibujarse a mano. El modelo se entrenzo con 2.337 fotografias de placas y opera a una escala fija de 10 pixeles por milimetro sobre teselas de 800 pixeles, con una precision (mAP50) de 94,9 % en el conjunto de test de 355 fotos de 158 placas.

Es un modelo especializado y de nicho, con 0 descargas y 0 likes en el Hub en el momento de la consulta, pensado para pipelines de inspeccion visual, documentacion de hardware o generacion de inventarios de componentes a partir de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-50 |
| Parametros totales | 42.875.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada en teselas de 800 pixeles a 10 px/mm) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica, modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Clases detectadas | 10 (bga, ic, transistor de potencia, bobina, condensador grande, conector, ranura de memoria, cristal, interruptor, diodo o fusible) |
| Pipeline | object-detection |
| Modelo base | PekingU/rtdetr_v2_r50vd |
| Dataset de entrenamiento | GwendalTsang/board-parts |
| Libreria | transformers |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un RT-DETRv2 (Real-Time Detection Transformer v2) con backbone ResNet-50, inicializado desde los pesos de PekingU/rtdetr_v2_r50vd y afinado para deteccion de componentes de PCB. RT-DETRv2 es un detector transformer end-to-end que elimina la necesidad de NMS y utiliza consultas de objeto para predecir cajas y clases directamente.

El entrenamiento empleo 2.337 fotografias de placas, con el optimizador Muon (tasa de aprendizaje 1e-3, reducida a 5e-4 en los ultimos 8.000 pasos), un total de 28.000 pasos, teselas de 800 pixeles, tamano de lote 8 y precision de 16 bits, ejecutado en una unica Tesla V100S. Un aspecto tecnico destacable es que las etiquetas provienen de los datos de diseno de la placa alineados automaticamente con las fotos, y que los componentes listados en el diseno pero no montados fueron reconocidos por una segunda red pequena y tratados como fondo. El modelo final se selecciono unicamente sobre las placas de validacion.

## Capacidades

- Deteccion de objetos en imagenes de placas de circuito impreso: localiza cajas delimitadoras con clase para diez categorias de componentes electronicos.
- Deteccion de componentes de gran tamano y conectores: bga, ic, transistor de potencia, bobina, condensador grande, conector, ranura de memoria, cristal, interruptor y diodo o fusible.
- Estimacion automatica de la escala: si no se proporciona px/mm o dpi, el script `detect_board.py` la estima a partir del tamano de los componentes (en 76 fotos con escala conocida, el 83 % de las estimaciones quedaron dentro del 15 % antes de una correccion de sesgo del 6,7 %).
- Procesamiento por teselas: gestiona imagenes de gran resolucion dividiendolas en teselas de 800 pixeles a 10 px/mm y uniendo los resultados.
- Integracion con la libreria transformers y compatible con endpoints.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Inventario automatico de componentes de placas base: a partir de una foto o escaneo plano, el modelo genera un listado con las posiciones de los componentes de gran tamano y los conectores, util para documentar hardware sin tecleado manual.
- Inspeccion visual en linea de produccion o post-mortem: colocando la placa a una escala conocida, el modelo detecta componentes ausentes o mal montados (por ejemplo, un conector que deberia estar y no aparece) con una precision superior al 90 % en la mayoria de clases.
- Reconstruccion de esquematicos o BOM parcial: las cajas detectadas sirven de base para cruzar con datos de diseno y confirmar la presencia y ubicacion de componentes clave (BGA, ranuras de memoria, conectores).
- Clasificacion y catalogacion de placas en bases de datos: procesar lotes de fotografias de placas para etiquetar automaticamente la densidad y el tipo de componentes presentes.
- Control de calidad en reparacion: comparar la deteccion de una placa reparada con la de referencia para verificar que no falta ningun componente tras un rework.
- Documentacion tecnica y guias de reparacion: generar imagenes anotadas con cajas y clases que sirvan de soporte visual para manuales o tutoriales de desmontaje.
- Deteccion en escaneos de alta resolucion: usar el escaneo plano a 300 dpi o superior para obtener cajas precisas de componentes grandes en placas de portatil o tarjetas graficas.

## Benchmarks y rendimiento

Evaluacion sobre placas que no comparten foto, placa ni archivo de diseno con el conjunto de entrenamiento. Se considera acierto una caja con IoU 0,5 y la clase correcta. Escala conocida, umbral de score 0,685 elegido en validacion.

| Conjunto / clase | Recall | Precision | AP50 |
|---|---|---|---|
| Test, componentes grandes | 95,0 % | 91,2 % | 94,8 % |
| Test, todos los componentes | 94,9 % | 93,6 % | 95,0 % |
| Test, bga | 93,0 % | 99,3 % | 94,5 % |
| Test, ic | 96,9 % | 97,8 % | 97,5 % |
| Test, transistor de potencia | 94,5 % | 96,5 % | 96,3 % |
| Test, bobina | 99,2 % | 99,2 % | 99,3 % |
| Test, condensador grande | 96,2 % | 96,7 % | 96,4 % |
| Test, conector | 93,2 % | 92,2 % | 95,2 % |
| Test, ranura de memoria | 97,1 % | 98,2 % | 97,7 % |
| Test, cristal | 91,4 % | 86,1 % | 91,0 % |
| Test, interruptor | 77,5 % | 97,9 % | 88,1 % |
| Test, diodo o fusible | 91,1 % | 93,3 % | 92,9 % |

Conjunto de test: 355 fotos de 158 placas, mAP50 94,9 %. Conjunto de validacion: 201 fotos de 105 placas, mAP50 95,7 %. Rango del 95 % entre familias de placas para componentes grandes: recall de 93,9 % a 96,0 % y precision de 89,4 % a 92,8 %.

## Requisitos de hardware

- El modelo tiene 42,88 millones de parametros en precision de 16 bits, lo que supone aproximadamente 86 MB para los pesos; con overhead de inferencia, cabe comodamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- GPU recomendadas: Tesla V100S (usada en entrenamiento), A100, H100 para inferencia masiva; RTX 4090, RTX 3090, RTX 4080 o superiores para despliegue de produccion.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (RTX 3060, RTX 4060, GTX 1660, entre otras).
- Opciones de despliegue: libreria transformers con PyTorch y torchvision; el pipeline de Hugging Face soporta endpoints; para pruebas locales el repositorio proporciona `detect_board.py` con dependencias opencv-python-headless.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere preprocesado especifico de escala (10 px/mm) y teselado de 800 pixeles, gestionado por el script del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Board part detector (este) | 42,88 M | teselas de 800 px a 10 px/mm | mAP50 94,9 % (test PCB) | no disponible | Hub, 0 descargas |
| PekingU/rtdetr_v2_r50vd | no disponible | no disponible | no disponible | no disponible | Hub (modelo base) |
| RT-DETRv2 en COCO | no disponible | no disponible | no disponible en esta ficha | no disponible | Hub |

No se dispone de datos publicados de otros detectores especificos de componentes de PCB en la informacion proporcionada para una comparativa cuantitativa. El modelo base (PekingU/rtdetr_v2_r50vd) es el unico antecesor directo documentado.

## Limitaciones y advertencias

- No detecta resistencias ni condensadores pequenos; solo componentes de gran tamano y conectores.
- Los interruptores pequenos, cristales y conectores poco frecuentes son los elementos que mas se pasan por alto (recall de 77,5 % en interruptores y 91,4 % en cristales).
- Los componentes tapados por etiquetas, cinta, espuma o disipadores no se detectan.
- Escasa representacion en entrenamiento de telefonos, placas de television y fuentes de alimentacion.
- El resultado es una estimacion de la posicion de los componentes; no informa sobre nets, valores ni nombres de componentes, y no es una vista de placa.
- Requiere conocer o estimar correctamente la escala (px/mm o dpi); una escala mal estimada degrada la deteccion.
- La licencia no esta indicada en el Hub: no se puede asumir uso comercial sin confirmacion del autor.
- Riesgo de alucinacion de detecciones en imagenes fuera de dominio (objetos que no son placas o placas con componentes no vistos en entrenamiento).
- El modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad; conviene probarlo en validacion propia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GwendalTsang/board-part-detector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Dataset de entrenamiento: https://huggingface.co/datasets/GwendalTsang/board-parts
