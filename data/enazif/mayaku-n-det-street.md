# enazif/mayaku-n-det-street

## Resumen

mayaku-n-det-street es un modelo de deteccion de objetos de la familia Mayaku, desarrollado por enazif (Emrah Nazif) y publicado bajo licencia Apache 2.0. Se trata de un detector especializado en escenas de calle y trafico, disenado para identificar personas, vehiculos, micromovilidad, senalizacion vial, matricula y rostros en imagenes de dashcam, camaras fijas y drones. Su propuesta principal es su uso directo sin necesidad de datos ni entrenamiento adicional: el modelo viene listo para inferencia con clases y ajustes de decodificacion embebidos.

La variante `n-det` es la version nano de la familia, con solo 5,2 millones de parametros y salida de cajas (sin mascaras de segmentacion). Esta pensada para CPUs, dispositivos de borde y despliegues con muchos flujos simultaneos por GPU. Forma parte de un conjunto de cuatro modelos de calle: nano y medium, cada uno en variante de deteccion y de segmentacion.

El modelo destaca por su eficiencia y portabilidad: exporta a ONNX, TensorRT, OpenVINO y Core ML, incluyendo cuantizacion int8, y se distribuye con artefactos precompilados para OpenVINO y Core ML. Con 2,11 ms por fotograma de 1920x1080 en una RTX 3060 con int8, esta orientado a inferencia en tiempo real en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de objetos de una etapa; la model card no especifica la arquitectura interna) |
| Parametros totales | 5,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No aplica (modelo de vision); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch), ONNX, TensorRT, OpenVINO IR (fp16 e int8), Core ML (.mlpackage, fp16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo mas alla de describirlo como un detector de objetos con salida de cajas. El autor indica que el grafo exportado consta de cinco operaciones simples, lo que facilita su ejecucion en cualquier runtime y NPU. La variante de segmentacion (`-seg`) comparte las mismas cajas que la de deteccion, con una Mask AP de 35,2.

El conjunto de validacion de calle empleado para medir precision consta de 17.712 imagenes procedentes de Objects365, COCO, Wikimedia Commons, y fuentes de dron y aereas, con 22 clases y metrica COCO AP@[.50:.95]. No se especifican en la informacion disponible el numero de tokens de entrenamiento (no aplica), la composicion exacta del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector). Tampoco se detalla la funcion de perdida ni el esquema de aumento de datos.

La innovacion tecnica destacable es la exportabilidad del grafo a multiples runtimes con cuantizacion int8, con clases y ajustes de decodificacion embebidos en cada artefacto, lo que elimina pasos de postprocesado manual en el despliegue.

## Capacidades

- Deteccion de objetos en escenas de calle y trafico con 22 clases agrupadas en personas, micromovilidad, vehiculos, objetos viales y otros.
- Clases de personas: person, face, helmet.
- Clases de micromovilidad y asistencia: bicycle, e-scooter, motorcycle, wheelchair, stroller.
- Clases de vehiculos: car, truck, bus, emergency vehicle, train, three-wheeler, construction vehicle, trailer.
- Clases de objetos viales: license plate, traffic light, safety sign, stop sign, traffic cone.
- Clase other: animal (perros, gatos, caballos, ganado, ovejas, aves y ciervos en una sola clase).
- Deteccion de rostros y matriculas orientada a desenfoque previo al almacenamiento o comparticion de metraje.
- Inferencia en tiempo real con latencias de milisegundos por fotograma.
- Exportacion a ONNX, TensorRT, OpenVINO y Core ML, con soporte int8.
- Ejecucion en CPU, GPU, NPU y Apple Neural Engine.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues (no aplica).

## Casos de uso

- Videovigilancia de trafico en tiempo real: el modelo procesa fotogramas de 1920x1080 en 2,11 ms en una RTX 3060 con int8, lo que permite analizar decenas de flujos simultaneos por GPU y detectar vehiculos, peatones y senalizacion en directo.
- Analisis de dashcam para flotas: integrado en el pipeline de video de vehiculos, detecta peatones, ciclistas, motos y vehiculos de emergencia para generar alertas de seguridad o resumenes de incidentes.
- Anonimizacion de metraje: las clases face y license plate permiten localizar rostros y matriculas para desenfocarlos antes de almacenar o compartir grabaciones, cumpliendo requisitos de privacidad.
- Monitorizacion de micromovilidad urbana: detecta e-scooters, bicicletas, sillas de ruedas y carritos para estudios de movilidad o gestion de carriles bici.
- Inspeccion con drones: entrenado con fuentes aereas y de dron, permite detectar vehiculos, personas y animales en imagenes aereas para tareas de vigilancia, agricultura o emergencias.
- Control de accesos y seguridad en parkings: detecta vehiculos, matriculas y personas en camaras fijas de baja potencia, ejecutandose en CPU con OpenVINO int8 a 11,6 ms por fotograma en un i9-10900X.
- Despliegue en dispositivos de borde: gracias a su tamano de 5,2 M de parametros y a la exportacion a Core ML, puede ejecutarse en el Apple Neural Engine de un M1 Max a 11,4 ms por fotograma, habilitando analitica de video local sin nube.

