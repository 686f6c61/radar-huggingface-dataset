# gpjt/8xa100m40-lore-4-input-only

## Resumen

El modelo `gpjt/8xa100m40-lore-4-input-only` es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (gpjt) a partir del codigo didactico de Sebastian Raschka para su libro "Build a Large Language Model (from Scratch)". Su interes no reside en sus capacidades, deliberadamente limitadas, sino en la tecnica que experimenta: LoRE (Low Rank Embeddings), que sustituye la matriz de embeddings por una factorizacion de bajo rango. En esta variante concreta, LoRE se aplica unicamente a los embeddings de tokens, no a la cabeza de salida, con un rango de 128.

Arquitectonicamente es un transformer decoder clasico de 12 capas, 768 dimensiones de embedding y 12 cabezas de atencion multi-cabeza, con una longitud de contexto de 1.024 tokens. El recuento real de parametros en los pesos safetensors es de 143.526.272, por debajo de los 163M de la variante sin LoRE, lo que refleja el ahorro que introduce la factorizacion de bajo rango en la matriz de vocabulario.

Es relevante como pieza de investigacion reproducible sobre eficiencia de parametros en la capa de embeddings, no como modelo de produccion. El propio autor advierte que es "tonto e ignorante": fue entrenado con aproximadamente 3.260 millones de tokens, el equivalente Chinchilla-optimo para la version sin LoRE, lo que le permite generar texto gramatical pero con un conocimiento factico minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo GPT-2 (12 capas, 768 d_model, 12 cabezas MHA) |
| Parametros totales | 143.526.272 (segun safetensors); 130.943.360 segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (entrenado en precision nativa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (dataset FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por codigo custom) |

## Arquitectura y entrenamiento

El modelo sigue la implementacion de referencia de Raschka: un transformer decoder con 12 bloques, atencion multi-cabeza con 12 cabezas, dimension de embedding 768, sin sesgo en las proyecciones QKV y sin weight tying entre embeddings y cabeza de salida. La innovacion es LoRE: la matriz de embeddings de vocabulario se factoriza como producto de dos matrices de menor rango (rango 128), reduciendo el numero de parametros de esa capa a costa de una perdida de expresividad. En esta variante LoRE esta activo solo en los embeddings de entrada; la cabeza de salida mantiene la matriz completa. La inicializacion "original" se refiere al esquema descrito en el blog del autor.

El entrenamiento se realizo en 8 GPU A100 de 40 GiB en Lambda, con un total de 3.260.252.160 tokens del dataset `gpjt/fineweb-gpt2-tokens` (tokenizado con el vocabulario GPT-2 sobre FineWeb). Hiperparametros: micro-batch 12, batch global 96, dropout 0.0, gradient clipping 3.5, learning rate 0.0014 con schedule, weight decay 0.01. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base puro de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles a nivel de continuacion de texto corto.
- Razonamiento y conocimiento factico muy limitados por el tamano y el volumen de entrenamiento.
- Generacion de codigo: no entrenado especificamente; capacidad residual minima.
- Matematicas: no disponible como capacidad fiable.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas; el corpus FineWeb es mayoritariamente anglofono.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio).
- Fine-tuning: si, el autor publica un notebook de ejemplo para ajuste supervisado.

## Casos de uso

- Investigacion sobre eficiencia de parametros en embeddings: reproducir el experimento LoRE y medir la degradacion de perplejidad frente a la variante sin factorizar, usando el mismo dataset y receta.
- Base para experimentos academicos de preentrenamiento a pequena escala: sirve como punto de partida barato para estudiar dinamicas de entrenamiento (curvas de loss, schedules) sin coste de GPU significativo.
- Fine-tuning de tareas estrechas de continuacion de texto: con 143M parametros se puede ajustar en una sola GPU consumer para tareas de formato fijo o dominio muy acotado.
- Docencia y cursos de LLM: ilustra de forma completa el pipeline GPT-2 (tokenizer, atencion, entrenamiento distribuido con DDP) con pesos reales y codigo abierto.
- Pruebas de infraestructura de inferencia: modelo ligero para validar pipelines de `transformers`, servidores de inferencia o integracion con `trust_remote_code` antes de escalar a modelos mayores.
- Generacion de texto creativo de baja exigencia en entornos offline: por su tamano cabe en CPU y permite demos locales sin GPU.
- Baseline en evaluaciones comparativas: referencia de un LLM "de 2020" para contrastar mejoras de arquitecturas y datos en estudios de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,6 GB de pesos; en fp16/bf16: ~0,3 GB. Con overhead de activaciones y cache KV para 1.024 tokens, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100/H100 no son necesarias y estarian infrautilizadas.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada). No se documentan pesos GGUF, por lo que llama.cpp/Ollama requeririan conversion manual. vLLM y TGI no estan verificados con el codigo custom.
- Latencia y throughput: no disponibles de forma oficial; por tamano, se espera generacion a decenas de tokens por segundo en GPU consumer y varios tokens por segundo en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gpjt/8xa100m40-lore-4-input-only | 143,5M (LoRE en embeddings) | 1.024 | Apache 2.0 | Base GPT-2 con factorizacion de bajo rango; experimental |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Referencia historica; pesos y tokenizer ampliamente soportados |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Entrenado con muchos mas tokens; calidad muy superior en generacion |
| Pythia-160M (EleutherAI) | 160M | 2.048 | Apache 2.0 | Suite de investigacion con checkpoints intermedios |

La comparacion de rendimiento cuantitativo no esta disponible: no hay benchmarks publicados para este modelo, y las diferencias de volumen de entrenamiento (3.260M tokens frente a los cientos de miles de millones de SmolLM o Pythia) hacen esperar una calidad de generacion claramente inferior en tareas abiertas.

## Limitaciones y advertencias

- Conocimiento factico minimo y alta tasa de alucinacion: el autor lo describe explicitamente como "tonto e ignorante".
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin ajuste por instrucciones ni RLHF: no sigue instrucciones de forma fiable; solo continua texto.
- Sesgos heredados de FineWeb sin filtrado adicional documentado; no se han publicado evaluaciones de sesgo.
- Idioma: practicamente solo ingles; el multilingue no esta soportado ni evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion seria.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo.
- Discrepancia entre el recuento de parametros de la model card (130.943.360) y el de los safetensors (143.526.272); conviene verificar en el repositorio antes de planificar recursos.
- No hay garantia de compatibilidad con herramientas de inferencia estandar distintas de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-4-input-only
- Blog del autor sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Repositorio de codigo: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Discusion original que sugirio la idea LoRE: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
