# gatheluck/asis-barlow-twins-imagenet1k

## Resumen

El modelo `gatheluck/asis-barlow-twins-imagenet1k` es un codificador de imagenes basado en ResNet-50 entrenado con el metodo de aprendizaje autosupervisado Barlow Twins sobre el conjunto de datos ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines de gatheluck en el contexto del articulo "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es ofrecer puntos de referencia reproducibles y comparables para metodos de vision por computador.

El modelo no incluye cabeza de clasificacion ni estado de optimizador: es un extractor de caracteristicas puro que produce vectores de 2.048 dimensiones a partir de imagenes de entrada. Esto lo hace util como componente intermedio en pipelines de vision (extraccion de embeddings, recuperacion de imagenes, clasificacion lineal con sondeo, etc.) mas que como clasificador listo para usar.

Su relevancia actual es metodologica: proporciona un punto de referencia limpio y verificable de Barlow Twins sobre ImageNet-1K, con pesos exportados en safetensors y verificacion de integridad mediante hashes SHA-256. La precision top-1 reportada en el articulo es del 70,254 % en ImageNet-1K, aunque el autor advierte que no se ha vuelto a medir tras la exportacion del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) con aprendizaje autosupervisado Barlow Twins |
| Parametros totales | no disponible (ResNet-50 estandar, aproximadamente 25,6 M sin cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar de torchvision a la que se le ha sustituido la capa totalmente conectada final (`fc`) por una identidad, de modo que la salida es un vector de 2.048 dimensiones por imagen. El entrenamiento sigue el paradigma Barlow Twins, un metodo autosupervisado que aprende representaciones maximizando la correlacion entre las dos vistas aumentadas de una misma imagen y minimizando la redundancia entre dimensiones del embedding mediante una funcion de perdida basada en la matriz de correlacion cruzada.

El entrenamiento se realizo sobre ImageNet-1K. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si hubo fases de RLHF/DPO (no aplicables en un modelo de vision autosupervisado). La innovacion destacable del release es la trazabilidad: los pesos se exportan en safetensors con verificacion criptografica (SHA-256) tanto del codigo fuente como del fichero de pesos, y se comprobo que las caracteristicas del checkpoint original y del exportado coinciden exactamente (diferencia absoluta maxima de cero) en tres imagenes de validacion con preprocesado comun.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de 2.048 dimensiones por imagen, adecuados para tareas de recuperacion, clustering y clasificacion lineal.
- Aprendizaje por transferencia: al ser un codificador autosupervisado, sirve como inicializacion para tareas aguas abajo con pocas etiquetas.
- Preprocesado documentado: redimensionado del lado corto a 256 px con interpolacion bilineal, recorte central a 224 x 224 y normalizacion con media [0,485, 0,456, 0,406] y desviacion [0,229, 0,224, 0,225] en valores RGB en [0, 1].
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).
- No incluye cabeza de clasificacion: para clasificar hay que anadir una capa lineal y entrenarla sobre los embeddings.
- No soporta modo thinking, vision generativa ni audio.

## Casos de uso

- Recuperacion de imagenes por similitud: los embeddings de 2.048 dimensiones permiten indexar un catalogo visual y buscar imagenes semanticamente cercanas mediante distancia coseno o producto escalar.
- Clasificacion lineal con sondeo (linear probing): congelar el codificador y entrenar solo una capa lineal sobre los embeddings para tareas de clasificacion con datasets pequeños, aprovechando la calidad de las representaciones autosupervisadas.
- Deteccion de duplicados y near-duplicates: comparar embeddings para identificar imagenes repetidas o casi identicas en grandes repositorios.
- Clustering no supervisado de imagenes: agrupar un corpus visual por similitud de contenido sin etiquetas, util para organizar archivos o descubrir categorias latentes.
- Preprocesado para sistemas de vision aguas abajo: usar el codificador como extractor de caracteristicas congelado en pipelines de deteccion, segmentacion o captioning, alimentando un cabezal especifico.
- Baseline de investigacion en aprendizaje autosupervisado: servir como referencia reproducible para comparar nuevos metodos de SSL bajo condiciones controladas y verificables.
- Filtrado de contenido visual: calcular embeddings para clasificar o moderar imagenes en un flujo de ingestion, con un cabezal entrenado sobre las caracteristicas extraidas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 70,254 % | Reportado en la Figura 2 (v45) del articulo; no remedido tras la exportacion |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, kNN o fine-tuning completo) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote pequeño (ResNet-50 con aproximadamente 25,6 M de parametros); en fp16 se reduce a la mitad.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput, A100 o H100; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM.
- Opciones de despliegue: PyTorch con torchvision y safetensors (el autor proporciona un ejemplo con verificacion de hashes); tambien es posible exportar a ONNX o TorchScript para servir con TensorRT o similar, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-barlow-twins-imagenet1k | ResNet-50 + Barlow Twins | ~25,6 M | no aplica | 70,254 % | MIT | Hugging Face |
| facebook/dino-vitb16 | ViT-B/16 + DINO | ~86 M | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| facebook/vit-mae-base | ViT-B/16 + MAE | ~86 M | no aplica | no disponible en esta ficha | CC BY-NC 4.0 | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de los modelos alternativos deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un artefacto de investigacion: el autor advierte explicitamente que no se ha evaluado su rendimiento en otros datos ni en otros entornos de despliegue distintos del original.
- La precision top-1 del 70,254 % procede del experimento registrado y no se ha vuelto a medir tras la exportacion; la verificacion de equivalencia se limita a tres imagenes de validacion.
- No incluye cabeza de clasificacion ni optimizador, por lo que no es un clasificador listo para usar sin trabajo adicional.
- Riesgo de sesgos: al entrenarse sobre ImageNet-1K, hereda los sesgos de ese dataset (representacion desigual de categorias, sesgos geograficos y culturales).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de la distribucion de entrenamiento.
- Limitaciones de idioma: no aplica; es un modelo puramente visual.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; conviene revisar el fichero NOTICE del repositorio para el alcance exacto.
- Requiere usar la implementacion fijada del repositorio (con hash SHA-256 verificado) para cargar los pesos correctamente; no se garantiza compatibilidad con otras variantes de ResNet-50.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-barlow-twins-imagenet1k
- Articulo "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de codigo (implementacion fijada): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/barlow_twins
- Configuracion del codificador: https://huggingface.co/gatheluck/asis-barlow-twins-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-barlow-twins-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-barlow-twins-imagenet1k/blob/main/NOTICE
