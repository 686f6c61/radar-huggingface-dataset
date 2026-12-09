# gpjt/8xa100m40-lore-11-output-only-corrected-smart-init

## Resumen

El modelo `gpjt/8xa100m40-lore-11-output-only-corrected-smart-init` es un modelo de lenguaje causal entrenado desde cero por Giles Thomas (usuario `gpjt` en Hugging Face), basado en la arquitectura GPT-2 de estilo clasico descrita en el libro "Build a Large Language Model (from Scratch)" de Sebastian Raschka. Su interes no reside en su capacidad, sino en su caracter experimental: implementa una variante tecnica llamada LoRE (Low Rank Embeddings), que sustituye la matriz de proyeccion de salida del vocabulario por una factorizacion de bajo rango con inicializacion corregida.

El modelo tiene 143.526.272 parametros reales en safetensors (la model card declara 130.943.360, diferencia atribuible a la matriz LoRE adicional del output head), 12 capas, dimension de embedding de 768, 12 cabezas de atencion multi-cabeza y una longitud de contexto de 1.024 tokens. Se entreno sobre aproximadamente 3.260 millones de tokens del dataset `gpjt/fineweb-gpt2-tokens`, una cantidad cercana al optimo de Chinchilla para un modelo de este tamano.

Es relevante ahora como banco de pruebas reproducible para estudiar el impacto de las factorizaciones de bajo rango en la cabeza de salida de un transformer, y como base para experimentos de fine-tuning o para quienes quieran entender el comportamiento de un LLM de "vintage 2020" a escala pequena. El propio autor advierte explicitamente de que no debe usarse para trabajo serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 (decoder-only) con output head de bajo rango (LoRE) |
| Parametros totales | 143.526.272 (safetensors); la model card declara 130.943.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (no se documentan pesos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Otros datos tecnicos: dimension de embedding 768, 12 cabezas MHA, 12 capas, sin bias en QKV, sin weight tying, LoRE activado solo en el output head con rango 128 e inicializacion "corrected".

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con atencion multi-cabeza clasica (12 cabezas, 768 dimensiones, 12 capas). La innovacion es el uso de LoRE (Low Rank Embeddings) en la cabeza de salida: en lugar de una matriz de proyeccion de vocabulario completa, se emplea una factorizacion de bajo rango de rango 128 con una inicializacion "smart" corregida, disenada para aproximar el comportamiento de la matriz completa al inicio del entrenamiento. En este modelo concreto LoRE esta desactivado para los embeddings de tokens y activado solo para el output head. No hay weight tying entre embeddings y cabeza de salida.

El entrenamiento se realizo en 8 GPU A100 de 40 GiB en Lambda, con un total de 3.260.252.160 tokens del dataset `gpjt/fineweb-gpt2-tokens` (objetivo de 3.260.190.720, exactamente 20 veces el numero de parametros de la version sin LoRE, redondeado al batch completo). Se uso micro-batch de 12, batch global de 96, dropout 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, y weight decay de 0.01. No se documenta RLHF, DPO ni ninguna fase de alineamiento.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, limitada por su tamano y su ventana de contexto de 1.024 tokens.
- Modelo base sin instrucciones: no esta afinado para seguir instrucciones ni para conversar.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento sobre FineWeb sugiere predominancia del ingles.
- No dispone de modo thinking, vision ni audio.
- Sirve como base para fine-tuning supervisado (el repositorio incluye un notebook de ejemplo).

## Casos de uso

- Investigacion sobre factorizaciones de bajo rango: permite comparar directamente el comportamiento de un GPT-2 pequeno con y sin LoRE en el output head, usando el mismo dataset y presupuesto de tokens.
- Fine-tuning educativo: el notebook del repositorio `gpjt/ddp-base-model-from-scratch` permite reproducir el pipeline completo de entrenamiento distribuido en transformers.
- Experimentos de compresion de vocabulario: al reducir la matriz de salida a rango 128, sirve para estudiar el ahorro de parametros y su efecto en la perplejidad.
- Generacion de texto de demostracion: util para ejemplos docentes sobre decodificacion (temperature, top_k) en un modelo pequeno que cabe en cualquier GPU consumer.
- Banco de pruebas de pipelines de inferencia: al ser un modelo de ~0,6 GB, permite validar integraciones con transformers, vLLM o llama.cpp sin coste de infraestructura.
- Estudio de inicializacion de matrices: la variante "corrected smart init" permite analizar como afecta la inicializacion a la convergencia en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos; en fp16, unos 0,3 GB. Con overhead de activaciones y cache KV para 1.024 tokens, cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia puntual; para entrenamiento se usaron 8x A100 de 40 GiB.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o inferiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo custom puede complicar la conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpjt/8xa100m40-lore-11-output-only-corrected-smart-init | 143,5 M | 1.024 | Apache 2.0 | Hugging Face, codigo custom | Output head con LoRE rango 128 |
| GPT-2 small (openai-community/gpt2) | 124 M | 1.024 | MIT | Hugging Face, ampliamente soportado | Referencia clasica, sin LoRE |
| GPT-2 medium (openai-community/gpt2-medium) | 355 M | 1.024 | MIT | Hugging Face | Mayor capacidad, mismo contexto |
| Modelos tipo SmolLM-135M | ~135 M | 2.048 | Apache 2.0 | Hugging Face | Entrenado con muchos mas tokens y alineamiento moderno |

La comparativa con GPT-2 small es la mas directa por arquitectura y tamano; la diferencia principal es la factorizacion LoRE del output head y el uso de un dataset distinto (FineWeb tokenizado en lugar del WebText original). No hay datos de rendimiento publicados para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, no rechaza peticiones daninas y puede generar contenido sesgado o inapropiado.
- Riesgo elevado de alucinacion: el autor lo describe como "dumb and ignorant", con conocimiento factual muy limitado.
- Ventana de contexto de solo 1.024 tokens, insuficiente para la mayoria de aplicaciones practicas.
- Idiomas: no documentados; el entrenamiento sobre FineWeb sugiere un sesgo fuerte hacia el ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para produccion real.
- Discrepancia entre el numero de parametros declarado en la model card (130,9 M) y el real en safetensors (143,5 M), probablemente por la matriz LoRE adicional; conviene verificar el conteo antes de planificar recursos.
- No hay soporte documentado para cuantizacion (GGUF, AWQ, GPTQ) ni para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-11-output-only-corrected-smart-init
- Repositorio de codigo: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Blog post sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Discusion original que sugirio la idea: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
