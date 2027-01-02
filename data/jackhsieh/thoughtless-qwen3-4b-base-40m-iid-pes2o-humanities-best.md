# JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best

## Resumen

Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best es un checkpoint experimental de Qwen3-4B-Base obtenido mediante "continued pretraining" (CPT) estándar sobre una ventana de 40 millones de tokens del subconjunto de humanidades del corpus peS2o. Lo desarrolla Jack Hsieh (junto con Neil Band, Tengyu Ma y Tatsunori Hashimoto en el artículo asociado) como la linea base "sin pensamientos" del escenario peS2o-humanities del trabajo TRIP (Thoughtful Prediction for Data-Efficient Pretraining).

Se trata, por tanto, de un modelo de 4.022 millones de parametros con arquitectura Qwen3 (transformer decoder-only denso), derivado por ajuste fino del modelo base Qwen/Qwen3-4B-Base. Su relevancia es metodologica: sirve como referencia controlada para medir la contribucion de tecnicas de prediccion "pensada" frente a un CPT convencional sobre el mismo presupuesto de datos. No es un modelo pensado para produccion, sino para experimentacion en investigación de preentrenamiento eficiente en datos.

La ficha refleja el hecho de que se trata de un artefacto de investigación con información limitada: la model card solo documenta hiperparametros de entrenamiento y NLL de validacion, sin benchmarks de tareas, sin idiomas declarados y sin detalles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3), segun el modelo base Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la model card (longitud de secuencia usada en entrenamiento: 4.096 tokens) |
| Tipos de cuantizacion | No disponible; el repo solo distribuye pesos en safetensors sin cuantizaciones publicadas |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. El finetune se realiza mediante CPT convencional, sin las tecnicas de "thoughtful prediction" del trabajo TRIP, sobre la ventana de entrenamiento de 40 millones de tokens del dataset peS2o-humanities (`train[:9728]` de JackHsieh/peS2o-humanities.train-160M.test-20M).

Detalles de entrenamiento documentados: proporción de replay del 25% con documentos del dataset JackHsieh/dclm-replay.32B-tokens; learning rate de 3e-6; 2 épocas (812 pasos); optimizador AdamW (β=0,9 y 0,95; ε=1e-8; weight decay 0,01); schedule coseno con 5% de warmup; gradient clipping de 1,0; batch de 32 documentos; longitud de secuencia de 4.096 tokens; semilla 0. La selección de learning rate, proporción de replay y épocas se hizo sobre NLL de validación (apéndice A.6 del artículo). No se reporta uso de RLHF, DPO ni otras técnicas de alineación posteriores; el proceso es puramente de preentrenamiento continuado.

El resultado de validación publicado es una NLL de 2,3881 nats por token sobre el conjunto de validación del escenario.

## Capacidades

- Generación de texto autorregresiva en ingles, heredada de Qwen3-4B-Base.
- Capacidad base de razonamiento, matemáticas y generación de código propia de un modelo Qwen3 de 4B, aunque el checkpoint es objeto de investigación y no se aportan evaluaciones que las verifiquen tras el CPT.
- Modelado de dominio: el ajuste sobre peS2o-humanities orienta la distribución hacia texto academico de humanidades.
- Soporte multilingüe limitado: la model card declara solo `en` como idioma.
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades de visión o audio en la información disponible.
- No se documenta modo "thinking" ni etiquetas think en esta variante; de hecho, es la linea base del estudio definida explicitamente como CPT "sin pensamientos".

## Casos de uso

- Investigación en preentrenamiento eficiente en datos: usar este checkpoint como linea base controlada (CPT sin "thoughts") frente a variantes "thoughtful" de TRIP sobre el mismo corpus y presupuesto de tokens.
- Reproducibilidad de experimentos: verificar la NLL de validación publicada (2,3881 nats/token) con los mismo hiperparametros y datasets, sirviendo de ancla para nuevos estudios.
- Evaluación de NLP especializado en humanidades: analizar cómo un CPT sobre peS2o-humanities desplaza la distribución de un Qwen3-4B-Base en corpus academicos de humanidades.
- Ablaciones de replay data: comparar el efecto de variar la proporción de replay (aquí 25%) cambiando el dataset dclm-replay, manteniendo este modelo como referencia.
- Fine-tuning posterior en tareas especificas: partir de un checkpoint adaptado al dominio humanidades como punto de partida para SFT en tareas academicas (resumen, Q&A sobre papers).
- Estudio de catastrophic forgetting: medir qué capacidades generales de Qwen3-4B-Base se degradan o se preservan tras 40M tokens de CPT puro sin alineación.
- Docencia y divulgación: ilustrar en cursos de ML el papel de los checkpoints intermedios y de la comparación de NLL como métrica de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de evaluación es la NLL de validación de 2,3881 nats por token.

