# EdgeFirst/yolov5-det

## Resumen
`yolov5-det` es un paquete de modelos de deteccion de objetos de la familia YOLOv5 distribudo por EdgeFirst dentro de su Model Zoo, orientado a despliegue en hardware de borde (NXP, Hailo, NVIDIA Jetson, NPUs en general). No se trata de un entrenamiento propio: la model card indica que usa los pesos preentrenados oficiales de Ultralytics byte a byte, sin reentrenamiento, y que el valor anadido esta en la validacion y el empaquetado para inferencia en dispositivo (ONNX, TFLite INT8 y otros artefactos compilados).

El repositorio agrupa cinco escalas de la arquitectura YOLOv5 —Nano (1,9 M de parametros), Small (7,2 M), Medium (21,2 M), Large (46,5 M) y XLarge (86,7 M)— entrenadas sobre COCO 2017 con 80 clases. El pipeline declarado es `object-detection` y el tamano total del repositorio es de 2,5 GB, coherente con la inclusion de multiples formatos y variantes por escala.

La relevancia actual es practica: frente a los pesos originales de Ultralytics, este paquete ofrece graficos de entrada fija, metricas reproducidas con `pycocotools` sobre `val2017` y sesiones de validacion enlazadas por plataforma, lo que facilita auditar el impacto de la cuantizacion INT8 antes de llevar el modelo a produccion. La contrapartida es una licencia AGPL-3.0 que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (detector convolutional de una etapa, familia Ultralytics) |
| Parametros totales | 1,9 M (Nano), 7,2 M (Small), 21,2 M (Medium), 46,5 M (Large), 86,7 M (XLarge) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica) |
| Tipos de cuantizacion | FP32 (referencia ONNX), INT8 (TFLite y artefactos compilados para NPU); otros no disponibles |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; etiquetas COCO en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite; artefactos compilados adicionales (por ejemplo HEF para Hailo) mencionados en la model card |
| Carga computacional | 4,5 GFLOPs (Nano), 16,5 (Small), 49,0 (Medium), 109,1 (Large), 205,7 (XLarge) |
| Tarea | Deteccion de objetos, 80 clases COCO |
| Libreria | `edgefirst` |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento
YOLOv5 es un detector de objetos de una sola etapa basado en una red troncal CSP-Darknet con cuello PAN-FPN y cabeceras de prediccion ancladas a multiples escalas. No hay componentes transformer, MoE ni SSM: es una CNN pura optimizada para latencia en hardware heterogeneo, lo que explica su amplia base de despliegue en NPUs de borde.

El detalle relevante de este repositorio es que no contiene entrenamiento nuevo. La model card afirma explicitamente que se emplean los pesos preentrenados oficiales de Ultralytics "byte a byte", sin reentrenamiento, y que sobre COCO 2017 (80 clases) se valida el modelo en hardware real mediante EdgeFirst Profiler, que ejecuta el pipeline y calcula la precision en el propio dispositivo. Cada medicion enlaza una sesion de validacion de EdgeFirst Studio (`v-XXXX`).

El conjunto de datos es COCO 2017: la validacion de referencia se hace sobre `val2017` (5.000 imagenes) con `pycocotools`, con grafo ONNX de entrada fija (letterbox cuadrado, `rect=False`), convencion estandar `AP@[maxDets=100]` y regiones de multitud (crowd) puntuadas como detecciones normales. La model card justifica asi una diferencia de aproximadamente 1 punto porcentual frente a la cifra oficial de Ultralytics (34,3 % para nano): entre 0,6 y 0,7 pp atribuidos a la metodologia y entre 0,5 y 0,9 pp a la decodificacion de despliegue. No se menciona RLHF, DPO ni tecnicas de alineacion, por tratarse de un modelo discriminativo.

