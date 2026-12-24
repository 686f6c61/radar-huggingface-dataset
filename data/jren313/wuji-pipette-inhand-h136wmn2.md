# jren313/wuji-pipette-inhand-H136WMn2

## Resumen

H136WMn2 es una politica de aprendizaje por refuerzo (RL) entrenada en simulacion para manipular una pipeta dentro del agarre de una mano robotica Wuji de 20 articulaciones montada sobre un brazo Dexmate Vega de 7 articulaciones. El modelo sigue cualquiera de 136 clips de referencia humana reasignados a la mano robotica y organizados en seis categorias de habilidad: deslizar la mano hacia arriba o hacia abajo por la pipeta, rotarla en sentido horario o antihorario sobre su eje longitudinal y transitar entre pinza de punta de dedo y agarre completo, en ambos sentidos.

Lo desarrolla jren313 y esta publicado bajo el pipeline `reinforcement-learning` de Hugging Face. Es relevante no como modelo de despliegue final sino como **profesor** (teacher) en una rutina de destilacion: lee el estado del simulador (la pose de la pipeta dentro de la mano) y los fotogramas futuros del clip de referencia, y sirve para entrenar politicas estudiantes que solo reciben el objetivo final. No se ha ejecutado sobre hardware fisico.

El checkpoint ocupa 13,8 MB (actor y critico con normalizadores de entrada, estado del optimizador, iteracion 1577, formato de guardado de `rsl_rl`); el paquete completo de evaluacion son 160 MB comprimidos y 208 MB descomprimidos, con 238 archivos. El repo completo pesa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico de aprendizaje por refuerzo (guardado de `rsl_rl`, con red de actor, red de critico y normalizadores de entrada); la topologia de capas no se detalla |
| Parametros totales | No disponible (el checkpoint pesa 13,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (politica reactiva sobre estado del simulador y fotogramas futuros del clip) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje); etiquetas de idioma no disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch `.pt` de `rsl_rl` (`model_8004698112.pt`) |

## Arquitectura y entrenamiento

Se trata de una politica de RL para control continuo entrenada en MuJoCo con la libreria `rsl_rl`. El entorno simula un brazo Dexmate Vega de 7 articulaciones con una mano Wuji de 20 articulaciones equipada con almohadillas blandas, manipulando un modelo de pipeta ONiLAB de 90 g. La politica recibe el estado del simulador (pose de la pipeta en la mano) junto con los fotogramas futuros del clip de referencia y emite la accion de las 27 articulaciones. El entrenamiento corresponde a la ejecucion `kin_p01L4ihgH136WMn2_left_g3`, en la iteracion 1577; el JSON de configuracion documenta en su campo `_note` la ejecucion padre y los cambios de cada paso del linaje.

Los datos de referencia provienen del dataset `jren313/wuji-pipette-dual-rgbd-retarget`, con demostraciones humanas reasignadas a la mano robotica. La familia de clips de entrenamiento tiene 340 miembros: los 136 clips de evaluacion mas 204 casos extra de agarre-a-pinza, 162 de ellos arrancando en mitad de la referencia de las tomas 10-15. El entorno carga ademas series de demostracion (`skill4obj_series_50hz.npz`), etiquetas (`skill8f_labels_50hz.npz`) y un codificador de habilidades preentrenado (`skills/runs/sl4_rel_amp_final/model.pt`). Las categorias se refieren a direcciones fisicas concretas: "slide up" significa que la mano avanza hacia el extremo del embolo; horario y antihorario se definen respecto a la pipeta vista desde el extremo del embolo.

## Capacidades

