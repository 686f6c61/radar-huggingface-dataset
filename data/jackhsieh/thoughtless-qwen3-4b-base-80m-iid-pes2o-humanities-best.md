# JackHsieh/Thoughtless.Qwen3-4B-Base.80M-iid.peS2o-humanities.best

## Resumen

Thoughtless.Qwen3-4B-Base.80M-iid.peS2o-humanities.best es un modelo de lenguaje basado en Qwen3-4B-Base (4.022.468.096 parametros) desarrollado por Jack Hsieh como parte del trabajo de investigacion TRIP (Thoughtful Prediction for Data-Efficient Pretraining, arXiv:2612.05253). Se trata de un modelo resultante de un entrenamiento continuado de preentrenamiento (CPT) estandar, sin modo de razonamiento, sobre una ventana de 80 millones de tokens del dataset peS2o-humanities, con un 25% de documentos de replay procedentes de dclm-replay.32B-tokens.

El modelo sirve como linea base de 2x datos del escenario peS2o-humanities descrito en la seccion 5.2 del articulo TRIP, y su proposito principal es servir de referencia experimental para evaluar tecnicas de prediccion mas eficientes en terminos de datos. No esta pensado como un modelo de produccion generalista, sino como un artefacto de investigacion con hiperparametros ajustados sobre NLL de validacion (2.3841 nats por token).

Su relevancia actual radica en que permite reproducir experimentos de CPT con datos cientificos en humanidades y comparar el efecto de metodologias alternativas de prediccion frente a un CPT convencional de referencia. La licencia Apache 2.0 y el formato de pesos safetensors estandar de transformers facilitan su reutilizacion en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), sin modo de razonamiento |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrenamiento de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de aproximadamente 4,02 mil millones de parametros, y se somete a un CPT estandar sin etiquetas think, sobre `train[:19456]` del dataset peS2o-humanities.train-160M.test-20M. La composicion de entrenamiento incluye un 25% de documentos de replay de dclm-replay.32B-tokens. El entrenamiento se realizo durante 2 epocas (1.622 pasos) con tasa de aprendizaje 7e-6, optimizador AdamW (beta = 0,9, 0,95; epsilon = 1e-8; weight decay 0,01), schedule coseno con 5% de warmup, gradient clipping 1,0, tamano de lote de 32 documentos, longitud de secuencia 4.096 y semilla 0.

La seleccion de hiperparametros (tasa de aprendizaje, proporcion de replay y epocas) se hizo ajustando NLL en validacion, segun el apendice A.6 del articulo. La NLL de validacion publicada es de 2,3841 nats por token. No consta el uso de RLHF ni DPO en la informacion disponible, y el proceso corresponde a un preentrenamiento continuado, no a una fase de alineamiento.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-4B-Base tras el CPT.
- Procesamiento de documentos cientificos y de humanidades, dado el dataset peS2o-humanities empleado.
- Capacidades de codigo y matematicas heredadas del modelo base (no auditadas en la model card).
- Soporte de tool calling y function calling: no documentado en la model card, pero potencialmente heredado de Qwen3-4B-Base; no verificado.
- Razonamiento multi-paso y uso como agente: no disponible en modo de razonamiento explicito (el embudo es "sin thoughts", es decir, sin etiquetas think).
- Capacidades multilingues: limitadas al ingles segun la metadata disponible.
- Capacidad especial: ninguna documentada para este finetune; el modelo es una linea base experimental de TRIP.

## Casos de uso

- Reproduccion de experimentos de CPT en humanidades: cargar el checkpoint en transformers y evaluar NLL sobre el split de test de peS2o-humanities para replicar la linea base de 2x datos del articulo TRIP.
- Ablacion de tecnicas de prediccion eficiente en datos: usar este modelo como referencia frente a variantes con "thoughts" y comparar NLL de validacion (referencia: 2,3841 nats/token).
- Benchmark interno de CPT en corpus cientifico: aplicar el checkpoint a tareas de continuacion de texto y modelado de lenguaje sobre documentos academicos de humanidades.
- Estudio de mezcla de datos con replay: experimentar variaciones de proporcion de replay frente al 25% fijado, midiendo el impacto en NLL.
- Evaluacion de arrastre de capacidades del modelo base: comprobar si el CPT sobre datos de humanidades degrada capacidades previas de Qwen3-4B-Base (codigo, matematicas, conocimiento general).
- Prototipado de asistentes academicos en ingles: uso acotado para resumir o completar texto de humanidades, solo tras validacion de calidad y sesgos, y no como modelo de produccion sin evaluación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrica reportada es la NLL de validacion:

| Metrica | Valor |
|---|---|
| Validation NLL | 2,3841 nats por token |

No hay tablas comparativas con MMLU, HumanEval, GSM8K u otros benchmarks en la material proporcionado, por lo que no se deben inferir numeros.

## Requisitos de hardware

- Tamano del repo: 16,1 GB (pesos safetensors en precision original).
- VRAM estimada para inferencia con pesos BF16/FP16: aproximadamente 8-9 GB; viable en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) cargando en BF16 con solicitud corta.
- VRAM estimada en cuantizacion 4-bit (no publicada por el autor, estimacion orientativa): aproximadamente 3-4 GB; cabe en GPUs como RTX 3060 12 GB o incluso en algunos modelos de 8 GB, sujeta a verificacion.
- GPUs recomendadas para entrenamiento continuado: A100 40/80 GB, H100; para inferencia: A10G, L4, RTX 4090.
- Opciones de despliegue: transformers (biblioteca indicada en el Hub), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM requeririan conversion y no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.80M-iid.peS2o-humanities.best | 4,02 mil millones | no disponible (entrena con 4.096) | NLL 2,3841 nats/token | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen3-4B-Base (modelo base) | 4,02 mil millones | no disponible | no evaluado en este contexto | Apache 2.0 | Hugging Face |
| Variantes TRIP del escenario peS2o-humanities | ~4 mil millones | no disponible | no disponible | Apache 2.0 (presumible) | referenciadas en el articulo |

No se dispone de datos cuantitativos del modelo base ni de las variantes para hacer una comparacion numerica completa. La enlace al paper de TRIP se incluye en la seccion de enlaces.

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: entrenado sobre una ventana de 80 millones de tokens, insuficiente para garantizar robustez en uso generalista.
- Solo ingles: la etiqueta de idioma es `en`; no hay evaluacion multilingue.
- Sesgos y alucinaciones: no documentados en la model card; heredados del modelo base y del corpus peS2o-humanities, no evaluados.
- Sin modo de razonamiento explicito: el modelo se entrena "sin thoughts", por lo que no se esperan mejoras de razonamiento encadenado; no cargar etiquetas think.
- Contexto efectivo no especificado: aunque el entrenamiento usa secuencias de 4.096 tokens, no hay confirmacion de la ventana soportada en inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint es un artefacto experimental sin garantias de calidad ni evaluacion de seguridad.
- Stat amortiguacion: solo 10 descargas y actualizado el 30/12/2026; verificar correspondencia entre el ID `Thoughtless` del Hub y el titulo `standard-CPT` de la model card antes de usarlo como referencia.
- NLL reportada solo en validacion propia del dataset; no comparable directamente con benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.80M-iid.peS2o-humanities.best
- Articulo TRIP (arXiv): https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset peS2o-humanities: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Dataset dclm-replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Ejecucion W&B: https://wandb.ai/latent-thoughts/prestar/runs/wnwi22h4
