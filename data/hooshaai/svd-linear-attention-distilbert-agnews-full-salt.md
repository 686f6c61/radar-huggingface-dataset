# Hooshaai/svd-linear-attention-distilbert-agnews-full-salt

## Resumen

`svd-linear-attention-distilbert-agnews-full-salt` es un checkpoint de DistilBERT (`distilbert-base-uncased`) publicado por Hooshaai, orientado a clasificacion de texto en ingles y obtenido mediante una combinacion de factorizacion por descomposicion en valores singulares (SVD) de las proyecciones de atencion y un pipeline de compresion post-entrenamiento denominado "salt". El modelo se presenta como una variante eficiente de DistilBERT con las proyecciones Q, K, V y O descompuestas y una asignacion simetrica de valores singulares (raiz de Sigma) para mantener estabilidad numerica en FP16.

La relevancia practica es la de un experimento de compresion estructurada sobre un backbone ya pequeno (66,9 millones de parametros), con el objetivo de reducir huella de memoria e incrementar el throughput sin degradar la representacion. El repositorio declara validacion (PASS) y una licencia MIT, pero la propia model card deja sin publicar los valores medidos de accuracy, F1, parametros tras la factorizacion, VRAM pico y throughput, por lo que no es posible verificar cuantitativamente la ganancia de compresion ni el impacto en calidad.

