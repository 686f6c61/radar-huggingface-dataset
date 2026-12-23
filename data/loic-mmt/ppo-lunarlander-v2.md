# loic-mmt/ppo-LunarLander-v2

## Resumen

`loic-mmt/ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3 sobre el entorno LunarLander-v2 de Gymnasium. Lo publica el usuario `loic-mmt` en Hugging Face como un checkpoint de política neuronal, no como un modelo de lenguaje: no tiene pesos en safetensors, ni tokenizador, ni ventana de contexto.

El agente se ha entrenado desde cero durante 2.097.152 transiciones de entorno y alcanza una recompensa media de 281,54 +/- 23,94 en 100 episodios con acciones deterministas, según declara el autor en la model card (métrica marcada como no verificada). El repo ocupa 0,0 GB y el artefacto principal es un archivo `.zip` compatible con la API `PPO.load` de Stable-Baselines3.

Su relevancia es didáctica y de referencia: sirve como ejemplo reproducible de entrenamiento PPO en un entorno de control continuo con observaciones de 8 dimensiones y acciones discretas de 4 valores, y como punto de partida para comparar hiperparámetros o currículos de entrenamiento en tareas de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal MLP gestionada por Stable-Baselines3 (algoritmo PPO); no disponible el detalle de capas y neuronas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint `.zip` de Stable-Baselines3 (`ppo-LunarLander-v2.zip`) |
| Libreria | stable-baselines3 |
| Pipeline | reinforcement-learning |
| Entorno | LunarLander-v2 (Gymnasium) |
| Espacio de acciones | Discreto, 4 acciones |
| Espacio de observaciones | Continuo, 8 dimensiones |

## Arquitectura y entrenamiento

El modelo es una política neuronal entrenada con PPO (Proximal Policy Optimization) usando Stable-Baselines3. En LunarLander-v2, el agente recibe una observación continua de 8 valores (posición, velocidad, ángulo, velocidad angular y contacto de las patas) y elige entre 4 acciones discretas (no hacer nada, encender motor principal, encender motor lateral izquierdo o derecho). El entrenamiento se realizó desde cero durante 2.097.152 transiciones de entorno, según la model card.

No se documentan en la información disponible los hiperparámetros de PPO (tasa de aprendizaje, `clip_range`, `n_steps`, `batch_size`, coeficientes de entropía o valor), la arquitectura exacta de la red (número de capas y unidades), ni si se aplicó normalización de observaciones o recompensas. Tampoco se indica si el entrenamiento usó múltiples entornos en paralelo ni qué semilla se empleó. La evaluación se realizó sobre 100 episodios con política determinista, obteniendo una recompensa media de 281,54 y una desviación estándar de 23,94; el autor menciona además un "score de clasificación" de 257,60 sin especificar su definición.

## Capacidades

- Control de política en el entorno LunarLander-v2: selecciona una de 4 acciones discretas a partir de observaciones continuas de 8 dimensiones.
- Inferencia determinista: la evaluación declarada usa acciones deterministas (`deterministic=True`), adecuada para reproducir el rendimiento reportado.
- Integración con Stable-Baselines3: carga directa mediante `PPO.load` y ejecución en CPU o GPU.
- Compatibilidad con Gymnasium: puede evaluarse con el bucle estándar `env.step(action)` sobre `LunarLander-v2`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos PPO: cargar el checkpoint con `PPO.load` y evaluar la recompensa media en 100 episodios para validar pipelines de entrenamiento o comparar hiperparámetros frente a este baseline.
- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de PPO en un entorno con acciones discretas y observaciones continuas, ilustrando el bucle entrenamiento-evaluación.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `model.learn()` sobre LunarLander-v2 para estudiar convergencia, estabilidad o sensibilidad a la semilla.
- Benchmarking de entornos: emplear el agente como referencia para comprobar que una instalación de Gymnasium y Stable-Baselines3 funciona correctamente antes de lanzar entrenamientos más costosos.
- Análisis de políticas: inspeccionar las acciones elegidas por la red en estados concretos (por ejemplo, cerca de la superficie o con ángulo elevado) para estudiar el comportamiento aprendido.
- Integración en pruebas de regresión de RL: incluir el checkpoint en una suite de CI que verifique que una actualización de dependencias (SB3, Gymnasium, PyTorch) no degrada la recompensa media por debajo de un umbral.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (métrica no verificada):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | LunarLander-v2 | mean_reward | 281,5380 +/- 23,9393 |
| reinforcement-learning | LunarLander-v2 | score de clasificación (sin definir) | 257,60 |

La evaluación se realizó sobre 100 episodios con acciones deterministas. No se han publicado en la información disponible resultados comparativos con otros agentes ni curvas de aprendizaje intermedias.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0,0 GB y la política es una red pequeña, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo de carga de la model card usa `device="cpu"`. Cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: carga mediante `stable_baselines3.PPO.load` tras descargar el `.zip` con `huggingface_hub.hf_hub_download`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de una política MLP pequeña, la latencia por paso es del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables publicados con el mismo entorno y algoritmo. Como referencia cualitativa:

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loic-mmt/ppo-LunarLander-v2 | LunarLander-v2 | PPO (SB3) | 281,54 +/- 23,94 | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La métrica de recompensa declarada está marcada como `verified: false` en el `model-index`; no ha sido reproducida de forma independiente.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial ni la redistribución del checkpoint.
- El rendimiento está acotado al entorno LunarLander-v2; el agente no generaliza a otras tareas ni entornos sin reentrenamiento.
- La desviación estándar de 23,94 sobre una media de 281,54 indica variabilidad apreciable entre episodios; no se documenta el número de semillas ni la varianza entre ejecuciones de entrenamiento.
- No se documentan hiperparámetros, arquitectura de red ni semilla, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El "score de clasificación" de 257,60 se menciona sin definición; no debe interpretarse como una métrica estándar.
- Al ser un modelo de refuerzo y no de lenguaje, no aplica ninguna de las advertencias típicas sobre sesgos textuales, alucinación o límites de contexto, pero tampoco ofrece capacidades de generación o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/loic-mmt/ppo-LunarLander-v2
- Stable-Baselines3 (documentación de PPO): https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Repositorio de Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