- Seguimiento de 136 clips de referencia en seis categorias: deslizar hacia arriba (19 clips), deslizar hacia abajo (23), rotacion antihoraria (39), rotacion horaria (15), pinza a agarre (20) y agarre a pinza (20).
- Manipulacion dentro del agarre (in-hand manipulation) de un objeto cilindrico con la mano completa de 20 articulaciones y 27 actuadores en total junto al brazo.
- Control coordinado brazo-mano de 27 articulaciones a partir de estado propietario del simulador.
- Robustez a perturbaciones: soporta empujones de 2 a 15 N sobre la muneca y rangos de aleatorizacion de fisica (friccion y torsion mano-pipeta, masa y diametro de la pipeta, ganancias de actuadores, offsets articulares, perdida de friccion de dedos, retardo y lag del brazo).
- Rol de profesor en destilacion: genera senal para estudiantes que solo tienen el objetivo final.
- No dispone de entrada visual; depende de la pose "ground-truth" de la pipeta del simulador.
- No es un modelo de lenguaje: sin generacion de texto, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- **Entrenamiento de estudiantes por destilacion**: usar H136WMn2 como politica profesora que observa la pose de la pipeta y los fotogramas futuros del clip, y entrenar una politica estudiante que solo recibe el objetivo final; el propio model card lo presenta como su proposito principal.
- **Evaluacion de control de mano robotica en simulacion**: ejecutar `run_eval.sh` con 12 o 36 mundos por clip en modalidad nominal y aleatorizada para obtener una linea base reproducible (96,5-97,0 % de exito agregado) antes de comparar cambios de hardware, almohadillas o actuadores.
- **Estudio de robustez al dominio fisico**: las dos condiciones de evaluacion permiten medir la caida de rendimiento en un rango concreto de friccion, masa, diametro, ganancias y retardos, y con empujones de 2-15 N sobre la muneca, lo que sirve para decidir tolerancias antes de una transferencia real.
- **Investigacion en manipulacion de objetos alargados y de baja carga**: la pipeta de 90 g con cambios de agarre entre pinza y agarre completo es un banco de pruebas para redes de reasignacion de demostraciones humanas a manos de muchas articulaciones.
- **Analisis de casos de fallo por clip**: cinco clips quedan por debajo del 75 % en el regimen nominal de 36 mundos y uno falla siempre (`d1217t13_pinch_to_grasp_1`), lo que permite aislar configuraciones de agarre problematicas en lugar de evaluar solo la media.
- **Curriculo de habilidades discretizadas**: los 340 clips de la familia de entrenamiento, con 162 arrancando a mitad de la referencia, sirven para construir tareas de reanudacion parcial en mitad de una secuencia de manipulado.
- **Comprobacion de reproducibilidad de simulacion**: el model card documenta que MuJoCo no es bit-reproducible entre ejecuciones y que las totales oscilan unos 0,5 puntos, dato util para dimensionar el numero de mundos necesario en cualquier evaluacion futura.

## Benchmarks y rendimiento

Tasa de exito en porcentaje sobre los 136 clips, con la politica determinista y sin fuerza de asistencia. Nominal = parametros fisicos propios de la escena. Aleatorizado = rangos de aleatorizacion del config de evaluacion mas empujones de 2-15 N sobre la muneca. Exito = el episodio termina sin caida, con la pipeta a 6 mm y 10 grados del objetivo dentro de la mano (giros sobre el eje longitudinal contados de forma acumulativa) y la muneca a 15 mm y 15 grados de su objetivo. Las columnas de 12 mundos usan semilla 7 (1632 episodios por condicion); las de 36 mundos, semilla 11 (4896 episodios por condicion).

| Categoria | Clips | Nominal, 12 mundos | Aleatorizado, 12 mundos | Nominal, 36 mundos | Aleatorizado, 36 mundos |
|---|---|---|---|---|---|
| Slide up | 19 | 99,1 | 96,5 | 98,7 | 97,1 |
| Slide down | 23 | 96,0 | 96,4 | 95,7 | 96,5 |
| Rotate anticlockwise | 39 | 96,8 | 97,2 | 96,4 | 96,7 |
| Rotate clockwise | 15 | 96,7 | 95,6 | 96,3 | 95,4 |
| Pinch to grasp | 20 | 94,2 | 97,9 | 94,4 | 97,8 |
| Grasp to pinch | 20 | 97,9 | 97,9 | 98,1 | 97,9 |
| **All** | **136** | **96,8** | **97,0** | **96,5** | **96,9** |

Comprobacion de la publicacion: la evaluacion de 12 mundos se repitio dos veces mas en otra maquina, desde el commit publico y con los archivos de este repositorio, dando 97,0 nominal / 96,9 aleatorizado y 96,3 / 97,4. La simulacion no es bit-reproducible entre ejecuciones, por lo que la total se mueve unos 0,5 puntos y las categorias individuales entre 1 y 2 puntos.

