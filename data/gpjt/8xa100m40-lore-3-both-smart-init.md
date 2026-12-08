# gpjt/8xa100m40-lore-3-both-smart-init

## Resumen

`gpjt/8xa100m40-lore-3-both-smart-init` es un modelo de lenguaje causal entrenado desde cero por Giles Thomas (usuario `gpjt` en Hugging Face) siguiendo la arquitectura GPT-2 propuesta por Sebastian Raschka en su libro *Build a Large Language Model (from Scratch)*. La peculiaridad del modelo es la incorporación de la tecnica LoRE (Low Rank Embeddings), que sustituye las matrices de embedding de tokens y de la cabeza de salida por descomposiciones de bajo rango, reduciendo el numero de parametros efectivos del modelo.

El modelo tiene 111.460.096 parametros segun los pesos en safetensors, aunque la model card declara 98.877.184 en su configuracion de referencia (la discrepancia probablemente refleja el conteo con las matrices de bajo rango materializadas). Se trata de un transformer denso de 12 capas, dimension de embedding 768 y 12 cabezas de atencion multi-cabeza, con una longitud de contexto de 1.024 tokens. La licencia es Apache 2.0.

El interes de este modelo no es su rendimiento, sino su valor como experimento reproducible: el autor lo presenta explicitamente como un banco de pruebas para estudiar el efecto de LoRE en modelos pequenos entrenados con un presupuesto tipo Chinchilla (~20 tokens por parametro). Es relevante para investigadores que quieran replicar o extender el estudio de factorizaciones de bajo rango en vocabularios y cabezas de salida, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 con LoRE (Low Rank Embeddings) opcional en embeddings y cabeza de salida |
| Parametros totales | 111.460.096 (pesos safetensors); 98.877.184 declarados en la model card |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (no se documentan versiones GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por codigo custom) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: 12 capas transformer con atencion multi-cabeza (12 cabezas), dimension de embedding 768, sin sesgo en las proyecciones QKV y sin weight tying entre embedding y cabeza de salida. La innovacion es LoRE: tanto la matriz de embedding de tokens como la matriz de la cabeza de salida se factorizan en dos matrices de bajo rango con rango 128, con una inicializacion "smart" (original) descrita en el blog del autor. Esto reduce el numero de parametros efectivos respecto a un GPT-2 equivalente con vocabulario completo.

El entrenamiento se realizo en 8 GPU A100 de 40 GiB en Lambda, sobre 3.260.252.160 tokens del dataset `gpjt/fineweb-gpt2-tokens` (aproximadamente 20 veces el numero de parametros del modelo sin LoRE, siguiendo la receta Chinchilla). Se uso micro-batch de 12, batch global de 96, dropout 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule y weight decay de 0.01. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (dominio de FineWeb).
- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene dialogos de forma fiable.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingues limitadas y no documentadas; el corpus de entrenamiento es mayoritariamente ingles.
- No incluye modo thinking, vision ni audio.
- Sirve como base para fine-tuning experimental (el autor publica un notebook de ejemplo).

## Casos de uso

- Investigacion sobre factorizacion de bajo rango: comparar el rendimiento de este modelo con un GPT-2 equivalente sin LoRE para medir el impacto de la reduccion de parametros en embeddings y cabeza de salida.
- Reproduccion de experimentos academicos: replicar el pipeline de entrenamiento en 8xA100 descrito en la model card para estudiar recetas Chinchilla en modelos pequenos.
- Fine-tuning educativo: usar el notebook del autor para ensenar tecnicas de ajuste supervisado sobre modelos GPT-2 pequenos.
- Generacion de texto de dominio especifico tras fine-tuning: al ser un modelo base de ~100M parametros, puede ajustarse para completar texto en un corpus concreto (por ejemplo, documentacion tecnica) con requisitos de hardware minimos.
- Banco de pruebas de tecnicas de inicializacion: evaluar el efecto de la "smart initialization" de LoRE frente a inicializaciones aleatorias en tareas de language modeling.
- Estudio de eficiencia de parametros: analizar la relacion entre rango de LoRE, calidad de generacion y tamano del checkpoint en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16/bf16 (111M parametros), y menos de 0,5 GB en cuantizacion de 8 bits si se generara una version cuantizada (no publicada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien CPU.
- Cabe holgadamente en GPU consumer y en entornos integrados.
- Opciones de despliegue: `transformers` con `pipeline` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el codigo custom y la ausencia de GGUF lo dificultan).
- Latencia y throughput: no disponibles; por tamano, se espera inferencia en milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpjt/8xa100m40-lore-3-both-smart-init | ~111M (98,9M declarados) | 1.024 | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| GPT-2 (124M, OpenAI) | 124M | 1.024 | MIT | Ampliamente disponible, ecosistema maduro |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | Hugging Face, integracion estandar |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, muy optimizado |

La comparativa de rendimiento con estos modelos no esta disponible en la informacion proporcionada. En la practica, este modelo es un experimento de investigacion y no compite en calidad con GPT-2, SmolLM o Qwen2.5.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no es adecuado para tareas de asistente, dialogo o seguimiento de instrucciones sin fine-tuning previo.
- Conocimiento factual muy limitado: el autor lo describe como "dumb and ignorant" y advierte de que no conoce muchos hechos.
- Riesgo alto de alucinacion en generacion abierta.
- Contexto corto (1.024 tokens) que limita tareas de contexto largo.
- Idiomas: entrenado sobre FineWeb, predominantemente en ingles; el rendimiento en castellano es incierto y no documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar antes de usar en entornos sensibles.
- No hay versiones cuantizadas publicadas ni soporte documentado en runtimes de inferencia optimizados.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin evaluacion previa.
- Sesgos: no documentados por el autor; al entrenarse sobre FineWeb, puede heredar sesgos del corpus web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/8xa100m40-lore-3-both-smart-init
- Repositorio de codigo: https://github.com/gpjt/ddp-base-model-from-scratch
- Blog del autor sobre matrices de vocabulario de bajo rango: https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens
- Discusion original que sugirio LoRE: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1
- Libro de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
