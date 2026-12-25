# kaanakan/slotadapt-coco

## Resumen

SlotAdapt es un modelo de aprendizaje centrado en objetos (object-centric learning) que descompone una imagen en 7 slots sin necesidad de etiquetas y utiliza Stable Diffusion para reconstruirla y permitir ediciones composicionales, como eliminar o intercambiar objetos. Lo desarrollan Adil Kaan Akan y Yücel Yemez y se publico en ICLR 2025 bajo el titulo "Slot-Guided Adaptation of Pre-trained Diffusion Models for Object-Centric Learning and Compositional Generation".

El modelo combina un backbone congelado facebook/dinov2-base para extraer caracteristicas, un modulo de slot attention entrenado y adaptadores que condicionan stable-diffusion-v1-5. El repositorio de Hugging Face contiene unicamente las partes entrenadas (slot attention y adaptadores), con 116.833.216 parametros y un tamano de 0,5 GB; DINOv2 y Stable Diffusion se descargan de sus propios repositorios.

Su relevancia radica en que obtiene segmentacion no supervisada (FG-ARI 43,79 y mBO 36,12/39,57 en COCO val2017, por encima de los valores del paper en FG-ARI y mBO-i) y, a la vez, permite generacion composicional manipulando los slots directamente, todo con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Slot attention sobre caracteristicas de facebook/dinov2-base y adaptadores que condicionan stable-diffusion-v1-5 |
| Parametros totales | 116.833.216 (solo pesos entrenados: slot attention y adaptadores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 448 x 448 segun el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

SlotAdapt adapta un modelo de difusion preentrenado (stable-diffusion-v1-5) para aprendizaje centrado en objetos. Las imagenes se codifican con dinov2-base congelado; sobre esas caracteristicas un modulo de slot attention produce 7 slots que se usan para condicionar la reconstruccion en Stable Diffusion mediante adaptadores. De este modo, la difusion actua como senal de supervisioon no supervisada para que los slots capturen objetos.

No se dispone de datos sobre el numero de tokens, composicion del dataset, uso de RLHF o DPO ni detalles del proceso de entrenamiento mas alla de lo indicado en el paper. La model card indica que los pesos corresponden a la mejor de tres ejecuciones que solo difieren en la semilla aleatoria. Las mascaras generadas son mapas de 32 x 32 reescalados a la resolucion de salida.

## Capacidades

- Segmentacion no supervisada de imagenes: descompone cada imagen en 7 slots sin etiquetas.
- Generacion de mascaras por slot: `slots.masks` devuelve un mapa [1, 448, 448] que asigna un slot a cada pixel.
- Reconstruccion de imagenes a partir de los slots mediante Stable Diffusion.
- Edicion composicional: eliminar el objeto contenido en un slot concreto (`slots.remove(i)`).
- Intercambio de objetos entre slots (mencionado en la model card: "objetos eliminados o intercambiados").
- Integracion con la libreria diffusers mediante `SlotAdaptPipeline`.
- Capacidades de tool calling, agentes, razonamiento o vision general: no disponibles; el modelo es especifico de vision centrada en objetos.

## Casos de uso

- Segmentacion sin etiquetas para preprocesado de datasets: obtener mascaras aproximadas de objetos en imagenes de COCO sin anotaciones previas para inicializar pipelines de etiquetado.
- Eliminacion de objetos en edicion fotografica: usar `slots.remove(i)` para quitar objetos concretos y reconstruir la imagen con Stable Diffusion.
- Intercambio de objetos entre imagenes: manipular los slots para sustituir un objeto por otro antes de la reconstruccion.
- Experimentos de investigacion en aprendizaje centrado en objetos: evaluar enfoques que usan difusion como senal de supervision no supervisada.
- Generacion composicional condicionada por slots: construir escenas nuevas combinando los slots extraidos de varias imagenes.
- Prototipado de interfaces de edicion por objetos: exponer los slots como entidades manipulables en herramientas de edicion.
- Analisis de escenas para tareas auxiliares: usar los mapas de 32 x 32 como regiones gruesas de objetos en pipelines de analisis de imagenes.

## Benchmarks y rendimiento

Evaluacion en COCO val2017 segun la model card (mejor de tres ejecuciones que difieren solo en la semilla):

| Modelo | FG-ARI | mBO-i | mBO-c |
|---|---|---|---|
| Este modelo | 43,79 | 36,12 | 39,57 |
| Paper | 41,4 | 35,1 | 39,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo es de vision, no de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el codigo de ejemplo usa imagenes de 448 x 448 y carga DINOv2-base y Stable Diffusion v1.5 ademas de los 116,8 M de parametros entrenados.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el uso de Stable Diffusion v1.5 en FP16 se necesitan aproximadamente 8-10 GB de VRAM, dato no confirmado por la fuente.
- Cabe en GPU de consumo (por ejemplo RTX 3090/4090) segun el tamano de los modelos base, aunque no hay cifras oficiales.
- Opciones de despliegue: pipeline `SlotAdaptPipeline` de la libreria diffusers (instalacion via `pip install git+https://github.com/kaanakan/SlotAdapt`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la informacion proporcionada; no se indican modelos alternativos de aprendizaje centrado en objetos ni de segmentacion no supervisada comparables.

## Limitaciones y advertencias

- Las mascaras son mapas de 32 x 32 reescalados, por lo que los contornos son gruesos.
- Un objeto puede quedar dividido en varios slots o compartir slot con su entorno; eliminar un slot puede borrar solo una parte del objeto.
- Las reconstrucciones preservan la disposicion y los objetos, no los detalles exactos ni los rostros.
- El repositorio solo contiene slot attention y adaptadores: es obligatorio descargar facebook/dinov2-base y stable-diffusion-v1-5 en las revisiones usadas en entrenamiento.
- Licencia MIT: permite uso comercial, aunque no se detallan restricciones adicionales.
- No se documentan sesgos concretos ni riesgos de alucinacion (el modelo es generativo de imagenes y podria reconstruir detalles incorrectos segun la limitacion anterior).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaanakan/slotadapt-coco
- Paper (arXiv:2501.15878): https://arxiv.org/abs/2501.15878
- Repositorio GitHub: https://github.com/kaanakan/SlotAdapt
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-base
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
