# Klarka/SEAR-CLIP-LoRA

## Resumen

SEAR-CLIP-LoRA es un adaptador LoRA para el codificador visual de CLIP ViT-L/14-336, desarrollado por Klarka Janouskova y colaboradores (Universidad Tecnica de Praga, segun el repositorio asociado) dentro del proyecto SEAR-VLM (*Semantic Embedding for Any Region Learned with Structured MLLM Annotations*). El modelo resuelve un problema concreto: el reconocimiento de regiones de imagen con vocabulario abierto (*open-vocabulary region recognition*), es decir, dado un recorte o mascara de una imagen, obtener un embedding comparable con embeddings de texto para clasificar esa region sin un conjunto cerrado de clases.

La arquitectura parte de CLIP ViT-L/14 a 336 px congelado y anade adaptadores LoRA (rank 16, alpha 32) en los primeros 23 bloques visuales, una cabeza de *pooling* (ultimo bloque visual, post-layernorm y proyeccion visual) y el *logit scale*. El torre de texto permanece congelada. El repositorio almacena 16,40 M de parametros entrenados (204 tensores) en `sear_weights.safetensors`, y el modelo base se descarga por separado de su fuente original.

Es relevante porque ofrece una via ligera (0,1 GB de repo) para dotar a CLIP de capacidad de localizacion y reconocimiento de regiones sin reentrenar el backbone completo, y porque el codigo y los datos de entrenamiento (STRAP) estan publicados bajo licencia MIT. La evaluacion reportada en LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases) alcanza un micro top-1 de 43,26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14-336 con adaptadores LoRA en el torre visual y cabeza de pooling |
| Parametros totales | 16,40 M de parametros entrenados (204 tensores); backbone CLIP ViT-L/14-336 congelado no incluido en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision y lenguaje tipo CLIP; no hay ventana de contexto de texto generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el torre de texto es CLIP ViT-L/14-336, multilingue no documentado) |
| Licencia | MIT (pesos aprendidos); el modelo base CLIP de OpenAI mantiene su propia licencia |
| Formato de pesos | safetensors (`sear_weights.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador sobre CLIP ViT-L/14 a 336 px. La imagen se codifica una sola vez y los *patch tokens* en cache se agrupan (*pool*) sobre una mascara o caja de consulta para producir un embedding de region que se compara con embeddings de texto. Se entrenan adaptadores LoRA de rango 16 y alpha 32 en los primeros 23 bloques visuales, la cabeza de pooling (ultimo bloque visual, post-layernorm y proyeccion visual) y el *logit scale*; el torre de texto queda congelado.

El entrenamiento usa las anotaciones estructuradas region-texto del dataset STRAP (`vrg-prague/STRAP`) con la receta `conf/finetune/aaai_s1_qwen_clip_loraall_hn.yaml` del repositorio SEAR-VLM. El checkpoint liberado es el seleccionado sobre el conjunto de desarrollo, en el paso de entrenamiento 40.323. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica a un modelo de embedding).

## Capacidades

- Codificacion de imagen una sola vez y extraccion de embeddings de region mediante cajas (`encode_boxes`) o mascaras booleanas (`encode_masks`).
- Reconocimiento de regiones con vocabulario abierto: comparacion de embeddings de region con embeddings de texto arbitrarios.
- Clasificacion de imagen zero-shot (pipeline declarado: `zero-shot-image-classification`).
- Recuperacion y coincidencia region-texto mediante similitud coseno y `logits`.
- No es un modelo generativo: no produce texto, codigo, matematicas ni razonamiento multi-paso.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (*thinking*).
- Capacidades multilingues: no disponibles (dependen del torre de texto de CLIP, no documentado en la ficha).

## Casos de uso

- Etiquetado automatico de regiones en imagenes: dado un conjunto de cajas o mascaras (por ejemplo, salidas de un detector o de un segmentador), el modelo genera embeddings de region y los compara con una lista abierta de nombres de clase, lo que permite anadir clases nuevas sin reentrenar.
- Anotacion asistida de datasets: en pipelines de etiquetado, el modelo propone la clase mas probable para cada region candidata y un humano solo valida, reduciendo el coste de anotacion en dominios con taxonomias cambiantes.
- Recuperacion de regiones por texto (*region retrieval*): indexar embeddings de region de un catalogo de imagenes y recuperar las regiones que mejor coinciden con una consulta textual, util en busqueda visual de producto o archivo documental.
- Analisis de imagenes medicas o industriales con vocabulario abierto: al no requerir un conjunto cerrado de clases, el modelo puede clasificar hallazgos o defectos descritos en texto sin reentrenar el backbone, siempre que las descripciones sean precisas.
- Integracion en sistemas de vision con deteccion previa: combinar un detector de objetos con SEAR-CLIP-LoRA para reetiquetar o refinar las clases detectadas con vocabulario abierto y umbrales de similitud ajustables.
- Evaluacion comparativa de codificadores de region: el repositorio incluye scripts de evaluacion (`scripts/eval/dense_bench.py`) con configuraciones como LVIS, utiles para reproducir resultados y comparar variantes de pooling o de adaptadores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases, `eval/aaai_lvis`) | Micro top-1 region recognition (mascaras GT, readout `region_pool`) | 43,26 |

El checkpoint liberado iguala al checkpoint completo de entrenamiento (43,26) bajo las mismas condiciones. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de adaptadores ocupa 0,1 GB, pero el backbone CLIP ViT-L/14-336 congelado se descarga aparte y su huella en memoria depende de la implementacion.
- GPU recomendadas: no disponible; el ejemplo de uso emplea `device="cuda"`, por lo que se asume GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: no disponible; CLIP ViT-L/14-336 es un modelo de ~300 M de parametros en el torre visual, por lo que es plausible en GPUs de consumo con VRAM suficiente, pero no se documenta.
- Opciones de despliegue: el modelo se ejecuta desde un checkout del repositorio SEAR-VLM con la libreria `sear-vlm` y `SEAR.from_pretrained("hf://Klarka/SEAR-CLIP-LoRA", device="cuda")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-CLIP-LoRA | 16,40 M entrenados sobre CLIP ViT-L/14-336 | Imagen 336 px + caja o mascara | LVIS micro top-1: 43,26 | MIT (adaptadores); CLIP base con su licencia | Hugging Face + repo SEAR-VLM |
| CLIP ViT-L/14-336 (base) | ~300 M (torre visual) | Imagen 336 px, sin soporte nativo de region | no disponible en la informacion | Licencia de OpenAI | Hugging Face |
| Otros codificadores de region open-vocabulary | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con alternativas concretas; la comparativa se limita al modelo base CLIP y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- El modelo no es generativo: no debe esperarse generacion de texto, codigo ni razonamiento; su salida son embeddings y logits de similitud.
- Riesgo de alucinacion en el sentido de falsos positivos en la clasificacion de regiones: al ser vocabulario abierto, una region sin clase correspondiente puede asignarse a la etiqueta mas cercana del conjunto de consulta.
- Dependencia del backbone CLIP ViT-L/14-336 congelado: el rendimiento final depende de la revision exacta del modelo base (se registran huellas en `sear_release.json`), y el modelo base no se incluye en el repositorio.
- Licencia: los adaptadores son MIT, pero el modelo base CLIP de OpenAI tiene su propia licencia que aplica a su uso; revisar NOTICE antes de uso comercial.
- Idiomas y sesgos: no documentados; los sesgos de CLIP en genero, raza y cultura pueden heredarse en las etiquetas de texto.
- Contexto: no hay ventana de contexto de texto generativo; la entrada es una imagen y una caja o mascara, con resolucion fijada por el backbone (336 px).
- Madurez: repositorio con muy pocas descargas y likes, creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion.
- Requiere instalar el repositorio SEAR-VLM y sus dependencias; no es un modelo desplegable directamente con librerias estandar como transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-CLIP-LoRA
- Paper (arXiv): https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14-336
- Receta de entrenamiento: https://github.com/klarajanouskova/SEAR-VLM/blob/main/conf/finetune/aaai_s1_qwen_clip_loraall_hn.yaml
