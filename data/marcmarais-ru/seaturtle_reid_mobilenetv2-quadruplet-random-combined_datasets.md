# marcmarais-ru/seaturtle_reid_mobilenetv2-quadruplet-random-combined_datasets

## Resumen

Seaturtle_reid_mobilenetv2-quadruplet-random-combined_datasets es un modelo de re-identificacion (re-id) de individuos de tortuga marina desarrollado por el usuario marcmarais-ru. Resuelve el problema de reconocer si dos fotografias corresponden al mismo ejemplar, proyectando cada imagen a un embedding de 512 dimensiones sobre el que se aplica recuperacion por vecino mas cercano contra una galeria etiquetada. No es un modelo generativo: es un extractor de caracteristicas visuales especializado.

Tecnicamente es una reproduccion del protocolo de re-id del benchmark SeaTurtleID2022, pero sustituyendo el backbone Swin-B con ArcFace del paper original por un MobileNetV2 completamente descongelado, entrenado con perdida quadruplet batch-hard y un muestreador WeightedMPerClassSampler. El objetivo declarado es medir hasta donde llega una receta pequena y totalmente entrenable frente a arquitecturas mucho mayores.

El checkpoint publicado corresponde al modelo combinado multi-dataset (Experimento 2) del paper asociado: entrena sobre la union de SeaTurtleID2022 (recortes de cabeza), Amvrakikos y Reunion, con identidades mapeadas globalmente para evitar colisiones. Con 2.914.881 parametros y un repo de 0,1 GB, es un modelo ligero, desplegable en hardware modesto y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (descongelado) + GeM pooling (p=3.0 aprendible) + Linear(1280→512) + LayerNorm + ReLU + Dropout(0.3) |
| Parametros totales | 2.914.881 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384×384) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no aplica (vision); metadatos en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch, integracion PyTorchModelHubMixin) |
| Dimension del embedding | 512 (normalizar L2 antes de recuperar) |
| Resolucion de entrada | 384×384 (centre-crop en evaluacion; resize + random-crop en entrenamiento) |
| Funcion de perdida | batch-hard quadruplet (top-k=6 soft-hard mining; alpha=0.3, beta=0.1) |
| Muestreador | WeightedMPerClassSampler (m=4 instancias por identidad y batch) |
| Modelo base | mobilenetv2 |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

La red parte de un MobileNetV2 totalmente descongelado que actua como extractor de caracteristicas convolucionales. Sobre el mapa final se aplica Generalized Mean pooling con p=3.0 aprendible, seguido de una capa lineal de 1280 a 512, LayerNorm, ReLU y dropout de 0,3. La salida es un embedding de 512 dimensiones que debe normalizarse L2 antes de cualquier calculo de distancia; con esa normalizacion, el producto escalar equivale a similitud coseno.

El entrenamiento usa perdida quadruplet batch-hard con mineria soft-hard (top-k=6, alpha=0.3, beta=0.1) y un muestreador que garantiza 4 instancias por identidad en cada batch. El batch es de 128 (32 clases, 124 negativos por ancla): segun la model card, ampliar de 64 a 128 subio el Recall@1 y redujo la varianza entre semillas aproximadamente 8 veces. El calendario es de 150 epocas con warmup lineal de 5 epocas y CosineAnnealingWarmRestarts (T_0=75, T_mult=2), LR base 1.4e-4 escalado desde 1e-4 por raiz de 2 para compensar el menor numero de pasos de optimizador, con AMP en fp16. En evaluacion se aplica TTA de 10 recortes (FiveCrop mas volteo horizontal, promediados sobre la esfera unitaria).

Los datos son la union de tres conjuntos cargados via `wildlifedatasets`: SeaTurtleID2022 en recortes de cabeza (233 identidades), Amvrakikos (poblacion griega) y Reunion (poblacion del oceano Indico). Las identidades se fusionan mediante un mapeo `global_id` y se usa la columna publicada `split_closed_random`, un split cerrado aleatorio en el que ninguna identidad aparece simultaneamente en train y test.

## Capacidades

- Extraccion de embeddings visuales de 512 dimensiones para imagenes de tortuga marina, orientados a recuperacion por similitud.
- Re-identificacion de individuos en protocolo closed-set: k-NN contra una galeria etiquetada con Recall@1 y Recall@5.
- Generalizacion cross-dataset: entrenado sobre tres poblaciones y condiciones fotograficas distintas (Grecia, Reunion, SeaTurtleID2022).
- TTA de 10 recortes con promedio sobre la esfera unitaria, reproducible mediante el `eval.py` incluido.
- Integracion directa con Hugging Face Hub via `PyTorchModelHubMixin` y `from_pretrained`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto ni audio: es exclusivamente un modelo de vision para extraccion de caracteristicas.
- Capacidad multilingue: no aplica.

## Casos de uso

