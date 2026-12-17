# fastforks/tiny-vit-5m-224-dist-in22k-ft-in1k-fp16

## Resumen

`fastforks/tiny-vit-5m-224-dist-in22k-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/tiny_vit_5m_224.dist_in22k_ft_in1k`, un modelo de vision TinyViT de 5 millones de parametros desarrollado por Microsoft Corporation y distribuido a traves de la libreria `timm`. El modelo original sigue el esquema de preentrenamiento en ImageNet-22k con destilacion, seguido de fine-tuning en ImageNet-1k a resolucion 224x224.

La aportacion de esta ficha no es un modelo nuevo, sino una version optimizada en almacenamiento: el checkpoint pasa de 21,64 MB a 12,24 MB sin reentrenamiento, manteniendo en FP32 los vectores y ciertos tensores sensibles a la precision. El autor, fastforks, valida la equivalencia funcional frente al original en una RTX 5060 Ti en modo CUDA FP16, con tensores y salidas doradas identicos.

Es relevante para desarrolladores que despliegan clasificadores de imagen ligeros en produccion, donde el ahorro de tamano de descarga y almacenamiento importa y se busca inferencia FP16 en CUDA sin sacrificar comportamiento respecto al checkpoint de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (vision transformer jerarquico con convoluciones locales) |
| Parametros totales | 5 millones (segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | FP16 con tensores sensibles en FP32; checkpoint original en precision completa |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TinyViT es una arquitectura de vision transformer jerarquica que combina bloques de atencion con convoluciones locales (`local_conv`) en las distintas etapas, lo que reduce el coste computacional frente a un ViT estandar manteniendo capacidad de representacion. El checkpoint base `tiny_vit_5m_224.dist_in22k_ft_in1k` fue preentrenado por Microsoft con destilacion sobre ImageNet-22k y posteriormente ajustado en ImageNet-1k a 224x224.

Esta version concreta no ha sido reentrenada: es una conversion de precision mixta realizada por fastforks el 17 de diciembre de 2026. La conversion conserva en FP32 los vectores y tensores seleccionados por sensibilidad a la precision (cabecera, `patch_embed`, `local_conv` de varias etapas y los `downsample`), segun la lista de prefijos `--keep` documentada en la model card. El script de conversion y las herramientas estan publicados en el repositorio `kleinicke/fastforks` bajo Apache-2.0.

## Capacidades

- Clasificacion de imagenes a 224x224 (fine-tuning sobre ImageNet-1k como tarea de referencia).
- Extraccion de caracteristicas visuales mediante el backbone TinyViT para tareas downstream.
- Inferencia en CUDA FP16 con equivalencia funcional verificada frente al checkpoint original.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No incluye modo de pensamiento, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en el borde o en servidores de baja capacidad: con 5 millones de parametros y un checkpoint de 12,24 MB en FP16, el modelo cabe holgadamente en memoria y permite servir clasificadores de imagen con latencia baja en GPUs modestas o incluso CPU.
- Filtrado previo en pipelines de datos: usar el backbone para descartar o etiquetar imagenes antes de pasarlas a modelos mayores, reduciendo coste computacional en procesos de curacion de datasets.
- Deteccion de contenido en flujos de moderacion: clasificador ligero para prefiltrar categorias visuales antes de una revision mas fina con modelos de mayor tamano.
- Extraccion de embeddings para busqueda visual: emplear las representaciones del backbone como caracteristicas para indexar y recuperar imagenes por similitud.
- Prototipado rapido de tareas de vision: punto de partida con fine-tuning sobre datasets propios pequenos, aprovechando el preentrenamiento en ImageNet-22k y el bajo coste de ajuste.
- Despliegue en entornos con restricciones de almacenamiento o ancho de banda: el ahorro de 21,64 MB a 12,24 MB facilita distribucion de actualizaciones en dispositivos o contenedores con cuotas estrictas.
- Validacion de pipelines de inferencia FP16: usar la equivalencia documentada frente al original como referencia para comprobar que una conversion de precision no altera las salidas en CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion de equivalencia funcional frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas doradas |
|---|---:|---:|
| portable | 198 | 1 |
| kernels | 188 | 1 |

En ambos modos, el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de ejecucion y salidas doradas identicos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5 millones de parametros y un checkpoint de 12,24 MB en FP16, el modelo ocupa del orden de decenas de MB en memoria, incluyendo activaciones para entradas de 224x224.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor valido en una RTX 5060 Ti. Tambien es viable en GPUs de gama baja y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con CUDA, y tambien en CPU.
- Opciones de despliegue: inferencia via `timm` (cargando el checkpoint safetensors), herramientas de conversion de FastForks para generar la version FP16, y frameworks estandar de PyTorch/ONNX para servir el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/tiny-vit-5m-224-dist-in22k-ft-in1k-fp16 | 5 M | 224x224 | Apache-2.0 | Hugging Face (este repo) |
| timm/tiny_vit_5m_224.dist_in22k_ft_in1k | 5 M | 224x224 | Apache-2.0 | Hugging Face (checkpoint original, 21,64 MB) |
| Otros ViT ligeros de timm (p. ej. variantes ViT-tiny) | no disponible | 224x224 | Apache-2.0 | Hugging Face via timm |

La comparativa directa mas relevante es frente al checkpoint original: misma arquitectura, mismos parametros y misma licencia, con la diferencia de tamano (12,24 MB frente a 21,64 MB) y de precision (FP16 con tensores sensibles en FP32 frente a precision completa). Para alternativas de otros backbones ligeros no se dispone de datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier limitacion del checkpoint original de TinyViT aplica igualmente aqui.
- La equivalencia funcional se verifico en un unico entorno (RTX 5060 Ti, CUDA FP16) y con un numero reducido de llamadas doradas; no se garantiza comportamiento identico en otras GPUs, versiones de CUDA o modos de ejecucion.
- Los tensores mantenidos en FP32 son necesarios para preservar la precision; eliminarlos o convertir todo a FP16 puede degradar las salidas.
- No hay datos publicados de benchmarks de precision (por ejemplo, accuracy en ImageNet-1k) en la informacion disponible.
- El modelo es solo de vision: no soporta texto, tool calling ni agentes.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos; el aviso NOTICE del repositorio debe conservarse.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0,0 GB en los metadatos, lo que sugiere que los pesos pueden no estar subidos o que los metadatos estan incompletos; conviene verificar la disponibilidad real del archivo safetensors antes de integrarlo en produccion.
- La fecha de creacion indicada (2026-12-17) es futura respecto a la fecha habitual de consulta; debe tratarse como metadato a verificar.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/tiny-vit-5m-224-dist-in22k-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k
- README del modelo base: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k/blob/b46989c2a2c95e7612b919a6f5e2cd7dcf4f1271/README.md
- Checkpoint original: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k/resolve/b46989c2a2c95e7612b919a6f5e2cd7dcf4f1271/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
