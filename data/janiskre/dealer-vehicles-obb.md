# JanisKre/dealer-vehicles-obb

## Resumen

Dealer Vehicles OBB es un modelo de deteccion de objetos orientados (oriented bounding boxes, OBB) derivado de YOLO11s-OBB de Ultralytics y afinado por el autor JanisKre para localizar y contar vehiculos en ortofotos aereas de concesionarios alemanes. Resuelve un problema especifico de teledeteccion aplicada: estimar cuantos coches hay en una parcela a partir de imagenes cenitales estatales de 0,10 m por pixel, con una unica clase `vehicle` y una caja orientada por vehiculo.

El modelo se desarrolla en el contexto de la aplicacion de codigo abierto Dealership Risk Mapping, orientada a evaluar la exposicion al granizo de los patios de concesionarios. Su relevancia practica esta en que reduce el error de conteo total (WAPE) del 12,0 % del YOLO11s-OBB sin afinar al 4,9 % sobre 20 sitios de prueba reservados, lo que lo convierte en una base realista para inventariado aproximado de flotas estacionadas a escala regional.

Se distribuye en dos formatos (ONNX de 39 MB y PyTorch de 20 MB) bajo licencia AGPL-3.0, con un umbral de confianza recomendado de 0,55 y una escala de entrada obligatoria de 0,10 m por pixel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-OBB (oriented object detection), afinada desde Ultralytics/YOLO11 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640 x 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`dealer_vehicles.onnx`, 39 MB), PyTorch (`best.pt`, 20 MB) |

## Arquitectura y entrenamiento

La red es un detector de un solo estadio YOLO11 en variante pequena (sufijo `s`) con cabeza de cajas orientadas (OBB). La entrada es una imagen de 640 x 640 pixeles, RGB de 8 bits, a 0,10 m por pixel; la salida es un tensor `output0` de forma 1 x 6 x 8400, donde cada columna contiene `cx, cy, w, h` en pixeles, la puntuacion de la clase `vehicle` y el angulo en radianes. El postprocesado fuera de Ultralytics requiere filtrar por puntuacion >= 0,55 y aplicar NMS rotada (la implementacion de referencia usa ProbIoU con umbral 0,7).

El ajuste fino se realizo sobre 112 concesionarios en Alemania, con un total de 1076 teselas de imagen, y la evaluacion se hizo sobre 60 concesionarios distintos con 8006 vehiculos etiquetados. El umbral de confianza 0,55 se selecciono sobre sitios de validacion, no sobre los de prueba. No se documenta el numero de tokens, la composicion del dataset mas alla de las ortofotos alemanas, ni si hubo tecnicas de alineamiento como RLHF o DPO, algo propio de modelos de lenguaje y no aplicable a un detector de vision. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de objetos orientados (OBB): devuelve una caja rotada por cada vehiculo, adecuada para coches alineados en filas y aparcamientos en angulo.
- Clasificacion de una unica clase `vehicle`, entrenada especificamente para parques de concesionarios.
- Conteo por parcela mediante ventanas deslizantes solapadas de 640 px con nucleo de 448 px y margen de 96 px, evitando dobles conteos.
- Inferencia sobre ortofotos aereas cenitales a 0,10 m por pixel (imageneria estatal alemana).
- Exportacion a ONNX para ejecucion sin Ultralytics (input float32 1 x 3 x 640 x 640, RGB, valores 0 a 1).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inventariado de flotas en concesionarios: procesar ortofotos estatales de una region y contar vehiculos por parcela con un error tipico del 4,9 % (WAPE), suficiente para decisiones de dimensionamiento operativo.
- Evaluacion de exposicion al granizo: es el caso de diseno original del modelo; a partir del conteo de vehiculos se estima la exposicion economica de cada concesionario antes de una tormenta.
- Monitorizacion temporal de stock: comparar conteos entre ortofotos de distintos anos para estimar la evolucion del numero de vehiculos aparcados en una red de concesionarios.
- Planificacion logistica y de ocupacion de suelo: usar las cajas orientadas para inferir densidad de aparcamiento y ocupacion en patios grandes y pequenos.
- Analisis de mercado y geolocalizacion: cruzar los conteos con datos catastrales o de licencias para identificar concesionarios con volumen de stock fuera de lo comun.
- Punto de partida para reentrenamiento: la base YOLO11s-OBB y el pipeline de ventanas sirven como plantilla para adaptar el conteo a otros paises u ortofotos con la misma resolucion.
- Integracion en pipelines de teledeteccion: la exportacion ONNX y el postprocesado documentado permiten incrustar el detector en servicios que no dependan de Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre ortofotos de concesionarios alemanes, conjunto de prueba de 20 sitios reservados:

