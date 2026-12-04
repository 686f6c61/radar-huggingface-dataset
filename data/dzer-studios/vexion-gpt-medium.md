# DZER-Studios/Vexion-gpt-medium

## Resumen

Vexion-GPT Medium es un modelo de lenguaje denso de 345 millones de parámetros desarrollado por DZER-Studios, construido desde cero en PyTorch puro sin depender de la librería `transformers` de Hugging Face. El proyecto nace con un objetivo explícito de investigación e ingeniería: comprender a fondo la arquitectura Transformer, optimizar el consumo de memoria y controlar el proceso completo de preentrenamiento sin frameworks de terceros pesados.

La arquitectura es un GPT causal clásico (sin MoE y sin RoPE), con atención causal estándar, activaciones GELU/SiLU, Flash Attention integrada y un DataLoader propio que transmite datos binarios (`.bin`) evitando el recolector de basura de Python. El modelo se preentrenó sobre 39 mil millones de tokens del dataset CulturaX en idioma ruso, con un vocabulario de 40960 tokens y una longitud de contexto de 1024 tokens.

Es relevante como pieza de ingeniería educativa y como modelo base (base model) de una familia más amplia (Vexion-WPE) que planea migrar a arquitecturas con YaRN, tokenizer libre de bytes y ventanas de contexto mayores. No obstante, su naturaleza de arquitectura completamente personalizada implica que no se puede cargar con `AutoModelForCausalLM`, lo que limita drásticamente su adopción en ecosistemas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT denso causal, PyTorch puro (custom code) |
| Parametros totales | 345.303.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura GPT densa clásica con atención causal estándar y funciones de activación GELU/SiLU, sin capas MoE ni codificaciones posicionales rotatorias (RoPE). Incorpora Flash Attention con kernels fusionados para reducir el consumo de VRAM durante el entrenamiento, permitiendo lotes que antes provocaban OOM en GPUs de consumo. La configuración está desacoplada del código mediante `config.json` compatible con los campos estándar de Hugging Face (`hidden_size`, `num_hidden_layers`, etc.), aunque la carga debe hacerse con los scripts propios del repositorio. El optimizador empleado es Adaw, que mantiene los valores en formato de 32 bits para lograr un LOSS más bajo.

El preentrenamiento se realizó sobre 39 mil millones de tokens del dataset CulturaX en ruso, con un vocabulario de 40960 tokens y un total de 382500 pasos. Según la model card, el entrenamiento se llevó a cabo en una única RTX 3060 Ti de 8 GB (o superior, como una RTX 4060 Ti de 16 GB), con `batch_size` 12 y `accumulate_steps` 8 a contexto 256, y `batch_size` 8 con `accumulate_steps` 32 a contexto 1024. El tiempo total de entrenamiento fue de 570 horas. El modelo reporta una `train_loss` de 2.58 y una `val_loss` de 2.53. No se menciona RLHF ni DPO; se trata de un modelo base sin ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en ruso, orientada a continuación de texto y modelado de lenguaje general.
- Razonamiento básico y coherencia local derivada del preentrenamiento sobre CulturaX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al ruso (idioma declarado en la model card).
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Compatible con ajuste fino posterior mediante los scripts `train.py` incluidos en el repositorio.

## Casos de uso

- Investigación educativa sobre arquitecturas Transformer: sirve como implementación de referencia en PyTorch puro para estudiar atención causal, Flash Attention y DataLoaders de streaming binario sin la abstracción de `transformers`.
- Reproducción de experimentos de preentrenamiento a pequeña escala: con 345 M de parámetros y contexto de 1024, permite iterar sobre hiperparámetros (learning rate, warmup, dropout) en una GPU de consumo.
- Generación de texto en ruso para prototipos: puede emplearse para completar textos, generar borradores o experimentar con prompts en ruso, siempre asumiendo la calidad de un modelo base de 345 M.
- Base para ajuste fino supervisado (SFT) en dominios concretos en ruso: al ser un modelo base, puede adaptarse con datos propios mediante `train.py` y checkpoints intermedios.
- Estudio comparativo de optimizadores: el uso de Adaw en 32 bits permite analizar su impacto en la curva de LOSS frente a AdamW en configuraciones equivalentes.
- Docencia y formación técnica: útil para explicar el ciclo completo de preentrenamiento (tokenización, streaming de datos, checkpoints, evaluación de val_loss) en un entorno controlado.
- Benchmarking de hardware: su reducido tamaño permite medir throughput y consumo de VRAM en GPUs de gama media (RTX 3060 Ti, RTX 4060 Ti) con fines de caracterización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas de entrenamiento: `train_loss` 2.58, `val_loss` 2.53, 382500 pasos totales y 39 mil millones de tokens de preentrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 345 M de parámetros en fp32, aproximadamente 1,4 GB de pesos; en fp16, unos 0,7 GB. El repo ocupa 1,4 GB, coherente con pesos en fp32.
- GPU recomendadas: RTX 3060 Ti 8 GB o RTX 4060 Ti 16 GB según la model card; cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y no carga con `AutoModelForCausalLM`. El despliegue debe hacerse con los scripts `generate.py` / `generation.py` / `generate_base.py` del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad HF | Idiomas |
|---|---|---|---|---|---|
| Vexion-GPT Medium | 345 M | 1024 | Apache 2.0 | No (custom code) | Ruso |
| GPT-2 Medium | 355 M | 1024 | MIT | Sí (`transformers`) | Inglés |
| Pythia-410M | 410 M | 2048 | Apache 2.0 | Sí (`transformers`) | Inglés |
| RuGPT-3 Small | 125 M | 2048 | MIT | Sí (`transformers`) | Ruso |

La comparativa se limita a parámetros, contexto y licencia, ya que no se han publicado benchmarks del modelo. Frente a GPT-2 Medium o Pythia-410M, Vexion-GPT Medium ofrece un tamaño similar pero con un contexto menor y sin integración en el ecosistema `transformers`, lo que reduce su interoperabilidad. Su principal ventaja diferencial es el soporte nativo del ruso y su carácter de implementación didáctica en PyTorch puro.

## Limitaciones y advertencias

- Arquitectura completamente personalizada: no es compatible con `transformers`, `AutoModelForCausalLM`, vLLM, llama.cpp, Ollama ni TGI. La integración en producción exige usar los scripts propios del repositorio.
- Modelo base sin ajuste por instrucciones ni RLHF: no está alineado para seguir instrucciones ni para conversación; su salida puede ser incoherente o divagante.
- Ventana de contexto muy reducida (1024 tokens), lo que limita tareas de contexto largo.
- Entrenado principalmente en ruso: el rendimiento en castellano u otros idiomas será previsiblemente bajo o nulo.
- Riesgo elevado de alucinación y de contenido sesgado, dado que se preentrenó sobre CulturaX sin filtrado adicional documentado.
- Calidad limitada por el tamaño (345 M) y por la ausencia de benchmarks públicos que permitan validar su rendimiento real.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y de soporte de la comunidad (0 likes, 512 descargas) desaconseja su uso en producción sin validación previa.
- La model card advierte que la línea WPE ha alcanzado su conclusión lógica y que los modelos futuros basados en YaRN serán los recomendados para investigación seria.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Repositorio del autor (scripts `model.py`, `train.py`, `generate.py`, `generation.py`, `generate_base.py`): incluidos en el propio repositorio de Hugging Face
- No se han encontrado papers, blogs, demos ni repositorios externos adicionales en la información proporcionada.
