# KhoiThanhNgx/trifuse-ad-runtime

## Resumen

TriFuse-AD Runtime es un paquete de artefactos de inferencia publicado por el usuario KhoiThanhNgx en Hugging Face. No se trata de un modelo de lenguaje, sino de un ensemble de 15 checkpoints de PyTorch entrenados para clasificacion de imagenes de resonancia magnetica (MRI) en tres clases, presumiblemente en el contexto del diagnostico asistido de la enfermedad de Alzheimer (las siglas AD del nombre apuntan a ello). El repositorio incluye ademas el preprocesado especifico de cada fold, un manifiesto de integridad de los checkpoints y metricas de evaluacion agregadas.

El modelo combina 27 cortes de MRI de 224 x 224 pixeles con siete caracteristicas tabulares y promedia las probabilidades de tres clases a traves de los 15 checkpoints. Fue entrenado con el dataset OASIS-1 para investigacion academica y el propio autor lo describe como un prototipo de investigacion no validado para uso clinico.

La relevancia de esta ficha es limitada: el repositorio no incluye la model card habitual de un modelo generativo, no declara licencia, no especifica idiomas y no ofrece benchmarks publicos. Su interes es acotado a investigadores que ya dispongan del codigo de inferencia original del proyecto TriFuse-AD y de los datos de ejemplo del paquete local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 15 checkpoints de PyTorch (arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/tabular, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch y artefactos joblib (segun tags del repo) |
| Tamano del repositorio | 6,6 GB |
| Entrada | 27 cortes MRI de 224 x 224 + 7 caracteristicas tabulares |
| Salida | probabilidades de 3 clases, promediadas sobre 15 checkpoints |
| Dataset de entrenamiento | OASIS-1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de cada checkpoint. Se sabe que el sistema es un ensemble de 15 modelos entrenados por validacion cruzada (hold-out por fold), ya que el repositorio incluye el preprocesado especifico de cada fold y un manifiesto de integridad de los checkpoints. La inferencia combina 27 cortes de MRI de 224 x 224 con siete caracteristicas tabulares y promedia las probabilidades de tres clases entre los 15 checkpoints, lo que sugiere una estrategia de ensembling para reducir varianza y mejorar la robustez frente a particiones de datos.

El entrenamiento se realizo sobre OASIS-1, un dataset publico de neuroimagen de acceso restringido bajo solicitud. No se especifican el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos, regularizacion o calibracion posteriores. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o attention linear, que no tienen sentido en este tipo de modelo.

## Capacidades

- Clasificacion de imagenes de MRI cerebral en tres clases, mediante ensemble de 15 checkpoints.
- Fusion de informacion de imagen (27 cortes de 224 x 224) con siete caracteristicas tabulares.
- Preprocesado especifico por fold incluido en el repositorio.
- Verificacion de integridad de los checkpoints mediante manifiesto.
- Evaluacion agregada con metricas incluidas en el paquete.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue ni genera texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades de modelos generativos.

## Casos de uso

- Investigacion academica en neuroimagen: el ensemble permite reproducir experimentos de clasificacion de MRI cerebral sobre OASIS-1 en entornos de laboratorio, siempre que se disponga del codigo de inferencia original.
- Validacion de pipelines de preprocesado: los artefactos de preprocesado por fold permiten comprobar que un pipeline propio produce las mismas entradas que las usadas en el entrenamiento.
- Benchmarking de ensembles: sirve como referencia para comparar estrategias de ensembling de 15 checkpoints en tareas de clasificacion medica con datos tabulares y de imagen.
- Docencia en aprendizaje automatico aplicado a medicina: util para ilustrar la fusion multimodal (imagen + tabular) y el promediado de probabilidades entre checkpoints.
- Auditoria de integridad de artefactos: el manifiesto de checkpoints permite verificar que los pesos no han sido alterados antes de su uso en experimentos.
- Desarrollo de aplicaciones de escritorio de investigacion: la model card indica que los archivos de `holdout/` se colocan en `Runtime/holdout/` de la aplicacion de escritorio, lo que facilita el despliegue en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el repositorio incluye metricas de evaluacion agregadas, pero no se transcriben valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,6 GB, pero no se especifica el reparto entre pesos, preprocesado y manifiesto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamano del paquete (6,6 GB) y que se trata de 15 checkpoints independientes, es plausible que quepa en GPUs de consumo con 8-12 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: no se documentan frameworks como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. El despliegue previsto es mediante la aplicacion de escritorio del proyecto original y el codigo de inferencia propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (ensembles de clasificacion de MRI para enfermedad de Alzheimer) con parametros, contexto, rendimiento o licencia documentados.

## Limitaciones y advertencias

- Modelo no validado para uso clinico; el autor lo describe explicitamente como prototipo de investigacion.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni para redistribucion.
- Entrenado unicamente con OASIS-1, lo que limita la generalizacion a otras poblaciones, escaneres o protocolos de adquisicion.
- Requiere el codigo de inferencia original del proyecto TriFuse-AD, no incluido en el repositorio.
- Requiere datos de ejemplo y manifiestos del paquete local obtenidos de una fuente autorizada, no incluidos en el repositorio.
- Riesgo de sesgo poblacional y de centro de adquisicion inherente a un unico dataset de neuroimagen.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje.
- El acceso a OASIS-1 esta sujeto a solicitud y a los terminos de uso del dataset, lo que condiciona la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KhoiThanhNgx/trifuse-ad-runtime
- Acceso y terminos de OASIS: https://sites.wustl.edu/oasisbrains/request-access/
- Marcus et al. (2007), referencia del dataset OASIS-1: https://doi.org/10.1162/jocn.2007.19.9.1498
