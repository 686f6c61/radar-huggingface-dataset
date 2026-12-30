# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.peS2o-humanities

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.peS2o-humanities es un modelo de generacion de texto derivado de Qwen/Qwen3-4B-Base mediante entrenamiento continuado (CPT) sobre 40 millones de tokens del corpus peS2o de humanidades. Lo desarrolla Jack Hsieh (con Neil Band, Tengyu Ma y Tatsunori Hashimoto como coautores del paper asociado), y forma parte del proyecto TRIP ("Thoughtful Prediction for Data-Efficient Pretraining", arXiv:2612.05253).

El modelo implementa una innovacion de formato: antes de cada fragmento de 8 tokens del documento se antepone una "nota" con un pensamiento de ronda 1, delimitada por los tokens especiales `<|note|>` y `<|/note|>`, que contiene la clave (los 8 tokens anteriores) y el pensamiento. De esta forma el modelo se entrena para predecir texto condicionado por un razonamiento previo, con el objetivo de mejorar la eficiencia de datos en el preentrenamiento.

Es relevante en el contexto de investigacion sobre preentrenamiento eficiente en datos: con la mitad de tokens que la variante estandar de 80M, alcanza una NLL de validacion de 2.3858 nats por token, ligeramente mejor que la variante estandar de 40M (2.3881) y muy cercana a la de 80M (2.3841). El modelo tiene 4.022.468.096 parametros y una ventana de contexto de 4.096 tokens segun los hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base), con tokens especiales `<|note|>` y `<|/note|>` anadidos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y aplica un CPT sobre el corpus peS2o-humanities (`train[:9728]` del dataset peS2o-humanities.train-160M.test-20M). El formato de entrada es `<|note|>\nKEY:{los 8 tokens anteriores al fragmento}\nTHOUGHT:{pensamiento}\n<|/note|>{documento hasta el fragmento incluido}`. Los pensamientos provienen del dataset TRIP.round-1.thoughts.Qwen3-4B.40M.peS2o-humanities. Se mezcla un 25% de documentos de replay del dataset dclm-replay.32B-tokens.

Hiperparametros: learning rate 3e-6, 2 epocas (812 pasos), AdamW (beta1 0.9, beta2 0.95, epsilon 1e-8, weight decay 0.01), schedule coseno con 5% de warmup, gradient clipping 1.0, batch size de 32 documentos, longitud de secuencia 4.096, semilla 0. Se anadieron los tokens especiales `<|note|>` (id 151669) y `<|/note|>` (id 151670). Este modelo es el predictor final del escenario peS2o humanities de TRIP (seccion 5.2) y su contrapartida de CPT estandar es standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best.

## Capacidades

- Generacion de texto en ingles condicionada por notas de pensamiento previas (formato KEY/THOUGHT).
- Modelado de lenguaje autoregresivo y prediccion de continuaciones de documentos academicos de humanidades.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito mas alla del mecanismo de notas.
- Multilingue: no disponible; solo se declara ingles.
- No se documentan capacidades de codigo ni matematicas especificas.

## Casos de uso

- Investigacion en preentrenamiento eficiente en datos: reproducir o extender los experimentos de TRIP comparando el predictor con pensamiento frente al CPT estandar sobre peS2o.
- Analisis de modelado de lenguaje en dominios academicos: evaluar la NLL del modelo sobre documentos de humanidades para medir el efecto de las notas de pensamiento.
- Experimentos de ablacion: comparar contra standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best y la variante de 80M usando la misma particion de test.
- Fine-tuning posterior para tareas academicas en ingles: usar el modelo como punto de partida para clasificacion o resumen de textos de humanidades, aprovechando el dominio del corpus.
- Estudio del formato de entrada con tokens especiales: investigar como el modelo usa el bloque `<|note|>` en inferencia y si las predicciones se benefician de notas generadas.
- Generacion de textos academicos de dominio (borradores de resumenes o continuaciones) en ingles, con la advertencia de que no hay evaluacion cualitativa publicada.

## Benchmarks y rendimiento

| Modelo | Validation NLL (nats/token) |
|---|---|
| standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best (sin pensamientos) | 2.3881 |
| standard-CPT.Qwen3-4B-Base.80M.peS2o-humanities.best (sin pensamientos, 2x datos) | 2.3841 |
| Este modelo (con pensamientos, 40M) | 2.3858 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; con 4.022 millones de parametros, a FP16 se estima en torno a 8 GB de pesos mas overhead, y a cuantizacion de 8 bits en torno a 4 GB, pero son estimaciones y no datos del autor.
- GPU recomendadas: no disponible en la informacion; no se indican GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no confirmado en la informacion; por tamano es previsible que quepa en tarjetas de 8-16 GB, pero no hay dato oficial.
- Opciones de despliegue: transformers (libreria declarada) y TGI (tag `text-generation-inference` y `endpoints_compatible`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1 predictor (este modelo) | 4,022M | 4.096 | NLL validacion 2.3858 | Apache 2.0 | Hugging Face |
| standard-CPT Qwen3-4B-Base 40M peS2o-humanities | 4,022M (base) | 4.096 | NLL validacion 2.3881 | Apache 2.0 (segun base) | Hugging Face |
| standard-CPT Qwen3-4B-Base 80M peS2o-humanities | 4,022M (base) | 4.096 | NLL validacion 2.3841 | Apache 2.0 (segun base) | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,022M | no disponible | no disponible | Apache 2.0 | Hugging Face |

Nota: las variantes standard-CPT y el modelo base se citan en la model card; no hay datos adicionales de sus fichas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al estar entrenado sobre peS2o de humanidades en ingles, puede reflejar los sesgos del corpus.
- Riesgo de alucinacion: no evaluado; el formato de notas con KEY/THOUGHT no garantiza veracidad.
- Limitaciones de contexto o idioma: solo ingles; contexto de 4.096 tokens segun entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el modelo hereda condiciones del base Qwen/Qwen3-4B-Base; revisar la licencia del base y de los datasets usados.
- Caveat de produccion: el formato de notas usa tokens especiales anadidos (151669, 151670); el tokenizador y la plantilla deben configurarse correctamente. No hay benchmarks de tareas reales, solo NLL. Descargas muy bajas (25) y sin likes, lo que sugiere un modelo puramente de investigacion sin validacion comunitaria.
- Las etiquetas think no se mencionan en la model card; el mecanismo equivalente son los bloques `<|note|>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.peS2o-humanities
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.peS2o-humanities
- Dataset peS2o-humanities: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Contrapartida CPT estandar: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best
- Run de W&B: https://wandb.ai/latent-thoughts/prestar/runs/nui68ily
