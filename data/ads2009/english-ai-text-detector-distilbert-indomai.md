# ads2009/english-ai-text-detector-distilbert-indomai

## Resumen

El modelo `ads2009/english-ai-text-detector-distilbert-indomai` es un clasificador de texto basado en la arquitectura DistilBERT, publicado en Hugging Face por el usuario ads2009. Por su identificador y su pipeline (`text-classification`), esta concebido como un detector de texto generado por IA en ingles, y el sufijo "indomai" sugiere un ajuste fino orientado a la deteccion de contenido sintetico en indonesio o en un contexto multilingue relacionado con Indomalaya, aunque la model card no lo confirma.

El modelo cuenta con 66.955.010 parametros segun los pesos en safetensors, un tamano coherente con DistilBERT ampliado con una cabeza de clasificacion (el DistilBERT base original tiene 66,4 millones de parametros). El repositorio ocupa 0,5 GB y se distribuye en formato safetensors, compatible con la libreria transformers y con text-embeddings-inference.

La relevancia de este modelo es limitada y practica: se trata de un artefacto de bajo perfil (9 descargas, 0 likes, creado en octubre de 2026) cuya model card es la plantilla autogenerada de Hugging Face, sin informacion sobre datos de entrenamiento, licencia, idiomas o evaluacion. Debe tratarse como un experimento comunitario, no como una herramienta de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) con cabeza de clasificacion de texto |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens como maximo arquitectonico) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el nombre sugiere ingles y posiblemente indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una version destilada de BERT con 6 capas de encoder, atencion multi-cabeza y embeddings de posicion aprendidos. El proceso de destilacion original reduce el modelo a aproximadamente el 60 % de los parametros de BERT-base manteniendo en torno al 97 % de su rendimiento en GLUE, lo que explica su bajo coste de inferencia. Sobre este backbone se anade una cabeza de clasificacion (probablemente una capa lineal sobre el token `[CLS]`) para la tarea binaria de deteccion de texto generado por IA.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion de las clases, el uso de RLHF/DPO ni hiperparametros. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]". El unico dato tecnico verificable es el recuento de parametros de los safetensors y la referencia al paper de DistilBERT (arXiv:1910.09700) en las etiquetas del repositorio.

## Capacidades

- Clasificacion de texto binaria o multiclase orientada a distinguir texto humano de texto generado por IA.
- Inferencia rapida y de bajo coste gracias al backbone destilado de 6 capas.
- Compatible con la API de `transformers` (`pipeline("text-classification")`) y con text-embeddings-inference.
- Capacidad multilingue: no confirmada; el identificador sugiere cobertura de ingles y posiblemente indonesio.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Moderacion de contenido en foros y plataformas: el modelo puede puntuar publicaciones y marcar aquellas con alta probabilidad de ser generadas por IA, como primer filtro barato antes de una revision humana.
- Deteccion de articulos generados masivamente en medios digitales: integrado en un pipeline de ingesta, permite etiquetar automaticamente piezas sospechosas para su verificacion editorial.
- Filtrado de datasets de entrenamiento: util para descartar muestras sinteticas de un corpus recolectado de la web antes de entrenar otros modelos.
- Analisis de integridad academica: como senal auxiliar (nunca como prueba definitiva) en la revision de trabajos, combinada con otras herramientas y criterio humano.
- Clasificacion por lotes de bajo coste: al ser un modelo de 67 millones de parametros, puede procesar grandes volumenes en CPU o en una unica GPU consumer dentro de un pipeline de datos.
- Prototipado e investigacion: sirve como linea base para comparar tecnicas de deteccion de texto IA en experimentos academicos, dado su tamano reducido y su compatibilidad con transformers.
- Enrutamiento en sistemas de gestion de contenido: clasificar entradas como "sospechosas" o "limpias" para derivar solo las primeras a modelos de revision mas caros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67 M parametros x 4 bytes), mas activaciones; en fp16 se reduce a unos 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas; tambien funciona en CPU con latencia de milisegundos por secuencia corta.
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060 o superior permite procesar lotes grandes con comodidad. Para alto throughput, A100 o H100 no aportan ventaja significativa frente a GPUs menores por el escaso tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline de clasificacion), text-embeddings-inference (etiqueta `text-embeddings-inference` presente en el repo), y servidores genericos compatibles con la API de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ads2009/english-ai-text-detector-distilbert-indomai | 66,9 M | no disponible (max. 512 tokens) | Deteccion de texto IA | no disponible | Hugging Face, 9 descargas |
| DistilBERT base (Sanh et al., 2019) | 66,4 M | 512 tokens | Clasificacion general (GLUE) | Apache 2.0 | Ampliamente disponible |
| Detectores de texto IA basados en RoBERTa (p. ej. variantes de OpenAI detector) | ~125 M | 512 tokens | Deteccion de texto IA | variable | Hugging Face |

La comparativa con detectores especificos de texto IA no puede completarse con datos verificables: no se conocen resultados de evaluacion de este modelo ni de alternativas concretas en la informacion disponible. Frente a DistilBERT base, la unica diferencia demostrable es la cabeza de clasificacion ajustada a una tarea especifica, sin evidencia publicada de su calidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluacion; no hay base para confiar en su precision en produccion.
- Riesgo alto de alucinacion en el sentido de falsos positivos y falsos negativos: los detectores de texto IA son notoriamente fragiles ante parafraseo, edicion humana o cambios de dominio.
- No se especifica la licencia, por lo que el uso comercial es juridicamente incierto y desaconsejado sin aclaracion del autor.
- Idiomas soportados no confirmados; el nombre mezcla "english" e "indomai", lo que sugiere un alcance limitado o ambiguo.
- Longitud de contexto limitada al maximo arquitectonico de DistilBERT (512 tokens); textos mas largos requieren truncado o segmentacion.
- Perfil de adopcion minimo (9 descargas, 0 likes) y fechas de creacion y actualizacion muy recientes; no hay evidencia de mantenimiento ni de validacion por terceros.
- No debe usarse como prueba definitiva en contextos de integridad academica o laboral; solo como senal auxiliar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ads2009/english-ai-text-detector-distilbert-indomai
- Paper de DistilBERT (referenciado en las etiquetas): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
