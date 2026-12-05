# litert-community/vit_base_patch16_224.augreg2_in21k_ft_in1k

## Resumen

`litert-community/vit_base_patch16_224.augreg2_in21k_ft_in1k` es la conversion al formato LiteRT (TFLite) del checkpoint ViT-B/16 de TIMM entrenado con la receta AugReg2 y afinado sobre ImageNet-1k. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos de `timm/vit_base_patch16_224.augreg2_in21k_ft_in1k` en un unico fichero `model.tflite`, pensado para inferencia en dispositivos moviles, navegador y edge.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet y, al ser un Vision Transformer completo, tambien puede emplearse como backbone de caracteristicas visuales. La arquitectura es el ViT original de Dosovitskiy et al. (2020): parches de 16x16 sobre entradas de 224x224, 12 capas de transformer, 86,6 millones de parametros y 16,9 GMACs por imagen.

Su relevancia actual es practica: permite llevar un ViT-B/16 a produccion sin runtime de PyTorch, con un repositorio de 0,5 GB y un solo fichero de pesos. La contrapartida es que la model card es minima y no documenta licencia, idiomas ni resultados de benchmarks del checkpoint convertido, por lo que la evaluacion debe hacerse contra el modelo base de TIMM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches 16x16, 12 capas |
| Parametros totales | 86,6 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 224 x 224 px |
| Tipos de cuantizacion | No disponible en la model card (el fichero distribuido es `model.tflite`; se desconoce si es float32, float16 o int8) |
| Idiomas soportados | No disponible (tarea visual, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | TFLite (`model.tflite`), libreria LiteRT |
| Dataset de evaluacion | ImageNet-1k |
| Dataset de preentrenamiento | ImageNet-21k |
| GMACs | 16,9 |
| Activaciones | 16,5 M |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `timm/vit_base_patch16_224.augreg2_in21k_ft_in1k` |

## Arquitectura y entrenamiento

El modelo es un transformer de vision estandar: la imagen se divide en 196 parches de 16x16, cada uno proyectado linealmente a un embedding, se anade un token de clase y codificacion posicional, y la secuencia resultante pasa por 12 bloques de self-attention multi-cabeza y MLP con normalizacion previa. La cabeza de clasificacion proyecta el token de clase a las 1.000 clases de ImageNet-1k.

El entrenamiento sigue la receta AugReg descrita en Steiner et al. (2021): preentrenamiento sobre ImageNet-21k con aumento de datos y regularizacion agresivos (AugReg2), seguido de ajuste fino sobre ImageNet-1k. La model card no detalla el numero de tokens vistos, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de vision supervisado. La innovacion tecnica del artefacto no esta en el entrenamiento sino en la conversion a LiteRT, que permite ejecutar el grafo en delegados de CPU, GPU o NPU de Android y en WebAssembly.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k a partir de entradas de 224x224.
- Extraccion de caracteristicas visuales como backbone congelado para tareas posteriores (deteccion, segmentacion, recuperacion de imagenes).
- Inferencia en dispositivos edge mediante el runtime LiteRT, sin dependencia de PyTorch.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales: no dispone de modo thinking, vision generativa ni audio; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Clasificacion en movil sin conexion: el fichero TFLite se integra en una app Android mediante el interprete LiteRT y clasifica fotos en el dispositivo, evitando enviar imagenes a un servidor y reduciendo la latencia a decenas de milisegundos en GPU movil.
- Moderacion de contenido visual en el edge: filtrado previo de imagenes en camaras o pasarelas para descartar categorias irrelevantes antes de un analisis mas costoso en la nube.
- Etiquetado automatico de catalogos de producto: preclasificacion de imagenes de e-commerce en categorias genericas de ImageNet como punto de partida para un afinado ligero con la taxonomia propia.
- Backbone para transfer learning: congelar el encoder y entrenar una cabeza lineal o un adaptador sobre un dataset de dominio especifico, aprovechando los 86,6 M de parametros ya preentrenados en ImageNet-21k.
- Recuperacion de imagenes por similitud: usar los embeddings del token de clase o de los parches como descriptor para busqueda visual en una base de datos vectorial.
- Control de calidad industrial: clasificacion de imagenes de linea de produccion en categorias de defecto conocidas, tras un ajuste fino, con despliegue en hardware embebido compatible con TFLite.
- Prototipado rapido en navegador: ejecucion del modelo con LiteRT para web en demos de clasificacion sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de coste computacional (86,6 M de parametros, 16,9 GMACs, 16,5 M de activaciones) y no incluye exactitud top-1 ni top-5 sobre ImageNet-1k para este checkpoint convertido. Para obtener cifras de referencia habria que consultar la ficha del modelo base en TIMM.

## Requisitos de hardware

- VRAM estimada: en float32, los 86,6 M de parametros ocupan aproximadamente 350 MB; en float16, unos 175 MB; en int8, unos 87 MB. Las activaciones anaden del orden de 16,5 M de elementos por imagen.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre sirve para inferencia por lotes; para entrenamiento o ajuste fino conviene una RTX 3090, RTX 4090, A100 o H100.
- GPU de consumo: cabe holgadamente en GTX 1650, RTX 2060, RTX 3060 y superiores, incluso en precision completa.
- Despliegue: el formato nativo es LiteRT (interprete TFLite en Android, Linux, iOS y WebAssembly). Para el checkpoint original de TIMM se puede usar PyTorch, ONNX Runtime, TensorRT o vLLM no aplica (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del delegado de LiteRT (CPU, GPU o NPU) y del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (ViT-B/16 AugReg2, LiteRT) | 86,6 M | 224x224 | ImageNet-21k + ImageNet-1k | No disponible | TFLite |
| `litert-community/vit-base-patch16-224` | ~86 M | 224x224 | Checkpoint de Google ViT | No disponible | TFLite |
| `timm/vit_base_patch16_224.augreg2_in21k_ft_in1k` | 86,6 M | 224x224 | ImageNet-21k + ImageNet-1k | No disponible | Safetensors / PyTorch |
| ResNet-50 (referencia CNN) | 25,6 M | 224x224 | ImageNet-1k | Apache 2.0 (segun implementacion) | Multiples |

La comparacion directa mas relevante es con la version LiteRT del checkpoint de Google: misma arquitectura ViT-B/16, pero pesos y preprocesamiento distintos, por lo que no son intercambiables sin ajustar la normalizacion de entrada. Frente al checkpoint original de TIMM, este artefacto solo cambia el formato de despliegue.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del checkpoint base de TIMM antes de desplegar en produccion.
- No se documenta el esquema de cuantizacion del fichero TFLite, de modo que la precision real puede diferir de la del modelo en float32.
- El preprocesamiento es especifico del checkpoint AugReg2 y no coincide con el del ViT de Google; usar la normalizacion equivocada degrada la exactitud de forma silenciosa.
- Entrada fija de 224x224: no admite resoluciones arbitrarias sin reconversion del grafo.
- Entrenado sobre ImageNet-1k, hereda los sesgos de esa taxonomia y de su distribucion de imagenes; el rendimiento cae en dominios alejados (imagen medica, satelital, industrial).
- Riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion; conviene calibrar umbrales o anadir deteccion de OOD.
- No es un modelo generativo ni de lenguaje: no soporta prompts, tool calling ni razonamiento multi-paso.
- Solo 121 descargas y 1 like en el momento de la consulta: ecosistema pequeno, poca validacion comunitaria y riesgo de falta de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/vit_base_patch16_224.augreg2_in21k_ft_in1k
- Modelo base en TIMM: https://huggingface.co/timm/vit_base_patch16_224.augreg2_in21k_ft_in1k
- Version LiteRT del checkpoint de Google: https://huggingface.co/litert-community/vit-base-patch16-224
- Checkpoint original de Google: https://huggingface.co/google/vit-base-patch16-224
- Paper AugReg: https://arxiv.org/abs/2106.10270
- Paper ViT original: https://arxiv.org/abs/2010.11929v2
- Repositorio de vision_transformer de Google: https://github.com/google-research/vision_transformer
- Repositorio PyTorch Image Models (TIMM): https://github.com/huggingface/pytorch-image-models
