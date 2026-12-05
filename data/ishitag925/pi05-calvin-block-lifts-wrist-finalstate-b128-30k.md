# ishitag925/pi05-calvin-block-lifts-wrist-finalstate-b128-30k

## Resumen

pi05-calvin-block-lifts-wrist-finalstate-b128-30k es un ajuste fino (fine-tuning) completo de la politica robotica pi0.5 desarrollada por Physical Intelligence, publicado por el usuario ishitag925 en Hugging Face. El modelo parte del checkpoint oficial `lerobot/pi05_base` y se entrena sobre 90 trayectorias de la tarea CALVIN de recoger bloques de una mesa, con el objetivo de aprender una politica visomotora que, dada una instruccion en lenguaje natural y la imagen de la muneca del robot, genere comandos Cartesianos relativos y de pinza.

La relevancia de esta ficha es doble: por un lado, demuestra el flujo de trabajo de ajuste fino con aprendizaje supervisado ponderado por recompensa (reward-weighted SFT) sobre politicas fundacionales de robotica; por otro, expone con detalle un esquema de ponderacion basado en la distancia final del TCP al bloque objetivo. El modelo usa un enfoque de flow matching para generar chunks de 50 acciones, con 32 canales de modelo de los que los 7 primeros codifican las acciones fisicas de CALVIN.

Se trata de un experimento de investigacion con cero descargas y sin resultados de evaluacion publicados. La model card es extremadamente transparente sobre el proceso de entrenamiento y las limitaciones, pero no aporta datos de rendimiento en rollout ni especificaciones de arquitectura mas alla de lo inferible del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de flow matching heredada de pi0.5; detalles del backbone no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observacion: 64 estados por trayectoria; horizonte de accion de 50 posiciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset: "Pick up the red/blue/pink block from the table.") |
| Licencia | no disponible |
| Formato de pesos | no disponible (se mencionan `norm_stats.json` y `latest.json`; el formato de los pesos no se especifica) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `lerobot/pi05_base`, una politica visomotora de Physical Intelligence basada en flow matching que genera chunks de acciones. La model card no detalla la arquitectura interna del backbone (transformer, numero de parametros, mecanismo de atencion), por lo que esos datos quedan como no disponibles. La salida tiene 50 posiciones de accion y 32 canales de modelo, de los cuales los 7 primeros codifican comandos Cartesianos relativos de CALVIN y el comando de pinza.

El entrenamiento es un ajuste fino completo desde el checkpoint base `gs://openpi-assets/checkpoints/pi05_base` sobre el dataset `ishitag925/calvin-block-lifts-90` (revision `45ed4aec11cbb68f3986e61e9ca0d2daa6dca770`). Las escenas A, B y C aportan 10 recogidas rojas, 10 azules y 10 rosas cada una; la escena D se reserva como held out. Cada trayectoria aporta ventanas de accion solapadas con stride uno y horizonte maximo de 50 acciones, y cada ventana se empareja con las tres instrucciones posibles, generando 5.670 ventanas fuente y 17.010 pares ventana-objetivo. Las acciones faltantes al final de las ventanas se enmascaran en atencion y perdida. La recompensa es `R(s,g)=exp(-d_g(s)/0.10)`, donde `d_g(s)` es la distancia euclidea en coordenadas de mundo del TCP al bloque objetivo, medida tras la ultima accion real. Los pesos de entrenamiento son `u=0.05+exp(beta*S)` con beta=3.0 y normalizacion `w=u/Z_g`. El entrenamiento usa batch global 128 (64 por GPU) en dos GPUs, 30.000 actualizaciones, LR coseno de 5e-4 a 5e-5 sin warmup, AdamW con clipping de norma de gradiente 1.0 y sin EMA. Se publican checkpoints cada 1.000 pasos (`step-001000` a `step-030000`).

## Capacidades

