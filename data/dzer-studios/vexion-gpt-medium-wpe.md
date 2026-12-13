# DZER-Studios/Vexion-gpt-medium-wpe

## Resumen

Vexion-gpt-medium-wpe es un modelo de lenguaje denso de tipo GPT entrenado desde cero en PyTorch por DZER-Studios, sin apoyarse en la librería `transformers` de Hugging Face. Con 345.303.040 parámetros (aproximadamente 345M), se presenta como un ejercicio de ingeniería centrado en comprender y optimizar el ciclo completo de preentrenamiento de un transformer causal, incluyendo atención con kernels fusionados y un cargador de datos binario propio.

El modelo forma parte de la familia Vexion-WPE, que incluye una variante pequeña de 117M de parámetros y esta versión "medium". Está entrenado exclusivamente en ruso sobre el dataset CulturaX, con una ventana de contexto de 1024 tokens, un vocabulario de 40.960 entradas y un total de 39.000 millones de tokens procesados durante 382.500 pasos. La pérdida final reportada por el autor es de 2,58 en entrenamiento y 2,53 en validación.

Su relevancia es fundamentalmente educativa y de investigación: documenta de forma transparente la dinámica de entrenamiento, el hardware utilizado (una única RTX 3060 Ti de 8 GB o una RTX 4060 Ti de 16 GB) y las decisiones arquitectónicas. No obstante, su arquitectura personalizada impide cargarlo con las clases estándar de Hugging Face, lo que limita seriamente su adopción en pipelines convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso tipo GPT (sin MoE, sin RoPE), atención causal clásica con activaciones GELU/SiLU |
| Parametros totales | 345.303.040 (~345M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`; no compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura transformer causal densa "clásica", sin mezcla de expertos ni codificaciones posicionales rotatorias (RoPE). Emplea atención causal estándar con kernels fusionados (Flash Attention) para reducir el consumo de VRAM durante el entrenamiento, y funciones de activación GELU/SiLU. La configuración se gestiona mediante un `config.json` compatible con los campos habituales de Hugging Face (`hidden_size`, `num_hidden_layers`, etc.), aunque el código de modelado es propio y reside en el repositorio (`model.py`, `generate.py`, `generation.py`).

El preentrenamiento se realizó sobre CulturaX (subconjunto en ruso), con 39.000 millones de tokens, 382.500 pasos totales y un vocabulario de 40.960 tokens. El autor reporta pérdidas de 3,21/3,1 en la variante de 117M y de 2,58/2,53 (train/val) en esta de 345M. El entrenamiento se llevó a cabo en una sola GPU consumer (RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB), con `batch_size` 12 y `accumulate_steps` 8 a contexto 256, y `batch_size` 8 con `accumulate_steps` 32 a contexto 1024, durante aproximadamente 570 horas. El optimizador es Adaw, que mantiene los valores en formato de 32 bits. No se documenta ninguna fase de RLHF, DPO o ajuste por instrucciones; se trata de un modelo base.

## Capacidades

- Generación de texto en ruso mediante decodificación autorregresiva con temperatura y penalización por repetición configurables.
- Modelo base (no ajustado por instrucciones): no está diseñado para seguir instrucciones de forma fiable ni para mantener diálogos estructurados.
- Razonamiento y conocimiento general limitados por el tamaño (345M) y por el corpus de entrenamiento (CulturaX en ruso).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de razonamiento multi-paso ni comportamiento agéntico.
- Capacidad multilingüe limitada al ruso; no se reporta competencia en otros idiomas.
- Sin modo de razonamiento explícito, visión ni audio.
- Inferencia y reentrenamiento únicamente a través de los scripts propios del repositorio.

## Casos de uso

- Investigación educativa sobre transformers: sirve para estudiar la dinámica de entrenamiento (curvas de pérdida, efecto del contexto y del tamaño de lote) en un modelo pequeño y con código accesible, sin depender de frameworks de alto nivel.
- Experimentación con preentrenamiento en ruso: permite reproducir o extender el pipeline sobre CulturaX con hardware de gama media, ajustando hiperparámetros en los scripts incluidos.
- Generación de texto creativo en ruso a pequeña escala: con temperatura y penalización por repetición ajustables, puede producir continuaciones de texto para prototipos o demos, asumiendo calidad limitada por el tamaño.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados en dominios concretos en ruso, siempre que se trabaje con los scripts propios.
- Docencia y formación técnica: el repositorio documenta el uso de Flash Attention, DataLoader binario y configuración estilo Hugging Face, lo que lo hace útil como material didáctico sobre implementación de LLM desde cero.
- Pruebas de infraestructura de inferencia: útil para validar entornos de ejecución personalizados (scripts `generate_base.py`) en GPUs consumer antes de escalar a modelos mayores.
- Benchmarking de eficiencia de kernels: permite medir el impacto de los kernels fusionados y del DataLoader propio en el consumo de VRAM y en el throughput de tokens durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento (Train_Loss 2,58 / Val_Loss 2,53) y datos de dinámica de entrenamiento mediante gráficas, sin evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~345M parámetros; en fp32 ocupa aproximadamente 1,4 GB de pesos, y en fp16/bf16 alrededor de 0,7 GB, más el espacio para el contexto y las activaciones. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor entrenó en una RTX 3060 Ti de 8 GB o una RTX 4060 Ti de 16 GB; para inferencia basta con GPUs de 4-8 GB de VRAM. GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma estándar, ya que no se puede cargar con `AutoModelForCausalLM`. El despliegue debe hacerse con los scripts propios del repositorio (`generate.py`, `generation.py`) en PyTorch con CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Compatibilidad HF |
|---|---|---|---|---|---|
| Vexion-gpt-medium-wpe | ~345M | 1024 | Ruso | Apache 2.0 | No (custom code) |
| Vexion-gpt-wpe | 117M | 1024 | Ruso | Apache 2.0 | No (custom code) |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 | Ingles | MIT | Si (transformers) |
| TinyLlama | 1.1B | 2048 | Multilingue | Apache 2.0 | Si (transformers) |

La comparación con alternativas establecidas es limitada porque no se han publicado benchmarks del modelo. Frente a GPT-2, Vexion ofrece un tamaño intermedio y entrenamiento específico en ruso, pero carece de la compatibilidad ecosistémica de `transformers`. Frente a TinyLlama, es más pequeño y con menor contexto, aunque su licencia permisiva y su transparencia de entrenamiento lo hacen útil para fines educativos.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes de múltiples turnos.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en ruso; su rendimiento en castellano u otros idiomas será previsiblemente muy pobre.
- Riesgo elevado de alucinación y de generar texto incoherente, dado su tamaño reducido y ausencia de alineación.
- Incompatibilidad con la librería `transformers`: no se puede cargar con `AutoModelForCausalLM`, lo que dificulta la integración en pipelines estándar y en herramientas de producción.
- Sesgos potenciales heredados de CulturaX (corpus web ruso), sin documentación de mitigación.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de benchmarks y de alineación desaconseja su uso en producción sin una evaluación exhaustiva previa.
- El repositorio depende de scripts propios y de un `custom_code`; la estabilidad y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium-wpe
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
