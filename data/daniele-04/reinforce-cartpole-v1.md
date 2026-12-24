# Daniele-04/Reinforce-CartPole-v1

## Resumen

Reinforce-CartPole-v1 es un agente de aprendizaje por refuerzo publicado por Daniele-04 en Hugging Face, entrenado específicamente para el entorno clásico CartPole-v1 de Gymnasium. No es un modelo de lenguaje: se trata de una política neuronal muy pequena (una capa oculta de 16 unidades ReLU) que mapea las cuatro componentes del estado (posición, velocidad, ángulo del poste y velocidad angular) a dos logits de acción, entrenada con Monte Carlo REINFORCE implementado desde cero en PyTorch.

El interés del artefacto es fundamentalmente didáctico y reproducible: forma parte del "Unit 4 laboratory" del Deep RL Course de Hugging Face y declara un resultado de recompensa media de 500.00 sobre el límite de 500 pasos de CartPole-v1, tanto en 10 episodios del curso como en un conjunto independiente de 1.000 episodios. El autor advierte explícitamente que ese resultado perfecto aplica al simulador y al protocolo de evaluación descritos, no a una garantía general de no fallo.

El checkpoint publicado proviene de la actualización 65 (650 episodios, 247.144 pasos) de un barrido de entrenamiento con semilla 408. El repositorio tiene un tamano practicamente nulo (0.0 GB) y no registra descargas ni likes en el momento de la consulta, lo que es coherente con un ejercicio de curso recién publicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully connected (MLP) con una capa oculta de 16 unidades ReLU; salida de 2 logits de acción; agregación simétrica de la observación reflejada |
| Parametros totales | no disponible (repositorio de 0.0 GB; por la arquitectura descrita, del orden de centenares de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es aplicable: agente RL con observación de 4 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`model.pt`), cargable con `weights_only=True` |

## Arquitectura y entrenamiento

El agente es una MLP pequeña con una única capa oculta de 16 neuronas ReLU. La red recibe las cuatro componentes de la observación de CartPole-v1 (posición, velocidad, ángulo del poste y velocidad angular) y produce dos logits. Además, la misma red puntúa la observación reflejada con sus salidas invertidas; el promedio de las dos vistas impone simetría izquierda-derecha y deja la selección de acción a la distribución aprendida. El escalado de la observación es fijo y no se modifican ni las recompensas ni la dinámica del entorno.

El entrenamiento implementa Monte Carlo REINFORCE desde cero: recoge lotes de diez episodios completos, calcula reward-to-go sin descuento y resta una línea base dependiente del tiempo a partir de otros episodios activos. Usa Adam con learning rate 0.02 y recorte de gradiente. El entrenamiento duró 1.000 episodios con semilla 408, evaluando cada quinta actualización sobre inicios de desarrollo a partir de 12000. Las configuraciones que alcanzaban 500 en los primeros 24 inicios se comprobaban sobre 128 inicios; la selección usó la media menos la desviación estándar, después menos terminaciones, menor desplazamiento máximo relativo a los límites de fallo y mayor temperatura. El checkpoint elegido es el de la actualización 65 (650 episodios, 247.144 pasos). El barrido completo se publica en `training.json`.

En inferencia, el agente congelado muestrea acciones categóricas con temperatura 0.25.

## Capacidades

- Control de políticas en el entorno CartPole-v1 de Gymnasium (equilibrado del poste mediante acciones discretas izquierda/derecha).
- Tomar decisiones a partir de observaciones continuas de 4 dimensiones mediante una política estocástica (muestreo categórico con temperatura configurable).
- Invarianza aproximada a la simetría izquierda-derecha gracias al mecanismo de promediado con puntuaciones invertidas de la observación reflejada.
- Carga reproducible de pesos: `model.pt` es un state dict PyTorch que se carga con `weights_only=True` y la arquitectura de `cart.py`.
- Evaluación verificable: scripts `verify.py` y `evaluate.py` con comprobación de digests de acción y recompensa, y soporte de holdout (`--holdout`).
- No dispone de generación de texto, visión, audio, tool calling, capacidades de agente multi-paso ni soporte multilingüe.

## Casos de uso

