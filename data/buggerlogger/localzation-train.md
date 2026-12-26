# buggerlogger/localzation-train

## Resumen

`localzation-train` es un repositorio de trabajo publicado en Hugging Face por el usuario buggerlogger (14.622 descargas, 1 like, repo de 7,3 GB, actualizado el 25 de diciembre de 2026) que agrupa dos tareas: clasificacion multi-etiqueta de objetos en fotos reales de calle (nueve decisiones si/no por mosaico, ocho clases de objeto mas la clase "Other") y localizacion de objetos sostenidos en escenas sinteticas de maquina de garra. La libreria declarada es `sam2`, con etiquetas de ONNX, object-detection, instance-segmentation y synthetic-data.

El componente con datos publicados de evaluacion es un sistema clasificador denominado R107, comparado de forma controlada contra cinco variantes de YOLO26 y tres de ConvNeXt. Sobre 3.145 mosaicos compartidos, R107 obtuvo 2.301 aprobados (73,16% STRICT) y lidero las imagenes con multiples etiquetas (117 de 244), pero fue sexto de nueve en tasa global y notablemente mas lento (287,05 ms por mosaico en una RTX 3050 Laptop, frente a 19,44 ms de ConvNeXt Tiny).

Su relevancia actual es de tipo metodologico: documenta de forma transparente el proceso de filtrado de datos de entrenamiento, presupuestos de computo igualados y umbrales calibrados sobre un conjunto de chequeo, algo poco habitual en repositorios experimentales. No obstante, la informacion disponible no aclara los pesos, el numero de parametros, la licencia ni los idiomas del modelo, por lo que no es recomendable como componente de produccion sin verificacion previa del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para el componente R107 (sin descripcion en la model card). El repo se declara bajo la libreria `sam2` y con etiquetas `sam2` y `onnx`; los sistemas comparados son familias ConvNeXt y YOLO26 |
| Parametros totales | no disponible para R107. Datos de la comparativa: ConvNeXt Tiny 27,83 M; YOLO26x 28,37 M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision; no se aplica) |
| Tipos de cuantizacion | no disponible. Las mediciones publicadas son en FP32; el repo incluye etiqueta `onnx` |
| Idiomas soportados | no disponibles (tarea de vision; las etiquetas de clase estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible explicitamente; la libreria declarada (`sam2`) y la etiqueta `onnx` apuntan a un formato ONNX, sin confirmar en la model card |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de R107 (`rl-r107-unassigned-signal`), que se presenta como un sistema con historial de entrenamiento propio y separado del resto. El repositorio sirve, en cambio, como marco comparativo: se entrenaron cinco redes YOLO26 y tres ConvNeXt con dos tasas de aprendizaje y tres semillas bajo dos presupuestos de computo, para un total de 96 entrenamientos, ejecutados en una RTX 5090. Los entrenamientos de diez pasadas vieron las mismas 18.738 imagenes de entrenamiento en el mismo orden por semilla; los entrenamientos limitados por computo compartieron presupuesto aritmetico, de modo que las redes mayores vieron menos imagenes.

El conjunto de evaluacion se depuro eliminando 1.227 mosaicos usados previamente en el entrenamiento de parte de R107 y seis imagenes relacionadas, con una advertencia explicita del autor de que los ejemplos de clase "Other" reflejan un filtro anterior. Los umbrales, tasas y lideres por familia se fijaron sobre 928 mosaicos de chequeo y se reportaron sobre 4.378 mosaicos de diagnostico separados, con los resultados de diez pasadas promediados sobre tres redes. Los ensembles nuevos promedian tres semillas tras diez pasadas de entrenamiento. No se informa de RLHF, DPO ni de datos sinteticos mas alla de la mencion a "synthetic-data" y a escenas de maquina de garra en las etiquetas.

## Capacidades

- Clasificacion multi-etiqueta en imagenes reales de calle: nueve decisiones si/no por mosaico sobre ocho clases de objeto mas "Other".
- Clasificacion de una imagen en varias clases simultaneas (el autor informa de 117 de 244 aciertos en mosaicos multi-etiqueta).
- Umbrales de confianza calibrados sobre un conjunto de chequeo, evaluados mediante las metricas STRICT, Exact y CHALLENGE.
- Localizacion de objetos sostenidos en escenas sinteticas de maquina de garra (mencionada en la model card y en las etiquetas `claw-machine`, `instance-segmentation` y `sam2`, sin resultados cuantitativos publicados).
- Segmentacion de instancias: la etiqueta aparece declarada, pero no se describe su comportamiento ni se aportan metricas.
- Deteccion de objetos como `pipeline_tag` del repositorio.
- Soporte de tool calling, agentes, razonamiento multilingue, vision generativa o modo de pensamiento: no disponible; no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion de infraestructura viaria urbana: el clasificador consume mosaicos de camara y devuelve banderas si/no para bicicletas, puentes, autobuses, pasos de peatones, hidrantes, motocicletas, palmeras y semaforos, lo que permite inventariar mobiliario urbano sin un detector generico.
- Revision de calidad de imagenes de una flota de camaras: la clase "Other" actua como control de escenas que no contienen ninguno de los ocho objetos y el esquema de tres metricas (STRICT/Exact/CHALLENGE) permite descartar mosaicos ambiguos antes de enviarlos a un detector mas caro.
- Filtrado previo en pipelines de anotacion: los mosaicos con 73,16% STRICT pueden usarse como pre-etiquetado con umbral de confianza para reducir el trabajo manual, y los casos "Other" dudosos se derivan a revision humana.
- Investigacion comparativa de familias de arquitectura: el repositorio proporciona 96 entrenamientos con presupuestos igualados, 307 evaluaciones en CSV y 4.378 mosaicos de diagnostico, util como referencia metodologica para estudios de clasificacion multi-etiqueta.
- Localizacion de objetos en entornos sinteticos de maquina de garra: aplicable a juegos de arcade o prototipos de robotica de bajo coste donde los datos de entrenamiento son renderizados y la escena esta controlada.
- Prototipado en DOOH o carteleria digital: deteccion de senales de trafico y pasos de peatones en imagenes de captura para moderar o etiquetar contenido antes de su publicacion.

## Benchmarks y rendimiento

Comparativa en los 3.145 mosaicos compartidos:

| Puesto | Sistema | Aprobados | STRICT | CHALLENGE | Multi-etiqueta | GPU ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | ConvNeXt Small | 2.481 | 78,89% | 96,72% | 101/244 | 37,86 |
| 2 | ConvNeXt Base | 2.451 | 77,93% | 96,79% | 93/244 | 48,93 |
| 3 | ConvNeXt Tiny | 2.437 | 77,49% | 96,79% | 77/244 | 19,44 |
| 4 | YOLO26l | 2.323 | 73,86% | 96,56% | 67/244 | 34,19 |
| 5 | YOLO26x | 2.308 | 73,39% | 96,27% | 69/244 | 51,58 |
| 6 | R107 | 2.301 | 73,16% | 94,75% | 117/244 | 287,05 |
| 7 | YOLO26m | 2.260 | 71,86% | 96,22% | 58/244 | 27,21 |
| 8 | YOLO26s | 2.101 | 66,80% | 95,77% | 48/244 | 21,45 |
| 9 | YOLO26n | 2.023 | 64,32% | 95,73% | 42/244 | 25,92 |

Tiempos medianos por mosaico en RTX 3050 Laptop, batch 1, incluyendo calibracion y decisiones, excluyendo carga, redimensionado y transferencias.

Presupuestos de entrenamiento igualados en RTX 5090 (medias de tres redes, FP32 hasta la sigmoide):

| Presupuesto | Lider de familia | STRICT | Exact | CHALLENGE | GPU ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Diez pasadas | YOLO26l | 74,61% | 83,81% | 96,88% | 3,707 |
| Diez pasadas | ConvNeXt Base | 81,12% | 85,69% | 97,27% | 3,770 |
| Computo igualado | YOLO26s | 70,12% | 82,10% | 96,47% | 1,239 |
| Computo igualado | ConvNeXt Tiny | 74,09% | 83,95% | 96,86% | 1,487 |

A igualdad de tamano, ConvNeXt Tiny (27,83 M) obtiene 78,13% STRICT frente a YOLO26x (28,37 M) con 73,71% tras diez pasadas. ConvNeXt Small registro la mejor media de diez pasadas con 81,18%. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO mAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamanio del repo (7,3 GB) no permite inferir las necesidades de inferencia al no detallarse pesos ni cuantizaciones.
- GPU utilizadas en las mediciones: RTX 3050 Laptop para la latencia del ranking principal y RTX 5090 para los entrenamientos comparativos.
- Cabe en GPU de consumo: desconocido para R107; en la comparativa, ConvNeXt Tiny ejecuta en 19,44 ms y YOLO26n en 25,92 ms por mosaico en una RTX 3050 Laptop a batch 1, encajando sin problemas en hardware de gama de entrada.
- Opciones de despliegue: no disponible. La etiqueta `onnx` sugiere exportacion ONNX y el repo declara la libreria `sam2`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: R107 tarda 287,05 ms por mosaico en RTX 3050 Laptop, unas 15 veces mas que ConvNeXt Tiny (19,44 ms) y unas 1,3 veces mas que ConvNeXt Base (48,93 ms). En FP32 sobre RTX 5090 los modelos comparados se situan entre 1,239 ms y 3,770 ms por imagen. Throughput en imagenes por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (STRICT, 3.145 mosaicos) | Latencia | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | ---: | --- | --- |
| R107 (`localzation-train`) | no disponible | no disponible | 73,16% | 287,05 ms (RTX 3050 Laptop) | no disponible | Hugging Face, 14.622 descargas |
| ConvNeXt Small | no disponible en la card | no aplica | 78,89% | 37,86 ms | no disponible en la card | comparado en el propio repo |
| ConvNeXt Base | no disponible en la card | no aplica | 77,93% | 48,93 ms | no disponible en la card | comparado en el propio repo |
| YOLO26l | no disponible en la card | no aplica | 73,86% | 34,19 ms | no disponible en la card | comparado en el propio repo |

En multi-etiqueta R107 supera a todos los sistemas comparados (117/244 frente a 101/244 de ConvNeXt Small y 93/244 de ConvNeXt Base), lo que sugiere un sesgo hacia la prediccion de multiples clases. Alternativas de arquitectura similares de otros autores: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- Opacidad de R107: sin descripcion de arquitectura, parametros, datos de entrenamiento ni pesos identificados; su reproducibilidad queda comprometida.
- Sesgo en la clase "Other": el propio autor advierte de que los ejemplos sin objeto nombrado reflejan un filtro anterior y recomienda usar tambien los 2.913 mosaicos con objetos nombrados.
- Riesgo de falsos positivos en multi-etiqueta: el buen resultado en imagenes multi-etiqueta puede reflejar una tendencia a activar varias clases; el CHALLENGE de R107 (94,75%) es el segundo peor de los nueve sistemas, indicando decisiones si/no peores a nivel de etiqueta individual.
- Latencia elevada: 287 ms por mosaico en GPU de portatil limita su uso en tiempo real; no hay datos de despliegue optimizado con ONNX o cuantizacion.
- Dominio estrecho: solo ocho clases de objeto y escenas callejeras; las etiquetas de escena sintetica de maquina de garra no tienen metricas publicadas.
- Evaluacion no estandar: no se reportan mAP de COCO ni metricas de segmentacion, por lo que no es comparable con detectores publicados fuera de este repositorio.
- Datos filtrados en la evaluacion: se eliminaron 1.227 mosaicos usados para entrenar parte de R107, pero el proceso de limpieza no se detalla completamente.
- Extraccion incompleta: la model card disponible esta truncada, por lo que puede existir informacion adicional no reflejada en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buggerlogger/localzation-train
- Informe de benchmark completo (real-life-b02): https://huggingface.co/buggerlogger/localzation-train/blob/main/benchmarks/real-life-b02/benchmark.md
- Graficos en PDF: https://huggingface.co/buggerlogger/localzation-train/resolve/main/benchmarks/real-life-b02/figures.pdf
- Panel offline: https://huggingface.co/buggerlogger/localzation-train/resolve/main/benchmarks/real-life-b02/index.html?download=true
- Paquete ZIP completo: https://huggingface.co/buggerlogger/localzation-train/resolve/main/benchmarks/real-life-b02/street-tiles-b02.zip?download=true
- Comparativa anterior: https://huggingface.co/buggerlogger/localzation-train/blob/main/benchmarks/real-life-yolo26.md
- Todas las 307 evaluaciones (CSV): https://huggingface.co/buggerlogger/localzation-train/resolve/main/benchmarks/real-life-b02/all-scores.csv?download=true
- Tabla de tiempos por sistema (CSV): https://huggingface.co/buggerlogger/localzation-train/resolve/main/benchmarks/real-life-b02/system-timing.csv?download=true
