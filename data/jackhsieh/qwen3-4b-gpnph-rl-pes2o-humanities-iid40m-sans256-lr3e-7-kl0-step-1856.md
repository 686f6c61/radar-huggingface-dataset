# JackHsieh/Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856

## Resumen

`Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856` es un checkpoint de Qwen3-4B (4.022.468.096 pesos) publicado por el usuario JackHsieh, resultado de aplicar aprendizaje por refuerzo para que el modelo genere trazas de razonamiento que ayuden a un predictor preentrenado a anticipar los siguientes 8 tokens. Forma parte del trabajo TRIP (Thoughtful Prediction for Data-Efficient Pretraining, arXiv:2612.05253), en su apartado 5.2 dedicado al dominio de humanidades de peS2o.

El modelo no es un asistente conversacional generalista: es un "thinker" de laboratorio que sirve de componente dentro de la configuración TRIP. Su utilidad practica esta ligada al predictor calentado (`TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities`), y su evaluacion se hace en terminos de NLL de validacion sobre documentos de humanidades de peS2o. La relevancia actual reside en que ejemplifica un caso de RL sobre cadenas de pensamiento para reducir datos de preentrenamiento, con mejoras medibles pero pequenas (NLL 2.3872 -> 2.3866 nats por token sobre todos los chunks).

El repo ocupa 65.9 GB y contiene multiples checkpoints o ficheros de cuantizacion; el checkpoint es de licencia Apache 2.0 y esta etiquetado como conversacional y de generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base: Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de generacion en RL: 2.560 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se afina mediante RL on-policy. El recompensador es un predictor preentrenado (`TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities`) que recibe el pensamiento generado por el thinker y predice los siguientes 8 tokens; el objetivo es que las trazas de razonamiento reduzcan el error de esa prediccion. Los documentos de RL son `train[9472:9728]` del dataset `peS2o-humanities.train-160M.test-20M`.

Hiperparametros declarados: tasa de aprendizaje 3e-7, 1.856 pasos de RL, RLOO con 8 muestras por prompt, 64 prompts por paso, sin normalizacion por desviacion tipica ni por longitud, sin penalizacion KL, weight decay 0.01, y una penalizacion de longitud nula hasta 512 tokens por debajo del maximo de generacion que crece linealmente hasta 0.1 en el maximo. El muestreo se hace con "thinking off", temperatura 1.0 y top-p 1.0, usando la plantilla `general-paragraph-nothink-prefill-humanities.jinja`. La evaluacion en validacion pasa de 2.3872 a 2.3866 nats por token en todos los chunks, y de 2.3703 a 2.3695 en la submuestra (uno de cada 32 chunks).

## Capacidades

- Generacion de trazas de razonamiento ("thoughts") diseñadas para reducir la NLL de un predictor preentrenado de 8 tokens.
- Generacion de texto y continuacion de parrafos sobre documentos academicos de humanidades (peS2o).
- Etiquetado como modelo conversacional y de generacion de texto (`text-generation`, `conversational`).
- Compatible con text-generation-inference y endpoints a traves de la libreria transformers.
- Soporte de modo de razonamiento desactivable: la configuracion de referencia usa "thinking off", con etiquetas think gestionadas por la plantilla.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Multilingue limitado a ingles segun la model card.

## Casos de uso

- Investigacion en preentrenamiento eficiente en datos: usar el thinker junto al predictor calentado para cuantificar cuanto ayudan las trazas de razonamiento generadas a la prediccion de contexto, replicando la seccion 5.2 de TRIP.
- Generacion de datos sinteticos de razonamiento: producir trazas que se añadan como preentrenamiento intermedio para dominios academicos con pocos datos, como humanidades.
- Evaluacion de metodos de RL (RLOO, sin KL, penalizacion de longitud): el checkpoint sirve como referencia reproducible con hiperparametros documentados y un W&B asociado.
- Analisis de longitud de pensamiento: estudiar el equilibrio entre longitud de la traza y mejora de NLL, thanks a la penalizacion de longitud configurada y al limite de 2.560 tokens.
- Continuacion de parrafos academicos en ingles: generacion de texto de dominio humanistico con prompts definidos por la plantilla jinja del repositorio.
- Comparativa de checkpoints intermedios: el repo contiene el paso 1856 dentro de una serie de runs etiquetados, util para trazar curvas de aprendizaje y validar la reproducibilidad de TRIP.

## Benchmarks y rendimiento

| Metrica | Antes de RL | Despues de RL (este checkpoint) |
|---|---|---|
| NLL de validacion, submuestra (1 de cada 32 chunks) | 2.3703 | 2.3695 |
| NLL de validacion, todos los chunks | 2.3872 | 2.3866 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la NLL de validacion en el dominio peS2o-humanities.

## Requisitos de hardware

- Inferencia a precision completa (bf16/fp16) con 4.022.468.096 parametros: aproximadamente 8 GB de pesos, mas memoria para KV cache y activaciones; se recomienda reservar 16 GB de VRAM.
- Cabe en GPU de consumo: cabe en RTX 4090 (24 GB) e incluso en tarjetas de 16 GB en bf16; en cuantizaciones de 8 o 4 bits cabria en tarjetas de 12-8 GB, aunque no se ofrecen ficheros cuantizados en la informacion disponible.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100 y L40S para servir con vLLM o TGI con mayor lote y contexto.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados por el autor.
- Latencia y throughput estimados: no disponible; el repo de 65.9 GB sugiere que incluye varios artefactos, pero no se reportan cifras de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B RL thinker) | 4.022.468.096 | no disponible | RL para que las trazas ayuden a un predictor de 8 tokens en peS2o-humanities | apache-2.0 | Hugging Face, 650 descargas |
| Qwen/Qwen3-4B (base) | no disponible en la informacion (modelo base de 4B) | no disponible | asistente generalista multilingue con modo thinking | apache-2.0 | Hugging Face oficial |
| TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities | no disponible | no disponible | predictor calentado recompensador en la configuracion TRIP | no disponible | Hugging Face (JackHsieh) |

La comparativa con alternativas de la misma categoria (thinkers de RL para predicion eficiente) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion acoplado a un predictor concreto: fuera de la configuracion TRIP su comportamiento no esta caracterizado.
- La mejora de NLL es marginal (0.0006 nats por token en el conjunto completo), por lo que puede no justificar su uso fuera de experimentos controlados.
- Entrenado solo en ingles y sobre `train[9472:9728]` de peS2o-humanities: alto riesgo de sobreajuste al dominio y sesgo hacia texto academico de humanidades.
- Riesgo de alucinacion estandar de un modelo de 4B, no evaluado en la model card ni en el articulo segun la informacion disponible.
- Sin datos publicados de sesgos, filtracion de datos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint esta diseñado y documentado como artefacto de investigacion; antes de produccion hay que validar su comportamiento y el de la plantilla jinja asociada.
- El repo de 65.9 GB puede contener ficheros intermedios o duplicados: conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856
- Articulo TRIP (Thoughtful Prediction for Data-Efficient Pretraining): https://arxiv.org/abs/2612.05253
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Rewarder (predictor calentado): https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities
- Dataset de RL: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Plantilla de prompt: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.peS2o-humanities/blob/main/trip/general-paragraph-nothink-prefill-humanities.jinja
- Registro de experimentos en W&B: https://wandb.ai/latent-thoughts/prestar-RL