- Generacion de comandos motores para un robot manipulador CALVIN: produce chunks de 50 acciones con 7 coordenadas fisicas (Cartesianas relativas y pinza).
- Percepcion visual limitada a la camara de muneca (`left_wrist_0_rgb`); no usa camaras externas ni estado global de la escena.
- Condicionamiento por instruccion en lenguaje natural (tres instrucciones de recogida de bloques en ingles).
- Integracion de pose TCP y comando de pinza como entradas de estado.
- Aprendizaje supervisado ponderado por recompensa basada en distancia final al objetivo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo thinking, vision general, audio ni otras capacidades fuera del dominio robotico CALVIN.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de ajuste fino completo de pi0.5 sobre un dataset pequeno (90 trayectorias) con ponderacion por recompensa, util para estudiar el efecto del reward shaping en politicas visomotoras.
- Reproduccion de experimentos de flow matching en robotica: el esquema de ventanas solapadas con stride uno y enmascaramiento de acciones permite analizar como afecta la correlacion entre ventanas al entrenamiento.
- Benchmark de manipulacion tabletop en CALVIN: el modelo puede emplearse como politica base para comparar variantes de recompensa (por ejemplo, distancia final frente a distancia inicial o cambio de distancia) en la tarea de recogida de bloques.
- Estudio de robustez a cambios de escena: al reservar la escena D como held out, permite evaluar la generalizacion a escenarios no vistos durante el entrenamiento.
- Desarrollo de pipelines de evaluacion en simulacion: los checkpoints intermedios cada 1.000 pasos permiten trazar curvas de aprendizaje y analizar la evolucion de la politica.
- Base para ajustes finos posteriores en tareas de pick-and-place: el checkpoint final puede servir como inicializacion para nuevas tareas de manipulacion con camara de muneca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hace ninguna afirmacion de exito en rollout sin un informe de evaluacion explicito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros ni cuantizaciones).
- GPU recomendadas: no disponible; el entrenamiento se realizo en dos GPUs con 64 ejemplos por GPU, lo que sugiere GPUs de alta capacidad, pero no se indica el modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card menciona `norm_stats.json` y un adaptador de acciones CALVIN, pero no frameworks de serving (vLLM, llama.cpp, Ollama, TGI no son aplicables a una politica robotica de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-calvin-block-lifts-wrist-finalstate-b128-30k | no disponible | no disponible | sin evaluacion publicada | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Otras variantes CALVIN de pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. El unico punto de referencia directo es el modelo base `lerobot/pi05_base`, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- La recompensa favorece terminar cerca del bloque objetivo independientemente del estado inicial; no es una probabilidad calibrada de exito.
- No se recompensa explicitamente la altura del bloque ni un contacto de agarre valido, por lo que la politica puede aprender aproximaciones sin agarre efectivo.
- El relabeling entre objetivos no crea trayectorias independientes nuevas; las ventanas solapadas estan correlacionadas, lo que puede inflar la sensacion de diversidad del dataset.
- No se aporta ningun informe de evaluacion en rollout; cualquier afirmacion de rendimiento carece de respaldo empirico en la informacion disponible.
- La licencia no esta especificada, lo que impide determinar restricciones de uso comercial.
- El modelo solo usa la camara de muneca y no dispone de vision global de la escena, lo que limita la generalizacion a configuraciones distintas.
- Las instrucciones estan en ingles y limitadas a tres objetivos de color; no se documenta soporte multilingue.
- Es un experimento de investigacion con cero descargas y cero likes, sin validacion por parte de la comunidad.
- El entrenamiento se realizo sobre solo 90 trayectorias de tres escenas, con la escena D fuera del entrenamiento; el riesgo de sobreajuste a las escenas A, B y C es alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishitag925/pi05-calvin-block-lifts-wrist-finalstate-b128-30k
- Dataset: https://huggingface.co/datasets/ishitag925/calvin-block-lifts-90
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio openpi (Physical Intelligence): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Benchmark CALVIN: no disponible en la informacion proporcionada