## Capacidades
- Deteccion de objetos en imagen con 80 clases del conjunto COCO.
- Multiples escalas de precision/eficiencia: desde Nano (1,9 M de parametros, 4,5 GFLOPs) hasta XLarge (86,7 M, 205,7 GFLOPs).
- Exportacion a ONNX FP32 y TFLite INT8, con artefactos compilados para NPUs de borde.
- Compatibilidad declarada con plataformas NXP, Hailo y NVIDIA Jetson (etiquetas del repositorio).
- Ejecucion con entrada de tamano fijo (letterbox cuadrado), lo que simplifica la compilacion en aceleradores.
- No ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales conversacionales: la tarea del pipeline es exclusivamente `object-detection`.
- No hay capacidad multilingue que documentar; las etiquetas de clase derivan de COCO en ingles.

## Casos de uso
- Inspeccion visual en linea de fabricacion: ejecutando la variante Small o Medium en una NPU de borde se pueden detectar defectos o piezas ausentes en cada ciclo de la cinta; el modelo cabe en memoria de dispositivo y el grafo de entrada fija reduce el coste de compilacion.
- Sistemas de vigilancia y conteo de personas: la variante Nano (4,5 GFLOPs) permite procesar varios flujos de camara por SoC, con la precision de 48,76 % mAP@0.5 como referencia de partida.
- Robotica movil y drones: con 1,9 M de parametros y 4,5 GFLOPs, Nano es adecuada para plataformas con restricciones termicas y de bateria, donde la latencia importa mas que el mAP@0.5-0.95.
- Analisis de trafico y flota: la variante Medium (64,67 % mAP@0.5) permite clasificar vehiculos y peatones desde imagenes capturadas en camaras embarcadas o postes con Jetson.
- Control de inventario y retail: la deteccion de las 80 clases COCO cubre los objetos mas frecuentes en escenas comerciales; la ruta ONNX permite integrarlo en servicios en servidor sin NPU.
- Validacion previa a despliegue en produccion: las sesiones de EdgeFirst Studio enlazadas permiten comprobar la caida de precision al pasar de FP32 a INT8 en el hardware objetivo antes de liberar el binario.
- Prototipado academico y comparativas de cuantizacion: al usar los pesos oficiales de Ultralytics, sirve como linea base reproducible para estudios sobre cuantizacion postentrenamiento en NPUs.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index y model card), evaluados sobre COCO `val2017` con `pycocotools` y grafo ONNX FP32 de entrada fija.

| Escala | Parametros | GFLOPs | mAP@0.5 | mAP@0.5-0.95 | mAP@0.75 | Sesion de validacion |
|---|---|---|---|---|---|---|
| Nano | 1,9 M | 4,5 | 48,76 % | 33,73 % | 36,64 % | v-1921 |
| Small | 7,2 M | 16,5 | 58,64 % | 42,20 % | 45,69 % | v-1923 |
| Medium | 21,2 M | 49,0 | 64,67 % | 48,12 % | 52,75 % | v-1924 |
| Large | 46,5 M | 109,1 | no disponible | no disponible | no disponible | no evaluado |
| XLarge | 86,7 M | 205,7 | no disponible | no disponible | no disponible | no evaluado |

Reconciliacion de la metrica Nano (COCO `val2017`, mAP@0.5:0.95, FP32) ofrecida por la model card:

| Fuente | Nano mAP@0.5:0.95 | Que mide |
|---|---|---|
| EdgeFirst (este zoo) | 33,73 % | Ruta completa de despliegue: ONNX de entrada fija + `pycocotools` |
| Proxy del validador de Ultralytics | 33,71 % | Reimplementacion portable del validador de Ultralytics |
| Ultralytics (oficial) | 34,3 % | Cifra publicada por Ultralytics |

Advertencia: los resultados del model-index figuran con `verified: false`. La model card no publica todavia numeros de las variantes Large y XLarge, que declara no evaluadas. Tampoco se incluian cifras de despliegue INT8 en la informacion disponible.

