# fastforks/owlv2

## Resumen

OWLv2 es un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary) desarrollado por Google y publicado en el articulo arXiv:2306.09683 (Minderer et al., 2023). A diferencia de los detectores clasicos con un conjunto cerrado de clases, OWLv2 permite especificar las clases a detectar en tiempo de inferencia mediante texto libre, puntuando cada propuesta de caja contra los embeddings de texto de un codificador CLIP. Este repositorio, `fastforks/owlv2`, es una ficha de modelo (no aloja pesos) que distribuye el modelo a traves de la libreria de inferencia `fastforks`, con dos variantes basadas en las torres de imagen CLIP B/16 y L/14.

El modelo resuelve el problema de la deteccion y segmentacion de instancias con vocabulario abierto, sin necesidad de reentrenamiento para nuevas categorias. Es relevante porque combina deteccion de objetos e instancia de segmentacion en un unico flujo, con soporte para CUDA/PyTorch y backends optimizados (`portable` y `kernels`). La ficha reporta mejoras de velocidad de hasta 5,1x frente a la implementacion original y un consumo de memoria reducido, lo que facilita su despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ViT + cabeza de deteccion, estilo OWL-ViT/CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen: cualquier H x W >= 32, rellenada a multiplo de 32; resize a 960 px en B/16 y 1008 px en L/14) |
| Tipos de cuantizacion | fp32 (original), fp16 (probado en portable y kernels); no se especifican otras |
| Idiomas soportados | no disponible (deteccion por texto libre en ingles via vocabulario CLIP BPE) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos alojados en los repositorios de Google, no en este repo) |
| Libreria / pipeline | fastforks / object-detection |
| Variantes | `owlv2-b16@1` (base-patch16-ensemble), `owlv2-l14@1` (large-patch14-ensemble) |
| Backends | `portable`, `kernels`; tambien torch.compile y TensorRT |

## Arquitectura y entrenamiento

OWLv2 es un modelo de deteccion de objetos de vocabulario abierto. Una torre de imagen CLIP ViT predice una caja por parche de la imagen y la puntua frente a los embeddings de texto CLIP de los nombres de clase en texto libre. En tiempo de llamada se pasa `text=[...]`; por defecto se usan las 80 clases de COCO. La imagen se rellena hasta formar un cuadrado y se redimensiona a 960 px (B/16) o 1008 px (L/14). El modulo portable `module()` es la torre de imagen con las cabezas y los nombres de COCO como consultas constantes. El modelo produce `boxes`, `scores`, `labels` y mascaras de instancia.

El entrenamiento se apoya en autoentrenamiento sobre pares imagen-texto de WebLI (datos web de Google no liberados) con pseudo-cajas generadas por un anotador OWL-ViT, entrenado a su vez con Objects365 y Visual Genome. Posteriormente se aplica un ensamblaje de pesos del modelo y su fine-tuning sobre Objects365 + Visual Genome. El articulo de referencia es arXiv:2306.09683 y los checkpoints de ensamblaje proceden de Google.

## Capacidades

- Deteccion de objetos de vocabulario abierto con clases definidas en texto libre en tiempo de inferencia.
- Segmentacion de instancias: devuelve mascaras ademas de cajas, etiquetas y puntuaciones.
- Generacion de cajas por parche de imagen y puntuacion frente a embeddings de texto CLIP.
- Ejecucion en CUDA/PyTorch con backends `portable` y `kernels`, y soporte de torch.compile y TensorRT.
- Manejo de imagenes de entrada de cualquier H x W >= 32 (rellenadas a multiplo de 32); probado hasta 3000x4000 en fp16.
- Capacidad multilingue: no disponible (el vocabulario de texto de CLIP es BPE de ingles).
- No dispone de modo think ni de razonamiento generativo; es un detector discriminativo.
- Outputs: `boxes`, `scores`, `labels` y mascaras de instancia (segun la model card).

## Casos de uso

- Deteccion de objetos generica en produccion: el modelo permite definir las clases en texto en tiempo de ejecucion (`text=[...]`), lo que evita reentrenar para nuevas categorias en pipelines de vision industrial o de inventario.
- Segmentacion de instancias para anotacion automatica: genera cajas y mascaras que pueden usarse como pseudoetiquetas para pre-entrenar o fine-tunear otros modelos de segmentacion.
- Moderacion de contenido visual: la consulta por texto libre permite filtrar categorias arbitrarias (por ejemplo objetos concretos) sin cambiar los pesos del modelo.
- Analisis de imagenes en retail y e-commerce: deteccion de articulos con vocabulario abierto y puntuacion de cajas para conteo y localizacion.
- Vision en robotica o conduccion: deteccion de objetos no vistos durante el entrenamiento, con latencia reducida gracias al backend `kernels` (18 ms en B/16 a 800x1344 en RTX 5060 Ti).
- Procesamiento de imagenes de alta resolucion: soporta entradas de hasta 3000x4000 en fp16 con ~1,1 GiB de pico en B/16 y ~1,7 GiB en L/14, adecuado para documentos, satelite o vigilancia.
- Busqueda visual y recuperacion multimodal: puntuacion de coincidencias entre regiones de imagen y descripciones textuales mediante embeddings CLIP.
- Aceleracion de inferencia con TensorRT: el modelo reporta 18,4 ms (B/16) y 95,9 ms (L/14) a 800x1344, util para despliegues en borde con GPU.

## Benchmarks y rendimiento

