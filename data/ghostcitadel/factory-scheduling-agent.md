# ghostcitadel/factory-scheduling-agent

## Resumen

`ghostcitadel/factory-scheduling-agent` es un agente de aprendizaje por refuerzo publicado por el usuario ghostcitadel en Hugging Face, orientado a la programación de talleres de trabajo (*job-shop scheduling*, JSS) en entornos flexibles con grupos de máquinas y estaciones paralelas. No es un modelo de lenguaje: se trata de una política entrenada desde cero con PPO sobre un codificador Graph Isomorphism Network (GIN) de dos iteraciones de paso de mensajes y 64 dimensiones ocultas, que produce acciones de despacho sobre un grafo de operaciones y precedencias.

Su relevancia es doble. Por un lado, demuestra un flujo completo y reproducible de RL para scheduling sobre grafos (entorno, entrenamiento y evaluación incluidos en el repositorio). Por otro, y de forma explícita, documenta un **resultado negativo**: la política iguala en makespan a reglas de despacho clásicas (FIFO, EDD, SPT) y no supera a EDD en tardanza, lo que convierte la ficha en un caso útil para evaluar cuándo el RL no aporta valor frente a heurísticas operativas sencillas.

El modelo está publicado bajo licencia Apache 2.0, con un checkpoint `model.pt` y curvas de entrenamiento, pero sin pesos en formatos estándar de inferencia de LLM (safetensors, GGUF) ni datos de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Isomorphism Network (GIN), 2 iteraciones de message passing, 64 dimensiones ocultas + BatchNorm, mean pooling; cabeza actor-critic PPO |
| Parametros totales | No disponible (el repo ocupa 0.0 GB y no se detalla el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos de operaciones del entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La política combina un encoder GIN con dos iteraciones de paso de mensajes, 64 unidades ocultas con BatchNorm y agregación por *mean pooling*, sobre un grafo cuyas características de nodo se amplían a 7 dimensiones (cota inferior de finalización, longitud de cola, holgura respecto a la fecha de entrega, entre otras) e incluyen aristas de cadena de precedencias. Sobre esa representación se entrena un actor-critic PPO con surrogate recortado, γ = 1, clip 0.2, coeficiente de entropía 0.01 y tasa de aprendizaje 2e-5.

El entrenamiento se realizó desde cero sobre el entorno flexible de job-shop `rl/jss_env.py`, derivado de la ruta de vehículos del simulador: 15 operaciones sobre 15 grupos de máquinas con estaciones paralelas. Se ejecutaron 400 iteraciones de 2 episodios cada una, con un pool de instancias de 10 a 40 trabajos, en una Nvidia T4 durante aproximadamente 25 minutos y un pico de 234 MiB de GPU. El autor señala simplificaciones respecto a la referencia L2D (arXiv:2010.12367) y define la recompensa como la mejora de la cota inferior menos la tardanza terminal.

## Capacidades

- Toma de decisiones secuenciales de despacho sobre instancias de job-shop scheduling flexible.
- Codificación de grafos de operaciones con GIN y agregación por *mean pooling*.
- Política estocástica entrenada con PPO (actor-critic) y evaluación greedy sobre acciones válidas.
- Soporte de entornos con precedencias (cadenas de precedencia como aristas) y estaciones paralelas por grupo de máquinas.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, tool calling, capacidades de agente conversacional ni multilingüismo.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Evaluación de políticas RL frente a reglas de despacho: el modelo sirve como referencia reproducible para comparar PPO sobre GIN con FIFO, EDD y SPT en instancias de 20 a 50 trabajos, usando `evaluate.py` del repositorio.
- Investigación en scheduling con grafos: permite reproducir el pipeline completo (entorno, entrenamiento y evaluación) en menos de media hora en una T4, útil para experimentos académicos de bajo coste.
- Línea base negativa en artículos y tesis: documenta de forma honesta que, para esta familia de instancias, las reglas simples siguen siendo el baseline operativo correcto.
- Prototipado de entornos de simulación: `jss_env.py` puede reutilizarse como banco de pruebas para otras políticas de RL en entornos derivados de rutas de vehículos.
- Estudio de features de grafo en scheduling: las 7 dimensiones de nodo (cota inferior, cola, holgura) y las aristas de precedencia sirven como punto de partida para ablaciones.
- Docencia y formación en RL aplicado: el caso ilustra el ciclo completo de diseño de recompensa, entrenamiento PPO y análisis crítico de resultados, incluida la publicación de resultados negativos.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre 100 instancias no vistas con n_jobs = 20 y 50 instancias con n_jobs = 50, comparando con reglas de despacho:

| Metrica | Agente | FIFO / EDD / SPT |
|---|---|---|
| Makespan (n=20) | Paridad con las tres reglas (idéntico hasta 10 decimales en agregado) | Referencia |
| Tardanza media (n=20) | 0.107 d | EDD: 0.065 d |
| Porcentaje a tiempo (n=50) | 17.2% | FIFO/SPT: 15.4% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el entrenamiento completo alcanzó un pico de 234 MiB en una Nvidia T4, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA (T4, RTX 3060, RTX 4090, A100, H100); también es viable en CPU para evaluación de instancias pequeñas.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en GPUs integradas para inferencia puntual.
- Opciones de despliegue: carga directa del checkpoint `model.pt` con PyTorch y el entorno `jss_env.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el coste dominante es el bucle de simulación del entorno, no la inferencia de la red.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ghostcitadel/factory-scheduling-agent | GIN + PPO para JSS | No disponible | No aplica | Paridad en makespan con FIFO/EDD/SPT; peor en tardanza que EDD | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| L2D (arXiv:2010.12367) | Referencia de RL para scheduling | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Paper |
| Reglas de despacho (FIFO, EDD, SPT) | Heurísticas deterministas | 0 | No aplica | Baseline operativo; EDD mejor en tardanza (0.065 d vs 0.107 d) | No aplica | Implementación trivial |

No se dispone de datos de otros agentes RL comparables en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo publicado: el agente no supera a EDD en tardanza y solo iguala en makespan a las reglas de despacho, por lo que no debe desplegarse como sustituto de estas en producción.
- Entrenamiento muy corto (400 iteraciones × 2 episodios) y sobre un único entorno derivado de una ruta de vehículos; la generalización a otras familias de instancias no está demostrada.
- El repositorio ocupa 0.0 GB y no se detalla el recuento de parámetros ni el contenido completo de los archivos; conviene verificar el checkpoint antes de reutilizarlo.
- Sin soporte de idiomas, texto ni visión: cualquier uso fuera de scheduling sobre grafos requiere reentrenamiento.
- Riesgo de sobreajuste al pool de instancias de 10 a 40 trabajos; el comportamiento a n_jobs = 50 solo mejora marginalmente el porcentaje a tiempo (17.2% frente a 15.4%).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- Sin datos de sesgos, alucinación o seguridad aplicables (no es un modelo generativo de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/ghostcitadel/factory-scheduling-agent
- Paper de referencia citado en las etiquetas: https://arxiv.org/abs/2010.12367
- Código de entorno y evaluación: incluido en el repositorio del dataset bajo `rl/` (`jss_env.py`, `train_ppo.py`, `evaluate.py`)
- Curvas de entrenamiento: `training_curves.json` en el repositorio
- Checkpoint: `model.pt` en el repositorio
