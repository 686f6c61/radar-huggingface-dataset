# Amr-185/sapiens2-seg-5b

## Resumen

Sapiens2-5B-Body-Part es un checkpoint de segmentacion por píxel de partes del cuerpo humana, con 29 clases (28 partes mas fondo), desarrollado por Meta a partir del backbone preentrenado facebook/sapiens2-pretrain-5b. Se trata de un Vision Transformer de 5.080 millones de parametros en su version de 5B, disenado especificamente para imagenes de personas y publicado con su propia licencia, Sapiens2 License.

El modelo resuelve una tarea concreta de visión por computador: asignar a cada píxel de una imagen una de las 28 partes anatomicas (o la clase fondo), trabajando a una resolucion de inferencia de 1024 x 768 píxeles. Es relevante porque forma parte de una familia escalonada (0.4B, 0.8B, 1B y 5B) que permite ajustar el coste computacional al caso de uso, y porque el 5B es la variante de mayor capacidad de la familia, con 56 capas, una dimension de embedding de 2432 y 32 cabezas de atencion.

La ficha se refiere al repositorio Amr-185/sapiens2-seg-5b, que replica el checkpoint de segmentacion de Meta (identificado como sapiens2_5b_seg.safetensors) con 0 descargas y 0 likes en el momento de la consulta. El modelo base y el desarrollo original son de Meta; el repositorio consultado es un espejo o redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Sapiens2 ViT backbone + cabeza de segmentacion Body-Part) |
| Parametros totales | 5.089.588.656 (~5.09 B segun metadatos del Hub); backbone: 5.071 B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de inferencia 1024 x 768, patch size 16) |
| Tipos de cuantizacion | no disponible (solo se distribuye safetensors en precision completa) |
| Idiomas soportados | no disponibles (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Sapiens2 License (license: other) |
| Formato de pesos | safetensors (fichero sapiens2_5b_seg.safetensors) |

Datos adicionales del backbone: embedding dim 2432, 56 capas, 32 cabezas de atencion, 15.722 TFLOPs por inferencia, patch size 16. Tamano del repositorio: 20,4 GB.

## Arquitectura y entrenamiento

El modelo es un Vision Transformer puro orientado a imagenes de personas, compuesto por un backbone Sapiens2 ViT (que corresponde al checkpoint facebook/sapiens2-pretrain-5b) y una cabeza de segmentacion de partes del cuerpo. El backbone tiene 5.071 B de parametros, 56 capas, dimension de embedding de 2432 y 32 cabezas de atencion; opera con parches de 16 x 16 y una resolucion de inferencia de 1024 x 768.

El entrenamiento consiste en un ajuste fino supervisado (finetune) del backbone preentrenado sobre la tarea de segmentacion por píxel con 29 clases (28 partes del cuerpo mas fondo). La informacion disponible no detalla el numero de tokens de imagen, la composicion del dataset de segmentacion, ni si se emplearon tecnicas adicionales como RLHF o DPO (no aplicables en un modelo de segmentacion). Tampoco se documenta una innovacion tecnica especifica mas alla de la escala del backbone y la familia de tamanos. Los resultados de la arquitectura se publican en arXiv:2604.21681.

## Capacidades

- Segmentacion por píxel de partes del cuerpo humana con 29 clases (28 partes anatomicas mas fondo).
- Pertenece a la familia Sapiens2 de segmentacion Body-Part, con variantes de 0.4B, 0.8B, 1B y 5B parametros.
- Inferencia a alta resolucion: 1024 x 768 píxeles con patch size 16.
- Procesamiento de imagen unico (pipeline image-segmentation); no genera texto.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- No dispone de capacidades multilingües ni de vision-lenguaje: es un modelo de vision puro.
- Sin capacidades de audio, video o thinking mode documentadas.

## Casos de uso

- Analisis de imagen medica deportiva o ergonomia: el modelo puede segmentar partes del cuerpo en fotografias de 1024 x 768 para estimar zonas de carga o postura, aprovechando su granularidad de 28 partes anatomicas.
- Moda y retail virtual: generacion de mascaras de partes del cuerpo para probadores virtuales o recomendacion de tallas, ya que la segmentacion por píxel permite separar tronco, extremidades y cabeza a alta resolucion.
- Animacion y motion capture asistido: extraccion de siluetas y regiones anatomicas por fotograma para pipelines de reconstruccion de pose o rigging, usando la version 5B cuando se prioriza precision sobre latencia.
- Contenido generativo y edicion: enmascarado de partes del cuerpo para inpainting o recoloreado selectivo de prendas y extremidades en flujos de edicion de imagen.
- Investigacion en vision centrada en humanos: banco de evaluacion y generacion de ground truth de partes del cuerpo sobre datasets propios, empleando el modelo como extractor de alta capacidad.
- Deporte y biomecanica: seguimiento de regiones anatomicas en secuencias de video procesadas fotograma a fotograma, con la variante 0.4B o 0.8B para tiempo real y la 5B para analisis offline.
- Moderacion de contenido y analitica de personas en imagen: localizacion de regiones del cuerpo para redactar o aplicar politicas de moderacion, aunque requiere revision de la licencia y de consideraciones eticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas cuantitativas de segmentacion (por ejemplo mIoU o pixel accuracy) ni comparaciones numericas con otros metodos; solo proporciona datos de arquitectura (5.071 B de parametros de backbone y 15.722 TFLOPs por inferencia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con pesos en safetensors de 20,4 GB en el repositorio, una carga en precision de 16 bits requiere del orden de 10-12 GB solo de pesos, mas activaciones para una entrada de 1024 x 768, lo que en la practica supera el rango de una GPU de 24 GB para inferencia holgada sin optimizaciones.
- GPU recomendadas: no disponibles datos oficiales; por tamano del modelo, son adecuadas GPU de centro de datos como A100 80GB o H100 para inferencia comoda, y GPU de 24 GB (por ejemplo RTX 4090) solo con tecnicas de reduccion de memoria o resolucion reducida.
- No cabe con holgura en GPU consumer de 24 GB; en consumer GPU de gama alta conviene usar las variantes 0.4B, 0.8B o 1B de la familia.
- Opciones de despliegue: el repositorio oficial (pip install -e . desde github.com/facebookresearch/sapiens2) y el script de demo ./scripts/demo/seg.sh; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que en todo caso no son el entorno previsto para este modelo de vision.
- Latencia y throughput: no disponibles; el dato oficial de coste computacional es 15.722 TFLOPs por inferencia del backbone.

## Comparativa con modelos similares

| Modelo | Parametros | FLOPs | Embed dim | Capas | Cabezas | Licencia |
|---|---|---|---|---|---|---|
| Sapiens2-0.4B (seg) | 0.398 B | 1.260 T | 1024 | 24 | 16 | Sapiens2 License |
| Sapiens2-0.8B (seg) | 0.818 B | 2.592 T | 1280 | 32 | 16 | Sapiens2 License |
| Sapiens2-1B (seg) | 1.462 B | 4.715 T | 1536 | 40 | 24 | Sapiens2 License |
| Sapiens2-5B (seg, este) | 5.071 B | 15.722 T | 2432 | 56 | 32 | Sapiens2 License |

Todas las variantes comparten licencia y tarea, difiriendo solo en la escala de la arquitectura. No se dispone de comparativa de rendimiento con modelos externos (Reales, DensePose o similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en imagenes de personas: el dominio de "human-centric" limita su uso fuera de este tipo de contenido.
- Riesgo de degradacion en imagenes con oclusiones, poses atipicas o personas de cuerpo parcial, comportamiento habitual en segmentacion por píxel aunque no se documenta en la model card.
- Posibles sesgos derivados de los conjuntos de entrenamiento de imagenes de personas; la informacion disponible no detalla su composicion.
- Restriccion de licencia: la Sapiens2 License es una licencia "other" distinta de las licencias abiertas estandar, por lo que el uso comercial requiere revisar explicitamente LICENSE.md del repositorio.
- Repositorio consultado con 0 descargas y 0 likes: la disponibilidad y el soporte de esta copia (Amr-185/sapiens2-seg-5b) no estan garantizados frente al repositorio oficial de Meta.
- El repo pesa 20,4 GB, lo que impone requisitos de almacenamiento y ancho de banda considerables.
- No se ofrecen datos oficiales de cuantizacion ni de despliegue optimizado; no hay metricas de latencia ni de rendimiento publicadas.
- La resolucion fija de inferencia (1024 x 768 con patch 16) condiciona el coste computational a 15.722 TFLOPs y limita el despliegue en entornos de baja capacidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Amr-185/sapiens2-seg-5b
- Modelo base: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Paper: https://arxiv.org/pdf/2604.21681
- Proyecto: https://rawalkhirodkar.github.io/sapiens2
- Codigo: https://github.com/facebookresearch/sapiens2
- Guia de segmentacion: https://github.com/facebookresearch/sapiens2/blob/main/docs/SEG.md
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Coleccion Sapiens2: https://huggingface.co/collections/facebook/sapiens2
- Variante 0.4B: https://huggingface.co/facebook/sapiens2-seg-0.4b
- Variante 0.8B: https://huggingface.co/facebook/sapiens2-seg-0.8b
- Variante 1B: https://huggingface.co/facebook/sapiens2-seg-1b
