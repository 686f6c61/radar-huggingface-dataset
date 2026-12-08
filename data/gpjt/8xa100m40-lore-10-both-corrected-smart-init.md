# gpjt/8xa100m40-lore-10-both-corrected-smart-init

## Resumen

El modelo `gpjt/8xa100m40-lore-10-both-corrected-smart-init` es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (gpjt). Se basa en la arquitectura de GPT-2 presentada en el libro "Build a Large Language Model (from Scratch)" de Sebastian Raschka, pero incorpora una extensión propia denominada LoRE (Low Rank Embeddings), que sustituye las matrices de embeddings y de la cabeza de salida por factorizaciones de bajo rango. La idea original fue sugerida por el usuario AndrewThompson1233 en una discusión de Hugging Face.

El modelo tiene 111.460.096 parámetros reales según el archivo de safetensors, aunque la model card declara 98.877.184 parámetros para la variante sin LoRE y menciona un total de 163M para la versión completa. La discrepancia se explica porque LoRE reduce el número de parámetros al factorizar las matrices de vocabulario. El contexto es de 1.024 tokens, con dimensión de embedding de 768, 12 capas y 12 cabezas de atención multi-cabeza.

Es relevante como experimento de investigación sobre eficiencia en matrices de vocabulario, no como modelo de producción. El propio autor advierte que el modelo es "tonto e ignorante": fue entrenado con aproximadamente 3.260 millones de tokens (unas 20 veces el número de parámetros, la cantidad óptima según Chinchilla para la versión sin LoRE) y no conoce muchos hechos. Su interés es didáctico y experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 con LoRE (Low Rank Embeddings) en embeddings y cabeza de salida |
| Parámetros totales | 111.460.096 (safetensors); la model card declara 98.877.184 para la variante sin LoRE y 163M para la versión completa |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de estilo GPT-2 con 12 capas, dimensión de embedding de 768, 12 cabezas de atención multi-cabeza, sin sesgo en QKV y sin weight tying entre embeddings y cabeza de salida. La innovación principal es LoRE: tanto la matriz de embeddings de tokens como la matriz de la cabeza de salida se representan como producto de matrices de bajo rango con rango 128, lo que reduce el número de parámetros asociados al vocabulario. Esta variante concreta usa inicialización "smart init" en modo "corrected" y tiene LoRE activado tanto en embeddings como en la cabeza de salida.

El entrenamiento se realizó en 8 GPU A100 de 40 GiB en Lambda, con un total de 3.260.252.160 tokens del dataset `gpjt/fineweb-gpt2-tokens` (tokenizado con el tokenizador de GPT-2 sobre FineWeb). Se usó micro-batch de 12, batch global de 96, dropout de 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, y weight decay de 0.01. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base entrenado únicamente con objetivo de modelado de lenguaje causal.

## Capacidades

- Generación de texto autoregresiva en estilo GPT-2, con capacidad limitada de coherencia en ventanas cortas.
- Modelado de lenguaje causal como modelo base, apto para fine-tuning posterior.
- Soporte de `AutoTokenizer`, `AutoModel` y `AutoModelForCausalLM` mediante `trust_remote_code=True`.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües no documentadas; el corpus de entrenamiento (FineWeb) es mayoritariamente inglés.
- No es un modelo de instrucciones ni de chat; no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre eficiencia de parámetros en matrices de vocabulario: sirve para comparar el rendimiento de un GPT-2 con y sin LoRE en embeddings y cabeza de salida, midiendo perplejidad y calidad de generación con distinto rango.
- Reproducción de experimentos de entrenamiento desde cero: el repositorio `gpjt/ddp-base-model-from-scratch` y el notebook de fine-tuning permiten replicar el pipeline con datos propios y comparar configuraciones.
- Fine-tuning educativo: el modelo puede ajustarse en tareas concretas de clasificación o generación de texto corto para demostrar el flujo completo de entrenamiento con transformers.
- Generación de texto creativo de dominio restringido: con temperatura alta (1.4) y top-k 25, como en el ejemplo de la model card, produce continuaciones exploratorias útiles para estudiar el comportamiento de modelos pequeños.
- Base para experimentos de destilación o poda: al ser un modelo pequeño y con licencia Apache 2.0, se puede usar como alumno o como punto de partida para técnicas de compresión.
- Docencia sobre arquitecturas transformer: su tamaño reducido y su código personalizado permiten inspeccionar capa por capa cómo funciona la atención multi-cabeza y la factorización de bajo rango en un modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (111M parámetros × 4 bytes), más activaciones y caché KV para 1.024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para entrenamiento o fine-tuning: A100 de 40 GiB (como en el entrenamiento original), aunque el fine-tuning de inferencia cabe en GPUs consumer de 8 GB o menos.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el código personalizado puede requerir adaptaciones para esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gpjt/8xa100m40-lore-10-both-corrected-smart-init | 111M (safetensors) | 1.024 | Apache 2.0 | GPT-2 con LoRE, modelo base experimental |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Referencia original de la arquitectura, sin LoRE |
| Modelo de Raschka (LLM from Scratch) | ~163M | 1.024 | Según repositorio | Base sin LoRE sobre la que se construye este experimento |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Alternativa moderna pequeña, con instrucciones y contexto mucho mayor |

La comparación con GPT-2 small es la más directa: mismo orden de magnitud de parámetros y misma arquitectura, pero este modelo sustituye las matrices de vocabulario por factorizaciones de rango 128. Frente a modelos modernos como Qwen2.5-0.5B, la diferencia en contexto, datos de entrenamiento y capacidades es enorme; el autor recomienda explícitamente usar modelos serios para trabajo real.

## Limitaciones y advertencias

- El autor advierte que el modelo es "tonto e ignorante": con unos 3.260 millones de tokens de entrenamiento no adquiere conocimiento factual significativo.
- Riesgo alto de alucinación y de generación incoherente, especialmente fuera de ventanas cortas.
- Contexto muy limitado (1.024 tokens), insuficiente para la mayoría de aplicaciones de producción actuales.
- No es un modelo de instrucciones: no sigue instrucciones ni mantiene conversaciones multi-turno de forma fiable.
- Idiomas no documentados; el entrenamiento sobre FineWeb implica un sesgo hacia el inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisarlo antes de usarlo en entornos sensibles.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no es adecuado para producción por su calidad y sus limitaciones de contexto.
- No se documentan cuantizaciones oficiales ni integración con motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-10-both-corrected-smart-init
- Repositorio del autor: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Blog post sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Discusión original que sugirió LoRE: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