## Benchmarks y rendimiento

Resultados de precision sobre el conjunto de validacion de calle (17.712 imagenes, 22 clases, COCO AP@[.50:.95]):

| Modelo | Box AP | AP50 | AP small | AP large | Mask AP |
|---|---:|---:|---:|---:|---:|
| street nano (este modelo) | 43,9 | 60,0 | 23,7 | 62,8 | — |
| street medium | 56,8 | 72,1 | 34,3 | 73,2 | 45,5 |

Latencias end-to-end por fotograma de 1920x1080, batch 1, mediana de 1.000 fotogramas en una RTX 3060 (TensorRT, exportacion propia de Mayaku):

| Modelo | fp16 | int8 |
|---|---:|---:|
| mayaku-n-det-street | 2,61 ms | 2,11 ms |
| mayaku-n-seg-street | 5,54 ms | 5,64 ms |
| mayaku-m-det-street | 6,42 ms | 3,94 ms |
| mayaku-m-seg-street | 10,4 ms | 7,86 ms |

Rendimiento en otras plataformas:

| Plataforma | Precision | Latencia (1920x1080) |
|---|---|---|
| Intel i9-10900X (CPU, OpenVINO) | int8 | 11,6 ms por fotograma (mediana de 60) |
| Apple M1 Max (Core ML, Neural Engine) | fp16 | 11,4 ms por fotograma (mediana de 60) |

En el conjunto de validacion de calle, la Box AP de la version OpenVINO int8 se mantiene dentro de 0,3 puntos de la fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Box AP | Licencia | Formatos |
|---|---|---:|---:|---|---|
| mayaku-n-det-street | 5,2 M | Cajas | 43,9 | Apache 2.0 | .pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-n-seg-street | 5,3 M | Cajas y mascaras | 43,9 (Mask AP 35,2) | Apache 2.0 | .pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-m-det-street | 32,4 M | Cajas | 56,8 | Apache 2.0 | .pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-m-seg-street | 32,7 M | Cajas y mascaras | 56,8 (Mask AP 45,5) | Apache 2.0 | .pth, ONNX, TensorRT, OpenVINO, Core ML |

No se dispone en la informacion proporcionada de comparaciones con detectores de objetos de otros autores (por ejemplo, familias YOLO u otros) sobre el mismo conjunto de validacion.

## Limitaciones y advertencias

- El modelo esta especializado en escenas de calle y trafico; su rendimiento fuera de ese dominio no esta documentado.
- La deteccion de objetos pequenos es limitada: AP small de 23,7 frente a AP large de 62,8, lo que puede afectar a matriculas, senales o peatones lejanos.
- La clase animal agrupa perros, gatos, caballos, ganado, ovejas, aves y ciervos en una sola categoria, sin distincion entre especies.
- Algunas clases son mas amplias o estrechas que en COCO: car incluye furgonetas, SUV y pickups; truck solo vehiculos pesados; train incluye tranvias; safety sign excluye rotulos de calle, direccion y comercios.
- La version nano presenta una precision notablemente inferior a la medium (43,9 frente a 56,8 Box AP); para escenarios que requieran mayor exactitud conviene evaluar la variante medium.
- La exportacion a Core ML entrega las salidas crudas de la red; la decodificacion a cajas debe implementarse en Swift, lo que anade complejidad de integracion.
- No se documentan sesgos demograficos ni geograficos del conjunto de entrenamiento, aunque al provenir de fuentes como Objects365, COCO y Wikimedia Commons puede heredar sesgos de esas colecciones.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; se recomienda validar umbrales de confianza sobre datos propios antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enazif/mayaku-n-det-street
- Repositorio Mayaku en GitHub: https://github.com/emrahnazif/mayaku
- Documentacion de exportacion: https://emrah.fr/mayaku/deployment/export/
- Modelo hermano mayaku-n-seg-street: https://huggingface.co/enazif/mayaku-n-seg-street
- Modelo hermano mayaku-m-det-street: https://huggingface.co/enazif/mayaku-m-det-street
- Modelo hermano mayaku-m-seg-street: https://huggingface.co/enazif/mayaku-m-seg-street
