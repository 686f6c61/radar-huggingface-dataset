# goodfellovv/so101-puzzle-act

## Resumen

`goodfellovv/so101-puzzle-act` es un paquete de politicas de robotica para el brazo manipulador SO-101, publicado por el usuario goodfellovv en Hugging Face bajo la libreria LeRobot. No es un modelo de lenguaje: agrupa dos politicas ACT (Action Chunking Transformer) entrenadas desde cero para tareas de manipulacion (pickup y assembly), un detector YOLO11n-seg de 24 clases y un orquestador que encadena la percepcion con la ejecucion de trayectorias en simulacion MuJoCo.

El objetivo concreto es la tarea "montar la fresa": un rompecabezas de cuatro cubos que debe ensamblarse en una cuadricula. Sobre la semilla 842017 el sistema completo logra 9/10 montajes completos y 39/40 celdas correctas. Las politicas ACT se entrenaron con 60 demostraciones convertidas a 30 Hz, con dos vistas RGB de 640x480 y seis dimensiones de accion (cinco articulaciones del brazo mas la pinza).

Es relevante porque documenta de forma reproducible el flujo completo de un pipeline de imitation learning para un brazo de bajo coste: calibraciones, normalizacion, checkpoints, evaluacion por episodios y metricas de exito con umbrales geometricos explicitos. El repositorio ocupa 6,4 GB e incluye pesos, calibraciones y resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 preentrenado en ImageNet, mas YOLO11n-seg para segmentacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de accion con `chunk_size=32` y `n_action_steps=8`) |
| Tipos de cuantizacion | no disponible (entrenamiento en BF16; no se documentan cuantizaciones de despliegue) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las instrucciones de la demo estan en ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors (politicas ACT), `.pt` (YOLO11n-seg), archivo tar.gz con el proyecto completo |

## Arquitectura y entrenamiento

Cada politica ACT se entreno desde cero en LeRobot 0.4.4 sobre 60 demostraciones convertidas por politica: 20 episodios originales mas 40 demostraciones aumentadas con desplazamientos XY de hasta 8 mm y guinada de hasta 8 grados. La unica inicializacion externa son los pesos de ResNet-18 preentrenados en ImageNet. El entrenamiento se ejecuto 18000 pasos en GPU con BF16, batch 16, `chunk_size=32` y `n_action_steps=8`. Las estadisticas de normalizacion de entradas y acciones se calcularon por separado sobre los 60 episodios de cada carpeta y se guardaron en los procesadores del checkpoint.

Las observaciones son dos imagenes RGB de 640x480 (`observation.images.top` y `observation.images.wrist`) en formato C, H, W con rango [0, 1], mas `observation.state` con la qpos del brazo. La accion son seis comandos a 30 Hz en radianes, en el orden `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll` y `gripper`. La conversion empareja el fotograma y la qpos del paso i con la accion del paso i+1, de modo que cada episodio produce T-1 filas.

El sistema completo anade YOLO11n-seg con 24 clases para localizar los cubos y determinar sus caras visibles, un orquestador que elige la primera celda sin completar y dos politicas ACT (pickup y assembly) con trayectorias de referencia de cinematica inversa para agarre, orientacion y colocacion. La cola de acciones se vacia antes de cada red y, tras cada par de acciones, una camara cenital comprueba la disposicion completa.

## Capacidades