| Tarea | Metrica | Valor | Notas |
|---|---|---|---|
| Conteo de vehiculos por sitio | WAPE (%) | 4,9 | Intervalo del 95 %: 3,1 % a 7,4 %; antes del afinado: 12,0 % |
| Conteo de vehiculos por sitio | Sesgo de conteo (%) | -3,7 | Intervalo del 95 %: -6,5 % a -1,4 %; antes del afinado: -9,3 % |
| Conteo de vehiculos por sitio | MAE (vehiculos por sitio) | 7,05 | Inferior es mejor |
| Conteo de vehiculos por sitio | Sitios dentro del 10 % del conteo etiquetado | 16 de 20 | No disponible el dato previo al afinado |
| Deteccion en teselas individuales | Precision (%) | 96,1 | Mayor es mejor |
| Deteccion en teselas individuales | Recall (%) | 89,3 | Mayor es mejor |

El autor indica ademas que, en los 20 sitios de prueba mas pequenos, el WAPE sube al 8,1 % y el sesgo al -4,9 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (ONNX de 39 MB y `best.pt` de 20 MB) y la entrada 640 x 640, el consumo es bajo y apto para GPU de consumo.
- GPU recomendadas: no disponible; el modelo es compatible con cualquier GPU capaz de ejecutar Ultralytics u ONNX Runtime en resolucion 640.
- Cabida en GPU de consumo: si, por el reducido tamano de los pesos; no se especifican modelos concretos.
- Opciones de despliegue: Ultralytics (Python) con `YOLO(path, task="obb")` y ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son opciones para modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponible; el flujo recomendado procesa la imagen por ventanas solapadas de 640 px con paso 448 px, lo que implica multiples inferencias por imagen completa.
- Requisito critico: la imagen debe ser de 8 bits y reescalada a 0,10 m por pixel; a otra escala el conteo resulta verosimil pero incorrecto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JanisKre/dealer-vehicles-obb | YOLO11s-OBB afinado | no disponible | Imagen 640 x 640 px a 0,10 m/px | WAPE 4,9 %, precision 96,1 %, recall 89,3 % (20 sitios de prueba) | AGPL-3.0 | Hugging Face |
| Ultralytics/YOLO11s-OBB (sin afinar) | Detector OBB generico | no disponible | Imagen 640 x 640 px | WAPE 12,0 %, sesgo -9,3 % sobre los mismos sitios | AGPL-3.0 | Ultralytics |
| Otros detectores orientados de vehiculos en ortofotos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo subcuenta vehiculos de forma sistematica (sesgo -3,7 % en prueba) y el error no se compensa al promediar muchos sitios; parte del sesgo proviene de que las etiquetas asistidas por modelo comparten los mismos fallos.
- Los sitios pequenos son los mas dificiles: WAPE 8,1 % y sesgo -4,9 % en los 20 sitios de prueba mas pequenos.
- Ambito geografico y de datos restringido a Alemania y a ortofotos estatales de determinados anos y estaciones; las imagenes de satelite y Esri World no estan cubiertas.
- Sensibilidad a la escala: si la imagen no se reescala a 0,10 m por pixel, los conteos parecen plausibles pero son erroneos.
- Vehiculos bajo arboles o en sombra profunda pueden no detectarse; la imagen de ejemplo se eligio por ser despejada y no constituye evidencia de precision.
- Uso previsto solo para estimaciones de cribado; no debe emplearse como base para decisiones de ingenieria, legales o de seguros, ni para seguimiento de personas o vehiculos.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicacion de codigo fuente para servicios en red, lo que puede condicionar el uso comercial cerrado.
- Los resultados de benchmarks estan declarados por el autor y no verificados de forma independiente; las etiquetas de prueba son imperfectas.
- Los conteos pueden diferir ligeramente respecto a los publicados porque el pipeline de la aplicacion fusiona ventanas con NMS de cajas orientadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanisKre/dealer-vehicles-obb
- Aplicacion Dealership Risk Mapping: https://github.com/JanisKre/DealerShipRiskMappingApp
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Imagen de ejemplo: https://huggingface.co/JanisKre/dealer-vehicles-obb/resolve/main/example.jpg
