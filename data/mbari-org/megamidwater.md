# MBARI-org/megamidwater

## Resumen

megamidwater es un detector de objetos basado en YOLOv5, desarrollado por MBARI (Monterey Bay Aquarium Research Institute) para la deteccion de fauna marina en imagenes de aguas medias (midwater). El modelo se enmarca en el proyecto de internado de verano de 2024 de Tarun Sharma (Caltech), cuyo objetivo era comparar estrategias de preentrenamiento autosupervisado y semisupervisado para la deteccion de animales marinos en conjuntos de datos con distribucion de cola larga.

El modelo parte de MegaFishDetector (Yang et al., 2023), un detector entrenado sobre la combinacion de seis conjuntos de datos submarinos, y se ajusta finamente para el dominio especifico de aguas medias del MBARI. La relevancia practica reside en su aplicacion a la monitorizacion ecologica marina automatizada: permite procesar grandes volumenes de imagenes capturadas por vehiculos submarinos autonomos (AUV) y estaciones de observacion, tarea en la que la anotacion manual resulta inviable por volumen.

Se distribuye con licencia Apache 2.0, un tamano de repositorio de 0,2 GB y una unica clase de tarea de deteccion de objetos. El modelo declara un mAP@0.5 de 0,73555 sobre el conjunto de evaluacion del autor. No es un modelo de lenguaje: no genera texto ni soporta razonamiento, tool calling ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (detector de objetos de una etapa, backbone CSPDarknet con cuello PANet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos YOLOv5 (PyTorch, cargables via libreria yolov5); repo de 0,2 GB |

## Arquitectura y entrenamiento

megamidwater es un detector YOLOv5, es decir, una red convolucional de una etapa que predice simultaneamente cajas delimitadoras y puntuaciones de clase en una unica pasada. La libreria declarada es yolov5 version 7.0.7, y el modelo se carga mediante el paquete `yolov5` de PyPI (fcakyon/yolov5-pip). La resolucion de inferencia recomendada en la model card es de 1280 pixeles, lo que refleja la necesidad de detectar objetos pequenos en imagenes submarinas de alta resolucion.

El entrenamiento parte de MegaFishDetector (Yang et al., 2023), entrenado sobre seis conjuntos de datos submarinos combinados, y se ajusta finamente sobre datos de aguas medias del MBARI. El trabajo asociado (Sharma, Caltech, 2024) estudia el uso de datos sin etiquetar mediante preentrenamiento autosupervisado y semisupervisado para mitigar el problema de cola larga caracteristico de los censos marinos, donde unas pocas especies son frecuentes y muchas son raras. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento mas alla de las estandar de YOLOv5.

## Capacidades

- Deteccion de objetos en imagenes submarinas de aguas medias (fauna marina, principalmente invertebrados y peces).
- Inferencia sobre imagenes individuales o lotes, con parametros de NMS configurables (confianza, IoU, multi-label, max_det).
- Ajuste fino sobre conjuntos de datos personalizados mediante el comando `yolov5 train` con pesos preentrenados.
- Salida estructurada en formato de cajas delimitadoras con clase y puntuacion, exportable a pandas.
- Procesamiento a resolucion 1280 px, adecuado para objetos de pequeno tamano.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidad multilingue no aplica: el modelo no procesa lenguaje.

## Casos de uso

- Monitorizacion ecologica automatizada: procesar lotes de imagenes capturadas por AUV y estaciones bentonicas para cuantificar la presencia de fauna de aguas medias, reduciendo el cuello de botella de anotacion manual.
- Censos de biodiversidad marina: detectar y contar organismos en transectos de video o imagen para estimar abundancia relativa y riqueza de especies en estudios de largo plazo.
- Filtrado previo en pipelines de datos: usar el detector como primera etapa para descartar imagenes sin organismos antes de enviarlas a revision humana o a modelos mas costosos.
- Punto de partida para ajuste fino en nuevos dominios: al estar preentrenado sobre seis datasets submarinos y ajustado en aguas medias, sirve como inicializacion para detectores especificos de otras regiones o campanas.
- Investigacion en aprendizaje semisupervisado: el modelo y su contexto de entrenamiento son utiles como linea base en experimentos sobre cola larga y datos sin etiquetar en vision marina.
- Educacion y prototipado: ejemplo reproducible de pipeline YOLOv5 aplicado a biologia marina, con codigo de carga e inferencia documentado en la model card.
- Integracion en herramientas de analisis de video submarino: combinado con seguimiento (tracking) para analizar secuencias y no solo fotogramas sueltos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| mAP@0.5 | 0,73555 | Conjunto de evaluacion del autor | No |

No se han publicado en la informacion disponible otros resultados (mAP@0.5:0.95, precision/recall por clase, latencia) ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un YOLOv5 a 1280 px se situa tipicamente en el rango de pocos GB, pero no se confirma para este checkpoint concreto.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA suficiente para YOLOv5 a 1280 px deberia servir; no se aportan datos de latencia ni throughput.
- GPU de consumo: probablemente viable en GPUs consumer recientes por el tamano del repo (0,2 GB), pero no confirmado.
- Opciones de despliegue: libreria `yolov5` (pip) segun la model card; exportacion a otros formatos (ONNX, TensorRT) no documentada para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MBARI-org/megamidwater | YOLOv5 | 1280 px | mAP@0.5 0,73555 (autor) | Apache 2.0 | Hugging Face |
| MegaFishDetector (Yang et al., 2023) | YOLOv5 (base) | no disponible | no disponible | no disponible | no disponible |
| Otros detectores YOLOv5 genericos | YOLOv5 | variable | no comparable (dominio distinto) | GPL-3.0 / AGPL segun variante | Amplia |

No se dispone de datos cuantitativos de MegaFishDetector ni de otros detectores marinos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no puede completarse.

## Limitaciones y advertencias

- Dominio restringido: entrenado para aguas medias del MBARI; el rendimiento puede degradarse en otros entornos, condiciones de iluminacion o especies no representadas.
- Cola larga: el propio trabajo de origen aborda la dificultad de detectar clases raras; es esperable un recall bajo en especies poco frecuentes.
- Riesgo de falsos positivos y negativos en imagenes con baja visibilidad, turbidez o particulas en suspension.
- Metrica no verificada: el mAP@0.5 declarado (0,73555) figura como no verificado en el model-index.
- Sin datos de sesgo: no se documentan analisis de sesgo por especie, profundidad o campana.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (MegaFishDetector y los seis conjuntos submarinos) antes de explotacion comercial.
- No es un modelo generativo: no debe usarse para tareas de texto, razonamiento o dialogo.
- Idiomas: documentacion y etiquetas solo en ingles.
- Mantenimiento: creado en diciembre de 2023, con muy pocas descargas (30) y una actualizacion posterior; el soporte comunitario es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBARI-org/megamidwater
- Informe del proyecto (Tarun Sharma, Caltech): https://www.mbari.org/wp-content/uploads/Sharma_Tarun.pdf
- Paper de MegaFishDetector: https://arxiv.org/abs/2305.02330
- Repositorio de la libreria yolov5-pip: https://github.com/fcakyon/yolov5-pip
- Organizacion MBARI en Hugging Face: https://huggingface.co/MBARI-org