Aunque el identificador menciona AGNews y las etiquetas incluyen `dataset:glue`, la model card no documenta el conjunto de evaluacion final ni el numero de clases, y el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta. Se trata, por tanto, de un artefacto experimental de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con proyecciones de atencion factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); numero tras la factorizacion: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (la model card solo menciona estabilidad numerica en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch descargado via `huggingface_hub`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su configuracion base: 6 capas de transformer, 12 cabezas de atencion y 768 dimensiones ocultas, con 66.955.779 parametros en su version densa. Sobre ese backbone se aplica una etapa de factorizacion que descompone las matrices de proyeccion de atencion (Q, K, V y O) mediante SVD, con un rango adaptativo que la model card describe como "subspace truncated" frente al rango completo de 768. El modulo de compresion post-entrenamiento se denomina `salt` y, segun la documentacion, asigna de forma simetrica la raiz cuadrada de los valores singulares para preservar la estabilidad en FP16 sin perder rango de representacion.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. Las etiquetas del repositorio apuntan a `dataset:glue` y el identificador a AGNews, pero la model card no detalla que corpus se uso para el ajuste de clasificacion ni el procedimiento exacto de factorizacion (por ejemplo, si se aplico destilacion tras el truncado o calibracion posterior). Tampoco se describe ninguna innovacion de decodificacion especulativa ni atencion lineal efectiva: el termino "linear attention" del nombre alude a la factorizacion de proyecciones, no a un mecanismo de atencion subcuadratico.

## Capacidades

- Clasificacion de texto en ingles (`pipeline_tag: text-classification`), con salida de logits por clase.
- Extraccion de representaciones de frases y documentos a partir del encoder de DistilBERT.
- Inferencia eficiente en memoria gracias a la factorizacion de las proyecciones de atencion (segun el diseno declarado, no verificado con metricas publicadas).
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles (`text-embeddings-inference`, `endpoints_compatible`).
- Carga mediante `transformers` (`AutoModelForSequenceClassification`) y descarga del checkpoint con `huggingface_hub`.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de noticias por categoria: el modelo esta asociado en el identificador a AGNews, de modo que puede usarse para etiquetar titulares y cuerpos de noticia en un pipeline de ingestion, siempre que se valide la calidad real del checkpoint (no publicada).
- Moderacion de contenido en ingles: clasificacion binaria o multiclase de comentarios y publicaciones con un encoder de 66,9 millones de parametros, adecuado para despliegues de baja latencia en CPU o GPU pequena.
- Enrutado de tickets de soporte: asignacion automatica de incidencias a departamentos o categorias usando la cabeza de clasificacion, con la ventaja de un coste de inferencia reducido frente a modelos generativos.
- Analisis de sentimiento en resenas de producto: ajuste de la cabeza de clasificacion sobre el backbone factorizado para obtener etiquetas de polaridad en lotes grandes.
- Filtrado previo en pipelines RAG: clasificacion rapida de documentos candidatos por tema antes de pasarlos a un modelo generativo, reduciendo el numero de llamadas costosas.
- Deteccion de spam o fraude textual: clasificador ligero integrable en servicios de mensajeria o formularios web, con despliegue via Text Embeddings Inference o un servidor propio de `transformers`.
- Experimentacion academica en compresion de modelos: punto de partida para reproducir la factorizacion SVD con asignacion simetrica de valores singulares y comparar frente al DistilBERT denso original.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos estan sin publicar (`N/A`). Los unicos datos numericos son los del baseline denso y el tamano del modelo:

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructurada de huella |
| Parametros antes | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros despues | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobreconsumo minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la informacion disponible. El ratio de compresion declarado (1,00x) no indica reduccion efectiva alguna, y el estado "PASS" de validacion no viene acompanado de umbrales ni de metricas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. La model card cita 420,0 MB como VRAM pico del baseline denso, pero no publica el valor del modelo factorizado.
- GPU recomendadas: no disponibles. Por tamano (66,9 millones de parametros), el modelo denso equivalente cabe holgadamente en cualquier GPU consumer con 4 GB o mas, incluidas GTX 1650, RTX 3050, RTX 4060 y RTX 4090; esta estimacion se deriva del tamano, no de mediciones del repositorio.
- Cabe en GPU consumer: si, previsiblemente en todas las GPU con al menos 2-4 GB de VRAM en FP32 y menos en FP16, aunque no hay cifras publicadas para la version factorizada.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; Text Embeddings Inference (declarado en las etiquetas); endpoints compatibles. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato `weights.pt` no es directamente compatible con motores que esperan safetensors o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-salt | 66,9 M (antes de factorizar); despues no disponible | no disponible | MIT | Hugging Face, 0 descargas | Factorizacion SVD experimental, metricas sin publicar |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, sin factorizar, con evaluacion publica en GLUE |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder de referencia, mayor coste de inferencia |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Apache 2.0 | Hugging Face | Encoder mas pequeno orientado a embeddings, no a clasificacion directa |

El modelo de Hooshaai comparte backbone con `distilbert-base-uncased`, por lo que la comparacion natural es frente a ese checkpoint: la diferencia es la factorizacion SVD y el pipeline `salt`, cuya ganancia real no puede contrastarse al no publicarse parametros ni metricas posteriores. Frente a BERT base, DistilBERT reduce parametros en torno al 40 % con una perdida de calidad moderada segun la literatura original; frente a MiniLM, el modelo de Hooshaai es aproximadamente tres veces mayor pero esta especializado en clasificacion.

## Limitaciones y advertencias

- Ausencia de metricas verificables: accuracy, F1, parametros tras la factorizacion, VRAM y throughput figuran como `N/A`; no es posible confirmar que la compresion preserve la calidad del baseline.
- Ratio de compresion declarado de 1,00x: no evidencia reduccion de tamano o de coste computacional respecto al modelo denso.
- Solo ingles: el modelo no esta entrenado ni evaluado para otros idiomas, por lo que su uso en castellano no esta respaldado.
- Longitud de contexto no documentada: no se confirma si se mantiene la ventana de 512 tokens de DistilBERT ni como afecta la factorizacion a secuencias largas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificaciones erroneas por sobreajuste al corpus de ajuste, especialmente al no publicarse el conjunto de evaluacion.
- Sesgos: no se documenta analisis de sesgos; al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus web en ingles con el que se entreno el modelo original.
- Formato de pesos `weights.pt`: requiere cargar el state dict manualmente; no es directamente desplegable con motores que esperan safetensors, GGUF o formatos estandar de `transformers`.
- Madurez del artefacto: 0 descargas y 0 likes, sin historial de uso comunitario; la validacion "PASS" es una afirmacion del autor sin umbrales publicados.
- Licencia MIT: permite uso comercial, pero al derivar de DistilBERT conviene revisar tambien las condiciones de la licencia Apache 2.0 del modelo base.
- Fecha de creacion y actualizacion en 2026: el repositorio es muy reciente y puede cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-salt
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Referencia citada en la model card (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin enlace directo disponible)
- Dataset GLUE (etiqueta declarada): https://huggingface.co/datasets/glue
- Paper original de DistilBERT: https://arxiv.org/abs/1910.01108
