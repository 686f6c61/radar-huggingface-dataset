# gpjt/8xa100m40-lore-1-baseline-disabled

## Resumen

`gpjt/8xa100m40-lore-1-baseline-disabled` es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (usuario `gpjt` en Hugging Face), a partir del codigo de Sebastian Raschka para su libro "Build a Large Language Model (from Scratch)". El modelo forma parte de una linea de experimentos sobre LoRE (Low Rank Embeddings), una tecnica que permite sustituir las matrices de embeddings y de la cabeza de salida por descomposiciones de bajo rango. En esta variante concreta, LoRE esta desactivado tanto en los embeddings como en la cabeza de salida, por lo que actua como linea base de comparacion.

Arquitectura transformer decoder-only clasica de 12 capas, 12 cabezas de atencion multi-cabeza, dimension de embedding de 768 y 163.009.536 parametros segun la model card (175.592.448 segun los safetensors del repo). La longitud de contexto es de 1.024 tokens. El entrenamiento se realizo en 8 GPU A100 de 40 GiB en Lambda con aproximadamente 3.260 millones de tokens del dataset `gpjt/fineweb-gpt2-tokens`, una cantidad cercana al optimo de Chinchilla para la version sin LoRE.

Su relevancia es fundamentalmente educativa y de investigacion: sirve como referencia reproducible para estudiar el efecto de tecnicas de compresion de vocabulario (LoRE) frente a un baseline sin compresion, y como ejemplo de entrenamiento distribuido desde cero con codigo abierto. El propio autor advierte que no debe usarse para trabajo serio por su tamano reducido y su limitado conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 163.009.536 (model card) / 175.592.448 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas, no documentada) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo custom, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 presentada en el libro de Sebastian Raschka: 12 capas transformer, 12 cabezas de atencion multi-cabeza, dimension de embedding de 768, sin sesgo en las proyecciones QKV (`QKV bias: False`) y sin weight tying entre embeddings y cabeza de salida. La innovacion experimental es el soporte opcional de LoRE (Low Rank Embeddings), que descompone las matrices de embeddings y de salida en productos de matrices de bajo rango (rango 128 en esta configuracion). En esta variante concreta, LoRE esta desactivado en ambas matrices y la inicializacion inteligente tambien esta desactivada, por lo que el modelo equivale a un GPT-2 pequeno convencional y sirve como referencia frente a las variantes con LoRE activo.

El entrenamiento se llevo a cabo en 8 GPU A100 de 40 GiB en Lambda, con un total de 3.260.252.160 tokens (objetivo de 3.260.190.720, redondeado al batch completo) del dataset `gpjt/fineweb-gpt2-tokens`. Se uso micro-batch de 12, batch global de 96, dropout de 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, y weight decay de 0.01. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (causal LM).
- Razonamiento limitado y conocimiento factual escaso, coherente con sus 163M de parametros y 3.260M de tokens de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus FineWeb es predominantemente ingles.
- No dispone de modo thinking, vision ni audio.
- Compatible con `AutoTokenizer`, `AutoModel` y `AutoModelForCausalLM` de transformers, y con fine-tuning posterior (hay un notebook de ejemplo en el repositorio).

## Casos de uso

- Linea base de comparacion en experimentos de compresion de vocabulario: sirve para medir la perdida o ganancia de calidad al activar LoRE en embeddings y cabeza de salida frente a esta variante desactivada, con la misma semilla y datos.
- Reproduccion de experimentos de entrenamiento distribuido: el repositorio `gpjt/ddp-base-model-from-scratch` permite replicar el pipeline DDP en 8 A100 y estudiar el efecto de hiperparametros como learning rate, batch global y gradient clipping.
- Fine-tuning educativo: el notebook `hf_train.ipynb` del autor muestra como adaptar el modelo a una tarea concreta; util para cursos y talleres sobre LLM desde cero.
- Generacion de texto de ejemplo en demos y tutoriales: con `pipeline("text-generation")` y `trust_remote_code=True` se puede ilustrar el funcionamiento de un transformer causal sin coste elevado de inferencia.
- Investigacion sobre weight tying y descomposicion de bajo rango: al tener `Weight tying: False` y soporte LoRE, permite aislar el efecto de cada decision de diseno sobre la perplejidad.
- Pruebas de infraestructura de serving: por su tamano (0.7 GB en safetensors) es adecuado para validar pipelines de despliegue (transformers, vLLM, llama.cpp) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para los pesos (175,6M parametros x 4 bytes), mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para entrenamiento el autor uso 8x A100 de 40 GiB, pero la inferencia funciona en RTX 3060, RTX 4090, etc.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte oficial); no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer GPT-2 estandar podria convertirse a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpjt/8xa100m40-lore-1-baseline-disabled | 163M (175,6M segun safetensors) | 1.024 | Apache 2.0 | Hugging Face, requiere `trust_remote_code` | Baseline sin LoRE, entrenado desde cero sobre FineWeb |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado | Referencia historica; mas descargas y ecosistema |
| Variantes LoRE del mismo autor | Variable (menos parametros si LoRE activo) | 1.024 | Apache 2.0 | Hugging Face | Mismo pipeline, con LoRE activado en embeddings y/o cabeza |
| Modelos pequenos modernos (p. ej. Qwen2.5-0.5B) | ~500M | 32.768 | Apache 2.0 | Hugging Face, vLLM, llama.cpp | Mayores capacidades y contexto, recomendados por el propio autor para trabajo serio |

## Limitaciones y advertencias

- Modelo muy pequeno (163M parametros) y entrenado con un numero limitado de tokens: el autor lo describe explicitamente como "dumb and ignorant", con escaso conocimiento factual y razonamiento limitado.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente fuera de las distribuciones vistas en FineWeb.
- Contexto muy corto (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Idiomas no documentados; el corpus de entrenamiento es predominantemente ingles, por lo que el rendimiento en castellano sera previsiblemente pobre.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del autor; conviene revisar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable su uso en produccion real; el autor recomienda modelos como los de Qwen para trabajo serio.
- No se documentan sesgos especificos, pero al entrenarse sobre FineWeb puede heredar sesgos del corpus web.
- Discrepancia entre el recuento de parametros de la model card (163.009.536) y los safetensors (175.592.448); conviene verificar antes de comparar con otras variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-1-baseline-disabled
- Blog post sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Repositorio del proyecto: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Discusion original que sugirio LoRE: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
- Perfil del autor: https://huggingface.co/gpjt