Casos de fallo documentados: un clip falla en todos los mundos nominales (`d1217t13_pinch_to_grasp_1`), y cinco clips bajan del 75 % en la evaluacion nominal de 36 mundos: `d1217t08_slide_down_2`, `d1217t09_slide_down_1_p2`, `d1217t07_rotation_anticlockwise_1_c2`, `d1217t07_rotation_anticlockwise_2_c2` y `h136op1_rotation_clockwise_1_c1`. Con aleatorizacion ningun clip baja del 75 %.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle. El checkpoint pesa 13,8 MB, por lo que la inferencia de la politica cabe de forma trivial en cualquier GPU; la carga real la impone el simulador MuJoCo y el numero de mundos evaluados en paralelo (1632 o 4896 episodios por condicion).
- GPU recomendada: CUDA con driver >= 580 para construir el entorno `.venv-rl-head` con `./node_setup.sh`, segun el README del repositorio; el model card no especifica modelo de GPU. El setup requiere `uv`.
- GPU de consumo: no confirmado por el autor; por el tamano del checkpoint no es la politica el cuello de botella, sino la simulacion y el parallazado de episodios.
- Despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI. Se ejecuta desde el repositorio `LidarDexManip/vega-wuji-pipette-rl` (rama `p01-glove-pen-allow`, commit `ad7c168`) con el script `tracker/runs/kin_p01L4ihgH136WMn2_left_g3/eval_kit/run_eval.sh [WORLDS_PER_CLIP] [SEED] [OUTDIR]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Se indican a continuacion las referencias mas cercanas que aparecen en el propio repositorio, sin datos comparativos de rendimiento:

| Referencia | Tipo | Relacion con H136WMn2 |
|---|---|---|
| `jren313/wuji-pipette-dual-rgbd-retarget` | Dataset de demostraciones | Fuente de los 136 clips reasignados que el modelo sigue |
| `skills/runs/sl4_rel_amp_final/model.pt` | Codificador de habilidades | Cargado por el entorno, no es una politica alternativa |
| Politicas estudiantes (mencionadas en la model card) | Politicas de RL destiladas | Objetivo de la destilacion; no publicadas en esta informacion |

## Limitaciones y advertencias

- Solo simulacion: el modelo lee el estado del simulador (pose de la pipeta en la mano) y nunca se ha ejecutado sobre hardware fisico; no hay evidencia de transferencia sim-a-real.
- Depende de informacion privilegiada (pose ground-truth de la pipeta y fotogramas futuros del clip de referencia), por lo que no puede desplegarse tal cual con percepcion sensorial real.
- Reproducibilidad limitada: MuJoCo no es bit-reproducible entre ejecuciones; el propio autor documenta variaciones de ~0,5 puntos en la total y de 1-2 puntos por categoria.
- Casos de fallo conocidos: `d1217t13_pinch_to_grasp_1` falla en el 100 % de los mundos nominales y otros cinco clips quedan por debajo del 75 % en nominal de 36 mundos.
- Alcance estrecho: un unico objeto (pipeta ONiLAB de 90 g), una sola mano (Wuji, 20 articulaciones) y un solo brazo (Dexmate Vega, 7 articulaciones); no hay datos de generalizacion a otros objetos, manos o brazos.
- Licencia no disponible: no se indica licencia del modelo, de los pesos ni del conjunto de datos, por lo que no puede asumirse uso comercial; conviene consultar al autor antes de cualquier explotacion.
- Sin idiomas, sin capacidades de texto ni vision: las etiquetas de idioma no aplican y no existe entrada visual.
- El paquete de evaluacion se descomprime sobre las carpetas del repositorio (todas ignoradas por git) y requiere driver CUDA >= 580; versiones anteriores de driver rompen el setup.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jren313/wuji-pipette-inhand-H136WMn2
- Dataset de demostraciones: https://huggingface.co/datasets/jren313/wuji-pipette-dual-rgbd-retarget
- Repositorio de codigo: https://github.com/LidarDexManip/vega-wuji-pipette-rl (rama `p01-glove-pen-allow`, commit `ad7c168`)
- Bundle de evaluacion: https://huggingface.co/jren313/wuji-pipette-inhand-H136WMn2/resolve/main/H136WMn2_8004698112_bundle.zip
