# gpjt/jax-with-mha-bias-fw-fwedu-5050

## Resumen

gpjt/jax-with-mha-bias-fw-fwedu-5050 es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (gpjt), siguiendo la arquitectura propuesta por Sebastian Raschka en su libro "Build a Large Language Model (from Scratch)". El modelo reproduce el tamano de GPT-2 small, con 163 millones de parametros, 12 capas, 12 cabezas de atencion y una dimension de embedding de 768. Se trata de un modelo base sin ajuste fino por instrucciones, pensado como experimento educativo y como punto de partida para investigacion sobre entrenamiento de LLM.

La particularidad tecnica de esta variante es que el entrenamiento se realizo en JAX mediante una reimplementacion de caja negra del codigo PyTorch original de Raschka, aunque los pesos se han convertido a un formato compatible con PyTorch para su uso con la libreria transformers. Ademas, el dataset de entrenamiento combina al 50% FineWeb-Edu y FineWeb, a diferencia de otros modelos del mismo autor entrenados solo con FineWeb, lo que forma parte de una serie de experimentos sobre el impacto de la calidad de datos en los pesos resultantes.

El modelo es relevante como referencia didactica y como banco de pruebas reproducible: entrena con aproximadamente 3.260 millones de tokens (el punto Chinchilla-optimal de 20 veces los parametros) en una unica RTX 3090 local. No esta pensado para produccion ni para tareas que requieran conocimiento factual o razonamiento complejo; el propio autor advierte que es "tonto e ignorante" en comparacion con modelos modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 163.009.536 (175.592.448 segun safetensors, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado principalmente con corpus web en ingles: FineWeb y FineWeb-Edu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: 12 capas transformer decoder-only, 12 cabezas de atencion multi-head (MHA), dimension de embedding de 768, contexto de 1.024 tokens, sin QKV bias y sin weight tying entre la capa de embedding y la de salida. El nombre del repositorio sugiere una variante con sesgo en la atencion multi-head ("with-mha-bias"), aunque la model card indica QKV bias: False, una inconsistencia que conviene verificar inspeccionando los pesos. El modelo incluye codigo personalizado (custom_code), por lo que es necesario activar trust_remote_code para cargarlo.

El entrenamiento se realizo en JAX sobre una maquina local con una RTX 3090, usando 3.260.190.720 tokens del dataset gpjt/fw-fwedu-5050-gpt2-tokens, una mezcla 50:50 de FineWeb-Edu y FineWeb tokenizada con el tokenizador GPT-2. Hiperparametros: micro-batch de 6, batch global de 96, dropout 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, weight decay de 0.01. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base puro. La innovacion principal es metodologica: la reimplementacion en JAX del codigo PyTorch de Raschka y la conversion de pesos de vuelta a formato PyTorch.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, con calidad limitada por el tamano y los datos de entrenamiento.
- Completado de texto y continuacion de prompts cortos dentro de la ventana de 1.024 tokens.
- Capacidad de ajuste fino (fine-tuning) sobre tareas especificas, con notebook de ejemplo proporcionado por el autor.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues muy limitadas y no documentadas; el corpus es fundamentalmente ingles.
- No incluye modo thinking, vision ni audio.
- Compatible con AutoTokenizer, AutoModel y AutoModelForCausalLM de transformers.

## Casos de uso

- Experimentacion educativa sobre entrenamiento de LLM: sirve para reproducir el pipeline completo de Raschka (tokenizacion, entrenamiento, evaluacion) y comparar una implementacion JAX con la original en PyTorch.
- Investigacion sobre calidad de datos: al entrenarse con una mezcla 50:50 de FineWeb-Edu y FineWeb, permite estudiar el efecto de la composicion del corpus en los pesos finales frente a variantes entrenadas solo con FineWeb.
- Fine-tuning para tareas acotadas de clasificacion o generacion de texto: con 163M de parametros cabe en una GPU de consumo y el autor proporciona un notebook de entrenamiento supervisado.
- Generacion de texto creativo de baja exigencia: completado de frases, ejercicios de escritura o generacion de texto de relleno en entornos controlados donde no se requiera precision factual.
- Benchmark de infraestructura: modelo pequeno y reproducible para validar pipelines de despliegue (transformers, vLLM, TGI) antes de escalar a modelos mayores.
- Base para ablaciones academicas: punto de partida controlado para comparar tecnicas de entrenamiento (dropout, weight decay, schedules) sin el coste de un modelo grande.
- Docencia y demos interactivas: su reducido tamano permite ejecutarlo en portatiles con GPU modesta para ilustrar el funcionamiento interno de un transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,35 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 3090, RTX 4090, e incluso en CPU para inferencia puntual.
- El entrenamiento original se realizo en una unica RTX 3090 con micro-batch de 6 y batch global de 96.
- Opciones de despliegue: transformers con trust_remote_code (requerido por el codigo personalizado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por token en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gpjt/jax-with-mha-bias-fw-fwedu-5050 | 163M | 1.024 | Apache 2.0 | Entrenado desde cero en JAX, base sin instrucciones |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Referencia original; mas tokens de entrenamiento y mayor calidad |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Entrenado con corpus mas amplio y curado; mejor rendimiento general |
| Pythia-160M (EleutherAI) | 160M | 2.048 | Apache 2.0 | Suite reproducible con checkpoints intermedios para investigacion |

No hay datos de benchmarks publicados para este modelo que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: 163M de parametros y 3.260 millones de tokens no bastan para retener hechos; el autor lo describe explicitamente como "tonto e ignorante".
- Alta propension a alucinaciones y a generar texto incoherente o repetitivo, especialmente con temperaturas bajas o prompts fuera de distribucion.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado principalmente con corpus web en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en entornos sensibles.
- Inconsistencia entre el nombre del repositorio (mha-bias) y la model card (QKV bias: False); verificar los pesos antes de asumir la arquitectura exacta.
- Discrepancia entre el recuento de parametros de la model card (163.009.536) y el de safetensors (175.592.448); no aclarada por el autor.
- No apto para produccion ni para tareas que requieran fiabilidad, razonamiento o conocimiento actualizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no ofrece garantias de calidad para tales fines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fw-fwedu-5050-gpt2-tokens
- Codigo de entrenamiento (JAX): https://github.com/gpjt/jax-gpt2-from-scratch
- Codigo de ejecucion y fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Blog del autor (entrada sobre calidad de datos, anunciada como proxima): https://www.gilesthomas.com/2026/09/why-do-openai-gpt2-weights-beat-mine-5-data-quality
- Libro de referencia de Sebastian Raschka: https://www.manning.com/books/build-a-large-language-model-from-scratch
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
