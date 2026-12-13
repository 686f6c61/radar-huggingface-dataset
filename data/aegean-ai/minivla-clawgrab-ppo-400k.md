# aegean-ai/minivla-clawgrab-ppo-400k

## Resumen

MiniVLA-clawgrab-ppo-400k es un modelo de vision-lenguaje-accion (VLA) de muy pequeno tamano (915.853 parametros segun los pesos en safetensors) publicado por aegean-ai. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de una politica previa de clonacion de comportamiento (behavioral cloning), entrenada durante 400.000 pasos de entorno contra una recompensa dispersa de entrega ("sparse delivery reward"). Forma parte de un curriculo docente sobre VLA y GRPO/PPO alojado en el sitio del autor.

El modelo no es un LLM de proposito general ni un asistente conversacional: es una politica de control para una tarea concreta de manipulacion robotica ("clawgrab", presumiblemente agarre con pinza) en un entorno simulado. Su relevancia es fundamentalmente pedagogica y de investigacion: demuestra el ciclo completo de entrenamiento por refuerzo sobre una politica VLA minima, con hiperparametros documentados (clip 0,2, gamma 0,99, lambda 0,95, lr 1e-5, 128 entornos paralelos, horizonte 64) y una curva de aprendizaje publicada.

El modelo esta liberado bajo licencia Apache 2.0 y los pesos se distribuyen en formato safetensors. No se dispone de informacion sobre idiomas, pipeline ni arquitectura detallada mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA; politica de control entrenada con PPO sobre base de behavioral cloning) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de episodio: 64 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (capas, tipo de encoder visual, mecanismo de atencion). Lo que si se documenta es el procedimiento de entrenamiento: se parte del checkpoint `aegean-ai/minivla-clawgrab-bc@v1` (politica de clonacion de comportamiento) y se aplica PPO durante 400.000 pasos de entorno con los siguientes hiperparametros: clip 0,2, gamma 0,99, lambda (GAE) 0,95, 4 epocas por actualizacion, minibatch de 1024, 128 entornos en paralelo, horizonte de 64 pasos, learning rate 1e-5, calentamiento del critico de 5 pasos, temperatura 0,5 y un limite de KL maximo de 0,01.

La recompensa es dispersa ("sparse delivery reward"), es decir, se concede al completar la tarea de entrega, lo que hace el aprendizaje mas dificil que con recompensas densas. La curva de entrenamiento muestra una mejora inicial rapida (del 0,66 de exito greedy en el paso 0 al 0,774 en el paso 131.072) seguida de un deterioro progresivo hasta el 0,528 en el paso 401.408, lo que sugiere inestabilidad o sobreentrenamiento respecto a la recompensa. El tiempo total de entrenamiento reportado es de 168 segundos.

## Capacidades

- Control robotico de una tarea especifica de agarre/entrega ("clawgrab") en un entorno simulado.
- Politica de accion condicionada por observacion (VLA): mapea percepcion visual y estado a acciones de control.
- Evaluacion greedy y estocastica (temperatura 0,5) documentada en la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No se documenta capacidad multilingue ni generacion de texto.
- No se documenta modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de experimentos de RL para VLA: el modelo y sus hiperparametros permiten replicar el ciclo BC -> PPO en una tarea de entrega con recompensa dispersa, util en docencia e investigacion.
- Estudio de estabilidad de PPO: la curva publicada (mejora hasta ~131k pasos y posterior degradacion) sirve como caso de analisis de colapso de politica y ajuste de regularizacion (KL, clipping, learning rate).
- Baseline para comparativas de algoritmos: puede usarse como referencia frente a variantes con GRPO u otros metodos en el mismo entorno "clawgrab".
- Prototipado de politicas de agarre en simulacion: para validar pipelines de evaluacion (rollout_delivery vs. greedy_delivery) antes de escalar a modelos mayores.
- Demostracion de entrenamiento masivamente paralelo: con 128 entornos y 400k pasos en 168 segundos, es un ejemplo de throughput de entrenamiento en simulacion ligera.
- Material docente: la pagina del libro enlazada por el autor lo integra en un curriculo sobre VLA y RL, por lo que encaja como ejemplo practico en cursos y tutoriales.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de entrenamiento (tasa de entrega en rollout y en evaluacion greedy):

| Pasos | Segundos | rollout_delivery | greedy_delivery |
|---|---|---|---|
| 0 | 0 | n/a | 0,66 |
| 65.536 | 25,5 | 0,766 | 0,742 |
| 131.072 | 53,5 | 0,774 | 0,774 |
| 196.608 | 79,7 | 0,705 | 0,73 |
| 262.144 | 108 | 0,699 | 0,72 |
| 327.680 | 136 | 0,649 | 0,632 |
| 393.216 | 164 | 0,66 | 0,582 |
| 401.408 | 168 | 0,614 | 0,528 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza del modelo (politica de control, no LLM).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros, los pesos en fp32 ocupan aproximadamente 3,7 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte para el framework de entrenamiento (no indicado) es suficiente. Para entrenamiento con 128 entornos paralelos se recomienda una GPU dedicada, aunque el tiempo reportado (168 s para 400k pasos) sugiere una carga ligera.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de politica; se requeriria el entorno de simulacion original).
- Latencia y throughput estimados: no disponibles; el unico dato es el tiempo de entrenamiento (168 s para 400k pasos con 128 entornos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-400k | 915.853 | no disponible | 0,528-0,774 de exito en tarea clawgrab | Apache 2.0 | Hugging Face |
| aegean-ai/minivla-clawgrab-bc@v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros VLA open source (p. ej. OpenVLA, RT-2) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria; la informacion proporcionada solo cubre este modelo y su checkpoint base.

## Limitaciones y advertencias

- El rendimiento final es inferior al pico intermedio: la tasa greedy cae del 0,774 (paso 131.072) al 0,528 (paso 401.408), lo que indica inestabilidad del entrenamiento PPO y posible sobreentrenamiento.
- Recompensa dispersa: el modelo solo aprende de senales de exito al final del episodio, lo que puede limitar la generalizacion.
- Dominio muy restringido: entrenado para una unica tarea ("clawgrab") en un entorno simulado; no es transferible a otras tareas sin reentrenamiento.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos, pero al ser una politica de control visual podria heredar sesgos del dataset de demostraciones de behavioral cloning.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la ejecucion de acciones incorrectas o inseguras en el entorno.
- Limitaciones de idioma: no aplica (no es un modelo de lenguaje).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: no se documenta el entorno de simulacion, el formato de observaciones ni el espacio de acciones, por lo que la integracion en produccion requeriria informacion adicional no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-400k
- Checkpoint base: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del libro (VLA y GRPO): https://aegean.ai/aiml-common/lectures/vla/grpo-vla
