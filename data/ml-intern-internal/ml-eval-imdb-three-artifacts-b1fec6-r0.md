# ml-intern-internal/ml-eval-imdb-three-artifacts-b1fec6-r0

## Resumen

`ml-eval-imdb-three-artifacts-b1fec6-r0` es un clasificador binario de sentimiento en ingles obtenido por ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased` sobre la configuracion `plain_text` del dataset `stanfordnlp/imdb` (25.000 resenas etiquetadas para entrenamiento, con 0 = negativo y 1 = positivo). Lo publica la organizacion `ml-intern-internal` como artefacto de evaluacion generado con la herramienta ML Intern, no como un modelo de proposito general.

El modelo resuelve una tarea acotada: asignar una etiqueta de polaridad a una resena de cine en ingles. Su relevancia es practica mas que arquitectonica: sirve como referencia reproducible de un pipeline de fine-tuning con receta documentada (transformers 5.x, learning rate 2e-5, batch size 16, 2 epocas, longitud maxima 256 con truncado y padding dinamico, warmup del 10 %, weight decay 0.01 y precision mixta bf16 sobre A10G) y como banco de pruebas para comparar artefactos de evaluacion.

La arquitectura subyacente es DistilBERT, un transformer encoder destilado de BERT con unos 66 millones de parametros, pensado para clasificacion de secuencias. El contexto efectivo esta limitado a 256 tokens por la configuracion de entrenamiento, muy por debajo de los 512 tokens nativos de la arquitectura base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) con cabeza de clasificacion de secuencia |
| Parametros totales | No disponible en la informacion proporcionada (la arquitectura base DistilBERT ronda los 66 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens efectivos durante el entrenamiento (truncado); arquitectura base admite hasta 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dataset de entrenamiento es exclusivamente en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos aptos para la libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased` y anade una cabeza de clasificacion para dos clases. El ajuste fino se realizo sobre la configuracion `plain_text` de `stanfordnlp/imdb` con 25.000 resenas de entrenamiento. La receta, segun la model card, sigue la guia de la tarea de clasificacion de texto de Hugging Face con transformers 5.x: learning rate 2e-5, batch size 16, 2 epocas, longitud maxima de secuencia de 256 tokens con truncado y padding dinamico, warmup del 10 %, weight decay de 0.01 y precision mixta bf16 sobre GPU A10G.

La evaluacion durante el entrenamiento se hizo sobre un subconjunto aleatorio de 5.000 resenas del split de test de IMDB, y la evaluacion final sobre las 25.000 resenas completas del test. La metrica declarada es accuracy. No se mencionan tecnicas de RLHF, DPO ni innovaciones adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) en resenas de cine en ingles.
- Inferencia con el pipeline `sentiment-analysis` de transformers.
- Entrada de texto hasta 256 tokens con truncado automatico; los textos mas largos pierden informacion.
- No hay soporte documentado de tool calling ni de function calling.
- No hay capacidades de agente, razonamiento multi-paso, generacion de texto ni thinking mode.
- No hay capacidades de vision, audio ni multimodalidad.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los tags del repositorio).

## Casos de uso

- Moderacion y triaje de resenas en plataformas de contenido: clasificar resenas de peliculas en positivas o negativas para priorizar las negativas en colas de atencion, con coste de inferencia minimo gracias al tamano reducido de DistilBERT.
- Analisis de opinion en investigacion academica: replicar o comparar resultados sobre el split de test de IMDB usando la receta documentada y la curva de entrenamiento publicada.
- Etiquetado automatico de resenas en lote: procesar decenas de miles de textos cortos en una sola GPU consumer con un pipeline de transformers.
- Control de calidad de resenas antes de su publicacion: filtrar textos con polaridad extrema para revision humana, integrandolo en una cola de premoderacion.
- Monitorizacion de la recepcion de estrenos: agregar la polaridad de resenas de usuarios para construir un indicador diario de satisfaccion por titulo.
- Baseline en experimentos de fine-tuning: servir de referencia frente a modelos mas grandes o recetas alternativas al evaluar mejoras en clasificacion de sentimiento.
- Filtrado previo en pipelines de datos: descartar resenas con sentimiento determinado antes de alimentar un modelo generativo que requiera menos volumen o un subconjunto equilibrado.

## Benchmarks y rendimiento

La model card declara la metrica `accuracy` y describe que la evaluacion final se realiza sobre las 25.000 resenas del split de test de IMDB, pero no incluye el valor numerico obtenido. No hay datos de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

| Metrica | Valor |
|---|---|
| Accuracy (test completo de IMDB, 25.000 resenas) | No disponible en la informacion proporcionada |
| Accuracy (subconjunto de 5.000 resenas, evaluacion en entrenamiento) | No disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada: para un modelo de la familia DistilBERT en precision fp16 o bf16, el rango habitual es de 0,5 a 1 GB de VRAM para pesos y activaciones con batch pequeno; no hay cifras confirmadas en la informacion disponible.
- GPU recomendadas: no hay recomendaciones en la informacion proporcionada; el entrenamiento se realizo en una A10G.
- GPU consumer: por el tamano de la arquitectura base, cabe con holgura en cualquier GPU consumer moderna (RTX 3060, 4060, 4070, 4090), aunque no esta confirmado explicitamente.
- Opciones de despliegue: transformers con el pipeline `sentiment-analysis`, y, si se dispone de pesos en formato GGUF, llama.cpp u Ollama; la informacion disponible no confirma esos formatos. La etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-intern-internal/ml-eval-imdb-three-artifacts-b1fec6-r0 | No disponible (base DistilBERT) | 256 tokens efectivos | Clasificacion de sentimiento binaria en IMDB | No disponible | Publico en Hugging Face |
| distilbert/distilbert-base-uncased | No disponible en esta ficha (base DistilBERT) | 512 tokens | Modelo base no ajustado para clasificacion | No disponible | Publico en Hugging Face |
| Alternativas ajustadas en IMDB | No disponible | No disponible | Clasificacion de sentimiento binaria | No disponible | No disponible |

No se han proporcionado datos de rendimiento comparado con estas alternativas; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con resenas de cine en ingles; el rendimiento en otros dominios o idiomas es desconocido.
- El truncado a 256 tokens descarta la parte final de resenas largas, lo que puede alterar la polaridad predicha en textos que cambian de tono al final.
- El dataset IMDB contiene sesgos propios de resenas de peliculas de una plataforma concreta; estos sesgos se trasladan al clasificador.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o con polaridad mixta.
- La licencia no esta indicada en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Es un artefacto de evaluacion con 0 descargas y 0 likes; su mantenimiento y soporte no estan garantizados.
- No se proporciona el valor de accuracy en la model card, por lo que no se puede verificar su rendimiento sin ejecutar la evaluacion.
- El identificador incluye la etiqueta "three-artifacts", lo que sugiere un experimento interno con posibles variantes relacionadas; no hay documentacion sobre diferencias entre ellas.
- Los enlaces de la model card apuntan a espacios de Hugging Face de la misma organizacion; su disponibilidad puede no estar garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-b1fec6-r0
- Demo: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-b1fec6-r0-demo
- Panel de curvas de entrenamiento (Trackio): https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-sentiment-trackio
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Evaluacion en el chat de Hugging Face: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20ml-intern-internal%2Fml-eval-imdb-three-artifacts-b1fec6-r0%20on%20the%20full%20IMDB%20test%20split
