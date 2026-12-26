# felsager/smolvla_joint_pick_cube_rel_acts_longest_warmup

## Resumen

`felsager/smolvla_joint_pick_cube_rel_acts_longest_warmup` es un checkpoint de política vision-lenguaje-acción (VLA) obtenido por ajuste fino supervisado de `lerobot/smolvla_base`, el modelo compacto presentado en el artículo SmolVLA (arXiv:2506.01844). Lo publica el usuario `felsager` en el Hub de Hugging Face y está pensado para controlar un brazo robótico `ur5e_hand_e` equipado con dos cámaras (`top` y `wrist`) más una tercera entrada visual denominada `empty_camera_0`, que completa el conjunto de observaciones exigido por el pipeline.

El modelo resuelve una tarea concreta de manipulación: recoger un cubo de un color especificado en instrucción de lenguaje natural ("pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube."). Se entrenó con el conjunto de datos `felsager/vla_cubes_v4`, compuesto por 1000 episodios y 239.640 fotogramas a 30 FPS, durante 80.000 pasos con lote de 128 y optimizador AdamW.

Su relevancia ahora es doble: por un lado, demuestra el flujo completo de ajuste fino de un VLA de menos de 500 millones de parámetros en LeRobot 0.6.2, desplegable en hardware de consumo; por otro, sirve como referencia reproducible de una política de imitación específica de tarea, con entradas y salidas perfectamente documentadas y código de ejecución listo para usar con `lerobot-rollout`. No obstante, el autor no ha publicado todavía ninguna evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje-accion (VLA) de tipo SmolVLA, adecuado para imitacion en robotica |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones de tarea en ingles en el conjunto de datos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos completos), libreria lerobot |

Datos adicionales del repositorio: modelo base `lerobot/smolvla_base`, pipeline `robotics`, tamano del repositorio 10,6 GB, 10 descargas y 0 likes en el momento de la consulta, creado el 8 de octubre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLA, un modelo vision-lenguaje-acción compacto descrito en el artículo arXiv:2506.01844. La política consume un vector de estado de 10 dimensiones (`observation.state`), dos imagenes RGB de 480x640 (`observation.images.top` y `observation.images.wrist`) y una tercera entrada visual de las mismas dimensiones (`observation.images.empty_camera_0`), y produce un vector de acción de 10 dimensiones (`action`). El checkpoint es un ajuste fino del modelo base `lerobot/smolvla_base`, por lo que hereda la representacion vision-lenguaje preentrenada y solo se especializa en la tarea de recogida de cubos.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el conjunto `felsager/vla_cubes_v4`: 1000 episodios, 239.640 fotogramas a 30 FPS y tareas definidas por instrucciones de lenguaje natural para cuatro colores de cubo (azul, amarillo, verde y rojo). La configuracion documentada es de 80.000 pasos de entrenamiento, lote de 128, optimizador AdamW, tasa de aprendizaje 0,001 y semilla 0. No se documenta en la ficha el número de tokens de entrenamiento, la composición exacta de datos más allá del conjunto citado, ni si se emplearon etapas de RLHF o DPO; en modelos de tipo SmolVLA el flujo habitual es imitación supervisada, pero este dato no está confirmado por el autor. El nombre del repositorio (`joint_pick_cube_rel_acts_longest_warmup`) sugiere una variante de acciones relativas y un esquema de calentamiento prolongado, aunque no hay documentación que detalle esos ajustes.

## Capacidades

