# bx6d/r2s2r-smolvla-blue-cube-to-bowl-stage1

## Resumen

SmolVLA fine-tuned on xArm6 blue cube to bowl (stage 1) es un modelo de politica visuomotora para robotica, publicado por el usuario bx6d en Hugging Face. Se trata de un ajuste fino del modelo base `lerobot/smolvla_base` mediante la receta estandar de SmolVLA de la libreria LeRobot, entrenado sobre 400 episodios del dataset sintetico `bx6d/r2s2r-blue-cube-to-bowl-stage1`. La tarea concreta es recoger un cubo azul y depositarlo en un cuenco, ejecutada sobre un brazo robotico xArm6 de seis ejes mas pinza.

El modelo resuelve el problema de generar trayectorias de accion continuas a partir de observaciones visuales (camara de mesa y camara de muneca) y del estado articular del robot. Cada llamada produce 20 objetivos absolutos de articulacion y pinza a 20 Hz, lo que equivale a un chunk de un segundo de duracion. Es relevante como referencia reproducible para comparar familias de politicas (SmolVLA frente a pi0.5) bajo condiciones de evaluacion identicas, y por incluir una ablacion sistematica sobre representacion de acciones y cabeza de prediccion.

Todo el entrenamiento y la evaluacion son exclusivamente en simulacion: demostraciones ejecutadas con actuadores MuJoCo y renderizadas con Blender EEVEE. No se han validado extrinsicos de camara reales ni la dinamica del robot fisico, por lo que su transferencia a hardware real es una incognita abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con cabeza de flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de accion de 20 pasos, 20 Hz, 1 s) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural documentada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (layout `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se ajusta con la receta estandar de SmolVLA de LeRobot. La politica consume dos imagenes (camara de mesa y camara de muneca) junto con el estado articular, y emite un chunk de 20 acciones a 20 Hz. La cabeza de accion por defecto es de flow matching; el repositorio incluye ademas variantes con cabeza MSE determinista (misma red entrenada con ruido cero en el paso de integracion 1, equivalente a regresion). La configuracion de politica fija `chunk_size` 20 y `n_action_steps` 20.

El entrenamiento usa los 400 episodios de entrenamiento del dataset sintetico, con demostraciones ejecutadas por actuadores MuJoCo y renderizado Blender EEVEE. El checkpoint final corresponde a 20.000 pasos. Se incluyen checkpoints intermedios a 5.000, 10.000 y 15.000 pasos, y dos variantes de ablacion a 10.000 pasos (relative + flow matching y relative + MSE). No se documentan en la informacion disponible el numero total de tokens, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de imitation learning sobre demostraciones, el paradigma es aprendizaje por imitacion supervisado.

La innovacion tecnica mas destacable del repositorio es la ablacion 2x2 sobre representacion de acciones (objetivos absolutos frente a relativos respecto a las articulaciones observadas, con pinza siempre absoluta) y cabeza de prediccion (flow matching frente a MSE). Las estadisticas de normalizacion para objetivos relativos se calcularon con `compute_relative_action_stats` de LeRobot sobre todos los chunks completos.

## Capacidades

- Generacion de trayectorias de accion continuas para un brazo xArm6 con pinza: 20 objetivos por llamada (6 articulaciones en radianes y pinza en rango 0-255) a 20 Hz.
- Percepcion visual multimodal: procesa simultaneamente imagen de camara de mesa e imagen de camara de muneca junto con el estado articular.
- Ejecucion de la tarea de pick-and-place "coger el cubo azul y dejarlo en el cuenco" en simulacion.
- Control en bucle cerrado: la politica se reevalua cada chunk con las observaciones actualizadas.
- Variantes de representacion de accion: objetivos absolutos o relativos, con cabeza de flow matching o MSE.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento explicito. Es un modelo de robotica, no un LLM conversacional.

## Casos de uso

- Investigacion en imitation learning para robotica: servir como referencia reproducible de SmolVLA frente a pi0.5 bajo suites de evaluacion congeladas y la misma semilla de ruido por trial, permitiendo comparaciones estadisticamente validas con intervalos de Wilson y test de McNemar.
- Benchmark de representaciones de accion: la ablacion incluida (absoluta frente a relativa, flow matching frente a MSE) permite estudiar como la eleccion de espacio de accion afecta al exito en bucle cerrado sin reentrenar desde cero.
- Prototipado de politicas pick-and-place en simulacion: el modelo resuelve la tarea cubo-cuenco con 80% de exito in-distribution y 70% OOD a 20k pasos, suficiente para generar rollouts y analizar modos de fallo antes de invertir en hardware.
- Generacion de datos sinteticos y aumento de datasets: los rollouts del modelo y las suites de evaluacion pueden usarse para estudiar distribuciones de fallo (timeouts de 90 s, tasa de agarre del 100% pero fallos en elevacion y colocacion).
- Educacion y divulgacion en VLA: el wrapper `inference_example.py` y los videos de rollout en `evaluation/` facilitan demostrar el ciclo completo observacion-politica-accion con LeRobot 0.6.1.
- Analisis de brecha simulacion-realidad: al estar entrenado solo en MuJoCo con render Blender EEVEE, sirve como caso de estudio controlado de que falla al transferir (extrinsicos de camara y dinamica real no validados).
- Comparativa de eficiencia de recetas: comparar el coste de ajuste fino de SmolVLA (20k pasos para 80%/70%) frente al full fine-tune de pi0.5 (10k pasos para 98%/88%) en las mismas condiciones.

## Benchmarks y rendimiento

Resultados de bucle cerrado sobre suites congeladas, con intervalos de confianza Wilson al 95%. Cada checkpoint ejecuto los mismos trials con el mismo ruido de politica por trial.

| Checkpoint | In-distribution (50) | OOD posiciones (50) | OOD cubo solo / cuenco solo / ambos |
|---|---|---|---|
| step 5.000 | 26/50 = 52% (39-65) | 17/50 = 34% (22-48) | 1/20 · 13/20 · 3/10 |
| step 10.000 | 40/50 = 80% (67-89) | 31/50 = 62% (48-74) | 11/20 · 15/20 · 5/10 |
| step 15.000 | 38/50 = 76% (63-86) | 30/50 = 60% (46-72) | 13/20 · 10/20 · 7/10 |
| step 20.000 (final) | 40/50 = 80% (67-89) | 35/50 = 70% (56-81) | 13/20 · 14/20 · 8/10 |

A 20k pasos la politica agarra el cubo en todos los trials (100% de tasa de agarre en ambas suites). Las perdidas se concentran en elevacion y colocacion: 86%/80% de elevacion y 80%/70% de colocacion (in-distribution / OOD). Todos los fallos son timeouts de 90 s y no hubo abortos de seguridad. El exito in-distribution se estanca tras 10k pasos mientras el OOD sigue subiendo.

Comparacion con pi0.5 en los mismos trials: el full fine-tune de pi0.5 alcanzo 49/50 in-distribution y 44/50 OOD a 10k pasos, con ventaja significativa en los trials emparejados (McNemar p = 0.012 in-distribution y p = 0.035 OOD). La precision en bucle abierto no explica la diferencia: sobre 76 frames de validacion reservados, los chunks de un segundo de SmolVLA 20k quedan a 0.0096 rad de los objetivos del experto (mediana 0.0062), practicamente igual que pi0.5. La brecha aparece solo en bucle cerrado.

Ablacion 2x2 a 10.000 pasos:

| Variante | In-distribution (50) | OOD posiciones (50) |
|---|---|---|
| relative + flow matching | 47/50 = 94% (84-98) | 45/50 = 90% (79-96) |
| relative + MSE | 42/50 = 84% (71-92) | 36/50 = 72% (58-83) |
| absolute + flow matching | 38/50 = 76% (63-86) | 32/50 = 64% (50-76) |
| absolute + MSE | 22/50 = 44% (31-58) | 22/50 = 44% (31-58) |

Los objetivos relativos mejoran con ambas cabezas (McNemar emparejado p <= 0.007) y el flow matching ayuda en dos de cuatro contrastes. La variante relative + flow matching es la mejor SmolVLA del repositorio y estadisticamente indistinguible del full fine-tune de pi0.5 en los mismos trials (49/50 y 44/50; p = 0.63 y 1.0), y supera al modelo absoluto de 20k de este repositorio (p = 0.016 y 0.013).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 5,4 GB e incluye varios checkpoints y variantes; el peso de un unico checkpoint es una fraccion de ese total.
- GPU recomendadas: no disponible. El ejemplo de inferencia se ha probado con `device="cuda"` bajo torch 2.11 y CUDA 13.0, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repositorio (5,4 GB con todos los checkpoints) sugiere que un unico checkpoint podria caber en GPUs de consumo con VRAM suficiente, pero no hay dato verificado.
- Opciones de despliegue: LeRobot 0.6.1 (`pip install 'lerobot[smolvla]==0.6.1'`), Python 3.12, torch 2.11 (CUDA 13.0), transformers 5.5. El wrapper `inference_example.py` actua como capa fina sobre la API de LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robotica de este tipo).
- Latencia y throughput: no disponible. La politica emite chunks de 20 acciones a 20 Hz (50 ms por paso), pero no se documenta el tiempo de inferencia por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Exito in-distribution | Exito OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (SmolVLA 20k, absoluto + flow matching) | no disponible | chunk de 20 acciones a 20 Hz | 40/50 = 80% | 35/50 = 70% | no disponible | Hugging Face (bx6d) |
| SmolVLA relative + flow matching (10k, misma receta) | no disponible | chunk de 20 acciones a 20 Hz | 47/50 = 94% | 45/50 = 90% | no disponible | Incluido en este repositorio |
| pi0.5 full fine-tune (`bx6d/r2s2r-pi05-blue-cube-to-bowl-stage1`) | no disponible | mismo formato de accion y evaluacion | 49/50 = 98% | 44/50 = 88% | no disponible | Hugging Face (bx6d) |
| `lerobot/smolvla_base` (modelo base sin ajustar) | no disponible | no disponible | no evaluado en estas suites | no evaluado en estas suites | no disponible | Hugging Face (lerobot) |

La comparacion es directa porque el dataset, el formato de accion (20 objetivos absolutos a 20 Hz) y la evaluacion en bucle cerrado son identicos entre SmolVLA y pi0.5. No se dispone de datos de parametros para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente en simulacion (MuJoCo con render Blender EEVEE). Los extrinsicos de camara fisicos y la dinamica del robot real no estan validados; la transferencia a hardware es incierta.
- Tarea unica y estrecha: solo "coger el cubo azul y dejarlo en el cuenco". No generaliza a otras tareas sin reentrenamiento.
- Todos los fallos observados son timeouts de 90 s, con perdidas concentradas en elevacion y colocacion pese a un 100% de tasa de agarre.
- Brecha en bucle cerrado frente a pi0.5: aunque la precision en bucle abierto es equivalente (0.0096 rad de error medio), el exito cerrado es significativamente menor (p = 0.012 in-distribution, p = 0.035 OOD).
- El exito in-distribution se estanca a partir de 10k pasos; mas entrenamiento no mejora esa metrica y solo ayuda al OOD.
- Licencia no disponible: no se puede confirmar el uso comercial. Verificar antes de cualquier despliegue productivo.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion en el sentido de LLM; el riesgo relevante es de fallo fisico (colisiones, agarres fallidos) si se traslada a un robot real sin validacion.
- Los estados del optimizador no estan incluidos, lo que impide reanudar el entrenamiento exactamente desde los checkpoints.
- El repositorio incluye varios checkpoints y variantes (5,4 GB en total); conviene descargar solo el patron necesario (`allow_patterns`) para no cargar todo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bx6d/r2s2r-smolvla-blue-cube-to-bowl-stage1
- Dataset de entrenamiento: https://huggingface.co/datasets/bx6d/r2s2r-blue-cube-to-bowl-stage1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo comparable pi0.5: https://huggingface.co/bx6d/r2s2r-pi05-blue-cube-to-bowl-stage1
- Libreria LeRobot: https://github.com/huggingface/lerobot
