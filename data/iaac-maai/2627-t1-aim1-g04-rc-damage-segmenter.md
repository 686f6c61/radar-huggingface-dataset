# iaac-maai/2627-t1-aim1-g04-rc-damage-segmenter

## Resumen

El modelo `iaac-maai/2627-t1-aim1-g04-rc-damage-segmenter` es un segmentador de instancias basado en YOLO26n-seg (Ultralytics) con 3,1 millones de parametros, afinado para detectar y delimitar cinco tipos de dano en fotografias de hormigon armado: fisuras (`crack`), desprendimientos (`spalling`), armadura expuesta (`rebar_exposure`), armadura corroida (`rebar_corrosion`) y aplastamiento del hormigon (`crushing`). Lo desarrolla el Grupo 4 (Luis, Fawad, Hetashri, Daria) en el marco del curso AI Methods I del programa MaAI del IAAC (2026/27).

El modelo resuelve un problema de triaje: ordenar grandes volumenes de fotografias de inspeccion de estructuras de hormigon armado (edificios, aparcamientos, puentes) para que un ingeniero revise primero las imagenes con dano mas relevante. No pretende sustituir la inspeccion humana ni emitir juicios de seguridad estructural. Parte de pesos `yolo26n-seg.pt` preentrenados en COCO y se afina sobre el dataset *Reinforced concrete structure segmentation dataset 2119* (Wang, 2026).

