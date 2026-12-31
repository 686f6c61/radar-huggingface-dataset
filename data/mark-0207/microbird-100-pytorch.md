# mark-0207/microbird-100-pytorch

## Resumen

MicroBird-100 (PyTorch Edition) es un agente de aprendizaje por refuerzo extremadamente compacto (92 parámetros entrenables en FP32, 76 en inferencia) entrenado con PPO vectorizado para jugar a Flappy Bird a partir de 5 observaciones físicas crudas, sin trayectorias futuras definidas a mano. Lo publica el usuario mark-0207 en Hugging Face bajo licencia MIT, con el checkpoint `best.pt` y el código de entrenamiento, entorno e inferencia incluidos en el repositorio.

El interés no está en su capacidad generalista (no es un modelo de lenguaje ni de visión), sino en su valor como caso de estudio de control con redes neuronales mínimas: demuestra que una política de 304 bytes en inferencia puede alcanzar el tope de 999 puntos configurado en 20 de 20 semillas con la física estándar del entorno, ejecutando a unos 350 pasos por segundo en CPU. Es relevante ahora como referencia reproducible y verificable (hash del checkpoint, script de verificación independiente de 20 semillas) para quienes investigan RL en entornos ligeros, políticas deterministas y despliegue en dispositivos sin GPU.

El repositorio ocupa 0,0 GB, está etiquetado para pipeline `reinforcement-learning`, solo contiene documentación en inglés (`en`) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward con tronco compartido y skip connection; cabezas actor (Bernoulli) y crítico, sin capas recurrentes |
| Parametros totales | 92 parámetros entrenables FP32 (368 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada de 5 valores por paso) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32) |
| Idiomas soportados | Inglés (`en`) en la documentación; el modelo no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`best.pt`), cargado con `torch>=2.1` |

## Arquitectura y entrenamiento

La entrada son 5 valores físicos crudos: `[y_norm, vy_norm, dx1, dy1, dy2]`. Sobre ellos se aplica un tronco compartido `Linear(5 -> 10) + Tanh` (60 parámetros), seguido de una conexión residual que concatena la observación original con la activación del tronco, produciendo 15 dimensiones. Sobre esas 15 dimensiones se sitúan dos cabezas lineales de 16 parámetros cada una: una cabeza actor con salida Bernoulli (`Linear(15 -> 1)`) y una cabeza crítico (`Linear(15 -> 1)`) que se descarta en inferencia. El recuento final es de 92 parámetros entrenables (368 bytes) y 76 parámetros en inferencia (304 bytes).

El entrenamiento se realiza desde cero con PPO vectorizado (`code/train_microbird_pt.py`), con la configuración documentada `--updates 400 --n-envs 256 --lr 3e-3 --max-score 999`. El checkpoint publicado corresponde a la actualización de guardado 400, con SHA-256 `7c6d6c5b95571011...771b90`. El entorno (`microbird_pt_env.py`) es puro NumPy y usa la física documentada: `BASE_FLAP_VY = -0.019`, `BASE_GRAVITY = 0.0022`, `GAP_SIZE = 0.25` y `BIRD_R = 0.024`, con una altura máxima de un solo aleteo de 0,0820 (40,6 % del hueco efectivo de 0,2020). La política de inferencia es determinista: aletea si `sigmoid(actor_logit) >= 0.5`, sin muestreo ni búsqueda. No se documenta el número de tokens de entrenamiento (no aplica) ni el uso de datasets externos.

## Capacidades

- Control de política determinista en un entorno de física discreta (Flappy Bird) con 5 observaciones por paso.
- Decisión binaria por paso (aleteo o no aleteo) a partir de un logit único.
- Razonamiento de estados físicos implícito en una red de 76 parámetros en inferencia.
- Reproducción y verificación: script independiente `verify_999.py` que comprueba hash del checkpoint y evalúa 20 semillas con salida PASS/FAIL.
- Soporte para exportación de repeticiones en HTML5 mediante `play_local.py` y plantilla `viewer_template.html`.
- Evaluación opcional con dominio aleatorizado (`--domain-rand`, 5 semillas: 4/5 alcanzan 999).
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni generación de texto o código.

## Casos de uso

