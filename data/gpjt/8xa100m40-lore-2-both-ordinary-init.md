# gpjt/8xa100m40-lore-2-both-ordinary-init

## Resumen

`gpjt/8xa100m40-lore-2-both-ordinary-init` es un modelo de lenguaje causal de estilo GPT-2 entrenado desde cero por Giles Thomas (gpjt), basado en la implementación didáctica de Sebastian Raschka en su libro "Build a Large Language Model (from Scratch)". Su interés no reside en su capacidad, sino en la técnica que explora: LoRE (Low Rank Embeddings), que sustituye las matrices de embedding de tokens y la cabeza de salida por factorizaciones de bajo rango. En este modelo ambas están activadas con rango 128.

Arquitectura transformer decoder-only clásica de GPT-2 small: 12 capas, dimensión 768, 12 cabezas de atención y contexto de 1.024 tokens. El recuento real de parámetros en safetensors es de 111.460.096, inferior a los 163M del GPT-2 small original precisamente por la compresión de las matrices de vocabulario mediante LoRE.

Es relevante como experimento reproducible y abierto (licencia Apache 2.0) sobre eficiencia en la capa de embedding, un cuello de botella significativo en modelos multilingües con vocabularios grandes. No es un modelo para producción: el propio autor advierte que es "tonto e ignorante" y recomienda modelos serios como los de Qwen para trabajo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 111.460.096 (safetensors); la model card cita 98.877.184 y 163M para la variante sin LoRE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 small: 12 capas, dimensión de embedding de 768, 12 cabezas de atención multi-cabeza, sin sesgo en QKV y sin weight tying entre embedding y cabeza de salida. La innovación es LoRE: tanto el embedding de tokens como la cabeza de salida se representan como producto de dos matrices de bajo rango con rango 128, en lugar de una matriz completa de vocabulario por dimensión. En esta variante la inicialización es "ordinaria" (no smart initialization).

El entrenamiento se realizó desde cero sobre el dataset `gpjt/fineweb-gpt2-tokens`, con 3.260.252.160 tokens procesados, equivalente a unas 20 veces el recuento de parámetros del modelo sin LoRE (objetivo Chinchilla). Se usaron 8 GPU A100 de 40 GiB en Lambda, micro-batch de 12, batch global de 96, dropout 0,0, gradient clipping de 3,5, learning rate de 0,0014 con schedule y weight decay de 0,01. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generación de texto autoregresiva básica en inglés, con calidad limitada por el tamaño y el volumen de entrenamiento.
- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo no documentado; el corpus FineWeb es mayoritariamente anglófono.
- Sin modo thinking, visión, audio ni otras capacidades especiales.
- Sirve como banco de pruebas para fine-tuning y para estudiar el efecto de LoRE en la capa de vocabulario.

## Casos de uso

- Investigación sobre compresión de embeddings: permite medir el impacto de LoRE con rango 128 frente a un GPT-2 small estándar en perplejidad y uso de memoria, usando el mismo corpus de entrenamiento.
- Fine-tuning educativo: el repositorio incluye un notebook de ejemplo para ajustar el modelo en tareas pequeñas de clasificación o generación, útil en cursos sobre LLM.
- Generación de texto creativo de baja exigencia: con temperatura alta (1,4) y top-k 25 produce continuaciones de estilo libre adecuadas para demos y prototipos.
- Estudio de dinámicas de entrenamiento: al ser reproducible con 8 A100 y un dataset público de tokens, sirve para analizar curvas de pérdida y decisiones de hiperparámetros.
- Base para experimentos de destilación o poda: su tamaño reducido (0,4 GB) facilita iterar rápidamente en una sola GPU.
- Evaluación de infraestructura de entrenamiento distribuido: el autor lo generó con DDP sobre 8 GPU; el código del repositorio sirve para replicar pipelines de entrenamiento multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16 o bf16, alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida.
- GPU recomendadas para entrenamiento o fine-tuning: una sola A100, H100 o RTX 4090 es suficiente; el entrenamiento original usó 8 A100 de 40 GiB por paralelismo de datos.
- Despliegue: transformers con `trust_remote_code=True` (requiere código custom); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño, se espera throughput muy alto y latencia de milisegundos en GPU moderna, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpjt/8xa100m40-lore-2-both-ordinary-init | 111,5M (LoRE rango 128) | 1.024 | Apache 2.0 | Hugging Face, código custom |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Hugging Face, transformers estándar |
| GPT-2 small con weight tying | 124M (sin duplicar embedding) | 1.024 | MIT | Ampliamente disponible |
| Modelos pequeños actuales (p. ej. Qwen2.5-0.5B) | ~500M | 32.768 | Apache 2.0 | Hugging Face, ecosistema amplio |

La comparación directa con GPT-2 small es la más pertinente: mismo diseño, menor número de parámetros por LoRE y misma ventana de contexto. Frente a modelos pequeños modernos como Qwen2.5-0.5B, la diferencia en contexto, calidad y soporte de herramientas es de órdenes de magnitud. No se dispone de datos de rendimiento comparativo publicados para este modelo.

## Limitaciones y advertencias

- Calidad muy limitada: el autor lo describe explícitamente como "tonto e ignorante"; no es apto para tareas de producción.
- Riesgo alto de alucinación y de afirmaciones factuales incorrectas por el escaso conocimiento almacenado.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin ajuste instructivo: no respeta instrucciones ni formatos de chat de forma fiable.
- Idiomas: no hay declaración oficial; el entrenamiento con FineWeb favorece el inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código custom antes de usarlo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la baja calidad desaconsejan cualquier despliegue real.
- No se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gpjt/8xa100m40-lore-2-both-ordinary-init)
- [Blog post: Low-rank vocab matrices](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)
- [Repositorio: gpjt/ddp-base-model-from-scratch](https://github.com/gpjt/ddp-base-model-from-scratch)
- [Notebook de fine-tuning](https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb)
- [Dataset: gpjt/fineweb-gpt2-tokens](https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens)
- [Discusión original que sugirió LoRE](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1)
- [Libro de Sebastian Raschka: Build a Large Language Model (from Scratch)](https://www.manning.com/books/build-a-large-language-model-from-scratch)
- [Artículo del autor sobre evaluación de LLM](https://www.gilesthomas.com/2026/01/llm-from-scratch-30-digging-into-llm-as-a-judge)
