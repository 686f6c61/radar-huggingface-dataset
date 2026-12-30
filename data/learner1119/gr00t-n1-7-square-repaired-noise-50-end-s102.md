# learner1119/gr00t-n1.7-square-repaired-noise-50-end-s102

## Resumen

`gr00t-n1.7-square-repaired-noise-50-end-s102` es un fine-tuning de NVIDIA GR00T N1.7 3B, un modelo de accion para robots (vision-language-action, VLA) destinado a control de manipuladores a partir de observaciones visuales y estado proprioceptivo. Lo publica el usuario `learner1119` y ajusta el modelo base sobre la tarea Square del banco robomimic, en modalidad de simulacion y brazo unico.

El ajuste emplea las primeras 50 demostraciones scripted de una recoleccion "repaired" con ruido anadido en las acciones, usando todos los pasos de cada demostracion como entrada y repitiendo la ultima accion mas alla del final (el cargador publico omite los ultimos 15 pasos). La configuracion declara dos camaras (outside y wrist), pose de mano y apertura de dedos como estado, etiqueta de embodiment LIBERO_PANDA y acciones de 16 dimensiones a 20 Hz.

Su relevancia es acotada: es un experimento de investigacion (0 descargas, 0 likes) que sirve como referencia de como se realiza un fine-tuning de GR00T N1.7 en una tarea de manipulacion concreta y que diferencias introduce la manipulacion del dataset (incluir todos los pasos, rellenar el final con la ultima accion, ruido en acciones) respecto al cargador estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) derivada de NVIDIA GR00T N1.7 3B (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 3B en el modelo base (nvidia/GR00T-N1.7-3B); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors de 12,6 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7 3B, un modelo vision-language-action que combina un backbone de lenguaje y vision con un modulo de accion que predice comandos motores a partir de imagenes y estado. La model card no detalla la arquitectura, el dataset de preentrenamiento del modelo base ni el uso de RLHF/DPO, por lo que esos datos figuran como no disponibles.

El fine-tuning se realiza sobre la tarea Square de robomimic (brazo unico, simulacion) con las primeras 50 demostraciones scripted de la recoleccion "repaired" y ruido anadido en las acciones. A diferencia del cargador publico, que descarta los ultimos 15 pasos, este ajuste usa todos los pasos como entrada y repite la ultima accion para los pasos posteriores al final. La configuracion usada: dos camaras (outside y wrist), pose de mano y apertura de dedos como estado, etiqueta de embodiment LIBERO_PANDA, horizonte de 16 acciones a 20 Hz, batch 64, learning rate 1e-4 y semilla identificada en el nombre del repositorio (s102).

## Capacidades

- Prediccion de acciones de manipulacion de 16 dimensiones a 20 Hz a partir de observaciones de dos camaras y estado de la mano.
- Control de un manipulador tipo Panda en la tarea Square de robomimic (brazo unico, simulacion).
- Entrada visual multi-camara (outside y wrist) mas estado proprioceptivo (pose de mano, apertura de dedos).
- Etiquetado por embodiment (LIBERO_PANDA), lo que permite condicionar la prediccion al tipo de robot.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues; el uso es especificamente de control robotico.

## Casos de uso

- Evaluacion de fine-tuning en robomimic Square: relevar el efecto de incluir todos los pasos de las demostraciones (frente a omitir los ultimos 15) y del ruido en acciones sobre la tasa de exito en la tarea Square en simulacion.
- Estudio de robustez al ruido en acciones: comparar este checkpoint con el modelo base o con ajustes sin ruido para cuantificar la sensibilidad del VLA.
- Linea base para experimentos de recoleccion "repaired": reproducir con el script de entrenamiento (batch 64, lr 1e-4, semilla s102) y medir transferencia a nuevos datasets.
- Integracion en un simulador de manipulacion: ejecutar el modelo como politica en un entorno robomimic/LIBERO compatible con la etiqueta LIBERO_PANDA.
- Pruebas de pipeline de datos de entrenamiento: validar como afectan distintas politicas de relleno de acciones finales a la convergencia.
- Investigacion academica sobre politicas VLA en tareas de precision: usar el checkpoint como referencia reproducible dado que se documentan hiperparametros y composicion exacta del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo ocupa 12,6 GB en safetensors, lo que sugiere pesos en precision de al menos 16 bits (3B parametros) y, por tanto, tipicamente >6 GB de VRAM para inferencia en 16 bits, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no verificada en la documentacion.
- Opciones de despliegue: no disponibles; el modelo es un checkpoint VLA de GR00T N1.7, por lo que se infiere ejecucion mediante el framework de GR00T, sin confirmar en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-square-repaired-noise-50-end-s102 | 3B (base) | 2 camaras + estado; 16 acciones a 20 Hz | no disponible | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B | 3B | no disponible en esta ficha | no disponible | modelo base citado en la model card |
| Otros fine-tunings de GR00T sobre robomimic / LIBERO | no disponible | no disponible | no disponible | no disponible |

No hay disponibles datos de rendimiento que permitan una comparativa cuantitativa; la unica comparacion identificable es frente al modelo base nvidia/GR00T-N1.7-3B, cuyo comportamiento en Square no se reporta.

## Limitaciones y advertencias

- Checkpoint experimental con 0 descargas y 0 likes; no hay validacion publica de rendimiento ni tasa de exito en Square.
- Orientado exclusivamente a simulacion y brazo unico; los resultados no son directamente extrapolables a robot real.
- Entrenado con solo 50 demostraciones y con ruido en acciones; el rendimiento esperado en distribuciones fuera de ese dataset es desconocido.
- La etiqueta de embodiment (LIBERO_PANDA) restringe el uso a entornos compatibles con ese formato.
- Licencia no disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base nvidia/GR00T-N1.7-3B y del propio repositorio.
- Propaga los sesgos y limitaciones del modelo base y de la recoleccion "repaired" del dataset robomimic, no documentados en la model card.
- Repositorio recien creado (2026-12-29); la documentacion del procedimiento de entrenamiento es minima y no incluye datos de validacion ni curvas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired-noise-50-end-s102
- Modelo base citado: nvidia/GR00T-N1.7-3B (enlace no proporcionado en la informacion disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
