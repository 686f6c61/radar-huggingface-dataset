# DZER-Studios/Vexion-gpt-nano

## Resumen

Vexion-gpt-nano es un modelo de lenguaje denso de tipo GPT, desarrollado desde cero en PyTorch por DZER-Studios. Con 117.299.712 parámetros reales (confirmados por los pesos en safetensors), se trata de la versión base de la familia Vexion-WPE, pensada como ejercicio de ingeniería para comprender la arquitectura Transformer, optimizar el consumo de memoria y gestionar el preentrenamiento sin depender de frameworks de terceros pesados.

El modelo emplea una arquitectura causal clásica con atención estándar y activaciones GELU/SiLU, sin mezcla de expertos ni codificaciones posicionales rotatorias (RoPE). Integra Flash Attention mediante kernels fusionados y un DataLoader propio que transmite datos binarios en streaming, lo que reduce el consumo de VRAM y permite entrenar con lotes mayores en GPUs de consumo.

Es relevante por su carácter didáctico y por su enfoque de bajo nivel: se entrenó sobre 21.000 millones de tokens del dataset CulturaX en una única RTX 4060 Ti de 16 GB durante 280 horas. Su principal advertencia es que no es compatible con la API de `transformers`: requiere los scripts propios del repositorio (`model.py`, `generate.py`, `generation.py`) para inferencia o reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GPT clásico), sin MoE ni RoPE |
| Parametros totales | 117.299.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 40.960 tokens |
| Dataset de preentrenamiento | uonlp/CulturaX |
| Tokens de entrenamiento | 21.000 millones |
| Hardware de entrenamiento | 1x RTX 4060 Ti 16 GB |
| Train_Loss / Val_Loss | 3,21 / 3,10 |
| Total de pasos | 220.000 |

## Arquitectura y entrenamiento

Vexion-gpt-nano es un transformer causal denso de 117M de parámetros con atención clásica y funciones de activación GELU/SiLU. No incorpora mezcla de expertos (MoE) ni codificaciones posicionales rotatorias (RoPE). La configuración se expone mediante `config.json` conforme al estándar de Hugging Face (`hidden_size`, `num_hidden_layers`, etc.), aunque la implementación está desacoplada de la librería `transformers` y reside en código PyTorch propio.

El entrenamiento se realizó sobre 21.000 millones de tokens del dataset CulturaX, con un vocabulario de 40.960 tokens y una longitud de contexto de 1.024 tokens. Se empleó el optimizador Adaw, que mantiene los valores en formato de 32 bits para reducir la pérdida, con `batch_size` de 8 y `accumulate_steps` de 24 sobre una única RTX 4060 Ti de 16 GB durante 280 horas (220.000 pasos). La innovación técnica más destacable es la integración de Flash Attention con kernels fusionados y un DataLoader que transmite datos binarios (`.bin`) evitando el recolector de basura de Python y la caché del sistema, manteniendo una tasa de alimentación de tokens estable.

## Capacidades

- Generación de texto autoregresiva en ruso, idioma único declarado en la model card.
- Razonamiento básico y continuación de texto derivados del preentrenamiento sobre CulturaX.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni de código específicas más allá de lo que el corpus de preentrenamiento contenga.
- Entrenamiento e inferencia posibles en GPU de consumo gracias a Flash Attention y al DataLoader en streaming.

## Casos de uso

- Investigación educativa sobre arquitecturas Transformer: sirve para estudiar de forma práctica el funcionamiento interno de un GPT denso, el impacto de Flash Attention y la dinámica de pérdida, al estar todo el código en PyTorch puro y ser fácilmente modificable.
- Experimentación con preentrenamiento a pequeña escala: el repositorio incluye `train.py` y permite reentrenar desde checkpoints intermedios (`--resume`) en una única GPU de consumo, útil para reproducir experimentos de laboratorio.
- Generación de texto en ruso para prototipos: puede emplearse para completar textos, redactar borradores o generar contenido sintético en ruso en entornos de prueba donde no se requiera calidad de producción.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0 y pesos safetensors, puede adaptarse a tareas concretas en ruso mediante ajuste fino con los scripts propios.
- Evaluación de infraestructura de inferencia: permite probar pipelines de generación personalizados (temperatura, penalización por repetición, `max_new_tokens`) sin depender de `transformers`, útil para validar herramientas de despliegue a medida.
- Docencia y formación técnica: su tamaño contenido (117M) y su entrenamiento documentado (21.000 millones de tokens, 280 horas en una RTX 4060 Ti) lo convierten en un caso de estudio realista sobre costes y compromisos del preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train_Loss | 3,21 |
| Val_Loss | 3,10 |
| Total de pasos | 220.000 |
| Tokens de preentrenamiento | 21.000 millones |
| Tiempo total de entrenamiento | 280 horas |

## Requisitos de hardware

- VRAM estimada para inferencia: con 117M de parámetros en FP32 los pesos ocupan aproximadamente 0,47 GB; en FP16 alrededor de 0,23 GB. Sumando estados de atención y caché KV para contexto de 1.024 tokens, el consumo se mantiene muy por debajo de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó en una RTX 4060 Ti de 16 GB, pero la inferencia cabe en GPUs mucho más modestas (GTX 1650, RTX 3050, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para pruebas.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI. El despliegue debe hacerse con los scripts propios del repositorio (`generate.py`, `generation.py`) sobre PyTorch con soporte CUDA.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad HF | Idiomas |
|---|---|---|---|---|---|
| Vexion-gpt-nano | 117M | 1024 | Apache 2.0 | No (custom code) | Ruso |
| GPT-2 small | 124M | 1024 | MIT | Sí (`transformers`) | Inglés |
| GPT-Neo 125M | 125M | 2048 | MIT | Sí (`transformers`) | Inglés |
| Vexion-gpt-medium-wpe | 345M | 1024 | no disponible | No (custom code) | Ruso |

La comparación con GPT-2 small y GPT-Neo 125M es por tamaño y categoría (modelos base densos de ~120M), no por rendimiento: no se han publicado benchmarks que permitan comparar calidad. La diferencia principal frente a esos modelos es la incompatibilidad con el ecosistema `transformers` y su enfoque exclusivo en ruso.

## Limitaciones y advertencias

- Incompatibilidad total con la API de `transformers`: no se puede cargar con `AutoModelForCausalLM`; requiere los scripts propios del repositorio.
- Modelo base sin ajuste por instrucciones ni RLHF/DPO: no está alineado para seguir instrucciones ni para diálogo; su salida es continuación de texto.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma restringido al ruso; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo elevado de alucinación y de generar contenido sesgado, dado que solo se ha preentrenado sobre CulturaX sin filtrado de alineación documentado.
- Pérdida de validación de 3,10, propia de un modelo pequeño y de un corpus amplio; la calidad esperada es la de un modelo de 117M parámetros.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del dataset CulturaX para usos comerciales derivados.
- Sin cuantizaciones publicadas (GGUF, GPTQ, etc.), lo que limita su uso en herramientas de inferencia estándar.
- Advertencia operativa del autor: el entrenamiento se documenta con comandos de CMD en Windows; no hay guía para Linux.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-nano
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Perfil del autor: https://huggingface.co/DZER-Studios
