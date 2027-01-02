# JackHsieh/TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv

## Resumen

TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv es un modelo de lenguaje de 4.022.468.096 parametros derivado de Qwen/Qwen3-4B-Base mediante preentrenamiento continuado (CPT por sus siglas en ingles) sobre un ventana de entrenamiento de 40 millones de tokens del dominio stat.ML, autorado por JackHsieh y publicado bajo licencia Apache 2.0.

Forma parte del ablation de "filler thoughts" del trabajo TRIP (Thoughtful Prediction for Data-Efficient Pretraining, arXiv:2612.05253, Apendice B.3) de Hsieh, Band, Ma y Hashimoto. En esta variante se antepone un "thought" de relleno a cada fragmento de 8 tokens, como control experimental para evaluar el aporte de la informacion contextual repetida frente a la prediccion estandar.

Su relevancia es fundamentalmente metodologica: no es un modelo para produccion, sino un artefacto de investigacion que permite comparar el efecto de distintas formulaciones de "thoughts" en la eficiencia de datos durante preentrenamiento continuado, con un NLL de validacion de 1.2394 nats por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base, no MoE) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (tag de model card: en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y se somete a preentrenamiento continuado (CPT) sobre los primeros 9.728 documentos del split `train` del dataset JackHsieh/statML-arxiv.train-160M.test-20M (ventana de 40M tokens). Se le anaden dos tokens especiales, `<|note|>` (id 151669) y `<|/note|>` (id 151670), y se define un formato de entrada en el que se inserta un "thought" de relleno antes de cada fragmento de 8 tokens: `<|note|>{los 8 tokens anteriores al fragmento, repetidos 32 veces}<|/note|>{documento hasta el fragmento inclusive}`.

El thought de relleno proviene del dataset JackHsieh/TRIP.filler-ablation.thoughts.key-repeat.40M.statML-arxiv. Se aplica un 10% de replay con documentos de dclm-replay.32B-tokens. Hiperparametros: learning rate 3e-6, 2 epocas (676 pasos), AdamW (beta 0,9 y 0,95; epsilon 1e-8; weight decay 0,01), scheduler coseno con 5% de warmup, gradient clipping 1,0, batch size de 32 documentos, longitud de secuencia 4.096 y semilla 0.

## Capacidades

- Generacion de texto autoregresiva al estilo de Qwen3-4B-Base.
- Prediccion condicionada a contexto previo etiquetado mediante los tokens especiales `<|note|>` y `<|/note|>`.
- Uso como modelo de referencia experimental para evaluar formulaciones de "thoughts" en CPT.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles de forma documentada en la informacion proporcionada (heredadas, si acaso, del modelo base Qwen3-4B-Base, pero sin validacion especifica en esta ficha).
- Capacidades multilingues: no disponibles (la model card declara unicamente ingles).

## Casos de uso

- Investigacion en preentrenamiento eficiente en datos: comparar el efecto de "filler thoughts" frente a otras variantes de thoughts (key-repeat, etc.) usando el NLL de validacion (1.2394 en esta ejecucion) como metrica.
- Ablaciones controladas en NLP academico: servir como condicion base en experimentos de la familia TRIP para aislar la contribucion del contenido del thought frente al formato `<|note|>...<|/note|>`.
- Reproducibilidad de articulos: permite reproducir la Tabla del Apendice B.3 de arXiv:2612.05253 ejecutando el mismo protocolo de evaluacion por NLL sobre el split test de statML-arxiv.
- Analisis de formatos de prompt con tokens especiales: estudiar como el modelo interpreta la estructura `<|note|>` y `<|/note|>` en tareas de continuacion de texto en dominio stat.ML.
- Experimentos de scaling de ventana de entrenamiento: confrontar esta ejecucion de 40M tokens con su contrapartida standard-CPT y con la de 80M tokens para analizar la curva de eficiencia.
- Desarrollo de metodologias de CPT en dominio especifico: usar la configuracion completa (lr 3e-6, 2 epocas, replay 10% sobre dclm-replay) como plantilla para nuevos fine-tunings continuados de Qwen3-4B-Base en dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la NLL de validacion sobre el split `test` (promedio de todos los fragmentos excepto el primero de cada documento):

| Modelo | Validation NLL (nats/token) |
|---|---|
| Without thoughts (standard-CPT 40M) | 1.2388 |
| Without thoughts, 2x data (standard-CPT 80M) | 1.2356 |
| This model (filler thoughts, 40M) | 1.2394 |

## Requisitos de hardware

- VRAM estimada: en bf16/fp16, los 4.022.468.096 parametros ocupan aproximadamente 8 GB solo de pesos, mas activaciones y KV cache para 4.096 tokens; presupuesto realista de 10-16 GB segun lote.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX A6000; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16.
- Cabe en consumer GPU: si, en GPUs de 16 GB o mas en bf16; en fuentes de cuantizacion de 8 bits, en GPUs de 10-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference, endpoints compatibles; vLLM, llama.cpp u Ollama no estan documentados para este artefacto en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv | 4.022.468.096 | 4.096 | apache-2.0 | NLL 1.2394 con thoughts de relleno |
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | derivado de Qwen3-4B-Base | 4.096 | apache-2.0 | NLL 1.2388 sin thoughts |
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best | derivado de Qwen3-4B-Base | 4.096 | apache-2.0 | NLL 1.2356 sin thoughts, 2x datos |
| Qwen/Qwen3-4B-Base (modelo base) | ~4B | no disponible en esta ficha | apache-2.0 | Punto de partida de todos los CPT anteriores |

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo esta entrenado para continuacion en dominio stat.ML, no como asistente de uso general.
- Sesgos: no documentados; el sesgo principal sera el derivado de Qwen3-4B-Base y de los datos statML-arxiv y dclm-replay.
- Idioma: la model card declara solo ingles; no hay datos de evaluacion multilingue.
- Formato: el modelo espera tokens especiales `<|note|>` y `<|/note|>` en la entrada. Usarlo sin esos tokens puede degradar la prediccion de forma sustancial.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion conviene revisar las condiciones del modelo base y de los datasets empleados (statML-arxiv, dclm-replay) antes de reutilizarlo.
- Uso en produccion: desaconsejado; se trata de una condicion de ablation sin evaluacion de seguridad, robustez o calidad conversacional.
- Numero de descargas bajo (83) y creado en noviembre de 2026; disponibilidad de artefactos derivados (GGUF, quantizadas) no consta.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.filler-ablation.thoughts.key-repeat.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Contrapartida standard-CPT 40M: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Contrapartida standard-CPT 80M: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best
- Paper TRIP: https://arxiv.org/abs/2612.05253
- W&B run: https://wandb.ai/latent-thoughts/prestar/runs/b9a3p5uy