- Práctica del Unit 4 del Deep RL Course: el agente se entrega junto con el laboratorio y el course checker, y sirve para que estudiantes comparen su propia implementación de REINFORCE con una referencia reproducible que alcanza 500.
- Validación de implementaciones propias de REINFORCE: como el repositorio incluye `verify.py`, `evaluate.py`, `training.json`, `results.json` y `holdout.json`, permite contrastar paso a paso el cálculo de reward-to-go, la línea base y el recorte de gradiente contra una referencia funcional.
- Benchmark de infraestructura de evaluación: el protocolo con semillas explícitas (seeds 60000–60999 para el entorno y 70000–70999 para la política) sirve para probar arneses de evaluación RL que exijan reproducibilidad determinista y verificación de digests.
- Ejemplo de simetría por aumento de datos en políticas: el promediado de puntuaciones sobre la observación reflejada porta a entornos de control continuo con simetría izquierda-derecha (por ejemplo, otros entornos de control clásico de Gymnasium) donde reducir el espacio de política efectivo simplifica el aprendizaje.
- Material docente para comparar métodos: al mostrar una política estocástica muestreada a temperatura 0.25 junto al entorno determinista, sirve para ilustrar la diferencia entre rendimiento observado y garantía de política.
- Reproducción en entornos aislados de CI: los comandos documentados (Python 3.12, PyTorch 2.8.0 CPU, Gymnasium 1.2.3) permiten montar una prueba de regresión ligera en CPU para pipelines de validación de modelos RL.
- Demostración de simetría y sensibilidad de semilla: los resultados publicados (500.00 ± 0.00 en 1.000 episodios) permiten discutir hasta qué punto un resultado perfecto en un simulador acotado (500 pasos) informa sobre generalización.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | CartPole-v1 | mean_reward | 500.00 +/- 0.00 |

El autor amplía estos datos en la model card:

| Evaluacion | Episodios | Mean reward | SD poblacional | Media menos SD |
|---|---:|---:|---:|---:|
| Course | 10 | 500.00 | 0.00 | 500.00 |
| Independent starts | 1,000 | 500.00 | 0.00 | 500.00 |

Los episodios del curso se inicializaron con semilla 0 para entorno y generador de acciones; el conjunto independiente usa semillas de entorno 60000–60999 y de política 70000–70999, con todos los episodios incluidos. CartPole-v1 puntúa un punto por paso y termina a los 500 pasos, de modo que 500 es el máximo alcanzable bajo el límite temporal estándar.

## Requisitos de hardware

- Inferencia en CPU: el entorno de referencia usa CPython 3.12.10, PyTorch 2.8.0 (rueda CPU) y Gymnasium 1.2.3; la red es lo bastante pequena para ejecutarse enteramente en CPU.
- VRAM: no disponible como cifra publicada; no es necesaria GPU para la inferencia ni para la evaluación.
- GPU recomendadas: no disponible; no se documenta el uso de aceleración GPU en el entrenamiento ni en la evaluación de referencia.
- Consumer GPU: no aplica en la práctica; el agente cabe en cualquier CPU actual por el tamano mínimo de la red.
- Opciones de despliegue: carga directa con PyTorch (`weights_only=True`) más los scripts `evaluate.py` y `verify.py`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables al ser un agente RL, no un LLM).
- Latencia y throughput: no disponibles; el repositorio no publica mediciones.
- Reproduccion: `python -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu`, `python -m pip install -r requirements.txt`, `python verify.py`, `python evaluate.py` y `python evaluate.py --holdout`. El autor advierte de que diferencias de punto flotante entre plataformas pueden cambiar una trayectoria muestreada.

## Comparativa con modelos similares

No se dispone de modelos comparables verificables en la información proporcionada (el repositorio no incluye referencias a otras políticas CartPole ni a checkpoints de terceros con los que contrastar). Se aplica "no disponible".

## Limitaciones y advertencias

- El resultado perfecto (500.00 ± 0.00 en 1.000 episodios) es autoinformado y no verificado (`verified: false` en el model-index); el autor aclara que aplica al simulador y al protocolo de evaluación concretos descritos y que no prueba que el agente no pueda fallar nunca.
- Política estocástica: la selección de acción se muestrea con temperatura 0.25 en lugar de ser determinista, por lo que trayectorias puedan variar ante diferencias de punto flotante entre plataformas.
- Alcance extremadamente estrecho: entrenado solo en CartPole-v1, con observación de 4 dimensiones y límite de 500 pasos; no hay indicación de generalización a variantes, a otros entornos de control o a perturbaciones de dinámica o recompensa.
- Licencia no disponible: no se declara licencia en el repositorio, por lo que no puede confirmarse el uso comercial ni la redistribución de los pesos.
- Idiomas no disponibles: no aplica como modelo de lenguaje.
- No se ha publicado medición de latencia, throughput, ni comparación con líneas base de entorno (por ejemplo, políticas aleatorias o de referencia).
- El autor indica que el script de entrenamiento no lee los pesos liberados, de modo que la concordancia entre entrenamiento y checkpoint se deduce de la documentación y de `training.json`, no de una carga directa de los pesos por el entrenador.
- Enlaces relativos a ficheros del repositorio (`replay.mp4`, `results.json`, `holdout.json`, `training.json`, `cart.py`, `requirements.txt`) pueden depender de la descarga completa del repositorio para poder verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/Reinforce-CartPole-v1
- Laboratorio Unit 4 del Deep RL Course: https://huggingface.co/learn/deep-rl-course/en/unit4/hands-on
- Course checker: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course
- Especificación del entorno Gymnasium CartPole: https://gymnasium.farama.org/environments/classic_control/cart_pole/
- Ficheros del repositorio citados en la model card: `replay.mp4`, `results.json`, `holdout.json`, `training.json`, `cart.py`, `evaluate.py`, `verify.py`, `requirements.txt`, `model.pt`