## Requisitos de hardware
- Nano: 1,9 M de parametros y 4,5 GFLOPs; pensada para microcontroladores con NPU o SBC economicas. En GPU de consumo (por ejemplo RTX 4090) la memoria ocupada es minima y el cuello de botella es la latencia de lanzamiento de kernels, no la computacion.
- Small: 7,2 M de parametros y 16,5 GFLOPs; encaja comodamente en cualquier GPU de consumo y es la opcion tipica para NPUs de gama media en Jetson.
- Medium: 21,2 M de parametros y 49,0 GFLOPs; su uso practico pasa por Jetson, Hailo o aceleradores de borde; sigue cabiendo con holgura en cualquier GPU de consumo.
- Large y XLarge: 46,5 M / 109,1 GFLOPs y 86,7 M / 205,7 GFLOPs; requieren aceleradores de mayor presupuesto computacional o GPU dedicada, y no estan validadas en este zoo.
- La VRAM exacta por cuantizacion no esta publicada en la informacion disponible; por el orden de magnitud de los parametros (hasta ~350 MB en FP32 para XLarge y ~87 MB en INT8), el modelo no presenta problema de memoria en hardware de consumo.
- Opciones de despliegue: runtime `edgefirst`, ONNX Runtime para los grafos FP32, TFLite y artefactos compilados para NPU (NXP, Hailo, Jetson segun las etiquetas). La model card no detalla compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo.
- Latencia y throughput concretos: no disponibles. La model card remite a trazas Perfetto por etapa en las sesiones de EdgeFirst Studio, pero las cifras no aparecen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolov5-det` (Nano/Small/Medium) | 1,9 M / 7,2 M / 21,2 M | no aplica | 33,73 % / 42,20 % / 48,12 % mAP@0.5-0.95 en COCO val2017 (ONNX FP32) | AGPL-3.0 | Hugging Face, EdgeFirst Model Zoo |
| YOLOv5 de Ultralytics | Mismas escalas (pesos identicos) | no aplica | 34,3 % mAP@0.5-0.95 declarado para Nano | AGPL-3.0 | Repositorio de Ultralytics |
| Modelos Compilados/int8 del mismo zoo (TFLite, HEF) | Mismo numero de parametros | no aplica | no disponible en la informacion proporcionada | AGPL-3.0 | Hugging Face |
| Otras familias YOLO (YOLOv8, YOLO26) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa honesta en este caso es contra Ultralytics: son los mismos pesos, y la diferencia de ~1 pp en nano se explica por metodologia de evaluacion y decodificacion, no por calidad del modelo. No se dispone de datos comparativos frente a otras familias de detectores en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia AGPL-3.0: es una licencia copyleft fuerte. Integrarla en productos propietarios o servicios expuestos por red puede obligar a liberar el codigo fuente; conviene revisar la implicacion legal antes de uso comercial.
- No hay reentrenamiento: los sesgos del modelo son exactamente los de los pesos oficiales de YOLOv5 sobre COCO 2017, con las 80 clases cerradas y las limitaciones de dominio consiguiente.
- Diferencia metrica de ~1 pp frente a las cifras oficiales de Ultralytics (33,73 % frente a 34,3 % en nano mAP@0.5-0.95). Quien compare tablas publicadas debe aplicar la misma metodologia o esperar ese desplazamiento.
- Resultados del model-index marcados como `verified: false`; ademas, la model card avisa de que la validacion en dispositivo puede caer mas de 10 puntos porcentuales respecto a la referencia FP32 en las filas marcadas con aviso. Esa perdida por cuantizacion INT8 debe medirse en el hardware objetivo antes de dar el modelo por apto.
- Large y XLarge no estan validadas: no hay numeros de precision para esas escalas.
- El repositorio agrupa pesos de varias escalas y formatos con licencia y obligaciones identicas, pero este tipo de demostracion no aporta inteligencia contextual, razonamiento ni robustez frente a oclusiones severas; la precision de deteccion cae en escenas densas o con objetos pequenos, como es habitual en detectores de una etapa.
- Entrada de tamano fijo: aunque simplifica el despliegue, obliga a reescalar y rellenar las imagenes, lo que penaliza la deteccion de objetos muy pequenos y distorsiona la relacion de aspecto.
- No se documentan sesgos de genero, raza o edad mas alla de los inherentes al etiquetado de COCO, ni se publica informacion sobre comportamiento con iluminacion adversa, dominios no naturales o camaras termicas.
