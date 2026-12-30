# JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities

## Resumen

TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities es un modelo de lenguaje de 4.022 millones de parametros obtenido mediante continuacion de preentrenamiento (CPT) de Qwen/Qwen3-4B-Base sobre una ventana de 40 millones de tokens del corpus peS2o-humanities (articulos cientificos de humanidades). Lo desarrolla Jack Hsieh como parte del trabajo TRIP (Thoughtful Prediction for Data-Efficient Pretraining), publicado en arXiv 2612.05253. El modelo no es un asistente conversacional al uso: es un predictor de "pensamientos" que actua como componente de arranque en caliente dentro de un esquema de preentrenamiento guiado por notas generadas externamente.

Su relevancia reside en la metodologia: a cada fragmento de 8 tokens del documento de entrada se le antepone una nota estructurada con los 8 tokens previos y un pensamiento producido por Qwen3-4B (antes de RL), delimitada por etiquetas think. El resultado es una mejora muy marginal pero medible en NLL de validacion (2.3872 nats/token frente a 2.3881 sin pensamientos y 2.3841 con el doble de datos).

El modelo se distribuye en formato safetensors bajo licencia Apache-2.0, con soporte nativo en transformers y compatibilidad con endpoints de text-generation-inference. La ventana de contexto efectiva durante el entrenamiento fue de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) con dos tokens especiales adicionales añadidos: etiquetas note de apertura (151669) y cierre (151670) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia usada en entrenamiento); no disponible la ventana nativa maxima del base |
| Tipos de cuantizacion | No disponible en la model card (los pesos se publican en safetensors, habitualmente convertibles a GGUF/AWQ por la comunidad) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-4B-Base, un transformer decoder-only con 4.022 millones de parametros, y le añade dos tokens especiales para delimitar notas (etiquetas note de apertura y cierre). El entrenamiento consistio en continuar el preentrenamiento sobre los documentos `train[:9472]` del dataset peS2o-humanities.train-160M.test-20M (articulos de humanidades, excluyendo los 256 documentos de RL de la ventana de 40M tokens).

Cada chunk de 8 tokens se presento con el siguiente formato de entrada: una nota con clave de los 8 tokens anteriores al chunk, el pensamiento correspondiente (generado por Qwen3-4B antes de RL) y el documento hasta el chunk incluido. Se uso un 25% de documentos de replay procedentes de dclm-replay.32B-tokens. Hiperparametros: learning rate 3e-6, 2 epocas (790 pasos), AdamW (beta = 0,9 y 0,95; epsilon 1e-8; weight decay 0,01), scheduler coseno con 5% de warmup, gradient clipping 1,0, batch size de 32 documentos, longitud de secuencia 4.096 y semilla 0. El modelo hermano sin pensamientos en la misma ventana es standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best; tambien se compara con una variante con el doble de datos (80M).

## Capacidades

- Modelado de lenguaje autoregresivo (next-token prediction) sobre texto en ingles, en particular articulos cientificos de humanidades.
- Prediccion condicionada a notas estructuradas con etiquetas note, apta para ingerir pensamientos precomputados como prefijo de contexto.
- No dispone de modo thinking nativo ni de las capacidades de razonamiento de Qwen3 tras RL: parte de la base sin RL y no se ha alineado con instrucciones.
- No soporta tool calling ni function calling de forma especifica.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue limitado: solo ingles segun los metadatos.
- Capacidades especiales: ninguno publicitado mas alla del formato de notas con etiquetas think.

## Casos de uso