- Benchmark reproducible de RL mínimo: usar `verify_999.py` como cabecera de integración continua para validar que cualquier cambio en el entorno o en la red mantiene 20/20 semillas en 999/999, comparando además el SHA-256 del checkpoint.
- Docencia y divulgación de PPO: el trainer `train_microbird_pt.py` es autocontenido y permite reproducir desde cero un agente que supera el 999 en 400 actualizaciones y 256 entornos, útil como ejemplo mínimo de PPO vectorizado.
- Despliegue en dispositivos sin GPU: al ejecutar a ~350 pasos/s en CPU y ocupar 304 bytes de parámetros en inferencia, la política puede integrarse en simuladores educativos o demostraciones interactivas en ordenadores modestos y microcontroladores.
- Investigación en robustez y dominio aleatorizado: el modo `--domain-rand` sirve para estudiar cuánto aguanta una política sobreajustada a la física estándar (4/5 semillas con jitter frente a 20/20 sin jitter), un caso típico al comparar "policy robustness" con "policy memorization".
- Generación de vídeos y repeticiones para informes: `play_local.py` exporta un visor HTML5 reproducible a partir de `best.pt`, lo que permite adjuntar evidencias verificables en papers técnicos o artículos de blog sin grabar pantalla con un servidor.
- Comparación de representaciones mínimas en investigaciones sobre redes pequeñas: el diseño con skip connection y dos cabezas (actor y crítico) sirve como línea base rara de control para comparar con SSM o transformers en tareas con estado de física de baja dimensión.
- Auditoría de reproducibilidad: el republicador puede usar el SHA-256 y `assets/eval_999.json` para auditar que el vídeo demostrativo corresponde a una ejecución real del checkpoint publicado.

## Benchmarks y rendimiento

Se detallan los datos verificados que anuncian en la model card (no son benchmarks generales de MMLU, HumanEval ni GSM8K):

| Comprobacion | Resultado |
|---|---|
| Física estándar, 20 semillas | 20/20 alcanzan 999/999 (`won=True`) |
| Pasos por partida (física estándar) | 43.303 |
| Ejecución del vídeo (semilla 100) | 999, `won=True`, 43.303 pasos |
| Dominio aleatorizado suave, 5 semillas | 4/5 alcanzan 999 (la semilla 102 se detiene en 441) |
| Checkpoint | `best.pt`, actualización de guardado 400, SHA-256 `7c6d6c5b95571011...771b90` |
| Velocidad de inferencia | ~350 pasos/s en CPU (entorno único) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable; 76 parámetros en inferencia (304 bytes) y entorno doblemente vectorizado en NumPy puro.
- GPU recomendadas: no requiere GPU (el autor ejecuta la evaluación determinista en CPU); cualquier GPU compatible con PyTorch es irrelevante para el rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU o incluso en CPU, dado que la carga computacional es mínima; no hay requisitos de aceleración externa.
- Opciones de despliegue: ejecución directa con PyTorch (`python code/play_local.py`, `python code/verify_999.py`); no hay despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo de texto.
- Latencia y throughput: ~350 pasos/s en CPU con el entorno de referencia (`microbird_pt_env.py`); los 43.303 pasos de una partida de 999 implican ~2 minutos por partida en CPU; no se ha publicado latencia en GPU.
- Requisitos de software: Python 3.10+, `torch>=2.1`, `numpy>=1.24`.

## Comparativa con modelos similares

No hay datos publicados en la ficha para comparar con modelos comparables del mismo tamaño. Se podría comparar con otras políticas de RL para entornos de control discreto (por ejemplo, agentes PPO de juguete), pero no se dispone de especificaciones en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroBird-100 (PyTorch) | 92 entrenables / 76 inferencia | No disponible | 999/999 en 20/20 semillas (física estándar) | MIT | Hugging Face (`mark-0207/microbird-100-pytorch`) |
| Modelos similares de RL para Flappy Bird | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sobreajuste a la física estándar: en dominio aleatorizado suave solo 4 de 5 semillas alcanzan 999; una se queda en 441, por lo que no es robusto a cambios en los parámetros físicos.
- El 999 es el límite `max_score` configurado para la demo, no un techo demostrado de la política; con `--max-score` más alto el rendimiento no está verificado.
- El vídeo demostrativo está cortado en hitos de 100 puntos (100, 200... 900) y muestra continuo el tramo 985-999; no es una toma continua de toda la partida.
- No genera lenguaje, código ni contenido multimodal: no debe usarse como modelo de propósito general.
- La documentación está solo en inglés; no hay textos multilingües oficiales, aunque el modelo no procesa lenguaje.
- Licencia MIT permite uso comercial y modificación, pero no garantiza exactitud de la política fuera del entorno documentado.
- Aunque la verificación de 20 semillas y el hash del checkpoint refuerzan la reproducibilidad, los resultados no incluyen varianza de tiempo de ejecución ni evaluación en hardware no documentado.
- El repositorio no registra descargas ni likes, por lo que no hay señal de uso en la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/microbird-100-pytorch
- Demo en vídeo: `assets/microbird_999.mp4` (1280x720, 30 fps, 50,7 s)
- Metadatos de verificación: `assets/eval_999.json`
- Script de verificación independiente: `code/verify_999.py`
- Entrenamiento y replay: `code/train_microbird_pt.py`
- Modelo y entorno: `code/microbird_pt_model.py`, `code/microbird_pt_env.py`
- Repositorio de referencia: https://huggingface.co/mark-0207
