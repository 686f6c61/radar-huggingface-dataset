# Amr-185/sapiens2-pose-5b

## Resumen

Sapiens2-5B-Pose es un modelo de estimacion de pose humana basado en Vision Transformer, desarrollado por Meta y distribuido en el Hub de Hugging Face bajo el identificador `Amr-185/sapiens2-pose-5b`, que es un espejo o reempaquetado del checkpoint oficial `facebook/sapiens2-pose-5b`. Es un fine-tuning del backbone preentrenado `facebook/sapiens2-pretrain-5b` sobre la tarea de keypoint detection, y predice 308 keypoints siguiendo el formato Sociopticon, con detalle facial de 274 puntos, manos y pies. La variante de 5B es la mayor de la familia Sapiens2-Pose, que tambien incluye versiones de 0.4B, 0.8B y 1B.

El modelo resuelve la deteccion top-down de keypoints: requiere cajas delimitadoras de personas generadas por un detector externo, como RTMDet, y a partir de ellas estima la pose. Su relevancia parte de que emplea un backbone ViT de 5.071 mil millones de parametros con 56 capas, dimension de embedding 2432 y 32 cabezas de atencion, trabajando a una resolucion de inferencia de 1024 x 768 con parches de 16 pixeles. Es una pieza pensada para investigacion en vision centrada en humanos y para pipelines que necesiten reconstruccion corporal de alta densidad de puntos.

El repositorio ocupa 20.5 GB y solo contiene el archivo de pesos `sapiens2_5b_pose.safetensors`, sin tarjetas de idiomas declaradas ni datos de benchmarks en la informacion disponible. La licencia es la Sapiens2 License, un termino propio de Meta distinto de las licencias abiertas habituales, por lo que conviene revisar sus condiciones antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Sapiens2 ViT backbone + cabeza de estimacion de pose) |
| Parametros totales | 5.120.198.663 (5.071B en el backbone, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de inferencia 1024 x 768 H x W, parche 16) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, sin idiomas declarados) |
| Licencia | Sapiens2 License (Meta) |
| Formato de pesos | safetensors |
| Dimension de embedding | 2432 |
| Capas | 56 |
| Cabezas de atencion | 32 |
| FLOPs del backbone | 15.722 T |
| Pipeline | keypoint-detection |
| Libreria | sapiens2 |
| Modelo base | facebook/sapiens2-pretrain-5b |
| Tamano del repositorio | 20.5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con backbone Sapiens2 de 5.071B de parametros, 56 capas, dimension de embedding 2432 y 32 cabezas de atencion. La cabeza de estimacion de pose se anade al backbone y produce 308 keypoints en el formato Sociopticon, incluyendo 274 keypoints faciales detallados, ademas de mano y pie. El backbone consume imagenes a 1024 x 768 con parche de 16 pixeles, lo que da 15.722 T FLOPs por inferencia segun la model card. La prediccion es top-down: el modelo no detecta personas por si mismo y depende de cajas delimitadoras externas, para las que la model card recomienda RTMDet.

El checkpoint se obtiene por fine-tuning supervisado del backbone preentrenado Sapiens2-5B sobre la tarea de pose. La informacion disponible no detalla el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO, que ademas son poco habituales en tareas de vision de keypoints. Tampoco se describen innovaciones especificas de decodificacion o atencion mas alla de las cifras del backbone. El articulo de referencia es arXiv:2604.21681, firmado por Khirodkar, Wen, Martinez, Dong, Su y Saito, con codigo en el repositorio `facebookresearch/sapiens2`.

## Capacidades

- Estimacion de pose humana top-down a partir de cajas delimitadoras de personas proporcionadas por un detector externo.
- Prediccion de 308 keypoints por persona, con 274 keypoints faciales detallados, keypoints de manos y keypoints de pies en formato Sociopticon.
- Procesamiento de imagenes a resolucion de inferencia 1024 x 768 con parche de 16 pixeles.
- Integracion con el ecosistema `sapiens2` mediante scripts de demo, como `scripts/demo/keypoints308.sh`.
- Peso en formato safetensors cargable desde el Hub con `hf download`.
- Modelo estrictamente de vision: no dispone de generacion de texto, razonamiento simbolico, tool calling, function calling ni capacidades de agente.
- No declara capacidades multilingues ni procesamiento de audio.

## Casos de uso