- Manipulacion robotica por imitacion: agarre (pickup), reorientacion y colocacion (assembly) de cubos con el brazo SO-101.
- Percepcion visual con segmentacion de instancias: YOLO11n-seg de 24 clases identifica cubos y caras visibles a partir de imagenes RGB de 640x480.
- Control en bucle cerrado con verificacion intermedia: la camara cenital valida la disposicion tras cada par de acciones.
- Coordinacion multi-politica mediante orquestador que selecciona la siguiente celda objetivo y limpia la cola de acciones entre redes.
- Reproduccion determinista de acciones guardadas sin redes neuronales (`bash run.sh replay`).
- Ejecucion acelerada en GPU NVIDIA con CUDA 12.8 y renderizado EGL (`bash run.sh cuda 10 "montar la fresa"`).
- Evaluacion automatica con umbrales geometricos: cara objetivo arriba con inclinacion hasta 3 grados, error de giro hasta 5 grados, error XY hasta 2 mm en colocacion.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Investigacion en imitation learning de bajo coste: el paquete incluye configuracion de entrenamiento, dataset referenciado por revision y checkpoints por politica, lo que permite reproducir el efecto de pasar de 20 a 60 demostraciones (26/130 frente a 22/130 y 12/130 en los controles).
- Pruebas de ensamblaje en simulacion MuJoCo: el orquestador y las dos ACT permiten validar pipelines de percepcion y control antes de transferir a hardware real, con metricas de exito por episodio en `eval.json`.
- Benchmark de politicas ACT en robos de manipulacion: los umbrales geometricos documentados (3 grados de inclinacion, 5 grados de giro, 2 mm de error XY) sirven como criterio de aceptacion replicable para comparar variantes de entrenamiento.
- Desarrollo de estaciones de ensamblaje con camara cenital y camara de muneca: la arquitectura de doble vista RGB y verificacion central encaja en celdas de trabajo donde se requiere comprobar la colocacion tras cada accion.
- Formacion y demostracion en robotica educativa: el brazo SO-101 y la tarea de cuatro cubos constituyen un banco de pruebas acotado, con guion de ejecucion en un comando y video de referencia.
- Validacion de deteccion segmentada en escenas controladas: el YOLO11n-seg de 24 clases puede reutilizarse como modulo de percepcion para tareas de clasificacion de caras de cubos en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar de modelos de lenguaje. Los datos de evaluacion propios del paquete son los siguientes.

| Metrica | Valor |
|---|---|
| Tarea completa en MuJoCo (semilla 842017) | 9/10 montajes completos, 39/40 celdas |
| Politicas con 60 demostraciones desde cero | 26/130 episodios de exito |
| Politicas con 20 demostraciones desde cero | 22/130 episodios de exito |
| Politicas con 60 demostraciones por fine-tuning | 12/130 episodios de exito |
| Semilla de evaluacion | 341727 |
| Perturbaciones de evaluacion | hasta 8 mm por eje en XY y hasta 8 grados de guinada inicial |
| Horizonte de evaluacion | 1,25 veces la longitud maxima de la demostracion, redondeado al alza |

Resultados por carpeta de habilidad (exitos sobre 10 episodios):

| Carpeta de datos y checkpoint | 20 episodios, desde cero | 60 episodios, fine-tuning | 60 episodios, desde cero |
|---|---:|---:|---:|
| `data/flip/0_to_2` | 3/10 | 2/10 | 3/10 |
| `data/flip/0_to_3` | 5/10 | 2/10 | 7/10 |
| `data/flip/0_to_4` | 4/10 | 1/10 | 6/10 |
| `data/flip/0_to_5` | 6/10 | 1/10 | 0/10 |
| `data/flip/2_to_1` | 1/10 | 0/10 | 1/10 |
| `data/flip/3_to_1` | 0/10 | 0/10 | 0/10 |
| `data/flip/4_to_1` | 0/10 | 0/10 | 0/10 |
| `data/flip/5_to_1` | 0/10 | 2/10 | 1/10 |
| `data/yaw` | 1/10 | 0/10 | 2/1 |

La model card indica que los horizontes de los dos entrenamientos con 60 demostraciones coinciden y que, en 7 habilidades, el horizonte es entre 1 y 11 pasos mas largo que con 20 demostraciones. Todos los horizontes figuran en `eval.json`.

## Requisitos de hardware

- GPU NVIDIA con CUDA 12.8 y EGL para el modo de ejecucion con redes: es el requisito documentado explicitamente para `bash run.sh cuda 10 "montar la fresa"`.
- Entrenamiento: 18000 pasos con BF16, batch 16, sobre un modelo ACT con backbone ResNet-18; no se especifica el modelo de GPU empleado. VRAM estimada no disponible.
- Inferencia: no se publican cifras de VRAM; el tamano se reparte entre dos ACT con ResNet-18, un YOLO11n-seg y el renderizado MuJoCo. No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: `bash run.sh cuda` para ejecucion con redes y `bash run.sh replay` para reproducir acciones guardadas sin redes. No se documenta exportacion a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La frecuencia de control de las demostraciones es de 30 Hz.
- Almacenamiento: el repositorio ocupa 6,4 GB, ademas de lo necesario para MuJoCo y el entorno Python 3.12 en Ubuntu.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Contexto / horizonte | Contexto de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `goodfellovv/so101-puzzle-act` | ACT + YOLO11n-seg para SO-101 | 60 demostraciones por politica, 18000 pasos, BF16 | `chunk_size=32`, `n_action_steps=8` | 26/130 episodios (60 demos, desde cero) | no disponible | Hugging Face, 6,4 GB, 0 descargas |
| Referencia interna: ACT con 20 demostraciones | ACT | 20 demostraciones | no disponible | 22/130 episodios | no disponible | mismo repositorio (evaluaciones historicas) |
| Referencia interna: ACT con fine-tuning | ACT | 20 demos + fine-tuning | no disponible | 12/130 episodios | no disponible | mismo repositorio (evaluaciones historicas) |

