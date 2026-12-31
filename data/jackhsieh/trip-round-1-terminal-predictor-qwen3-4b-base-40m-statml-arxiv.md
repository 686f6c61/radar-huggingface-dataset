# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv es un modelo de lenguaje de 4.022 millones de parámetros obtenido mediante preentrenamiento continuado (CPT) sobre Qwen/Qwen3-4B-Base. Lo publica JackHsieh como caso de estudio de TRIP (Thoughtful Prediction for Data-Efficient Pretraining), trabajo firmado junto a Neil Band, Tengyu Ma y Tatsunori Hashimoto. El modelo predice el siguiente fragmento de un documento de estadística y machine learning de arXiv condicionado a una "nota" que contiene los 8 tokens previos y un pensamiento generado en la ronda 1.

La variante "terminal" se entrena con los 9.728 documentos completos de la ventana de entrenamiento de 40M tokens del corpus statML-arxiv, sin reservar documentos para una fase posterior de RL, a diferencia de la variante no terminal. Cada fragmento de 8 tokens se antepone con una nota delimitada por las etiquetas `|note|` y `|/note|`, que se añaden como tokens especiales con los identificadores 151669 y 151670.

Es relevante como evidencia empírica de que un preentrenamiento condicionado por pensamientos sintéticos puede igualar la eficiencia de datos de duplicar el corpus: con 40M tokens alcanza una NLL de validación de 1,2359 nats por token, frente a 1,2388 del CPT estándar con los mismos datos y 1,2356 del CPT estándar con 80M tokens. El modelo se publica bajo licencia Apache 2.0 y en formato safetensors, listo para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (sin datos detallados de capas y cabezas en la información disponible) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y aplica un CPT de 2 épocas (676 pasos) sobre los 9.728 documentos de la ventana de entrenamiento de 40M tokens del dataset statML-arxiv.train-160M.test-20M. El formato de entrada es una nota con los 8 tokens previos al fragmento y el pensamiento de la ronda 1, seguida del documento hasta el fragmento inclusive: `|note|`, `KEY:{8 tokens previos}`, `THOUGHT:{pensamiento}`, `|/note|` y a continuación el texto. Los pensamientos provienen del dataset TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv, generado por el mismo Qwen3-4B-Base antes del entrenamiento.

El entrenamiento usa una proporción de replay del 10% con documentos de dclm-replay.32B-tokens, tasa de aprendizaje 3e-6, AdamW (β = 0,9 y 0,95; ε = 1e-8; weight decay 0,01), esquema coseno con 5% de warmup, recorte de gradiente 1,0, tamaño de lote de 32 documentos, longitud de secuencia 4.096 y semilla 0. No se menciona RLHF, DPO ni otra fase de alineación. La innovación técnica es el condicionamiento por pensamientos generados para predecir el siguiente fragmento de 8 tokens, que el artículo propone como alternativa data-efficient al escalado del corpus.

## Capacidades

- Generación de texto y modelado de lenguaje autorregresivo sobre textos científicos de estadística y machine learning.
- Predicción de fragmentos de 8 tokens condicionada a una nota con contexto previo y pensamiento, que es el modo para el que se entrenó específicamente.
- Finalización y continuación de documentos técnicos en inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento en varios pasos.
- No se documentan capacidades multimodales (visión, audio) ni modo de pensamiento nativo en la interfaz de chat.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma de la model card.

## Casos de uso

- Estudio de métodos de preentrenamiento eficiente en datos: sirve como referencia reproducible con hiperparámetros, semilla y registro de W&B para comparar CPT condicionado por pensamientos frente a CPT estándar en un corpus científico de 40M tokens.
- Investigación en destilación de razonamiento: permite analizar cómo los pensamientos generados por el propio modelo base guían la asignación de probabilidad sobre documentos de arXiv sin etiquetas humanas.
- Modelado de lenguaje científico: generación y continuación de resúmenes o secciones de artículos de estadística y machine learning en inglés, dominio del corpus de ajuste.
- Evaluación de NLL como métrica de calidad: el modelo actúa como predictor de referencia para medir nats por token sobre el split de test del corpus statML-arxiv.
- Base para ajuste posterior supervisado (SFT) en tareas de investigación: al estar en formato transformers y safetensors con licencia Apache 2.0, puede inicializar experimentos de fine-tuning sin restricciones comerciales.
- Línea base en experimentos de ablación: la variante terminal, al consumir todos los documentos de la ventana, permite comprobar el efecto de no reservar datos para RL posterior.

## Benchmarks y rendimiento

| Modelo | Validacion NLL (nats/token) |
|---|---|
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best (sin pensamientos, 40M) | 1,2388 |
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best (sin pensamientos, 80M) | 1,2356 |
| TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv (este modelo) | 1,2359 |

La NLL se calcula en nats por token sobre el split de test, promediando todos los fragmentos excepto el primero de cada documento. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: unos 8 GB para los pesos (4.022 millones de parámetros) más la caché KV, que depende de la longitud de secuencia y del lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 a 5 GB; en 4 bits: alrededor de 2,5 a 3 GB (estimaciones estándar, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 (24 GB) y, en cuantización de 8 o 4 bits, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16/BF16 y en tarjetas de 4 a 6 GB en cuantizaciones de baja precisión.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de ajuste | Licencia | NLL de validacion |
|---|---|---|---|---|---|
| Este modelo (TRIP terminal) | 4B | 4.096 | 40M tokens statML-arxiv + 10% replay | Apache 2.0 | 1,2359 |
| TRIP.round-1-non-terminal | 4B | 4.096 | 40M tokens statML-arxiv (subconjunto de documentos) + 10% replay | Apache 2.0 | No disponible |
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | 4B | 4.096 | 40M tokens statML-arxiv + replay | Apache 2.0 | 1,2388 |
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best | 4B | 4.096 | 80M tokens statML-arxiv + replay | Apache 2.0 | 1,2356 |

## Limitaciones y advertencias

- Sesgos: el ajuste se realiza sobre artículos de estadística y machine learning de arXiv en inglés, por lo que el modelo hereda los sesgos y la distribución lingüística de esa fuente.
- Riesgo de alucinación: el entrenamiento está orientado a modelado de lenguaje de continuación, no a responder preguntas ni a razonamiento fiable; no se ha validado su comportamiento fuera del dominio del corpus.
- Contexto limitado a 4.096 tokens y ausencia de optimizaciones de contexto largo documentadas.
- Idioma: solo inglés; su rendimiento en castellano u otros idiomas no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el artículo y el autor no aportan garantías sobre el comportamiento en producción ni sobre la procedencia y los sesgos de los datasets de entrenamiento.
- Uso previsto de investigación: es un artefacto de caso de estudio (ronda 1, ventana de 40M tokens) y no un modelo instructivo ni un asistente de chat; carece de alineación con instrucciones.
- El formato de entrada espera los tokens especiales `|note|` y `|/note|` (ids 151669 y 151670); usarlo sin esa estructura y sin un pensamiento previo se aparta de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante no terminal: https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Contraparte CPT estándar (40M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Contraparte CPT estándar (80M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best
- Dataset de entrenamiento y test: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de pensamientos (ronda 1): https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Paper TRIP (arXiv:2612.05253): https://arxiv.org/abs/2612.05253
- Registro de entrenamiento en W&B: https://wandb.ai/latent-thoughts/prestar/runs/vit63y1w
