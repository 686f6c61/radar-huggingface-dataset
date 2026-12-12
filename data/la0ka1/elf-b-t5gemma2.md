# la0ka1/ELF-B-T5Gemma2

## Resumen

ELF-B-T5Gemma2 es un modelo de lenguaje de difusión continua desarrollado por la0ka1 (Zekai Zhang y colaboradores) en el marco del artículo *Scaling and Distilling Text Embeddings for Better Diffusibility* (arXiv:2610.01016). A diferencia de los modelos autorregresivos convencionales, ELF (Embedded Language Flow) genera secuencias de embeddings de texto mediante un proceso de difusión continua con flow matching y posteriormente las decodifica a tokens. El modelo no se entrena directamente sobre tokens, sino sobre los embeddings congelados del codificador de T5Gemma-2-270M, lo que lo convierte en un artefacto de investigación sobre espacios latentes de embeddings.

Se trata de la variante "B" de la familia ELF, entrenada sin modificaciones sobre OpenWebText-1024 (secuencias de 1024 tokens) durante 5 épocas con un batch de 512. El checkpoint ocupa aproximadamente 1,1 GB e incluye los pesos promediados por EMA, una configuración reducida y el tokenizador de T5Gemma-2. El muestreo emplea un sampler SDE con guiado por self-conditioning, controlable mediante los parámetros de escala de guiado y número de pasos.

Es relevante ahora porque explora una vía alternativa a la generación autorregresiva (difusión en espacio de embeddings en lugar de tokens), un área de investigación activa. No obstante, el propio autor lo describe como un artefacto de investigación sin uso downstream previsto, con capacidades limitadas a la generación de texto web en inglés sin condicionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión continua (diffusion-language-model) con flow matching sobre embeddings de texto |
| Parametros totales | no disponible (tamano de la variante "B" de ELF; el repo pesa 1,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use (licencia gemma) |
| Formato de pesos | .pt (PyTorch, pesos EMA promediados) |

## Arquitectura y entrenamiento

ELF es un modelo de difusión continua que opera sobre el espacio de embeddings del codificador de T5Gemma-2-270M, que permanece congelado durante el entrenamiento. En lugar de predecir tokens de forma autorregresiva, el modelo aprende un flujo (flow matching) que transforma ruido en una secuencia de embeddings de texto; esos embeddings se decodifican después a tokens. El muestreo se realiza con un sampler SDE y self-conditioning guidance, con dos hiperparámetros principales: la escala de guiado (`--sc`) y el número de pasos o evaluaciones de función (`--nfe`).

El entrenamiento se llevó a cabo sobre OpenWebText-1024 (secuencias de 1024 tokens) durante 5 épocas con un batch de 512. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales de alineación. La innovación técnica central es precisamente el enfoque: estudiar la "difusibilidad" de embeddings de texto escalados y destilados, es decir, hasta qué punto un espacio de embeddings es adecuado como latente para un modelo de difusión. El checkpoint publicado contiene los pesos promediados por EMA junto con una configuración pequeña (tamaño del modelo, dimensión de embedding, longitud de secuencia, vocabulario, tokenizador y media/desviación típica de los embeddings).

## Capacidades

- Generación de texto no condicionada (unconditional) en inglés, con estilo de texto web.
- Generación mediante difusión en espacio de embeddings, no autorregresiva.
- Muestreo controlable mediante escala de guiado (`--sc`) y número de pasos (`--nfe`).
- Decodificación de embeddings a tokens mediante el tokenizador de T5Gemma-2 incluido.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Sin capacidades multilingües: solo inglés.
- Sin visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Investigación sobre difusión en espacio latente de embeddings: el modelo sirve como banco de pruebas para estudiar si los embeddings de texto son un espacio latente adecuado para modelos de difusión, replicando los experimentos del artículo.
- Reproducción de resultados académicos: permite reproducir las métricas de Gen. PPL y entropía del paper sobre OpenWebText-1024 con los parámetros `--sc 1 --nfe 64`.
- Estudio de la relación entre entropía y perplejidad en muestras generadas: útil para analizar cómo varía la calidad (PPL bajo GPT-2-Large) al modificar la escala de guiado y el número de pasos.
- Comparación de paradigmas generativos: sirve para contrastar la generación por difusión continua frente a la autorregresiva (GPT-2-S, GPT-2-Large) en las mismas condiciones de evaluación.
- Exploración de destilación y escalado de embeddings: el modelo forma parte de una colección que estudia cómo escalar y destilar embeddings para mejorar su difusibilidad.
- Docencia y divulgación: ejemplo práctico de un pipeline de difusión de texto completo (entrenamiento, muestreo, evaluación) con código abierto bajo MIT.

## Benchmarks y rendimiento

Evaluación sobre OpenWebText-1024 con muestreo a `--sc 1 --nfe 64`:

| Modelo | Gen. PPL (GPT-2-Large) | Entropia unigrama |
|---|---|---|
| Texto real | 15,4 | 5,43 |
| ELF-B-T5Gemma2 | 38,5 | 5,41 |
| GPT-2-S | 34,1 | 5,45 |

El autor señala que este modelo no alcanza la entropía del texto real en la rejilla de muestreo empleada, y que esta configuración es la de mayor entropía. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,1 GB, por lo que en precisión completa cabría en GPUs de consumo con 4-8 GB, aunque no se documenta el consumo real durante el muestreo.
- GPU recomendadas: no disponible; al ser un modelo de investigación pequeño, una GPU de consumo moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no hay datos publicados.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, aunque no confirmado por el autor.
- Opciones de despliegue: el código oficial del repositorio `diffusing-scaled-text-embeddings` (`sample.py`, `evaluate.py`) con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Paradigma | Parametros | Contexto | Gen. PPL (OWT-1024) | Licencia |
|---|---|---|---|---|---|
| ELF-B-T5Gemma2 | Difusion continua sobre embeddings | no disponible (variante B) | 1024 | 38,5 | Gemma Terms of Use |
| GPT-2-S | Autorregresivo | 124M | 1024 | 34,1 | MIT |
| Texto real (referencia) | — | — | — | 15,4 | — |

No se dispone en la información proporcionada de otros modelos de difusión de texto comparables con especificaciones detalladas.

## Limitaciones y advertencias

- Genera texto web en inglés sin filtrar; puede producir contenido falso o sesgado.
- Es un artefacto de investigación para estudiar embeddings como espacios latentes, no para uso downstream.
- Solo soporta inglés.
- No alcanza la entropía del texto real en la rejilla de muestreo del autor.
- Riesgo de alucinación inherente a un modelo no condicionado y sin alineación documentada.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos y a la Gemma Prohibited Use Policy; el código es MIT, pero los pesos no.
- No es un producto de Google ni está respaldado por Google.
- Sin soporte documentado de tool calling, agentes ni cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/la0ka1/ELF-B-T5Gemma2
- Paper: https://arxiv.org/abs/2610.01016
- Codigo: https://github.com/la0ka1/diffusing-scaled-text-embeddings
- Project page: https://la0ka1.github.io/diffusing-scaled-text-embeddings/
- Coleccion de modelos: https://huggingface.co/collections/la0ka1/diffusing-scaled-text-embeddings-6abd7ff3c91fd70bd749c197
- T5Gemma-2-270M: https://huggingface.co/google/t5gemma-2-270m-270m
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
