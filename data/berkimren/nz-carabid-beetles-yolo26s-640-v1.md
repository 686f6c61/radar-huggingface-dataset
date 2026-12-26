# berkimren/nz-carabid-beetles-yolo26s-640-v1

## Resumen

`nz-carabid-beetles-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, publicado por el usuario berkimren, especializado en la deteccion a nivel de genero de escarabajos carabidos de Nueva Zelanda (76 generos). El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante hasta 100 epocas en una unica GPU, empleando el conjunto de datos `berkimren/nz-carabid-beetles-yolo`.

El problema que aborda es la identificacion taxonomica automatica de especimenes de coleccion entomologica a partir de imagenes de laboratorio, una tarea de biodiversidad y seguimiento de fauna donde la clasificacion manual es lenta y requiere especialistas. El modelo devuelve cajas delimitadoras etiquetadas con uno de los 76 generos, lo que permite triaje y catalogacion masiva de imagenes.

Es relevante porque publica metricas de validacion detalladas por clase (mAP@50 global del 94,5 % y mAP@50-95 del 92,4 %), muestra el rendimiento heterogeneo entre generos y ofrece una linea base reproducible con codigo de inferencia directo mediante `ultralytics` y `huggingface_hub`. No es un modelo de lenguaje: no tiene parametros en el sentido de un transformer generativo, sino los propios de una red convolucional/hibrida de deteccion YOLO en escala "small".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrenamiento e inferencia de 640 px |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no disponible (no aplica; modelo de vision sin componente textual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo es un YOLO26S de Ultralytics, es decir, un detector de una etapa con backbone, cuello de agregacion multiescala y cabeza de prediccion de cajas y clases. Se inicializa desde pesos preentrenados en COCO y se ajusta con imagenes de 640 px durante hasta 100 epocas en una sola GPU, sobre la plataforma EVREN. No se documenta en la informacion disponible si hubo tecnicas adicionales como aumento de datos, perdidas especificas o decodificacion sin NMS propia de YOLO26.

El conjunto de entrenamiento procede de `berkimren/nz-carabid-beetles-yolo` (CC BY 4.0, DOI 10.5281/zenodo.20634783) y contiene 4.715 imagenes de laboratorio de especimenes de coleccion, con una caja por imagen y 76 generos (entre 10 y 260 imagenes por genero). La particion de origen se mantiene: 3.744 de entrenamiento, 674 de validacion y 297 de prueba. Las cajas suelen encerrar el cuerpo, de modo que cabeza y patas pueden quedar fuera; en algunos nombres de fichero aparecen numeros de coleccion y las etiquetas de coleccion pueden ser visibles en la imagen. Cuatro especimenes con numero de coleccion en el nombre de fichero tienen imagenes en mas de una particion, lo que supone una posible fuga de datos entre splits.

## Capacidades

- Deteccion de objetos con caja delimitadora y etiqueta de clase para 76 generos de carabidos de Nueva Zelanda.
- Inferencia sobre imagenes de laboratorio de especimenes de coleccion a 640 px.
- Integracion nativa con la libreria `ultralytics` (`YOLO.predict`), con visualizacion de resultados.
- Salida por imagen con multiples detecciones y puntuaciones de confianza por clase.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generalista, audio, tool calling ni capacidades de agente.
- No es multilingue ni procesa lenguaje natural; las etiquetas son nombres de genero en notacion taxonomica.

## Casos de uso

- Catalogacion masiva de colecciones entomologicas: procesar lotes de imagenes de especimenes de museo y obtener una etiqueta de genero por caja para acelerar el registro en bases de datos taxonomicas.
- Triaje previo de muestras de campo: filtrar imagenes de trampas o muestreos y separar los carabidos de interes de otros insectos antes de la revision por especialistas.
- Monitorizacion de biodiversidad: cuantificar la composicion de generos en estudios de ecologia de comunidades a partir de imagenes estandarizadas de capturas.
- Control de calidad en digitalizacion: detectar si una imagen contiene un especimen correctamente encuadrado (caja presente) o si la captura es inutil para identificacion.
- Herramienta de apoyo a la identificacion en aplicaciones de ciencia ciudadana: sugerir el genero mas probable con una puntuacion de confianza que el usuario puede revisar.
- Generacion de conjuntos de datos etiquetados: usar las detecciones con alta confianza como preetiquetado para ampliar el corpus de entrenamiento de modelos taxonomicos.
- Investigacion en vision aplicada a entomologia: linea base reproducible para comparar arquitecturas de deteccion o estrategias de aumento de datos en un problema de 76 clases desbalanceadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Conjunto de evaluacion: "Genus-level detection of New Zealand carabid beetles (76 classes)", `berkimren/nz-carabid-beetles-yolo`.

| Metrica | Caja |
|---|---|
| mAP@50 | 94,5 % |
| mAP@50-95 | 92,4 % |
| Precision | 91,6 % |
| Recall | 86,4 % |

Rendimiento por clase (AP@50, precision, recall), segun la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Zolus | 99,5 % | 100,0 % | 93,6 % |
| Oregus | 99,5 % | 100,0 % | 83,8 % |
| Clivina | 99,5 % | 91,8 % | 100,0 % |
| Diglymma | 99,5 % | 96,0 % | 100,0 % |
| Egadroma | 99,5 % | 100,0 % | 82,5 % |
| Perigona | 99,5 % | 77,8 % | 100,0 % |
| Platynus | 99,5 % | 89,5 % | 100,0 % |
| Actenonyx | 99,5 % | 90,7 % | 100,0 % |
| Bembidion | 99,5 % | 100,0 % | 97,5 % |
| Demetrida | 99,5 % | 98,0 % | 100,0 % |
| Gaioxenus | 99,5 % | 98,0 % | 100,0 % |
| Holcaspis | 99,5 % | 100,0 % | 98,6 % |
| Hypharpax | 99,5 % | 99,3 % | 100,0 % |
| Notagonum | 99,5 % | 96,9 % | 100,0 % |
| Parabaris | 99,5 % | 100,0 % | 61,7 % |
| Syllectus | 99,5 % | 100,0 % | 79,5 % |
| Amaroxenus | 99,5 % | 100,0 % | 49,7 % |
| Anomotarus | 99,5 % | 100,0 % | 79,0 % |
| Dicrochile | 99,5 % | 98,4 % | 100,0 % |
| Euthenarus | 99,5 % | 97,5 % | 100,0 % |
| Kiwitachys | 99,5 % | 100,0 % | 86,0 % |
| Metaglymma | 99,5 % | 100,0 % | 94,2 % |
| Paratachys | 99,5 % | 100,0 % | 88,1 % |
| Synteratus | 99,5 % | 95,7 % | 100,0 % |
| Agonocheila | 99,5 % | 91,4 % | 100,0 % |
| Amarophilus | 99,5 % | 41,9 % | 100,0 % |
| Haplanister | 99,5 % | 99,2 % | 100,0 % |
| Kiwitrechus | 99,5 % | 96,5 % | 100,0 % |
| Kupetrechus | 99,5 % | 97,5 % | 100,0 % |
| Maungazolus | 99,5 % | 74,1 % | 100,0 % |
| Nesamblyops | 99,5 % | 64,5 % | 100,0 % |
| Pentagonica | 99,5 % | 95,0 % | 100,0 % |
| Pericompsus | 99,5 % | 100,0 % | 80,6 % |
| Pholeodytes | 99,5 % | 91,1 % | 100,0 % |
| Trichopsida | 99,5 % | 100,0 % | 91,1 % |
| Triplosarus | 99,5 % | 100,0 % | 78,8 % |
| Tuiharpalus | 99,5 % | 91,1 % | 100,0 % |
| Zeopoecilus | 99,5 % | 99,0 % | 100,0 % |
| Kenodactylus | 99,5 % | 97,4 % | 100,0 % |
| Kiwiplatynus | 99,5 % | 100,0 % | 96,6 % |
| Maoritrechus | 99,5 % | 93,1 % | 100,0 % |
| Philophlaeus | 99,5 % | 100,0 % | 45,9 % |
| Rhytisternus | 99,5 % | 90,6 % | 100,0 % |
| Maoripamborus | 99,5 % | 96,2 % | 100,0 % |
| Mecyclothorax | 99,5 % | 97,2 % | 100,0 % |
| Physolaesthus | 99,5 % | 91,2 % | 100,0 % |
| Pseudoopterus | 99,5 % | 100,0 % | 78,5 % |
| Plocamostethus | 99,5 % | 96,9 % | 100,0 % |
| Psegmatopterus | 99,5 % | 91,0 % | 100,0 % |
| Neocicindela | 99,4 % | 97,3 % | 96,0 % |
| Kupeplatynus | 98,8 % | 96,5 % | 93,8 % |
| Lecanomerus | 98,5 % | 100,0 % | 89,5 % |
| Zecicindela | 98,5 % | 96,4 % | 97,9 % |
| Ctenognathus | 98,0 % | 95,0 % | 91,7 % |
| Allocinopus | 97,9 % | 98,9 % | 92,9 % |
| Laemostenus | 97,9 % | 94,5 % | 89,5 % |
| Kupeharpalus | 97,3 % | 90,2 % | 83,5 % |
| Harpalus | 97,1 % | 98,0 % | 94,4 % |
| Mecodema | 96,8 % | 100,0 % | 82,4 % |
| Gourlayia | 95,4 % | 91,5 % | 93,8 % |
| Prosphodrus | 94,5 % | 94,8 % | 75,0 % |
| Amarotypus | 93,1 % | 98,0 % | 91,7 % |
| Megadromus | 92,9 % | 73,2 % | 97,5 % |
| Molopsida | 90,6 % | 59,4 % | 80,0 % |
| Duvaliomimus | 88,5 % | 100,0 % | 80,5 % |
| Cerabilia | 86,3 % | 82,8 % | 66,7 % |
| Tarastethus | 84,6 % | 90,5 % | 60,0 % |
| Aulacopodus | 83,0 % | 96,2 % | 66,7 % |
| Oopterus | 81,8 % | 87,3 % | 66,7 % |
| Loxomerus | 79,9 % | 78,9 % | 75,0 % |
| Zeanillus | 74,5 % | 87,7 % | 50,0 % |
| Tuiplatynus | 71,3 % | 87,4 % | 66,7 % |
| Neoferonia | 65,5 % | 64,7 % | 50,0 % |
| Meonochilus | 49,6 % | 79,9 % | 25,0 % |
| Selenochilus | 44,7 % | 33,2 % | 25,0 % |
| Anisodactylus | 12,4 % | 100,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por la escala "S" de YOLO26 y la resolucion de 640 px, cabe esperar un consumo de inferencia modesto, del orden de pocos GB, aunque el dato exacto debe medirse.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en 1 GPU sin detallar el modelo.
- GPU de consumo: no documentado; un modelo de esta escala suele caber en GPU de consumo, pero no se aporta lista ni requisito minimo.
- Opciones de despliegue: `ultralytics` (via `YOLO.predict` con `best.pt` importado con `huggingface_hub`). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Otros detectores genericos de la familia Ultralytics (YOLOv8, YOLO11, YOLO26 en distintas escalas) podrian servir de referencia, pero no se aportan datos experimentales de ellos sobre este conjunto de datos.

| Modelo | Parametros | Clases | Resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nz-carabid-beetles-yolo26s-640-v1 | no disponible | 76 generos | 640 px | 0,945 | AGPL-3.0 | Hugging Face |
| Otros detectores comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de datos esta dominado por imagenes de laboratorio de especimenes de coleccion; el rendimiento en fotografias de campo, con fondos naturales, iluminacion variable o insectos parcialmente ocultos, no esta medido y puede degradarse.
- Las cajas encerran principalmente el cuerpo: cabeza y patas pueden quedar fuera de la caja, lo que afecta a tareas que asuman la silueta completa del insecto.
- Rendimiento muy desigual entre clases: generos como `Anisodactylus` (AP@50 12,4 %, recall 0 %), `Selenochilus` (44,7 %), `Meonochilus` (49,6 %) o `Neoferonia` (65,5 %) estan muy por debajo de la media, en parte por clases con pocas imagenes (rango de 10 a 260 por genero).
- Posible fuga de datos: cuatro especimenes con numero de coleccion en el nombre de fichero aparecen en mas de una particion, lo que puede inflar ligeramente las metricas de validacion.
- Las etiquetas de coleccion o numeros de referencia visibles en la imagen pueden actuar como atajos correlacionados con el genero y no generalizar a nuevas imagenes sin esos marcadores.
- Restriccion de licencia: los pesos se distribuyen bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO; el uso comercial requiere licencia empresarial de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores (Harmer, A., 2026, Zenodo DOI 10.5281/zenodo.20634783).
- Las metricas son declaradas por el autor y aparecen como no verificadas (`verified: false`) en el model-index.
- No se documentan cuantizaciones, exportaciones optimizadas ni requisitos de hardware, por lo que el despliegue en produccion requiere validacion propia.
- Es un detector especifico de fauna neozelandesa: no debe esperarse transferencia directa a otras regiones ni a otros ordenes de insectos sin ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nz-carabid-beetles-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/nz-carabid-beetles-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.20634783
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yeni-zelanda-kosucu-boceklerinde-cins-tespiti-yolo26s