La ficha de fastforks reporta tiempos y memoria en GPU RTX 5060 Ti 16 GB (fp16) a 800x1344:

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `owlv2-b16` | 92,3 | 31,1 | 18,0 | 5,1x | 921/960 | 423/446 | 425/466 |
| `owlv2-l14` | 212 | 156 | 87,7 | 2,4x | 2550/2606 | 1027/1062 | 1029/1062 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Portable (s) | Kernels (s) |
|---|---|---|---|---|---|---|
| `owlv2-b16` | 8,22 | 2,61 | 2,82 | 0,74 | 0,26 | 0,24 |
| `owlv2-l14` | 9,55 | 3,15 | 3,33 | 1,18 | 0,41 | 0,41 |

torch.compile y TensorRT (input 800x1344):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Compile cold (s) | ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `owlv2-b16` | 31,1 ms | 28,5 ms | 18,4 ms | 18,0 ms | 10,6 | 25,9 |
| `owlv2-l14` | 156 ms | 141 ms | 95,9 ms | 87,7 ms | 12,4 | 33,8 |

Velocidad fija por resolucion (portable / kernels):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP |
|---|---|---|---|---|---|
| `owlv2-b16` | portable | 30,3 ms / 417-458 MiB | - | 31,8 ms / 451-528 MiB | - |
| `owlv2-b16` | kernels | 23,1 ms / 416-472 MiB | - | 24,9 ms / 451-568 MiB | - |
| `owlv2-l14` | portable | 155,0 ms / 1026-1184 MiB | - | - | - |

No se han publicado resultados de benchmarks de precision (por ejemplo, mAP en LVIS o COCO) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `owlv2-b16` necesita ~423-466 MiB de pico en 800x1344 (fp16, portable/kernels) y ~921 MiB en la implementacion original; `owlv2-l14` ~1027-1062 MiB en portable/kernels y ~2550 MiB en original. En resolucion 1080x1920, B/16 usa ~451-568 MiB.
- GPU recomendadas: el rendimiento reportado se midio en una RTX 5060 Ti 16 GB; por consumo (menos de 2 GiB en L/14), el modelo cabe en GPUs consumer como RTX 4090, RTX 4080, RTX 3090 o RTX 4060 Ti.
- Cabe en GPU consumer: si. El L/14 en fp16 requiere alrededor de 1-1,8 GiB segun backend.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), torch.compile y TensorRT (via ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 18,0 ms (B/16) y 87,7 ms (L/14) a 800x1344 con kernels; primera llamada ~0,24-0,41 s. No se reporta throughput (imagenes por segundo) en la informacion disponible.
- Preparacion con TensorRT: 10,6-12,4 s de compilacion y 25,9-33,8 s de construccion ONNX+engine; consumo de engine+torch de ~655-726 MiB (B/16) y ~1786-1820 MiB (L/14).

## Comparativa con modelos similares

No se dispone de datos de rendimiento (mAP, F1) de este modelo ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales disponibles.

| Modelo | Tipo | Vocabulario | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/owlv2` (B/16 y L/14) | Deteccion + segmentacion open-vocabulary | Texto libre en inferencia (default 80 COCO) | Imagen H x W >= 32, resize 960/1008 px | Apache-2.0 | Repo de ficha; pesos en google/owlv2-* |
| OWL-ViT (Google, arXiv) | Deteccion open-vocabulary | Texto libre | Imagen | Apache-2.0 (segun repo base) | Google |
| Grounding DINO | Deteccion open-vocabulary | Texto libre | Imagen | no disponible | Disponible publicamente |
| YOLO-series (clasico) | Deteccion vocabulario cerrado | Fijo | Imagen | variable | Disponible publicamente |

Los modelos alternativos indicados son referencias de la misma categoria; no se han consultado sus fichas para esta ficha y no se incluyen numeros comparativos.

## Limitaciones y advertencias

- Este repositorio no aloja los pesos: el modelo descarga los pesos desde los repositorios de Google (`google/owlv2-base-patch16-ensemble`, `google/owlv2-large-patch14-ensemble`) y verifica su SHA-256; requiere acceso a esos repositorios.
- Riesgo de alucinacion: como todo detector open-vocabulary, puede producir cajas y puntuaciones sobre categorias no presentes en la imagen, especialmente con etiquetas de texto poco especificas.
- Idiomas: la informacion no confirma soporte multilingue; el vocabulario CLIP BPE es de ingles, por lo que las etiquetas en otros idiomas pueden degradar la deteccion.
- Datos de entrenamiento no liberados (WebLI); sesgos derivados de los datos web y de Objects365/Visual Genome no se documentan.
- Licencia: codigo Apache-2.0; la modelo card advierte "research-use package; check them before any other use" y pide revisar las cadenas de licencia originales antes de usos distintos.
- Precision: no se publican metricas de precision (mAP) en la informacion disponible; no se debe asumir una calidad concreta sin evaluacion propia.
- Tier experimental: la ficha del modelo clasifica la tarea como "experimental".
- Rendimiento medido solo en una GPU (RTX 5060 Ti 16 GB, fp16); la latencia en otros entornos no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/owlv2
- Repositorio de codigo: https://github.com/kleinicke/fastforks
- Define kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original: https://github.com/huggingface/transformers (commit c4c4605f9618)
- Pesos base B/16: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Pesos base L/14: https://huggingface.co/google/owlv2-large-patch14-ensemble
- Articulo: https://arxiv.org/abs/2306.09683
- Evidencia de licencia: https://huggingface.co/google/owlv2-base-patch16-ensemble/blob/cfd3195ba4ea9592eec887ded089f4c08eff231d/README.md
- Hash completo en card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/owlv2/card.toml