- Catalogacion de poblaciones de tortuga marina: procesar un archivo fotografico de avistamientos y agrupar imagenes por individuo mediante k-NN sobre los embeddings, reduciendo el trabajo manual de identificacion en estudios de captura-recaptura.
- Seguimiento de individuos a lo largo del tiempo: comparar una foto nueva contra una galeria historica etiquetada para determinar si el ejemplar ya fue registrado, con la ventaja de que el modelo generaliza entre condiciones fotograficas distintas.
- Monitorizacion en programas de conservacion: integrar el extractor en un pipeline que reciba imagenes de camaras o de ciudadania y devuelva el vecino mas cercano de la galeria, con umbral de distancia para marcar casos ambiguos.
- Investigacion en metric learning: servir como linea base reproducible (MobileNetV2 + quadruplet) frente a recetas mas pesadas como Swin-B + ArcFace, ya que el repo incluye `eval.py` y `model.py` autocontenidos.
- Despliegue en hardware de borde: con menos de 3 millones de parametros y un repo de 0,1 GB, cabe en dispositivos con recursos limitados para preprocesar lotes de imagenes in situ antes de enviar solo los embeddings.
- Construccion de indices de similitud a escala: generar embeddings de 512 dimensiones para toda una base de imagenes y montar un indice vectorial (FAISS u similar) que responda consultas de re-id en milisegundos.
- Validacion de pipelines de re-id animal: reutilizar la clase `MobileNetV2ReID` como plantilla para adaptar la receta a otras especies cambiando el dataset de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test aleatorio, a 384 de resolucion con TTA de 10 recortes, como media ± desviacion tipica sobre 3 semillas (batch 128, top-k=6, lr 1.4e-4). El checkpoint publicado es la mejor semilla del barrido (semilla 2026, R@1 global 0.7200).

| Split objetivo | R@1 (media ± std, n=3) | R@5 (media ± std, n=3) |
|---|---|---|
| Global cross-dataset | 0.7166 ± 0.0036 | 0.7722 ± 0.0056 |
| Sea Turtle (recorte de cabeza) | 0.7344 ± 0.0051 | 0.7880 ± 0.0051 |
| Amvrakikos | 0.3267 ± 0.0462 | 0.4400 ± 0.0200 |
| Reunion | 0.4762 ± 0.0119 | no disponible (truncado en la informacion proporcionada) |

El rendimiento cae de forma marcada en Amvrakikos y Reunion, poblaciones con menos identidades y condiciones fotograficas distintas a la del conjunto principal. No se han publicado en la informacion disponible resultados comparativos directos contra el Swin-B + ArcFace del paper SeaTurtleID2022.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (2,9 M de parametros, unos 12 MB de pesos); el consumo real lo domina el tamano del batch de imagenes a 384×384.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es mas que suficiente. A100/H100 solo tendrian sentido para procesar galerias muy grandes en paralelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Tambien es viable en CPU para inferencia por lotes pequenos, dado el reducido numero de parametros.
- Opciones de despliegue: PyTorch nativo con `from_pretrained`; exportacion a TorchScript u ONNX para servir con ONNX Runtime o Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MobileNetV2 + quadruplet) | 2,9 M | 384×384 | Re-id de tortugas, embedding 512-d | MIT | Hugging Face, pesos safetensors |
| Swin-B + ArcFace (paper SeaTurtleID2022) | no disponible en la informacion | no disponible | Re-id de tortugas, backbone transformer | no disponible | Protocolo de referencia; no se confirma checkpoint publico |
| Otros modelos de re-id animal del ecosistema `wildlifedatasets` | no disponible | no disponible | Re-id de fauna | no disponible | no disponible |

La comparacion cuantitativa con el Swin-B + ArcFace del paper no esta disponible en la informacion proporcionada; la model card solo indica que este checkpoint es una reproduccion con backbone mucho menor y perdida metrica.

## Limitaciones y advertencias

- Rendimiento bajo en poblaciones con pocos individuos o condiciones fotograficas alejadas del entrenamiento: R@1 de 0.3267 en Amvrakikos y 0.4762 en Reunion frente a 0.7344 en el conjunto principal.
- Protocolo exclusivamente closed-set: asume que toda identidad de consulta existe en la galeria; no se evalua el rechazo de individuos desconocidos (open-set).
- Los embeddings no vienen pre-normalizados; olvidar la normalizacion L2 antes de calcular distancias invalida la recuperacion.
- El modelo solo se ha entrenado y evaluado con recortes de cabeza de tortuga marina; no se documenta su comportamiento con otras especies, cuerpos completos u otras condiciones.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en la recuperacion cuando la distancia al vecino mas cercano es alta; conviene fijar un umbral de rechazo.
- Sesgos conocidos: no se documentan analisis de sesgo por condicion de iluminacion, calidad de imagen o demografia de las poblaciones.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantias; conviene citar el paper SeaTurtleID2022 y verificar los terminos de los datasets de entrenamiento (Amvrakikos y Reunion) antes de un uso productivo.
- Solo se publica el checkpoint del Experimento 2 (multi-especie); el del Experimento 1 (mono-especie) no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcmarais-ru/seaturtle_reid_mobilenetv2-quadruplet-random-combined_datasets
- Paper de referencia del protocolo SeaTurtleID2022: https://arxiv.org/abs/2211.10307
- Repositorio `wildlifedatasets` (cargador de datasets citado en la model card): no disponible como enlace directo en la informacion proporcionada
- Scripts `model.py` y `eval.py`: incluidos en el propio repositorio de Hugging Face del modelo
- Demo o espacio interactivo: no disponible
