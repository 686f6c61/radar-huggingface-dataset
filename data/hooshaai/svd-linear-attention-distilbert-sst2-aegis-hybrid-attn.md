# Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attn

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attn` es un checkpoint comprimido de un DistilBERT afinado para clasificacion de sentimiento en SST-2, publicado por el usuario Hooshaai. El modelo aplica una factorizacion SVD sobre las capas de atencion mediante un modulo propio denominado `aegis_hybrid_attn`, con el objetivo de reducir el numero de parametros manteniendo la precision de la tarea.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de investigacion sobre compresion de modelos, no de un modelo de proposito general. El checkpoint declara 63.781.394 parametros frente a los 66.955.010 del DistilBERT original, lo que supone una reduccion del 4,74 % (factor de compresion 1,0498x), con una precision reportada del 90,14 % y un F1 de 0,9047 en SST-2.

No debe confundirse con un modelo generativo ni con un LLM: es un clasificador de texto binario (positivo/negativo) derivado de `distilbert/distilbert-base-uncased`, con licencia MIT y sin datos de idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base) con atencion hibrida factorizada por SVD (`aegis_hybrid_attn`) |
| Parametros totales | 63.781.394 (comprimido); 66.955.010 (original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (seq_len de la configuracion de evaluacion); limite nativo de DistilBERT: 512 tokens |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en fp16) |
| Idiomas soportados | no disponible (modelo base en ingles: `distilbert-base-uncased`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,0 GB; libreria `transformers`) |

Otros datos declarados en la model card:

| Metrica de eficiencia | Valor |
|---|---|
| Tasa de compresion | 1,0498x |
| Reduccion de parametros | 4,74 % |
| Reduccion de FLOPs | 0,0 % |
| Capas factorizadas | 6 |
| Capas con fallback | 0 |
| Error medio de reconstruccion | no disponible (`None`) |
| VRAM pico | 464,44 MB |
| Throughput de inferencia | 128.857,85 tokens/s |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66,9 M de parametros. Sobre ese backbone se aplica una factorizacion SVD de las matrices de atencion mediante el modulo `aegis_hybrid_attn`, que sustituye total o parcialmente la atencion estandar por una variante lineal de bajo rango. La configuracion registrada indica `rank: 256`, `asvd_dynamic_rank: true`, umbral de energia 0,95 y umbral de error 0,2, con `aasvd_target_attention_only: true` y `aasvd_fallback_to_original: true`. Se factorizaron 6 capas y ninguna cayo al modo de respaldo.

El proceso de recuperacion tras la compresion consistio en un ajuste de la cabeza de clasificacion (`finetune_mode: head`, `finetune_steps: 200`) mas 50 pasos de recuperacion adicionales, con optimizador AdamW, learning rate 2e-4, weight decay 0,01, batch size 16, precision fp16, semilla 42 y `seq_len` de 128. La configuracion tambien declara parametros de LoRA (rango 16 y 32, alpha 32, dropout 0,05) y `kl_distill: false`, es decir, sin destilacion por divergencia KL. La evaluacion se ejecuto con `max_steps: 1` sobre el split de validacion de GLUE SST-2 y el resultado se marco como `PASS`.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos en ingles, con salida de probabilidad por clase.
- Extraccion de representaciones de texto (embeddings) mediante el encoder subyacente.
- Inferencia de bajo coste: 464,44 MB de VRAM pico y 128.857,85 tokens/s segun la model card.
- Compatibilidad con `transformers` y con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible` en las etiquetas).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo base es uncased en ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios: el modelo clasifica cada texto en positivo o negativo con un F1 de 0,9047 en SST-2, suficiente para agregar puntuaciones por producto o campana.
- Monitorizacion de reputacion en redes sociales: al procesar fragmentos cortos (hasta 128 tokens en la configuracion evaluada) con 464 MB de VRAM, puede desplegarse en una GPU pequena o incluso en CPU para clasificar volumenes altos de mensajes en tiempo casi real.
- Enrutamiento de tickets de soporte: usar la polaridad como senal auxiliar para priorizar conversaciones negativas antes de que las atienda un agente humano.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos con tono negativo antes de alimentar un sistema de analisis posterior, reduciendo el coste computacional del resto del pipeline.
- Baseline de investigacion en compresion de modelos: el checkpoint sirve como punto de comparacion reproducible (semilla 42, configuracion completa publicada) para evaluar tecnicas SVD y de atencion lineal frente al DistilBERT original.
- Clasificacion en el borde (edge): con un repositorio de 0,0 GB y huella de memoria inferior a 500 MB, es viable integrarlo en servicios contenedorizados ligeros o en dispositivos con recursos limitados para tareas de moderacion de tono.
- Etiquetado automatico de corpus para entrenamiento: generar pseudoetiquetas de sentimiento sobre un corpus en ingles y usarlas para preentrenar o afinar clasificadores mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de SST-2 (fecha 2026-09-23, estado `PASS`):

| Metrica | Valor |
|---|---|
| Accuracy | 90,14 % |
| F1 | 0,9047 |
| Precision | 0,9019 |
| Recall | 0,901 |
| Validation loss | 0,3186 |

No se han publicado resultados de benchmarks adicionales (GLUE completo, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se proporciona comparacion con el DistilBERT original sin comprimir, por lo que no es posible cuantificar la perdida exacta de precision atribuible a la factorizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 464,44 MB en pico segun la model card, en fp16 y con `seq_len` de 128.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 y H100. Para lotes grandes, una T4 o L4 es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y exportacion a ONNX o TorchScript no documentada pero tecnicamente viable al ser un encoder estandar. No se declara soporte de llama.cpp ni Ollama, que no aplican a un clasificador de este tipo.
- Latencia y throughput: 128.857,85 tokens/s reportados por el autor; no se especifica el hardware utilizado para esa medicion, por lo que la cifra debe tomarse con cautela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attn | 63,78 M | 128 (evaluado) / 512 nativo | 90,14 % | MIT | Hugging Face |
| distilbert/distilbert-base-uncased (base sin afinar) | 66,96 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos DistilBERT afinados en SST-2 de la comunidad | ~67 M | 512 | no disponible en esta ficha | variable | Hugging Face |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye resultados de referencia de otros modelos. La unica comparacion cuantitativa directa es con el propio DistilBERT base: 4,74 % menos de parametros y 0,0 % de reduccion de FLOPs, lo que sugiere que el beneficio de la compresion es principalmente de huella de memoria y no de coste computacional.

## Limitaciones y advertencias

- Es un clasificador binario de sentimiento en ingles; no genera texto ni responde preguntas.
- El modelo base es `distilbert-base-uncased`, por lo que el rendimiento fuera del ingles no esta garantizado ni documentado.
- La ventana evaluada es de 128 tokens; textos mas largos requeriran truncado o troceado, con posible perdida de informacion.
- La reduccion de FLOPs es del 0,0 %, por lo que no cabe esperar aceleracion de inferencia respecto al modelo original pese a la atencion lineal.
- El error medio de reconstruccion de la SVD no se reporta (`None`), lo que impide evaluar la fidelidad de la aproximacion.
- El checkpoint tiene 1 descarga y 0 likes en el momento de la consulta, y procede de un autor individual sin validacion externa; debe tratarse como artefacto experimental.
- No se especifica el hardware usado para medir el throughput de 128.857,85 tokens/s ni el tamano de lote, por lo que la cifra no es directamente reproducible.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo base DistilBERT tiene su propia licencia Apache 2.0 que conviene verificar en la distribucion.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en dominios distintos de SST-2 (resenas de cine) por falta de datos de generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-aegis-hybrid-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