Es relevante por su caracter practico y su tamano reducido: cabe en hardware de consumo, se entrena en 90 minutos en una GPU de portatil Apple M4 y alcanza un mask mAP50 de 0,478 en el conjunto de test, muy por encima del modelo base sin afinar (0,00). Su principal debilidad son las clases raras, que ademas son las mas graves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-seg (Ultralytics), segmentacion de instancias |
| Parametros totales | 3,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada RGB redimensionada a 640 px en el lado mayor) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un modelo Ultralytics es compatible con exportacion ONNX/TensorRT/OpenVINO, no confirmado en la ficha) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible explicitamente (libreria `ultralytics`; pesos `.pt` de Ultralytics por convencion, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un YOLO26n-seg de Ultralytics, una red de deteccion y segmentacion de instancias de una sola etapa. La variante "n" (nano) tiene 3,1 M de parametros y produce, por cada objeto detectado, una mascara de pixeles, una caja delimitadora, una clase y una puntuacion de confianza. La entrada es una imagen RGB redimensionada a 640 px en el lado mayor; la salida son las cinco clases de dano definidas en la model card.

El ajuste fino se realizo durante 50 epocas (paciencia 15) con batch 16, tamano de imagen 640, optimizador `auto` de Ultralytics, learning rate inicial 0,01, momentum 0,937, weight decay 0,0005, aumento por defecto de Ultralytics y semilla 42, en una GPU de portatil Apple M4 durante 90 minutos. La mejor epoca fue la 47. Una prueba con tamano de imagen 416 resulto 0,024 mask mAP50 peor en validacion, por lo que se mantuvo 640. El dataset de entrenamiento (Wang, 2026) contiene 2.119 fotos con 3.124 poligonos (crack 1.833, spalling 282, rebar exposure 89, rebar corrosion 832, crushing 88). El split se hizo por grupos de duplicados (hash perceptual + caracteristicas ResNet18), ya que el 77 % de las imagenes son copias volteadas, rotadas o recortadas: train 1.513 / validacion 303 / test 303.

## Capacidades

- Segmentacion de instancias de cinco clases de dano en hormigon armado: `crack`, `spalling`, `rebar_exposure`, `rebar_corrosion`, `crushing`.
- Salida por deteccion: contorno (mascara), caja, clase y confianza.
- Deteccion y delimitacion de fisuras y corrosion con buen rendimiento (AP50 en torno a 0,8 en test).
- Triaje y ordenacion de fotografias de inspeccion por presencia y gravedad aparente de dano.
- Funcionamiento sobre fotografias de proximidad (close-ups) de estructuras, camaras e iluminaciones variadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No mide anchos de fisura ni areas danadas en m² (no hay escala en las imagenes).

## Casos de uso

- Triaje de inspecciones de aparcamientos y edificios: procesar lotes de fotografias y ordenarlas por confianza y clase de dano para que el ingeniero revise primero las mas graves, usando el umbral recomendado de 0,30.
- Mantenimiento de puentes y estructuras de hormigon: prefiltrar imagenes de campanas de inspeccion y marcar candidatas con corrosion de armadura, clase con AP50 de 0,78 en test.
- Investigacion en vision aplicada a estructuras: usar el modelo como linea base reproducible (3,1 M de parametros, entrenamiento de 90 minutos en portatil) para comparar tecnicas de segmentacion de dano.
- Generacion de inventarios preliminares de dano: extraer mascaras y cajas para alimentar bases de datos o GIS de activos, siempre con revision humana.
- Formacion y docencia: ilustrar el flujo completo de un proyecto de segmentacion (dataset, split por duplicados, evaluacion por clase) en cursos de IA aplicada.
- Preetiquetado asistido: usar las predicciones como propuesta inicial que un anotador corrige, acelerando la creacion de nuevos datasets de dano en hormigon.

## Benchmarks y rendimiento

| Conjunto de test (303 imagenes) | mask mAP50 | mask mAP50-95 |
|---|---|---|
| YOLO26n-seg preentrenado sin afinar | 0,00 | 0,00 |
| Este modelo | 0,478 | 0,301 |

Con umbral 0,30: precision 0,75, recall 0,69.

| Clase (poligonos en test) | mask AP50 | mask AP50-95 |
|---|---|---|
| crack (283) | 0,83 | 0,50 |
| spalling (34) | 0,28 | 0,16 |
| rebar_exposure (12) | 0,28 | 0,20 |
| rebar_corrosion (98) | 0,78 | 0,52 |
| crushing (11) | 0,22 | 0,12 |

La model card reporta ademas que, contando cualquier clase, se encuentran 20 de 34 areas de spalling, 9 de 12 de armadura expuesta y 8 de 11 de aplastamiento; y que 62 de 400 contornos marcados no corresponden a dano anotado, 40 de ellos fisuras (juntas, bordes, sombras). No se han publicado comparaciones con otros modelos de segmentacion de dano en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (3,1 M de parametros); no se proporciona cifra concreta en la informacion disponible.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entreno en una GPU de portatil Apple M4 en 90 minutos, lo que indica que la inferencia es viable en hardware de consumo.
- Cabe en GPU de consumo: si, por el reducido numero de parametros y la resolucion de entrada de 640 px.
- Opciones de despliegue: libreria `ultralytics` (Python 3.12, torch 2.15.0, ultralytics 8.4.210); exportaciones a otros runtimes no documentadas en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de segmentacion de dano en hormigon armado en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia interna, el propio modelo supera ampliamente a su base sin afinar (YOLO26n-seg preentrenado en COCO), que obtiene 0,00 de mask mAP50 en el conjunto de test.

| Modelo | Parametros | Contexto/entrada | mask mAP50 (test) | Licencia |
|---|---|---|---|---|
| Este modelo | 3,1 M | imagen 640 px | 0,478 | AGPL-3.0 |
| YOLO26n-seg sin afinar | 3,1 M | imagen 640 px | 0,00 | AGPL-3.0 |
| Otros segmentadores de dano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento debil en clases raras y graves: spalling (AP50 0,28), rebar_exposure (0,28) y crushing (0,22); a menudo se delimitan bien pero se etiquetan con clase incorrecta, frecuentemente como corrosion de armadura.
- Falsos positivos en fisuras: 40 de 62 contornos sin dano anotado corresponden a juntas, bordes y sombras.
- No debe usarse para decisiones de seguridad estructural ni de capacidad portante, ni para declarar un elemento seguro: "sin dano encontrado" no equivale a "sin dano".
- No mide anchos de fisura ni areas danadas en m² (no hay escala en las imagenes).
- Fuera de alcance: otros materiales (fabrica de ladrillo, acero, madera, asfalto), imagenes aereas, termicas o nocturnas, y cualquier decision sobre personas.
- Requiere revision humana de cada fotografia; es una herramienta de triaje, no de sustitucion del ingeniero.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar implicaciones antes de uso comercial en produccion.
- El modelo se entreno con un dataset con fuerte presencia de duplicados; el split por grupos mitiga la fuga, pero el rendimiento en imagenes muy distintas a las de entrenamiento puede degradarse.
- No se documentan sesgos demograficos (no procesa personas), pero si un sesgo hacia las clases frecuentes del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g04-rc-damage-segmenter
- Repositorio de codigo: https://github.com/iaac-maai/Group4-day4-assignment
- Dataset (Wang, 2026): https://doi.org/10.17632/2vkm6k4cfg.1
- Imagenes de ejemplo y resultados: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/09_test_predictions.png
- AP por clase en test: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/08_test_per_class.png
- Curvas de entrenamiento: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/04_training_curves.png
- Resultados por dano en test: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/11_test_outcomes.png
- Ejemplos de entrenamiento frente a puntuacion: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/12_examples_vs_score.png
- Fallos en validacion: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation/resolve/main/06_failures_val.png
