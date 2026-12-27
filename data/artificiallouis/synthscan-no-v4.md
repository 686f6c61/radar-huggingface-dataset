# artificiallouis/SYNTHSCAN-NO-v4

## Resumen

SYNTHSCAN-NO-v4 es un clasificador de texto en noruego (bokmal `nb` y nynorsk `nn`) desarrollado por artificiallouis, orientado a la deteccion de texto generado por IA en el marco del proyecto SYNTHSCAN. Se construye mediante fine-tuning sobre el encoder multilingue `FacebookAI/xlm-roberta-large`, que aporta el conocimiento multilingue subyacente, y aparece ademas referenciado el modelo `intfloat/multilingual-e5-large` como base adicional en los metadatos de la ficha de Hugging Face.

El modelo resuelve una tarea concreta de clasificacion binaria o de puntuacion de autoria sintetica: distinguir text escrito por humanos de texto generado por modelos de lenguaje en las dos variantes estandar del noruego. Es relevante ahora porque las herramientas de deteccion existentes estan mayoritariamente entrenadas y calibradas para ingles, y los idiomas escandinavos de menor volumen de datos presentan un rendimiento pobre cuando se usan detectores anglosajones sin adaptacion.

La ficha de Hugging Face lo marca explicitamente como `deprecated` y con licencia de investigacion (`synthscan-research`), por lo que debe considerarse una version en fin de ciclo experimental y no un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) para clasificacion de secuencias |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa large tiene aproximadamente 560 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (repo en safetensors/pytorch; sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Noruego bokmal (`nb`) y nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia diferente a las estandar, con acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |
| Tarea / pipeline | `text-classification` |
| Tamano del repositorio | 0,2 GB |
| Modelo base | FacebookAI/xlm-roberta-large (finetune); referencia tambien a intfloat/multilingual-e5-large |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Estado | Deprecated |

## Arquitectura y entrenamiento

La arquitectura es un encoder basado en XLM-RoBERTa large con cabeza de clasificacion para la tarea de deteccion de texto IA. Al derivar de un encoder preentrenado multilingue, el modelo hereda representaciones compartidas entre idiomas y reutiliza la tokenizacion SentencePiece de XLM-R, lo que permite procesar texto en `nb` y `nn` con vocabulario subword adaptado a lenguas nordicas. La inferencia devuelve una o varias valores de puntuacion asociados a la condicion "texto sintetico frente a humano".

No se han proporcionado datos sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset de generacion sintetica, la posible aplicacion de tecnicas de calibracion de confianza ni el uso de RLHF o DPO. Tampoco se detallan tecnicas de regularizacion especificas como data augmentation, mezcla de distribuciones por generador o estratificacion por longitud. Toda esta informacion debe considerarse no disponible a partir de la fuente consultada.

## Capacidades

- Clasificacion de texto para deteccion de contenido generado por IA en noruego bokmal y nynorsk.
- Puntuacion de texto con cabida para flujos de verificacion automatica en pipelines editoriales.
- Procesamiento de dos variantes linguisticas del noruego dentro de un mismo modelo, sin necesidad de dos artefactos separados.
- Integracion en pipelines de Hugging Face `transformers` mediante la tarea `text-classification`.
- Capacidad de servir como modelo base para experimentacion e investigacion en autoria y watermarking estadistico.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Moderacion editorial en medios noruegos: el modelo se emplea como filtro previo para marcar articulos o comentarios sospechosos de generacion sintetica antes de la revision humana, aprovechando el soporte de `nb` y `nn` en una sola pieza.
- Auditoria academica en Noruega: permite clasificar fragmentos de trabajos enviados en universidades de habla noruega para priorizar la inspeccion manual de los casos de mayor confianza.
- Deteccion en foros y plataformas de comentarios: con inferencia ligera y salida de logits o puntuaciones, se puede desplegar como microservicio que devuelve una puntuacion por comentario en tiempo casi real.
- Investigacion en meta-evaluacion de detectores: al estar aislado y con fuentes documentadas, sirve como punto de partida para reproducir comparativas frente a detectores entrenados en ingles cuando se aplican sin adaptacion.
- Generacion de conjuntos de datos etiquetados: se puede usar para pre-etiquetar grandes volumenes de texto en noruego y luego revisar manualmente las muestras de alta y baja confianza para construir datasets etiquetados con menor coste.
- Prototipado de un detector especializado en dominio: tareas como la deteccion de resenas falsas en noruego se benefician de reentrenar la cabeza de clasificacion sobre datos del dominio, reutilizando las representaciones del texto base multilingue.
- Screening previo en pipelines de RAG o de publicacion automatica: comprobar que una respuesta generada por otro modelo no se incurre en contenido rotulado como sintetico cuando el contenido debe ser de origen humano (por ejemplo, citas verificadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No consta en la ficha de Hugging Face ni en los metadatos descritos ningun resultado de MMLU, HumanEval, GSM8K, GLUE, SuperGLUE, ni metricas especificas de deteccion como AUC-ROC, F1 o TPR a tasa fija de falsos positivos. Tampoco hay comparativas frente a detectores como los de OpenAI o modelos similares en noruego.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): entre 2 y 3 GB cifrando un encoder de ~560 M de parametros en precision completa y activaciones modestas.
- VRAM en fp16: aproximadamente 1,2-1,5 GB para los pesos, con margen para la secuencia de entrada.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM, como GTX 1650, RTX 3060, RTX 4060 o RTX 4090; tambien funciona en GPU de datacenter como T4, A10 o A100 sin aprovechar de forma exclusiva la capacidad de computo.
- Cabe en GPU consumer: si, en la practica totalidad de tarjetas con 4 GB o mas.
- Opciones de despliegue: Hugging Face `transformers` con `pipeline` de `text-classification`, `text-embeddings-inference` y `torch` para inferencia batcheada; tambien es viable como servicio con FastAPI o dentro de un proceso Python. No hay informacion sobre soporte de cuantizacion o provision de GGUF, por lo que despliegues con llama.cpp u Ollama no son directamente posibles sin conversion adicional.
- Latencia y throughput estimados: no disponibles en la informacion suministrada. Con un encoder de ~560 M en una GPU consumer se esperan latencias de decenas de milisegundos por segmento de texto corto, pero estos valores no estan publicados.

## Comparativa con modelos similares

No disponible. No se documentan modelos comparables en la informacion proporcionada; en particular, no hay datos de rendimiento ni de licencia frente a detectores de texto IA similares en noruego u otras lenguas nordicas. Tampoco se ofrecen cifras de comparacion frente a variantes anteriores (v1, v2, v3) del mismo proyecto.

## Limitaciones y advertencias

- Modelo marcado como `deprecated` en la propia ficha de Hugging Face: no debe adoptarse como dependencia nueva en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica el despliegue automatizado y los pipelines de CI.
- Licencia `synthscan-research` (licencia no estandar): el uso comercial queda sujeto a los terminos de dicha licencia y no consta autorizacion explicita de uso comercial en la informacion disponible.
- Cobertura linguistica limitada a `nb` y `nn`: no hay evaluacion documentada para otras lenguas escandinavas ni para texto mezclado.
- Corpora y datos de entrenamiento no documentados, por lo que no se puede evaluar el sesgo hacia generadores concretos, hacia longitudes especificas ni hacia estilos determinados.
- Riesgo de falsos positivos en textos humanos formalizados (pliegos legales, boletines oficiales) y falsos negativos frente a modelos de generacion nuevos o editados.
- No se dispone de informes de robustez frente a ataques adversarios, parafraseo o perturbaciones de estilo.
- No hay benchmarks publicados ni cifras de calibracion de probabilidades, por lo que sus puntuaciones no deben interpretarse como una probabilidad de autoria sin validacion empirica en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base adicional referenciado: https://huggingface.co/intfloat/multilingual-e5-large