- Generacion de acciones de manipulacion robotica condicionadas por instruccion de lenguaje natural, en concreto la recogida de cubos de cuatro colores.
- Fusion multimodal de estado articular (10 dimensiones) con tres flujos de imagen de 480x640.
- Control en bucle cerrado compatible con el pipeline de inferencia de LeRobot (`lerobot-rollout` con `--strategy.type=base`).
- Seguimiento de instrucciones de tarea cortas en ingles (`pick up the blue cube.`, etc.).
- Ejecucion continua con duracion configurable (`--duration`) sobre el robot `ur5e_hand_e`.
- Reentrenamiento y continuacion del ajuste fino mediante `lerobot-train` con checkpoints periodicos.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento de texto, visión generalista, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- **Recogida selectiva de cubos por color en laboratorio**: la política acepta una instruccion de texto y ejecuta la trayectoria con el brazo `ur5e_hand_e`; es adecuada porque fue entrenada exactamente con esas cuatro instrucciones y el mismo robot.
- **Banco de pruebas de imitacion supervisada**: permite reproducir el flujo completo de LeRobot (grabacion de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) con un caso de estudio pequeno y bien delimitado.
- **Punto de partida para nuevos ajustes finos**: al derivar de `lerobot/smolvla_base` con licencia Apache 2.0, se puede reentrenar con datos propios y verificar rapidamente el pipeline antes de escalar a tareas mas complejas.
- **Validacion de configuraciones de entrenamiento**: el nombre del checkpoint indica variantes de acciones relativas y de calentamiento, por lo que sirve como referencia comparativa frente a otras ejecuciones del mismo autor.
- **Integracion didactica en cursos de robotica**: el repositorio incluye comandos listos para ejecutar en un espacio de trabajo con LeRobot instalado, util para demostrar conceptos de VLA sin requerir modelos de miles de millones de parametros.
- **Pruebas de sustituibilidad de camaras**: el modelo espera tres claves de observacion concretas (`top`, `wrist` y `empty_camera_0`), lo que permite diagnosticar errores de configuracion de sensores y calibrar el cableado de camaras en el robot.
- **Prototipado de automatizacion de pick-and-place sencillo**: en entornos controlados con objetos azules, amarillos, verdes o rojos y disposicion similar a la del conjunto de datos, puede usarse como demostrador de la tarea antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del modelo indica explicitamente: «No evaluation results have been provided for this policy yet.», por lo que no existen tasas de exito en robot real, ni metricas de MMLU, HumanEval, GSM8K u otros estandares, ya que este es un modelo de robotica y no un modelo de lenguaje generalista.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la documentacion; con 450.046.176 parametros, la inferencia en precision completa consumiria aproximadamente 900 MB solo en pesos, a los que se suman los tensores de las tres imagenes de 480x640 y las activaciones, por lo que es previsible que quepa en tarjetas de consumo de 8 GB o superiores si se ejecuta en FP16, pero no hay cifras verificadas por el autor.
- **GPU recomendadas**: no disponibles; el articulo de SmolVLA afirma que el modelo puede desplegarse en hardware de consumo, sin lista concreta de GPU.
- **Compatibilidad con GPU de consumo**: no confirmada para este checkpoint; no se enumeran modelos como RTX 4090, RTX 3090 u otros.
- **Opciones de despliegue**: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=felsager/smolvla_joint_pick_cube_rel_acts_longest_warmup`; el entrenamiento se realiza con `lerobot-train --policy.device=cuda`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son los formatos habituales para un VLA servido junto a un robot.
- **Latencia y throughput**: no disponibles; no se publican mediciones de frecuencia de control ni de tiempo por inferencia, aunque los datos estan grabados a 30 FPS, lo que sugiere una >frecuencia objetivo cercana a ese valor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/smolvla_joint_pick_cube_rel_acts_longest_warmup` | 450.046.176 | No disponible | Sin evaluacion publicada | Apache 2.0 | Hugging Face, 10 descargas |
| `lerobot/smolvla_base` | No disponible en la informacion proporcionada | No disponible | Modelo base de SmolVLA; no se citan cifras concretas | Apache 2.0 | Hugging Face |
| Otros VLA comparables (RT-2, OpenVLA, pi0) | No disponible | No disponible | No comparados en la informacion proporcionada | No disponible | No disponible |

La unica comparacion fehaciente es con el modelo base `lerobot/smolvla_base`, del que este checkpoint es un ajuste fino para una tarea y un robot concretos. No hay datos de rendimiento que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sin evaluacion en robot real**: el autor no ha publicado tasas de éxito, numero de ensayos ni condiciones de evaluacion, por lo que no se puede afirmar que la política funcione de forma fiable.
- **Sobreajuste a un entorno concreto**: el entrenamiento se limito a cubos azules, amarillos, verdes y rojos con el robot `ur5e_hand_e`; no hay evidencia de generalizacion a otros objetos, posiciones, iluminaciones o distractores.
- **Dependencia de la configuracion de camaras**: el modelo espera exactamente las claves `top`, `wrist` y `empty_camera_0` con imagenes de 480x640; un nombre o una resolucion distinta provocara fallos en la inferencia.
- **Instrucciones solo en ingles**: las tareas del conjunto de datos estan en ingles; no hay soporte multilingue documentado.
- **Riesgo de alucinacion y de acciones erráticas**: como cualquier política de imitacion, puede generar trayectorias no previstas ante entradas fuera de distribucion; requiere limites de seguridad en el robot.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene revisar las obligaciones de atribucion del conjunto de datos y del articulo SmolVLA.
- **Tamano del repositorio**: 10,6 GB, superior a lo esperable por los parametros solo, probablemente por checkpoints intermedios u otros artefactos; debe preverse espacio en disco antes de descargarlo.
- **Datos tecnicos ausentes**: no se documentan contexto, cuantizaciones soportadas ni idiomas, por lo que cualquier plan de despliegue debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_longest_warmup
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Conjunto de datos: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizacion del conjunto de datos: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
