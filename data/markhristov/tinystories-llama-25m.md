# markhristov/tinystories-llama-25m

## Resumen

TinyStories Llama From Scratch es un modelo de lenguaje causal de 25,7 millones de parámetros con arquitectura estilo Llama, desarrollado por markhristov y publicado en Hugging Face. Se ha entrenado por completo desde cero en PyTorch puro, sin utilizar el wrapper de `transformers`, sobre el dataset `roneneldan/TinyStories`, un corpus de cuentos cortos en inglés diseñado para estudiar el grano de modelo mínimo necesario para generar texto coherente.

El modelo emplea una arquitectura Transformer pre-norm con atención de consultas agrupadas (GQA), RoPE, SwiGLU y RMSNorm, con dimensión de modelo de 512, 8 capas y una ventana de contexto de 512 tokens. Su tokenizador es un BPE a nivel de byte personalizado de solo 4.096 entradas, con embeddings atados. Todo el conjunto de pesos ocupa aproximadamente 51 MB en `bfloat16`.

Su relevancia es fundamentalmente educativa y de investigación: serve como caso reproducible de preentrenamiento completo en GPUs de gama media, con cuantificación experimental del coste computacional entre una A100 y una L4, incluyendo notebooks de entrenamiento abiertos y scripts de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo Llama (pre-norm, GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 25.698.816 (aprox. 25,7M) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos PyTorch; repo de 0,1 GB, aprox. 51 MB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso pre-norm de 8 capas con dimensión de modelo 512. La atención usa Grouped-Query Attention con 8 cabezas de consulta y 4 cabezas de clave-valor, implementada mediante `torch.nn.functional.scaled_dot_product_attention` (SDPA). El codificado posicional es RoPE con valor real y `theta = 10000.0`. El bloque feed-forward emplea SwiGLU con `ffn_hidden = 1408` y sin sesgo (`bias=False`). Las normalizaciones son RMSNorm calculadas en varianza FP32. El tokenizador es un BPE a nivel de byte personalizado con vocabulario de 4.096 entradas, que representa un 8,2 % de los parámetros totales, con embeddings atados a la cabeza de salida.

El entrenamiento se realizó desde cero sobre el dataset `roneneldan/TinyStories` con precisión `bfloat16`, tamaño de lote efectivo de 65.536 tokens por paso y un schedule de tasa de aprendizaje cosenoidal. Se registran dos ejecuciones: una en NVIDIA A100-SXM4-40GB durante 8.000 pasos (524,3M tokens vistos, 16,5 minutos, 638,5k tokens/s) con mejor pérdida de validación de 1,3386 (perplejidad 3,81), y otra en NVIDIA L4-24GB durante 6.000 pasos (393,2M tokens vistos, aprox. 40 minutos) con mejor pérdida de validación de 1,3573 (perplejidad 3,89). No se mencionan fases de RLHF, DPO ni ajuste de instrucciones; el entrenamiento parece ser exclusivamente de preentrenamiento autoregresivo estándar.

## Capacidades

- Generación de texto autoregresivo en inglés, orientada a cuentos cortos y relatos sencillos.
- Generación de historias breves y coherentes con estilo narrativo infantil, a partir de prompts como "Once upon a time...".
- Capacidad lingüística limitada al vocabulario y la estructura de TinyStories: no se documenta razonamiento general, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüismo no disponible: el modelo está entrenado y etiquetado únicamente en inglés.
- No se documentan modos especiales (thinking mode, audio, visión u otros).

## Casos de uso

- Investigación educativa sobre preentrenamiento desde cero: el modelo y sus notebooks permiten reproducir todo el pipeline (tokenizador, arquitectura, bucle de entrenamiento) en hardware modesto y estudiar el efecto del tamaño del corpus y de los hiperparámetros.
- Generación de cuentos cortos con vocabulario sencillo: resulta adecuado para generar relatos infantiles breves a partir de una primera frase, dado su entrenamiento específico en TinyStories y su contexto de 512 tokens.
- Experimentos de escalado y ablaciones: con 25,7M de parámetros y ejecuciones documentadas en A100 y L4, sirve para medir rendimiento relativo entre GPUs y estudiar leyes de escalado a pequeña escala.
- Benchmark de infraestructura de entrenamiento: las cifras de 638,5k tokens/s en A100 y aprox. 40 minutos en L4 permiten calibrar presupuestos de cómputo en entornos de nube y Colab Pro.
- Docencia sobre GQA, RoPE y SwiGLU: la implementación en PyTorch puro sin capas de abstracción facilita explicar cada componente de una arquitectura estilo Llama sobre código legible.
- Generación de datos sintéticos sencillos para pruebas de canalizaciones: puede usarse para producir textos cortos en inglés que alimenten tests de otros sistemas (por ejemplo, pipelines de resumen o de evaluación), aunque con las cautelas de calidad y alcance del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos de evaluación son las pérdidas y perplejidades de validación del entrenamiento:

| Ejecucion | GPU | Pasos | Tokens vistos | Tiempo | Mejor val loss | Mejor val ppl |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| A100 | NVIDIA A100-SXM4-40GB | 8.000 | 524,3M | 16,5 min (638,5k tok/s) | 1,3386 | 3,81 |
| L4 | NVIDIA L4-24GB | 6.000 | 393,2M | aprox. 40 min | 1,3573 | 3,89 |

## Requisitos de hardware

- VRAM para inferencia: con 25,7M de parámetros en `bfloat16` (aprox. 51 MB de pesos) y contexto de 512 tokens, el consumo de memoria es mínimo, del orden de unos pocos cientos de MB incluyendo el runtime de PyTorch y la caché KV; no se ha publicado una medición concreta.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; se ha entrenado y ejecutado en A100-SXM4-40GB y L4-24GB, pero la inferencia cabe en GPUs de consumo muy modestas.
- GPU de consumo: sí cabe en GPUs de consumo básicas (cualquier tarjeta NVIDIA con soporte de PyTorch y bfloat16 o fp16); no se especifican modelos concretos.
- Opciones de despliegue: el repo proporciona scripts de PyTorch puro (`model.py`, `generate.py`) y carga desde Hugging Face con `huggingface-hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado cifras de inferencia; solo se documenta throughput de entrenamiento (638,5k tokens/s en A100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
| :--- | :---: | :---: | :--- | :--- | :--- |
| markhristov/tinystories-llama-25m | 25,7M | 512 | MIT | Hugging Face, GitHub y notebook de Colab | Implementacion propia en PyTorch puro |
| Modelos TinyStories originales (Ronen Eldan et al.) | no disponible | no disponible | no disponible | dataset y estudios publicados | Corpus de referencia; los modelos del paper no se comparan en la informacion disponible |
| Otros modelos Llama-style pequenos de la comunidad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Alcance muy limitado: entrenado exclusivamente con TinyStories, el modelo produce cuentos sencillos en inglés y no debe esperarse razonamiento general, conocimiento factual, código ni matemáticas.
- Sesgos: el corpus TinyStories contiene narrativas infantiles estereotipadas; pueden aparecer sesgos de género, roles y vocabulario propios de ese material.
- Alucinación: como todo modelo generativo pequeño, puede inventar detalles incoherentes; con 25,7M de parámetros la coherencia decae rápidamente fuera de prompts narrativos típicos.
- Idioma y contexto: solo inglés y 512 tokens de ventana; no apto para conversaciones multi-turno largas ni para documentos extensos.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no existe garantía de calidad ni de idoneidad para producción.
- Requisitos de código: la carga requiere los scripts del repositorio (`model.py`, `generate.py`), ya que no se documenta compatibilidad con `transformers`; esto implica mantener código propio en producción.
- Sin evaluación estándar: no hay benchmarks públicos ni mediciones de latencia de inferencia; cualquier uso en producción requiere evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/markhristov/tinystories-llama-25m
- GitHub: https://github.com/markhristov/tinystories-llama
- Notebook de Colab: https://colab.research.google.com/github/markhristov/tinystories-llama/blob/main/TinyStories_Llama_From_Scratch.ipynb
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