| Metrica | Valor |
|---|---|
| Validation NLL | 2,3881 nats/token |
| MMLU, HumanEval, GSM8K u otros | No disponibles |

## Requisitos de hardware

- VRAM estimada en inferencia (no publicada, estimación por tamano): en bfloat16/fp16, ~8 GB de pesos más overhead de activaciones y KV cache, en torno a 10-12 GB para contextos moderados; en cuantización 8 bits ~4-5 GB; en 4 bits ~2,5-3,5 GB.
- GPU recomendadas: cualquier GPU de 12 GB o más para fp16 (RTX 3060 12GB, RTX 4070, A10, L4, A100, H100). En 4/8 bits cabe en GPUs de 8 GB (RTX 3070/4060) y posiblemente 6 GB según implementación.
- Cabe en consumer GPU: sí, en RTX 3090, RTX 4090, RTX 3060/3070/4060 con cuantización, y en RAM del sistema usando llama.cpp si se convierte a GGUF (no se publican pesos GGUF).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (según los tags), vLLM y llama.cpp/Ollama mediante conversión propia desde safetensors.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best (este) | 4,02 B | No disponible (seq. entrenamiento 4.096) | NLL 2,3881 en validacion peS2o-humanities | Apache 2.0 | Hugging Face (68 descargas) |
| Qwen/Qwen3-4B-Base | ~4 B | Segun Qwen3 (no verificado en esta busqueda) | Benchmark general de Qwen3, no aplicable directo al dominio peS2o | Apache 2.0 | Hugging Face oficial Qwen |
| Otros checkpoints CPT de TRIP sobre peS2o-humanities | ~4 B | No disponible | Variantes "thoughtful" a comparar en el articulo | Apache 2.0 | Presumiblemente en la coleccion del mismo autor (no verificable en esta busqueda) |

No se dispone de benchmarks comparables en la información proporcionada para alternativas de la misma categoria; la comparación efectiva debe hacerse frente al propio Qwen3-4B-Base y a las variantes del paper TRIP.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio de CPT con 40M tokens, no una versión final alineada; puede presentar comportamientos bruscos, repetición o baja instrucción implícita.
- Solo inglés declarado: no hay evidencia de capacidades en castellano u otros idiomas tras el CPT.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad ni de seguridad.
- Sesgos: el corpus peS2o-humanities es academico y en inglés, lo que puede introducir sesgos de dominio y de registro; no hay auditoría de sesgos en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint hereda la licencia y debería evaluarse su idoneidad comercial (probablemente baja) antes de desplegar.
- Sin cuantizaciones oficiales ni documentación de hardware: cualquier conversión (GGUF, AWQ, GPTQ) debe hacerse manualmente y verificarase su calidad.
- Contexto de entrenamiento de 4.096 tokens: aunque Qwen3 soporta más, el CPT se realizó con esta ventana, lo que puede degradar el comportamiento en contextos mayores.
- Hiperparametros elegidos sobre NLL de validación del mismo escenario: riesgo de sobreajuste al conjunto de validación en la selección de configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Paper TRIP (Thoughtful Prediction for Data-Efficient Pretraining): https://arxiv.org/abs/2612.05253
- Dataset de entrenamiento peS2o-humanities: https://huggingface.co/datasets/JackHsieh/peS2o-humanities.train-160M.test-20M
- Dataset de replay dclm-replay.32B-tokens: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Ejecucion W&B (run n0qumxfq): https://wandb.ai/latent-thoughts/prestar/runs/n0qumxfq
