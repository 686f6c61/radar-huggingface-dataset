# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-mmlu

## Resumen

`nanogpt-pretraining-interaction-code-heavy-32m-mmlu` es un modelo de lenguaje de 32 millones de parámetros desarrollado por el usuario davidheineman, construido sobre la arquitectura NanoGPT (implementación minimalista de un transformer decoder-only de GPT-2) y entrenado en dos fases: un preentrenamiento sobre una mezcla de datos orientada a código ("code mixture") y un ajuste posterior mediante refuerzo sobre la tarea `hinted-mmlu` del conjunto `davidheineman/hinted-rl-tasks`.

El modelo se publica como un punto de control de investigación para estudiar interacciones entre preentrenamiento, ajuste por refuerzo y evaluación tipo MMLU en modelos de escala muy reducida. Su relevancia es metodológica: permite reproducir experimentos de RL sobre modelos pequeños con recursos muy limitados, no como un asistente de propósito general.

El repositorio ocupa 0,3 GB e incluye los pesos finales en `model.pt` y el código de arquitectura en `model.py`. No se publican datos sobre licencia, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (NanoGPT) |
| Parametros totales | 32 millones (32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`) con código de arquitectura en `model.py` |
| Pipeline declarado | reinforcement-learning |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, un transformer decoder-only con atención causal estándar y sin innovaciones arquitectónicas adicionales documentadas. Con 32M de parámetros, se sitúa en el rango de GPT-2 small reducido, adecuado para experimentos de bajo coste.

El entrenamiento se describe en dos etapas: primero un preentrenamiento sobre una mezcla de datos con peso hacia código ("code mixture"), y después un ajuste mediante refuerzo sobre la tarea `hinted-mmlu`, cargada con `load_dataset("davidheineman/hinted-rl-tasks", "hinted-mmlu")`. La model card indica que "los pesos originales no se modifican", lo que sugiere que el ajuste RL se realizó sobre el checkpoint preentrenado y se guarda un único conjunto final de pesos (`model.pt`). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset, ni el algoritmo de RL empleado (PPO, GRPO u otro).

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño de 32M de parámetros.
- Resolución de tareas de opción múltiple en formato MMLU con pistas ("hinted-mmlu"), que es el objetivo específico del ajuste RL.
- Capacidad potencial de razonamiento de un solo paso sobre preguntas de conocimiento general, aunque muy restringida por la escala del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste por refuerzo a pequeña escala: el modelo sirve como banco de pruebas para estudiar cómo afecta el RL sobre tareas tipo MMLU a un transformer de 32M, con coste de cómputo muy bajo.
- Reproducción de experimentos de preentrenamiento con mezclas sesgadas hacia código: permite comparar el efecto de la composición del dataset en el rendimiento posterior tras RL.
- Evaluación de metodologías de "hinted" prompting: útil para analizar cómo las pistas en las preguntas influyen en la precisión de modelos pequeños en tareas de opción múltiple.
- Docencia y formación en RL para LLM: el tamaño reducido y la simplicidad de NanoGPT facilitan explicar el ciclo completo de preentrenamiento y ajuste por refuerzo en un entorno controlado.
- Línea base (baseline) en comparativas de modelos pequeños: sirve como referencia mínima frente a modelos de 100M-1B en estudios de escalado.
- Prototipado rápido de pipelines de RL: al caber en cualquier GPU consumer, permite iterar sobre recompensas, prompts y datasets sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (32M parámetros × 4 bytes ≈ 128 MB de pesos, más activaciones y overhead); en fp16/bf16, aproximadamente 64 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: al publicarse como `model.pt` con código en `model.py`, el despliegue natural es mediante PyTorch directamente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanogpt-32m-pretrain.code-rl.mmlu | 32M | No disponible | No disponible | No disponible | Hugging Face (repo 0,3 GB) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | Benchmarks públicos (MMLU bajo) | MIT (código), pesos con términos OpenAI | Hugging Face, ampliamente disponible |
| NanoGPT baseline (Karpathy) | ~10M-124M según configuración | Configurable | No aplica (framework) | MIT | GitHub |
| Pythia-70M (EleutherAI) | 70M | 2048 tokens | Benchmarks públicos (MMLU muy bajo) | Apache 2.0 | Hugging Face |

La comparativa se ofrece a título orientativo: no hay datos de rendimiento publicados para el modelo descrito, por lo que la comparación se limita a escala, contexto y licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas no disponibles: no se documenta qué idiomas cubre el preentrenamiento ni el ajuste RL.
- Escala muy reducida (32M parámetros): el riesgo de alucinación es alto y la precisión en tareas de conocimiento general (MMLU) será muy limitada en comparación con modelos de mayor tamaño.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada, lo que impide planificar aplicaciones con entradas largas.
- Sin benchmarks publicados: no es posible validar empíricamente su rendimiento frente a alternativas.
- Formato de pesos PyTorch (`model.pt`) sin cuantizaciones publicadas: requiere cargar el código de `model.py` para la inferencia, lo que complica su integración con servidores estándar (vLLM, TGI, llama.cpp).
- Modelo de investigación: la model card lo presenta como un punto de control experimental, no como un modelo listo para producción.
- Sesgos conocidos: no documentados, pero esperables sesgos derivados de la mezcla de datos de código y de la tarea `hinted-mmlu`.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-mmlu
- Dataset `hinted-rl-tasks`: https://huggingface.co/datasets/davidheineman/hinted-rl-tasks
- NanoGPT (repositorio de referencia de la arquitectura): https://github.com/karpathy/nanoGPT
