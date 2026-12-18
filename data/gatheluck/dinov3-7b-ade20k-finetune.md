# gatheluck/dinov3-7b-ade20k-finetune

## Resumen

`gatheluck/dinov3-7b-ade20k-finetune` es un modelo de segmentacion de imagenes obtenido mediante fine-tuning del backbone DINOv3 ViT-7B/16 de Meta AI sobre el conjunto de datos ADE20K. Lo publica la organizacion gatheluck en Hugging Face y esta pensado como baseline de vision para tareas de segmentacion semantica densa. El modelo base, `facebook/dinov3-vit7b16-pretrain-lvd1689m`, es un Vision Transformer de aproximadamente 7.000 millones de parametros con parches de 16x16, preentrenado con el objetivo de auto-supervision DINOv3 sobre el corpus LVD-1689M.

La relevancia de esta ficha radica en que ejemplifica el patron actual de reutilizacion de backbones fundacionales de vision de gran escala: en lugar de entrenar desde cero, se adapta un ViT de 7B a una tarea concreta de segmentacion (ADE20K, con 150 clases de escena) y se distribuye como checkpoint listo para inferencia. El repositorio ocupa 40,3 GB, coherente con pesos en precision completa o media para un modelo de ese tamano.

El acceso esta restringido (gated): es necesario aceptar las condiciones de la licencia DINOv3 en Hugging Face antes de descargar los pesos. No se dispone de informacion sobre hiperparametros de entrenamiento, cabecera de segmentacion ni metricas publicadas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) con fine-tuning para segmentacion; backbone DINOv3 |
| Parametros totales | ~7.000 millones (segun nomenclatura "7b" del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 (etiquetada como "other" en Hugging Face; acceso restringido) |
| Formato de pesos | no disponible (repo de 40,3 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un ViT con parches de 16x16 y aproximadamente 7.000 millones de parametros, preentrenado por Meta AI con el metodo auto-supervisado DINOv3 sobre el dataset LVD-1689M (un corpus de imagenes a gran escala curado para preentrenamiento). DINOv3 produce representaciones densas de alta calidad que se transfieren bien a tareas downstream de vision, incluida la segmentacion semantica.

Sobre ese backbone, gatheluck ha realizado un fine-tuning supervisado con ADE20K, un benchmark de segmentacion semantica de escenas con 150 clases. La informacion disponible no detalla la cabecera de segmentacion empleada (por ejemplo, si es un decodificador tipo Mask2Former, un linear head o un adaptador), ni el numero de epochs, la resolucion de entrenamiento, la funcion de perdida o si se congelaron capas del backbone. Tampoco se especifica si se aplico alguna tecnica de eficiencia como LoRA o congelacion parcial. El pipeline declarado en Hugging Face es `image-segmentation`.

## Capacidades

- Segmentacion semantica de imagenes: el pipeline declarado es `image-segmentation`, orientado a etiquetar cada pixel de una imagen con una de las clases de ADE20K.
- Extraccion de caracteristicas visuales densas: al derivar de DINOv3, el backbone es util para representaciones de imagen de alta calidad, aunque la ficha se centra en la tarea de segmentacion.
- Transferencia a escenas interiores y exteriores: ADE20K cubre 150 clases de escena, lo que incluye objetos, mobiliario, vegetacion, estructuras y elementos de entorno.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, agentes ni multilingue, al ser un modelo exclusivamente de vision.
- No se documenta modo thinking, audio ni otras modalidades.

## Casos de uso

- Segmentacion semantica de escenas para analisis de imagenes de interior: el modelo puede etiquetar pixel a pixel elementos como paredes, suelos, muebles o ventanas en fotografias de interiores, aprovechando el entrenamiento sobre ADE20K.
- Anotacion automatica de datasets de vision: sirve como preetiquetador para acelerar la creacion de mascaras de segmentacion en proyectos propios, reduciendo el trabajo manual de anotacion.
- Baseline de investigacion en segmentacion: al ser un fine-tuning estandar de un backbone DINOv3 7B sobre ADE20K, es un punto de comparacion para experimentos con cabeceras o estrategias de adaptacion alternativas.
- Analisis de imagenes en pipelines de vision por computador: puede integrarse como etapa de segmentacion en sistemas de inspeccion o catalogacion de imagenes donde se requiera separar regiones de escena.
- Extraccion de caracteristicas para tareas downstream: el backbone ViT-7B puede reutilizarse para clasificacion, deteccion o retrieval visual tras un nuevo fine-tuning, aunque el checkpoint publicado esta especializado en segmentacion.
- Evaluacion de coste/rendimiento de backbones de vision a gran escala: util para medir el compromiso entre calidad de segmentacion y requisitos de VRAM en un ViT de 7B frente a alternativas mas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de mIoU, accuracy por clase ni comparaciones numericas con otros modelos en la ficha de Hugging Face ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un ViT de ~7.000 millones de parametros, la inferencia en precision completa (fp32) requiere del orden de 28 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 14 GB de pesos mas activaciones; en cuantizacion de 8 bits aproximadamente 7 GB de pesos. Estas cifras son estimaciones generales, no datos publicados del modelo.
- GPU recomendadas: para inferencia comoda en precision media, GPU con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4 de 24 GB). Para precision completa o lotes grandes, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como RTX 3090 o RTX 4090 usando fp16/bf16 o cuantizacion; en GPUs de 16 GB probablemente solo con cuantizacion agresiva y resoluciones reducidas, sin datos confirmados.
- Opciones de despliegue: no se documentan en la informacion disponible. Al ser un modelo de vision con pipeline `image-segmentation`, seria desplegable mediante frameworks de inferencia de Hugging Face (Transformers, Optimum) o servidores tipo TGI con soporte de vision, aunque no consta compatibilidad verificada con vLLM, llama.cpp u Ollama (estos ultimos orientados a LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-ade20k-finetune | ~7B | Segmentacion semantica (ADE20K) | no disponible | DINOv3 (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | Backbone de vision auto-supervisado | no disponible | DINOv3 (gated) | Hugging Face |
| Backbones de segmentacion tipo Mask2Former / SegFormer (familia) | Desde decenas de millones hasta ~1B | Segmentacion semantica | Resolucion variable | Diversas (MIT, Apache, etc.) | Amplia disponibilidad publica |

La comparativa detallada con metricas no esta disponible en la informacion proporcionada. Como referencia cualitativa, este checkpoint es un fine-tuning de un backbone DINOv3 7B, por lo que su tamano es notablemente mayor que el de la mayoria de modelos especializados en segmentacion (SegFormer, Mask2Former), lo que implica mayor coste computacional a cambio de representaciones potencialmente mas ricas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de la licencia DINOv3 en Hugging Face; sin ello no se pueden descargar los pesos.
- Licencia DINOv3: las condiciones de uso (incluido uso comercial) deben consultarse en la licencia oficial de DINOv3; no se detallan en la informacion disponible.
- Dominio limitado: el fine-tuning se ha realizado sobre ADE20K, un dataset de escenas con 150 clases; el rendimiento fuera de ese dominio o con clases no presentes puede degradarse.
- Sin metricas publicadas: no hay mIoU ni evaluaciones que permitan juzgar la calidad real del checkpoint; se recomienda validarlo en un conjunto propio antes de usarlo en produccion.
- Sin documentacion de entrenamiento: no se conocen hiperparametros, cabecera ni estrategia de adaptacion, lo que dificulta reproducir o extender el modelo.
- Riesgo de sesgo: los datasets de vision como ADE20K pueden reflejar sesgos en la distribucion de escenas y objetos; no se documentan analisis de sesgo.
- Tamano elevado: con ~7B de parametros y un repo de 40,3 GB, el despliegue exige hardware de gama alta o cuantizacion, y la latencia puede ser alta en GPUs de consumo.
- Modelo exclusivamente de vision: no procesa texto ni tiene capacidades linguisticas; no debe esperarse soporte multilingue ni de instrucciones en lenguaje natural.
- Fecha de creacion en metadatos: 2026-12-18; verificar la vigencia y posibles actualizaciones del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-ade20k-finetune
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
