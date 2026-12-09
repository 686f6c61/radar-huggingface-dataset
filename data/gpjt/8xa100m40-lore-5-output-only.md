# gpjt/8xa100m40-lore-5-output-only

## Resumen

gpjt/8xa100m40-lore-5-output-only es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (gpjt), basado en el codigo de Sebastian Raschka para su libro "Build a Large Language Model (from Scratch)". Se trata de un experimento de investigacion sobre una tecnica denominada LoRE (Low Rank Embeddings), que sustituye la matriz de proyeccion de salida del vocabulario por una factorizacion de bajo rango con el objetivo de reducir el numero de parametros del modelo sin alterar el resto de la arquitectura.

El modelo emplea una arquitectura transformer clasica de 12 capas, dimension de embedding de 768 y 12 cabezas de atencion multi-cabeza, con una longitud de contexto de 1.024 tokens. La variante concreta de esta ficha aplica LoRE unicamente a la cabeza de salida (output head), con rango 128, mientras que los embeddings de tokens se mantienen en su forma original. El resultado es un modelo de aproximadamente 143,5 millones de parametros reales segun los pesos en safetensors.

Su relevancia es fundamentalmente educativa y experimental: permite estudiar el comportamiento de un LLM de "vintage 2020" entrenado con un presupuesto de tokens cercano al optimo de Chinchilla y comparar el efecto de las factorizaciones de bajo rango en el vocabulario. No esta pensado para uso en produccion ni para tareas que requieran conocimiento factual amplio; el propio autor advierte que es "a la vez tonto e ignorante" en comparacion con modelos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 (decoder-only) |
| Parametros totales | 143.526.272 (segun safetensors); 130.943.360 segun model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (no se documentan en la model card) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 descrita en el libro de Raschka: 12 capas transformer, dimension de embedding de 768, 12 cabezas de atencion multi-cabeza, sin sesgo en las proyecciones QKV y sin weight tying entre embeddings y cabeza de salida. La innovacion principal es la aplicacion de LoRE (Low Rank Embeddings) a la cabeza de salida: en lugar de una matriz de proyeccion de dimension 768 x vocab_size, se factoriza en dos matrices de menor rango con rango 128, inicializadas de forma inteligente segun el esquema "original". En esta variante, los embeddings de tokens no usan LoRE.

El entrenamiento se realizo en 8 GPUs A100 de 40 GiB en Lambda, con un total de 3.260.252.160 tokens (el objetivo era 3.260.190.720, exactamente 20 veces el numero de parametros del modelo sin LoRE, redondeado al siguiente batch completo). El dataset es gpjt/fineweb-gpt2-tokens, una tokenizacion de FineWeb con el tokenizador GPT-2. Se uso micro-batch de 12, batch global de 96, dropout 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, y weight decay de 0.01. No se documenta RLHF, DPO ni ajuste por instrucciones; es un modelo base.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (continuacion de prompts).
- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable ni mantiene formato conversacional.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue muy limitada; el entrenamiento sobre FineWeb lo sesga hacia el ingles.
- Sirve como plataforma de experimentacion para fine-tuning y para estudiar el efecto de LoRE en el vocabulario.

## Casos de uso

- Investigacion sobre factorizacion de bajo rango en vocabularios: permite comparar directamente esta variante (LoRE en output head) con la version sin LoRE y con la variante que aplica LoRE tambien a embeddings, usando el mismo dataset y presupuesto de tokens.
- Fine-tuning educativo: el autor proporciona un notebook de ejemplo para ajustar el modelo, util para cursos y tutoriales sobre entrenamiento de LLMs desde cero.
- Generacion de texto de continuacion en demos y prototipos: adecuado para ejemplos de pipeline de Hugging Face con `text-generation` y `trust_remote_code=True`.
- Estudio de eficiencia de parametros: con 143,5 M de parametros reales frente a los 130,9 M declarados, sirve para medir el ahorro (o coste) de la factorizacion en la cabeza de salida.
- Reproduccion de experimentos: el repositorio gpjt/ddp-base-model-from-scratch y el dataset publico permiten replicar el entrenamiento en 8xA100 40 GiB.
- Base para experimentos de tokenizacion: al usar el tokenizador GPT-2 sobre FineWeb, es util para analizar como afecta el vocabulario GPT-2 a la calidad de un modelo pequeno.
- Docencia sobre limitaciones de LLMs pequenos: el propio autor lo presenta como ejemplo de modelo "tonto e ignorante" para ilustrar el impacto del tamano y del presupuesto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (143,5 M parametros x 4 bytes), alrededor de 0,3 GB en fp16/bf16 y menos de 0,2 GB en cuantizacion de 8 bits. No se documentan pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien CPU. El entrenamiento original requirio 8xA100 de 40 GiB.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas o en CPU para inferencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo custom). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al ser un modelo con codigo custom y sin GGUF, su integracion en esos ecosistemas no esta garantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gpjt/8xa100m40-lore-5-output-only | 143,5 M (safetensors) | 1.024 | Apache 2.0 | GPT-2 con LoRE en output head, rango 128 |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Referencia clasica; sin factorizacion de vocabulario |
| Modelo base de Raschka (from scratch) | ~163 M | 1.024 | Segun repositorio | Version sin LoRE sobre la que se construye este experimento |
| Variantes LoRE del mismo autor (embeddings y/o output) | Variable | 1.024 | Apache 2.0 | Permiten aislar el efecto de LoRE en cada componente |

No se dispone de datos de benchmarks que permitan comparar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones, no mantiene formato conversacional y puede generar contenido incoherente o inapropiado.
- Conocimiento factual muy limitado: entrenado con unos 3.260 millones de tokens, el autor lo describe como "tonto e ignorante".
- Riesgo alto de alucinacion en cualquier tarea que requiera hechos.
- Contexto corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos heredados de FineWeb, sin filtrado ni mitigacion documentada.
- Capacidad multilingue practicamente nula fuera del ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el repositorio antes de usarlo en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion por su calidad.
- La discrepancia entre los parametros declarados en la model card (130.943.360) y los reales en safetensors (143.526.272) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-5-output-only
- Blog post sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Repositorio del autor: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Discusion original que sugirio la idea de LoRE: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
- Perfil del autor: https://huggingface.co/gpjt
