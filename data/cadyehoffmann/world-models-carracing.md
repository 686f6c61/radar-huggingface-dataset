# cadyehoffmann/world-models-carracing

## Resumen

World Models — CarRacing es una reimplementación independiente y con extensión experimental del artículo World Models de Ha y Schmidhuber (2018), desarrollada como proyecto de posgrado de Deep Learning en la Northeastern University por el usuario cadyehoffmann. No es un modelo de lenguaje: es un sistema de reinforcement learning basado en modelos (model-based RL) que aprende una representación comprimida de observaciones visuales y una dinámica latente para resolver el entorno CarRacing-v0 de OpenAI Gym.

El sistema se compone de tres redes entrenadas por separado: un VAE convolucional (Visión) que comprime observaciones RGB de 64 × 64 en un latente de 32 dimensiones, un MDN-LSTM (Memoria) que predice el siguiente estado latente con un estado oculto de 256 dimensiones y cinco componentes de mezcla gaussiana por dimensión, y un controlador lineal (Controlador) que mapea latente y estado recurrente a acciones de dirección, aceleración y frenado. El total asciende a 4.772.806 parámetros, un orden de magnitud muy inferior al de cualquier LLM actual.

Su relevancia es fundamentalmente educativa y de investigación: demuestra el paradigma de entrenar un agente dentro del "sueño" de un modelo aprendido del entorno, y se distribuye en formato ONNX para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, sin servidor de inferencia remoto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional (Visión) + MDN-LSTM (Memoria) + política lineal (Controlador) |
| Parametros totales | 4.772.806 (Visión: 4.348.547; Memoria: 423.392; Controlador: 867) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado oculto LSTM de 256 dimensiones; latente de 32 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `mdn_rnn.onnx`) y JSON (`controller.json`, `initial_z.json`) |

## Arquitectura y entrenamiento

El sistema sigue la arquitectura clásica de World Models en tres bloques. El componente V (Visión) es un VAE convolucional que reduce cada fotograma RGB de 64 × 64 a un vector latente de 32 dimensiones, con 4.348.547 parámetros. El componente M (Memoria) es un MDN-LSTM que modela la dinámica latente: recibe el latente actual y la acción, y predice una distribución de mezcla gaussiana sobre el siguiente latente, usando un estado oculto de 256 dimensiones y cinco componentes de mezcla por dimensión latente, con 423.392 parámetros. El componente C (Controlador) es una política lineal de solo 867 parámetros que mapea el latente y el estado recurrente a las tres acciones continuas del entorno.

El entrenamiento se realizó en PyTorch sobre hardware Apple Silicon (MPS y CPU), sobre una adaptación de CarRacing-v0 de OpenAI Gym 0.9.4. Se recopilaron 10.000 episodios, aproximadamente 10 millones de observaciones. El VAE se entrenó con Adam durante 10 épocas sobre el dataset original; el MDN-RNN, con Adam durante 20 épocas sobre el dataset ampliado; y el controlador se optimizó con CMA-ES durante 100 generaciones. La memoria ampliada alcanzó una log-verosimilitud negativa de validación de 0,9231. El controlador seleccionado obtuvo una recompensa media de 787,27 ± 155,62 en 100 pistas de evaluación, que también se usaron para la selección de checkpoints.

## Capacidades

- Control autónomo de un vehículo en el entorno CarRacing-v0 a partir de observaciones visuales RGB de 64 × 64.
- Compresión y reconstrucción de imágenes mediante el VAE (encoder y decoder exportados por separado en ONNX).
- Predicción autoregresiva de dinámicas latentes: el MDN-LSTM genera trayectorias "imaginadas" en el espacio latente.
- Política de control continuo con tres dimensiones de acción (dirección, aceleración, frenado).
- Inferencia local en navegador mediante ONNX Runtime Web, sin servidor remoto.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües; no procesa texto ni audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Demostración educativa interactiva en navegador: comparar un entorno físico simulado con un entorno neural aprendido, ejecutando encoder, decoder y MDN-RNN en ONNX Runtime Web. Es el uso previsto declarado por el autor.
- Investigación en model-based RL: servir como base reproducible para estudiar cómo la calidad del modelo de dinámica afecta al rendimiento de la política, dado que el controlador se optimiza en el entorno físico y no en el aprendido.
- Docencia de VAEs sobre imágenes: el par `encoder.onnx`/`decoder.onnx` permite ilustrar compresión a 32 dimensiones y reconstrucción de fotogramas de 64 × 64 en un portátil.
- Estudio de dinámicas latentes con mezclas gaussianas: el MDN-LSTM con cinco componentes por dimensión sirve para analizar predicción multimodal y acumulación de error autoregresivo.
- Prototipado de agentes ligeros para entornos visuales de baja resolución: con menos de 5 millones de parámetros, el sistema es viable en hardware modesto, incluido Apple Silicon.
- Benchmark de optimización sin gradientes: el controlador lineal de 867 parámetros y su entrenamiento con CMA-ES son un caso de estudio compacto de optimización evolutiva.
- Base para experimentos de "aprendizaje en sueños": entrenar políticas dentro del entorno imaginado por el MDN-RNN y transferirlas al simulador físico.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recompensa media del controlador (100 pistas) | 787,27 ± 155,62 |
| Log-verosimilitud negativa de validación (MDN-RNN) | 0,9231 |

No se han publicado resultados comparables con MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es un LLM. El propio autor advierte que los resultados no son directamente comparables con los del artículo original debido a diferencias de implementación y entrenamiento.

## Requisitos de hardware

- Inferencia muy ligera: menos de 5 millones de parámetros en total, apta para CPU y para ejecución en navegador con ONNX Runtime Web.
- VRAM estimada: no disponible con precisión; por el tamaño del modelo, cabe holgadamente en cualquier GPU consumer e incluso en memoria unificada de Apple Silicon.
- GPU recomendadas: no se requieren; el entrenamiento se realizó en Apple Silicon (MPS y CPU). Cualquier GPU con soporte CUDA o MPS es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060 o superior, e inferiores).
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime nativo, y PyTorch para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| World Models — CarRacing (este) | 4.772.806 | LSTM de 256 dim., latente de 32 dim. | CarRacing-v0 | no disponible | Hugging Face, ONNX |
| World Models original (Ha & Schmidhuber, 2018) | no disponible en la información | no disponible | CarRacing-v0 y VizDoom | código de referencia público | GitHub (hardmaru) |
| Simuladores físicos de CarRacing (p. ej. Box2D de Gym) | no aplica | no aplica | CarRacing-v0 | según Gym | OpenAI Gym |

No se dispone de datos de benchmarks del modelo original ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Las predicciones autoregresivas acumulan error en horizontes largos.
- Las trayectorias imaginadas pueden divergir de las físicamente correctas.
- El controlador se optimizó en el entorno físico, no en el entorno aprendido, lo que limita el aprendizaje puramente "en sueños".
- Los resultados no son directamente comparables con los benchmarks del artículo original por diferencias de implementación y entrenamiento.
- No se declara licencia: el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- No se declaran idiomas soportados porque el modelo no procesa lenguaje.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad y con enlaces a código fuente y demo pendientes de publicación.
- Entorno basado en una adaptación de Gym 0.9.4, una versión antigua con posibles problemas de compatibilidad.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de dinámicas latentes plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cadyehoffmann/world-models-carracing
- Artículo World Models: https://arxiv.org/abs/1803.10122
- Implementación original: https://github.com/hardmaru/WorldModelsExperiments
- Artículo interactivo original: https://worldmodels.github.io/
- OpenAI Gym: https://github.com/openai/gym
