# janvi-ai/PixelCopter-DeepRL-Unit4

## Resumen

PixelCopter-DeepRL-Unit4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo REINFORCE (policy gradient) para resolver el entorno Pixelcopter-PLE-v0, un juego de control de un helicóptero bidimensional incluido en la librería PLE (PyGame Learning Environment). El modelo lo publica el usuario janvi-ai en Hugging Face como parte de las prácticas del Deep RL Course de Hugging Face (etiquetas `deep-rl-class` y `custom-implementation`), por lo que se trata de un artefacto educativo más que de un modelo de propósito general.

Técnicamente no es un modelo de lenguaje ni un transformer: es una política neuronal pequeña que recibe 7 características del estado del entorno y produce una distribución sobre 2 acciones posibles. La red tiene dos capas ocultas de 64 y 128 neuronas respectivamente, y se ha entrenado con una fase de ajuste fino (fine-tuning) de 50 episodios sobre una política previa denominada V7 NormalizedPolicy.

Su relevancia es limitada fuera del ámbito didáctico: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, normalización de observaciones, evaluación con criterios oficiales del curso) y como referencia para quienes estén siguiendo el mismo itinerario formativo. No debe confundirse con un modelo generativo ni utilizarse para tareas de texto, código o visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (policy network) para policy gradient, algoritmo REINFORCE |
| Parametros totales | no disponible (capas ocultas de 64 y 128 neuronas; entrada de 7 features, salida de 2 acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`) y estadísticas de normalización en `.npz` |
| Entorno | Pixelcopter-PLE-v0 |
| Entrada | 7 características del estado |
| Salida | 2 acciones discretas |
| Ficheros | `v7_normalized_pilot_50.pth`, `v7_normalization_stats.npz`, `v7_official_evaluation_10.json`, `v7_pilot_evaluation_100.json` |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo MLP con dos capas ocultas (64 y 128 unidades) que mapea un vector de 7 características del estado del entorno Pixelcopter-PLE-v0 a una distribución de probabilidad sobre 2 acciones. El algoritmo de entrenamiento es REINFORCE, un método de policy gradient con estimación de retorno por Monte Carlo. Las observaciones se normalizan mediante estadísticas guardadas en `v7_normalization_stats.npz`, lo que estabiliza el aprendizaje dada la disparidad de escalas entre las features del entorno.

El proceso de entrenamiento documentado consiste en un ajuste fino (fine-tuning) de 50 episodios sobre una política previa identificada como V7 NormalizedPolicy (pilot). No se especifican el número total de tokens ni la composición de un dataset, ya que no aplica: los datos provienen de la interacción con el simulador. Tampoco se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, por tratarse de un agente de RL y no de un modelo generativo.

## Capacidades

- Control de un agente en el entorno Pixelcopter-PLE-v0 mediante política estocástica entrenada con REINFORCE.
- Toma de decisiones discretas entre 2 acciones a partir de 7 características del estado.
- Normalización de observaciones integrada mediante estadísticas precalculadas.
- Evaluación reproducible con scripts y ficheros JSON de resultados incluidos en el repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente conversacional.
- No tiene capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo thinking, visión, audio ni ninguna capacidad generativa.

## Casos de uso

- Docencia en aprendizaje por refuerzo: sirve como ejemplo completo y reproducible de un pipeline REINFORCE con normalización de observaciones y evaluación estandarizada, adecuado para cursos introductorios de Deep RL.
- Reproducción de experimentos del Deep RL Course: el repositorio incluye pesos, estadísticas y ficheros de evaluación que permiten replicar los resultados declarados por el autor y compararlos con los de otros estudiantes.
- Punto de partida para fine-tuning: al ser una política pequeña y con pesos en PyTorch, se puede continuar el entrenamiento con más episodios o modificar la arquitectura para experimentar con variantes de policy gradient.
- Estudio de estabilidad de REINFORCE: la diferencia entre la evaluación de 10 episodios (media 20,60) y la de 100 episodios (media 21,52, desviación 19,851) permite analizar la varianza del estimador de gradiente y la sensibilidad al número de episodios.
- Integración en entornos PLE: útil para quienes trabajan con la librería PyGame Learning Environment y quieren incorporar una política preentrenada como baseline en otros experimentos.
- Comparación de algoritmos de RL: sirve como referencia de bajo coste computacional para contrastar REINFORCE frente a métodos como PPO, A2C o DQN en el mismo entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Evaluación | Episodios | Media de recompensa | Desviación típica | Media − desviación | Objetivo |
|---|---|---|---|---|---|
| Evaluación estilo oficial | 10 | 20,60 | 12,611 | 7,989 | 5 (alcanzado) |
| Evaluación adicional | 100 | 21,52 | 19,851 | 1,669 | no especificado |

El criterio de éxito del curso (media menos desviación ≥ 5) se cumple en la evaluación de 10 episodios, pero no en la de 100 episodios, donde la media menos la desviación cae a 1,669. Esto sugiere una alta varianza en el rendimiento de la política y una posible sobreestimación en la muestra corta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red es minúscula (entrada de 7 features, capas de 64 y 128 neuronas, salida de 2 acciones).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, etc.) es más que suficiente y no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (carga directa de `.pth`), con posibilidad de exportar a TorchScript u ONNX. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de una red de pocos miles de parámetros, la inferencia es del orden de microsegundos a milisegundos por paso en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PixelCopter-DeepRL-Unit4 | REINFORCE | Pixelcopter-PLE-v0 | no disponible (MLP 7→64→128→2) | no aplica | no disponible | Hugging Face |
| Políticas del Deep RL Course (otros usuarios) | REINFORCE / PPO / A2C | Pixelcopter-PLE-v0 y otros entornos PLE | variables, típicamente < 100k | no aplica | variable | Hugging Face |
| Stable-Baselines3 PPO (referencia) | PPO | Pixelcopter-PLE-v0 | ~ tens of thousands | no aplica | MIT | GitHub / PyPI |

No se dispone de datos comparativos de rendimiento publicados para alternativas en el mismo entorno dentro de la información proporcionada, por lo que la comparación cuantitativa se limita a la tabla anterior sin cifras de recompensa para los competidores.

## Limitaciones y advertencias

- Modelo de propósito muy restringido: solo opera en Pixelcopter-PLE-v0 y no es transferible a otras tareas sin reentrenamiento.
- Alta varianza en el rendimiento: la desviación típica de 19,851 en 100 episodios indica que la política puede fallar de forma notable en episodios individuales.
- El criterio de éxito solo se cumple en la evaluación de 10 episodios; en la de 100 episodios la media menos la desviación cae por debajo del umbral de 5.
- Resultados no verificados de forma independiente (`verified: false` en el model-index).
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, alucinaciones o limitaciones idiomáticas, ya que no procesa lenguaje natural.
- Artefacto educativo: no está pensado para producción ni para entornos reales de control.
- No se documentan detalles del dataset de entrenamiento (número de episodios totales, semillas, hiperparámetros), lo que dificulta la reproducibilidad exacta.
- El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que puede indicar que los pesos no están realmente subidos o que son de tamaño despreciable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janvi-ai/PixelCopter-DeepRL-Unit4
- Deep RL Course de Hugging Face (contexto del proyecto): https://huggingface.co/learn/deep-rl-course
- Librería PLE (PyGame Learning Environment): https://github.com/ntasfi/PyGame-Learning-Environment
- Entorno Pixelcopter-PLE-v0 en Gymnasium: https://gymnasium.farama.org/environments/pygame/pixelcopter/