- Investigacion en preentrenamiento data-efficient: el modelo sirve como warmstart predictor que puntua o predice tokens condicionado a notas generadas por otro modelo, permitiendo reproducir el experimento §5.2 del articulo TRIP sobre peS2o-humanities.
- Evaluacion de metodos de thought-augmented pretraining: permite medir el efecto aislado de los pensamientos frente a la variante standard-CPT en la misma ventana de datos (delta de NLL de 0,0009 nats/token).
- Generacion de continuaciones en dominio cientifico-humanistico: util como modelo base para literatura, filosofia o historia si se acepta la ausencia de alineacion instructiva.
- Fine-tuning posterior con anotaciones: el prefix pattern de notas puede reutilizarse para tareas de prediccion o clasificacion token a token sobre corpus academicos.
- Baseline de ablacion arquitectonica: con los tokens especiales 151669/151670 ya presentes, sirve como punto de partida para experimentos de condicionamiento diferencial en el preentrenamiento.
- Analisis de calidad de pensamientos: comparando predicciones con notas reales frente a notas nulas o corruptas se puede auditar la utilidad informativa de los pensamientos generados por Qwen3-4B.
- Estudio de replay mixing: su proporcion del 25% de dclm-replay lo hace util para analizar el trade-off entre datos de dominio y datos de replay durante el CPT.

## Benchmarks y rendimiento

| Modelo | Validation NLL (nats/token) |
|---|---|
| standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best (sin pensamientos) | 2,3881 |
| standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best (sin pensamientos, 2x datos) | 2,3841 |
| TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities (este modelo) | 2,3872 |

Metodologia: NLL en nats por token sobre el split `test`, promediando todos los chunks excepto el primero de cada documento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8 GB de pesos mas estado de KV cache; con contexto de 4.096 tokens y batch pequeno, se recomienda al menos 16 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5 GB; en 4 bits: alrededor de 2,5-3 GB, aunque el autor no publica artefactos cuantizados.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A6000 para batch alto y contexto completo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin problemas en BF16 con batch moderado; en RTX 3090 y RTX 4080 (16 GB) con batch reducido; en GPUs de 8-12 GB solo mediante cuantizacion a 4-8 bits.
- Opciones de despliegue: transformers (libreria de referencia), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles; el modelo no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities | 4,022 B | 4.096 (entrenamiento) | NLL 2,3872 nats/token en peS2o-humanities test | Apache-2.0 | Hugging Face |
| standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best | 4,022 B (base) | 4.096 | NLL 2,3881 | Apache-2.0 | Hugging Face |
| standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best | 4,022 B (base) | 4.096 | NLL 2,3841 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (modelo base original) | 4,022 B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |

Comparado con el base original, el modelo incorpora dos tokens especiales mas y 40M tokens de CPT, pero no se publica NLL del base original en el mismo split. Frente a modelos instructivos del mismo tamano (por ejemplo, variantes Qwen3-4B post-RL), este modelo no esta alineado y no es apto para tareas conversacionales generales.

## Limitaciones y advertencias

- No es un modelo instructivo ni conversacional: carece de alineacion con instrucciones (sin RLHF/DPO mencionado) y puede producir respuestas poco utiles o incoherentes en formatos de chat.
- El formato de entrada esperado es muy especifico (nota con eiqutetas note, clave de 8 tokens y pensamiento); usarlo fuera de ese patron degrada la prediccion.
- Sesgos conocidos: no se documentan, pero hereda los del corpus peS2o (sesgo hacia humanidades academicas y hacia el idioma ingles) y los de Qwen3-4B-Base.
- Riesgo de alucinacion: presente como cualquier modelo de lenguaje; la prediccion es puramente estadistica y no tiene ninguna garantia de veracidad.
- Solo soporta ingles; no hay capacidades multilingues anunciadas.
- Mejora marginal: el delta de NLL frente a la variante sin pensamientos es de 0,0009 nats/token, y sigue por detras de la variante con el doble de datos (2,3841). Puede no compensar el coste de generar y almacenar pensamientos.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; no obstante, el modelo base Qwen3-4B-Base y los datasets derivados deben cumplir sus propias licencias.
- Tamano del repositorio: 18,8 GB; conviene planificar cuantizacion antes del despliegue en produccion.
- Esta es una release experimental de investigacion (43 descargas, 0 likes a fecha de la ficha), sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Articulo TRIP: https://arxiv.org/abs/2612.05253
- Dataset de documentos: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.40M.peS2o-humanities
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Contraparte standard CPT: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best
- Registro de entrenamiento (W&B): https://wandb.ai/latent-thoughts/prestar/runs/k1b23pti
