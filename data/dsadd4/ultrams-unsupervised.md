# dsadd4/UltraMS-Unsupervised

## Resumen

UltraMS Unsupervised es un codificador (encoder) de proposito general para espectros de masas en tandem (MS/MS), disenado para generar embeddings de espectros, calcular similitudes entre espectros y servir como base para ajuste fino en tareas posteriores de metabolomica. Lo desarrolla el usuario dsadd4 y se distribuye bajo licencia Apache 2.0 en Hugging Face.

El modelo devuelve un embedding CLS normalizado a nivel de espectro de 1024 dimensiones y, opcionalmente, embeddings para cada pico de fragmento individual. Se entreno sobre el dataset UltraMSdata en tres fases: reconstruccion de picos enmascarados, adaptacion a tiempo de retencion y entrenamiento conjunto de tiempo de retencion y modo ionico sobre un subconjunto equilibrado por modo ionico.

Su relevancia radica en que ofrece una representacion vectorial reutilizable de espectros MS/MS sin necesidad de etiquetas, lo que habilita busqueda por similitud, agrupamiento y clasificacion en flujos metabolomicos donde el etiquetado manual es costoso. El repositorio ocupa 0,8 GB y los pesos se distribuyen en un fichero `model.pt` cargable con la libreria UltraMS 0.3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder de espectros MS/MS; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrada limitada a un maximo de 150 picos espectrales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; procesa datos numericos de espectrometria) |
| Licencia | apache-2.0 |
| Formato de pesos | `model.pt` (PyTorch, con configuracion de inferencia incluida) |

Otros parametros relevantes:

| Parametro | Valor |
|---|---|
| Dimension del embedding | 1024 |
| Maximo de picos espectrales | 150 |
| Nombre del modelo en Python | `"unsupervised"` |
| Libreria requerida | UltraMS 0.3.2 (`pip install ultrams`) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del encoder (tipo de transformer, numero de capas, dimensiones ocultas ni mecanismo de atencion). Si se especifica que el modelo produce un embedding CLS normalizado a nivel de espectro y que puede devolver embeddings alineados con los picos retenidos mediante `return_peaks=True`.

El entrenamiento se realizo sobre el dataset UltraMSdata en tres etapas sucesivas: primero reconstruccion de picos enmascarados (preentrenamiento auto-supervisado), despues adaptacion al tiempo de retencion y finalmente entrenamiento conjunto de tiempo de retencion y modo ionico utilizando un subconjunto equilibrado por modo ionico. No se indica el numero de tokens ni el volumen del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en este dominio).

El preprocesado de entrada exige al menos tres picos espectrales con `m/z` positivo, normaliza las intensidades por su maximo cuando este es positivo y conserva los 150 picos mas intensos cuando la entrada excede ese limite. La entrada requiere arrays de `m/z` e intensidad medidos mas el `m/z` del ion precursor.

## Capacidades

- Generacion de embeddings de espectro MS/MS normalizados de 1024 dimensiones.
- Generacion de embeddings por pico de fragmento alineados con los picos retenidos (`return_peaks=True`).
- Comparacion de similitud entre espectros mediante sus embeddings.
- Ajuste fino supervisado en tareas posteriores (se incluye ejemplo de fine-tuning en PyTorch en el repositorio).
- Procesamiento de espectros con hasta 150 picos, con normalizacion automatica de intensidades.
- Integracion con tiempo de retencion y modo ionico gracias a las fases de entrenamiento correspondientes.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso; es un modelo puramente de representacion de datos espectrometricos.

## Casos de uso

- Busqueda por similitud de espectros en bases de datos metabolomicas: dado un espectro desconocido, se calcula su embedding de 1024 dimensiones y se compara por distancia coseno o producto escalar contra una base indexada de embeddings, permitiendo recuperar candidatos anotados sin requerir coincidencia exacta de picos.
- Agrupamiento no supervisado de espectros: los embeddings sirven como entrada a algoritmos como HDBSCAN o k-means para descubrir familias de compuestos o modos de fragmentacion recurrentes en grandes lotes de espectros sin etiquetar.
- Preentrenamiento para clasificacion downstream: el encoder actua como extractor de caracteristicas congelado o ajustable; el ejemplo de fine-tuning en PyTorch del repositorio permite adaptarlo a tareas como prediccion de clase quimica o tiempo de retencion.
- Anotacion asistida en metabolomica clinica o ambiental: al recuperar los espectros mas cercanos a una muestra, el modelo acelera la revision manual de candidatos en flujos de cribado.
- Control de calidad y deteccion de outliers: espectros con embeddings alejados de los clusters mayoritarios pueden senalarse como posibles artefactos de adquisicion o contaminantes.
- Indexacion y recuperacion a gran escala: al ser un encoder compacto (embedding de 1024 dimensiones, repositorio de 0,8 GB), es viable desplegarlo en pipelines de ingesta para vectorizar lotes de espectros y almacenarlos en bases vectoriales.
- Comparacion entre modos ionicos y condiciones de retencion: las fases de entrenamiento con tiempo de retencion y modo ionico permiten usar el modelo para estudiar variaciones sistematicas entre adquisiciones positivas y negativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,8 GB y embeddings de 1024 dimensiones, el modelo es previsiblemente ligero y cabe en GPUs de consumo, aunque no se confirma el consumo exacto.
- GPU recomendadas: no disponible; por tamano del repositorio, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: la via oficial es la libreria UltraMS 0.3.2 (`pip install ultrams`), cargando `UltraMS.from_pretrained("unsupervised")`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre UltraMSdata, por lo que su comportamiento fuera de la distribucion de ese dataset (instrumentos, condiciones de ionizacion o tipos de compuestos no representados) no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero los embeddings pueden producir similitudes enganosas si el espectro de entrada esta fuera de dominio o tiene pocos picos.
- Limitaciones de contexto o idioma: la entrada se limita a 150 picos espectrales y requiere al menos tres picos con `m/z` positivo; los picos menos intensos se descartan, lo que puede perder informacion diagnostica en espectros complejos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere ausencia de validacion comunitaria; la version de la libreria UltraMS esta fijada a 0.3.2 y los pesos dependen de ese formato `model.pt`; no se publican metricas de rendimiento que respalden su calidad en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/dsadd4/UltraMS-Unsupervised
- Dataset de entrenamiento: https://huggingface.co/datasets/dsadd4/UltraMSdata
- Coleccion de la familia UltraMS: https://huggingface.co/collections/dsadd4/ultrams-6ab4cfaa860cbbd1f9a6b9b6
- Repositorio GitHub: https://github.com/Dsadd4/UltraMS
- Documentacion de formato de entrada: https://github.com/Dsadd4/UltraMS/blob/main/docs/data-format.md
- Guia de seleccion de modelo: https://github.com/Dsadd4/UltraMS/blob/main/docs/model-selection.md
- Ejemplo de fine-tuning en PyTorch: https://github.com/Dsadd4/UltraMS/blob/main/examples/pytorch_finetune.py