No se dispone de datos de otros modelos publicos de ACT para SO-101 en la informacion proporcionada, por lo que la comparativa se limita a las variantes internas evaluadas por el autor.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, redistribucion ni atribucion. Debe consultarse al autor antes de cualquier uso en produccion.
- Los datos de entrenamiento originales no se incluyen en el archivo tar.gz; solo se enlaza el dataset `goodfellovv/so101-puzzle-data` en una revision concreta, lo que condiciona la reproducibilidad.
- Los resultados son exclusivamente de simulacion MuJoCo. No hay evidencia de transferencia a un brazo SO-101 fisico ni de robustez ante cambios de iluminacion, oclusiones o variaciones de camara.
- El rendimiento agregado es bajo: 26/130 episodios de exito en la mejor configuracion. Varias habilidades tienen 0/10 tanto con 20 como con 60 demostraciones (`data/flip/3_to_1`, `data/flip/4_to_1`).
- El fine-tuning sobre las politicas de 20 demostraciones empeora el resultado (12/130 frente a 22/130 y 26/130), por lo que no es una via recomendable de mejora.
- Las evaluaciones exigen tolerancias estrechas (3 grados de inclinacion, 5 grados de giro, 2 mm de error XY), lo que hace las metricas sensibles a la calibracion de camaras y a la precision del simulador.
- El modelo no procesa lenguaje: las instrucciones tipo "montar la fresa" se resuelven con el orquestador y el guion, no con comprension textual.
- Sesgos y tasas de alucinacion no aplican como en modelos de lenguaje, pero si existe riesgo de errores de percepcion del segmentador YOLO11n-seg con cubos parcialmente ocluidos o con caras confundibles.
- No se publican cifras de latencia, throughput ni VRAM; planificar el despliegue requiere medirlas en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodfellovv/so101-puzzle-act
- Dataset: https://huggingface.co/datasets/goodfellovv/so101-puzzle-data/tree/702331eed9502ffe8dfe7225d8e0e77eb5e21ad4
- Proyecto completo (tar.gz): https://huggingface.co/goodfellovv/so101-puzzle-act/resolve/main/fruit-842017/so101-puzzle-full.tar.gz?download=true
- SHA-256 del proyecto: https://huggingface.co/goodfellovv/so101-puzzle-act/resolve/main/fruit-842017/so101-puzzle-full.tar.gz.sha256
- Codigo fuente: https://github.com/goodfellovv/so101-puzzle/tree/5d84512317caff6359d0cc6314fea014fa41244a
- Guia de ejecucion: https://github.com/goodfellovv/so101-puzzle/tree/5d84512317caff6359d0cc6314fea014fa41244a/START.md
- Configuracion de entrenamiento: https://github.com/goodfellovv/so101-puzzle/blob/27f47f10644576e56531e81ecea9db425670e76e/configs/act.json
- Video de la tarea: https://huggingface.co/goodfellovv/so101-puzzle-act/resolve/main/fruit-842017/outputs/fruit/842017/00.mp4?download=true
- Informe de la tarea completa: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/main/fruit-842017/outputs/fruit/REPORT.md
- Pesos YOLO11n-seg: https://huggingface.co/goodfellovv/so101-puzzle-act/resolve/main/fruit-842017/outputs/fruit/segment/weights/best.pt
- Checkpoint ACT de agarre: https://huggingface.co/goodfellovv/so101-puzzle-act/tree/main/fruit-842017/outputs/assembly/checkpoints/pickup
- Checkpoint ACT de colocacion: https://huggingface.co/goodfellovv/so101-puzzle-act/tree/main/fruit-842017/outputs/assembly/bottom-54181353/checkpoints/assembly
- Resultados de evaluacion: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/main/eval.json
- Evaluacion 22/130: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/d03e07089c9b723c6c8c6c2d8b8c0ba4a85e2045/eval.json
- Evaluacion 12/130: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/10e5d704b27c144cb4a2540bb75b4a21312914b0/eval.json
- Carpeta de ejecucion: https://huggingface.co/goodfellovv/so101-puzzle-act/tree/main/fruit-842017/