- Analisis biomecanico y estudio del movimiento: sobre secuencias de video con cajas de personas detectadas por RTMDet, el modelo entrega 308 keypoints por fotograma, incluidos los 274 faciales y los de manos y pies, lo que permite medir angulos articulares y trayectorias con alta densidad de puntos.
- Animacion y captura de movimiento: el detalle facial de 274 keypoints y los puntos de mano y pie sirven para alimentar rigs de personajes en produccion audiovisual, siempre que el pipeline previo proporcione recortes de persona a 1024 x 768.
- Analisis deportivo y ergonomia: el modelo puede medir posturas en imagenes de entrenamiento o puesto de trabajo para evaluar tecnicas y detectar posturas de riesgo, aprovechando la resolucion de 1024 x 768 y la precision de la variante de 5B.
- Investigacion en vision centrada en humanos: el checkpoint sirve como extractor de representaciones y como linea base en estudios academicos sobre pose, dado que la model card lo orienta explicitamente a investigacion.
- Entrenamiento de modelos derivados o distillation: los 308 keypoints del modelo de 5B pueden actuar como pseudoetiquetas para supervisar variantes mas pequenas de la familia Sapiens2-Pose (0.4B, 0.8B, 1B), reduciendo el coste posterior de despliegue.
- Reconstruccion corporal en entornos creativos o de analisis de imagen: con las cajas delimitadoras y el formato Sociopticon, los keypoints se integran en herramientas de visualizacion y reconstruccion 3D de cuerpos humanos en imagenes de alta resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta unicamente metricas de arquitectura (5.071B parametros de backbone, 15.722 T FLOPs, 56 capas, embedding 2432, 32 cabezas, resolucion 1024 x 768) y no incluye valores de metricas de keypoint detection como OKS o AP comparados con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. De forma orientativa, los 5.120.198.663 parametros en safetensors a precision de 16 bits ocupan unos 10 a 11 GB solo en pesos, a los que hay que sumar activaciones a 1024 x 768 y el modelo detector de personas; en FP32 el peso de los pesos se acercaria a 20 GB.
- GPU recomendadas: no especificadas por el autor. Para una variante de ViT de 5B a 1024 x 768, el rango tipico de despliegue de alta gama son A100, H100 o L40S; el check de una RTX 4090 de 24 GB requeriria medir activaciones y sobrecarga del detector, dato no disponible.
- Se recomienda revisar el tamano de repo de 20.5 GB para estimar el espacio en disco antes de la descarga.
- Opciones de despliegue: el repositorio oficial `facebookresearch/sapiens2` con `pip install -e .` y los scripts de demo; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no aparecen en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | FLOPs | Embedding | Capas | Cabezas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sapiens2-0.4B-Pose | 0.398 B | 1.260 T | 1024 | 24 | 16 | Sapiens2 License | Hugging Face (`facebook/sapiens2-pose-0.4b`) |
| Sapiens2-0.8B-Pose | 0.818 B | 2.592 T | 1280 | 32 | 16 | Sapiens2 License | Hugging Face (`facebook/sapiens2-pose-0.8b`) |
| Sapiens2-1B-Pose | 1.462 B | 4.715 T | 1536 | 40 | 24 | Sapiens2 License | Hugging Face (`facebook/sapiens2-pose-1b`) |
| Sapiens2-5B-Pose | 5.071 B | 15.722 T | 2432 | 56 | 32 | Sapiens2 License | Este repositorio y `facebook/sapiens2-pose-5b` |

Las cuatro variantes comparten tarea (pose, 308 keypoints, top-down) y licencia, y se diferencian escalando el backbone. No se dispone de datos de benchmarks comparativos entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un detector de personas externo: el modelo es top-down y no detecta personas por si mismo; sin cajas de RTMDet u otro detector no produce resultados.
- Sesgos y alucinacion: no hay informacion sobre sesgos en la model card; en modelos de pose de este tipo son frecuentes las degradaciones en oclusiones, poses extremas, grupos de personas y recortes mal ajustados, pero no se documentan oficialmente.
- Sin datos de idiomas ni capacidades de texto: no debe usarse como modelo de lenguaje ni para tareas que no sean vision de keypoints.
- Licencia Sapiens2 License: es un termino propio distinto de licencias permisivas como MIT o Apache; antes de un uso comercial es imprescindible revisar `https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md`.
- Repositorio espejo con 0 descargas y 0 likes: `Amr-185/sapiens2-pose-5b` parece un reempaquetado del checkpoint oficial; para produccion conviene referenciar `facebook/sapiens2-pose-5b` y el repositorio de Meta.
- Sin benchmarks publicados en la informacion disponible, por lo que no puede compararse en rendimiento numerico con la variante 1B o con modelos de pose de terceros.
- Coste computacional elevado: 15.722 T FLOPs en el backbone a 1024 x 768 y repositorio de 20.5 GB, lo que condiciona el despliegue en entornos de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Amr-185/sapiens2-pose-5b
- Checkpoint oficial de pose 5B: https://huggingface.co/facebook/sapiens2-pose-5b
- Backbone preentrenado: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Coleccion Sapiens2: https://huggingface.co/collections/facebook/sapiens2
- Articulo: https://arxiv.org/pdf/2604.21681
- Pagina del proyecto: https://rawalkhirodkar.github.io/sapiens2
- Codigo: https://github.com/facebookresearch/sapiens2
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Guia de pose: https://github.com/facebookresearch/sapiens2/blob/main/docs/POSE.md
- Configuracion de keypoints 308: https://github.com/facebookresearch/sapiens2/blob/main/sapiens/pose/configs/_base_/keypoints308.py
- Detector RTMDet: https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet
