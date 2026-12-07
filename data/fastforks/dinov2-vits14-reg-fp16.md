# fastforks/dinov2-vits14-reg-fp16

## Resumen

dinov2-vits14-reg-fp16 es una conversion a float16 de los pesos originales de DINOv2 ViT-S/14 con registros (reg4), un modelo de vision auto-supervisado desarrollado por Meta AI (Facebook Research). DINOv2 produce representaciones visuales densas de proposito general que sirven como backbone para tareas de vision por computador sin ajuste fino, y este artefacto concreto es unicamente una reempaquetado de los pesos oficiales en formato safetensors float16, sin reentrenamiento ni modificacion de la arquitectura.

El modelo subyacente es un Vision Transformer pequeno (ViT-S) con parches de 14x14 y cuatro tokens de registro adicionales, entrenado con el objetivo auto-supervisado DINOv2 (destilacion self-distillation con perdida de coherencia de features). El checkpoint original pesa 88,3 MB en float32; esta version ocupa 45,3 MB en float16. La relevancia de este artefacto es practica: elimina la dependencia del pickle de PyTorch y reduce a la mitad el espacio y el ancho de banda de memoria en inferencia, manteniendo una fidelidad numerica verificada contra el original.

No es un modelo generativo ni conversacional: es un extractor de caracteristicas visuales. Su utilidad esta en pipelines de vision (clasificacion lineal sobre features, segmentacion, retrieval, deteccion de profundidad) donde se necesita un backbone ligero y rapido. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14) con 4 tokens de registro, entrenamiento auto-supervisado DINOv2 |
| Parametros totales | no disponible (ViT-S/14, aproximadamente 22 M en el backbone; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada tipica 518x518 en DINOv2) |
| Tipos de cuantizacion | float16 (pesos); 51 de 176 tensores flotantes convertidos a fp16, el resto permanece en float32 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo, 45,3 MB, SHA-256 `daf449cd...ef012f`) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer pequeno (ViT-S) con tamano de parche 14 y cuatro tokens de registro anadidos al token CLS, tal como se describe en el trabajo DINOv2. El entrenamiento se realizo de forma auto-supervisada por Meta AI sobre un dataset curado de imagenes sin etiquetas, con un objetivo que combina self-distillation (DINO) y perdida de consistencia de features (iBOT), y sin ajuste supervisado en el checkpoint base. Este artefacto no introduce cambios de arquitectura: conserva nombres de claves, formas y tensores enteros del original.

La conversion a float16 es determinista y selectiva: solo 51 de 176 tensores flotantes se redondean a fp16; las estadisticas de normalizacion, embeddings de posicion y token, tensores 0-d/1-d y cualquier matriz que fp16 alteraria de forma apreciable (valores fuera del rango de 65504 o error relativo superior a 1e-3) se mantienen en float32. El autor verifica que, cargado en fp16 en CUDA, el resultado es byte-identico al del original casteado a fp16, y que el golden test del modelo pasa con errores medios y maximos dentro de los limites establecidos (0,0038/0,0135 en modo portable y 0,0054/0,0198 en modo kernels).

## Capacidades

- Extraccion de caracteristicas visuales densas (patch-level y CLS) para imagenes.
- Clasificacion de imagenes mediante sonda lineal sobre las features congeladas.
- Segmentacion semantica y de instancias (con cabezas o metodos aguas abajo).
- Retrieval y busqueda por similitud visual (image-to-image, image-to-text con adaptadores).
- Estimacion de profundidad y correspondencia de puntos (capacidades reportadas para DINOv2 en general).
- Deteccion de objetos y tareas densas como backbone congelado.
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso.
- No es multilingue ni procesa texto: solo vision.

## Casos de uso

- Clasificacion de imagenes con sonda lineal: se congelan los pesos y se entrena un clasificador ligero sobre las features CLS, adecuado porque DINOv2 produce representaciones lineales separables sin ajuste fino.
- Busqueda visual y retrieval en catalogos: se indexan embeddings de imagenes y se recuperan por similitud coseno; el tamano reducido (45 MB) permite mantener el indice cerca del servicio.
- Segmentacion en pipelines de vision: se usa como backbone congelado para cabezas de segmentacion, aprovechando la coherencia espacial de las features por parche.
- Preprocesado de imagenes en sistemas de moderacion o deduplicacion: la extraccion de features permite detectar imagenes casi duplicadas o similares a bajo coste.
- Estimacion de profundidad monocular y correspondencia: util en robotica ligera o realidad aumentada donde se necesita un backbone pequeno y rapido.
- Despliegue en GPU de consumo: al ocupar 45 MB en fp16 y ser un ViT-S, cabe en cualquier GPU moderna (incluso integradas) y permite inferencia por lotes con baja latencia.
- Prototipado de investigacion en vision: sirve como baseline reproducible con licencia permisiva y sin dependencia de pickle de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificacion de fidelidad numerica de la conversion (errores medios/maximos contra la salida de referencia: 0,0038/0,0135 en modo portable y 0,0054/0,0198 en modo kernels), no metricas de tareas como ImageNet, ADE20K o COCO.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia por lotes pequenos; el archivo de pesos son 45,3 MB en fp16.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16; el autor verifico en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: si, incluidas RTX 20/30/40/50, GPUs integradas con soporte fp16 y aceleradores tipo Jetson.
- Opciones de despliegue: el autor usa la libreria fastforks; tambien es cargable como safetensors estandar con `load_state_dict` en PyTorch, y convertible a ONNX o TensorRT para produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2-vits14-reg-fp16 (este) | ViT-S/14, ~22 M (no declarado) | no aplica | no disponible | Apache-2.0 | Hugging Face |
| DINOv2 ViT-S/14 reg4 original (float32) | ViT-S/14, ~22 M | no aplica | no disponible | Apache-2.0 | dl.fbaipublicfiles.com |
| DINOv2 ViT-B/14 | ViT-B/14, ~86 M | no aplica | no disponible | Apache-2.0 | Meta AI |
| CLIP ViT-S/14 | ViT-S/14, ~22 M | no aplica | no disponible | MIT (segun variante) | Hugging Face |

La comparativa se limita a tamano, licencia y disponibilidad porque no hay datos de benchmarks en la informacion proporcionada. Frente al original float32, este artefacto ofrece la mitad de tamano y formato safetensors sin pickle; frente a CLIP, DINOv2 esta optimizado para features visuales densas y no para alineacion imagen-texto.

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: no produce texto, codigo ni respuestas; solo features visuales.
- La conversion a fp16 puede introducir diferencias numericas minimas en tareas muy sensibles; el autor verifica fidelidad, pero no se garantiza equivalencia exacta en todos los backends.
- No hay datos de benchmarks publicados en la informacion disponible, por lo que no se puede afirmar su rendimiento en tareas concretas sin evaluacion propia.
- DINOv2 puede heredar sesgos de su dataset de entrenamiento no etiquetado; no se documentan en la model card.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversion es de los mantenedores de fastforks.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vits14-reg-fp16
- Pesos originales: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_reg4_pretrain.pth
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- Licencia Apache-2.0 de DINOv2: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
