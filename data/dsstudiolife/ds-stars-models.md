# dsstudiolife/ds-stars-models

## Resumen

`dsstudiolife/ds-stars-models` no es un modelo de lenguaje propiamente dicho, sino un repositorio de respaldo de pesos en formato ONNX para la aplicacion de seleccion de fotos DS-STARS (DS.STUDIO). El autor, dsstudiolife, lo mantiene como espejo de dependencias que la aplicacion descarga primero de fuentes oficiales (PyPI de NVIDIA y Hugging Face de los autores originales) y a las que recurre cuando esas fuentes no estan disponibles. El repositorio ocupa 8,7 GB y se actualizo por ultima vez el 26 de diciembre de 2026.

El contenido son pesos de terceros: YOLO11x para deteccion de objetos, CLIP ViT-L/14 (solo la torre visual), DINOv2-L, LVFace-B de ByteDance para reconocimiento facial y RetinaFace R34 para deteccion de rostros, ademas de bibliotecas nativas de ONNX Runtime, CUDA, cuDNN y TensorRT para Windows. Es relevante porque permite reproducir el pipeline de clasificacion y seleccion fotografica de la aplicacion sin depender de la disponibilidad de cada fuente original, verificando cada archivo por SHA-256.

No incluye ningun modelo generativo de texto ni un pipeline de Hugging Face declarado: la tarjeta no indica tarea, idiomas ni parametros. Cualquier uso en produccion exige revisar individualmente la licencia de cada componente, ya que el repositorio agrupa modelos con licencias distintas (AGPL-3.0, MIT, Apache-2.0 y licencias propietarias de NVIDIA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de modelos ONNX: YOLO11x (deteccion), CLIP ViT-L/14 (vision), DINOv2-L (encoder visual), LVFace-B (reconocimiento facial), RetinaFace R34 (deteccion de rostros) |
| Parametros totales | No disponible (no se declara el conteo por componente) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (`*-fp16.onnx` con pesos de media precision) |
| Idiomas soportados | No disponible |
| Licencia | `other`: compuesta por AGPL-3.0 (YOLO11), MIT (CLIP ViT-L/14, LVFace-B, RetinaFace R34, ONNX Runtime), Apache-2.0 (DINOv2-L) y licencias redistribuibles de NVIDIA (CUDA 13.0, cuDNN 9.24, TensorRT 10.16) |
| Formato de pesos | ONNX; bibliotecas nativas Windows (`onnxruntime_providers_*.dll`, `cu*.dll`, `nvJitLink*.dll`, `cudnn*.dll`, `nvinfer*.dll`, `nvonnxparser*.dll`) |

## Arquitectura y entrenamiento

El repositorio no aporta modelos entrenados por el autor ni informacion sobre datos de entrenamiento, iteraciones de RLHF/DPO o innovaciones propias. Agrupa artefactos de inferencia exportados a ONNX por terceros:

- `yolo11x*.onnx`: YOLO11 en su variante extra-large, exportado desde Ultralytics a ONNX, licencia AGPL-3.0.
- `clip-vit-l14-vision*.onnx`: unicamente la torre visual de CLIP ViT-L/14 de OpenAI, licencia MIT.
- `dinov2-large*.onnx`: DINOv2-L de Meta, licencia Apache-2.0.
- `LVFace-B_Glint360K.onnx`: modelo de reconocimiento facial de ByteDance, licencia MIT.
- `retinaface-r34.onnx`: RetinaFace con backbone ResNet-34, procedente de `yakhyo/retinaface-pytorch` v0.0.1, licencia MIT (`LICENSE-retinaface.txt`).
- Bibliotecas de ejecucion: ONNX Runtime 1.31 (compilacion pyke ort), CUDA 13.0, cuDNN 9.24 y TensorRT 10.16 en su distribucion redistribuible para Windows.

El pipeline de la aplicacion combina deteccion de rostros y objetos con embeddings visuales y reconocimiento facial, un esquema tipico de filtrado y agrupacion de fotografias. Las variantes `*-fp16.onnx` existen para reducir memoria y acelerar la inferencia en GPU.

## Capacidades

- Deteccion de objetos en imagenes mediante YOLO11x en ONNX.
- Extraccion de embeddings visuales con la torre visual de CLIP ViT-L/14 y DINOv2-L, utiles para similitud, clustering y busqueda de imagenes.
- Deteccion de rostros con RetinaFace R34 y reconocimiento/verificacion facial con LVFace-B entrenado sobre Glint360K.
- Ejecucion en Windows con ONNX Runtime y aceleracion por CUDA, cuDNN y TensorRT.
- Verificacion de integridad de cada archivo mediante SHA-256 antes de usarlo.
- No ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seleccion automatica de fotografias: el pipeline descarta tomas desenfocadas o sin sujeto usando deteccion con YOLO11x y deteccion de rostros con RetinaFace R34 antes de aplicar criterios de calidad.
- Agrupacion de personas en un album: los embeddings de LVFace-B permiten clusterizar caras y separar a distintos individuos dentro de un lote de fotos.
- Busqueda visual por similitud: los vectores de CLIP ViT-L/14 o DINOv2-L permiten recuperar imagenes parecidas a una consulta o detectar duplicados casi identicos.
- Instalacion sin acceso a fuentes externas: el repositorio actua como espejo de respaldo cuando PyPI de NVIDIA o los repositorios originales de Hugging Face no responden, manteniendo operativa la aplicacion.
- Despliegue en estaciones de trabajo con GPU: las variantes `*-fp16.onnx` y los binarios de TensorRT y CUDA permiten ejecutar la inferencia en Windows con aceleracion por hardware y menor huella de memoria.
- Auditoria y trazabilidad de dependencias: al documentar origen y licencia de cada archivo, el repositorio facilita revisiones de cumplimiento en entornos corporativos donde se exige conocer la procedencia de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. El repositorio pesa 8,7 GB, pero incluye bibliotecas nativas (CUDA, cuDNN, TensorRT) y varios modelos independientes; los pesos FP16 reducen aproximadamente a la mitad la memoria respecto a FP32.
- GPU recomendadas: no disponibles en la informacion proporcionada; el conjunto de binarios apunta a GPU NVIDIA compatibles con CUDA 13.0 y TensorRT 10.16.
- Cabe en GPU de consumo: no se especifica; depende del componente que se cargue en cada momento y de si se usan las variantes FP16.
- Opciones de despliegue: ONNX Runtime (con proveedores CUDA/TensorRT en Windows) es la unica via documentada por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no define un modelo propio comparable, sino que agrupa pesos de terceros; la comparativa relevante seria la de cada componente (YOLO11x, CLIP ViT-L/14, DINOv2-L, LVFace-B, RetinaFace R34) frente a sus respectivas alternativas, datos que no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse como tal.
- License `other` agregada: YOLO11 esta bajo AGPL-3.0, lo que impone obligaciones de copyleft si se distribuye la aplicacion que lo integra; CLIP, LVFace-B y RetinaFace son MIT; DINOv2-L es Apache-2.0; los binarios de NVIDIA se rigen por sus propias licencias redistribuibles.
- La tarjeta esta redactada en ucraniano y no documenta parametros, tarea, idiomas ni metricas; la informacion tecnica es insuficiente para evaluar calidad.
- Repositorio sin descargas ni likes (0/0) y creado el 21 de diciembre de 2026, por lo que no hay evidencia de uso ni de mantenimiento prolongado.
- Los archivos llevan verificacion SHA-256, pero los hashes no aparecen en la informacion disponible; sin ellos no es posible validar la integridad.
- Dependencia de Windows y de versiones muy concretas de CUDA (13.0), cuDNN (9.24) y TensorRT (10.16), lo que complica la portabilidad a Linux u otras versiones de drivers.
- LVFace-B incorpora reconocimiento facial: su uso implica tratamiento de datos biometricos y obligaciones normativas (RGPD y regulacion europea de IA) que el repositorio no aborda.
- No se especifican sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a modelos generativos, pero tampoco hay evaluacion de sesgo en los componentes de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dsstudiolife/ds-stars-models
- Ultralytics YOLO11 (licencia AGPL-3.0): no se proporciona enlace en la informacion disponible
- OpenAI CLIP ViT-L/14 (mitad visual, licencia MIT): no se proporciona enlace en la informacion disponible
- Meta DINOv2-L (licencia Apache-2.0): no se proporciona enlace en la informacion disponible
- ByteDance LVFace (licencia MIT): no se proporciona enlace en la informacion disponible
- `yakhyo/retinaface-pytorch` v0.0.1 (licencia MIT): no se proporciona enlace en la informacion disponible
- ONNX Runtime 1.31 (compilacion pyke ort, licencia MIT): no se proporciona enlace en la informacion disponible
- CUDA 13.0, cuDNN 9.24 y TensorRT 10.16 (redistribuibles de NVIDIA): no se proporciona enlace en la informacion disponible
