# mobilint/convnext_nano_in12k_ft_in1k

## Resumen

`mobilint/convnext_nano_in12k_ft_in1k` es un paquete de inferencia publicado por Mobilint que contiene una conversión al formato propietario MXQ (variante `baseline-setcal`) del clasificador de imágenes ConvNeXt-Nano de la librería `timm`. El modelo original es una red convolucional pura (no transformer) de la familia ConvNeXt, preentrenada en ImageNet-12k y afinada en ImageNet-1k, pensada para clasificación de imágenes a 224x224 con un coste computacional muy bajo.

La relevancia de esta publicación no está en la arquitectura, que es un estándar consolidado de 2019-2022, sino en el empaquetado: Mobilint distribuye el checkpoint en su formato MXQv7 con soporte declarado para los modos de ejecución `single`, `multi`, `global4` y `global8`, lo que sugiere despliegue orientado a aceleradores NPU de la compañía. El modelo reporta una precisión top-1 de 0,8278 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,90 % respecto al checkpoint de referencia.

Se trata de un artefacto de nicho: cero descargas y cero likes en el momento de la consulta, repositorio de 0,0 GB declarado aunque el binario MXQ pesa 17.445.855 bytes (aproximadamente 17,4 MB). Es útil para quien necesite un clasificador de imágenes compacto ejecutable en el stack de Mobilint, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Nano (red convolucional pura con bloques ConvNeXt, kernel 7x7 y normalización LayerNorm) |
| Parametros totales | No disponible en la informacion proporcionada (la variante ConvNeXt-Nano de timm ronda los 15 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen; resolución de entrenamiento típica 224x224, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 (variante `baseline-setcal`) |
| Idiomas soportados | No aplica (clasificación de imágenes; sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (binario propietario de Mobilint, 17.445.855 bytes); el upstream de timm usa safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo subyacente es ConvNeXt-Nano, una red neuronal convolucional diseñada por Liu et al. (2022) que moderniza ResNet adoptando decisiones de diseño de los transformers de visión: kernels de convolución de 7x7 con depthwise convolution, normalización LayerNorm en lugar de BatchNorm, función de activación GELU, menos capas de normalización y un ratio de expansión invertido de 4 en el bloque MLP. La variante "Nano" es la más pequeña de la familia y está pensada para dispositivos con recursos limitados.

El entrenamiento reportado en la ficha es el estándar de timm: preentrenamiento en ImageNet-12k (aproximadamente 12.000 clases, conjunto de imágenes de mayor escala que ImageNet-1k) seguido de fine-tuning en ImageNet-1k, de ahí el sufijo `in12k_ft_in1k`. La model card no detalla el número de tokens ni de épocas, ni si hubo técnicas de aumento de datos específicas, ni datos de regularización. La conversión a MXQv7 la realiza la toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-7c93f31c`), con `inference_scheme: all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (protocolo `imagenet/imagenet-top1@1`).
- Extracción de características visuales mediante el backbone convolucional, si se expone la salida intermedia en el runtime de Mobilint.
- Ejecución en los cuatro modos declarados por el paquete MXQ: `single`, `multi`, `global4` y `global8` (modos de ejecución del runtime, no descritos en detalle en la ficha).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No se declara modo de pensamiento, audio ni ninguna capacidad multimodal más allá de la clasificación visual.

## Casos de uso

- Clasificación de imágenes en el borde con acelerador Mobilint: el paquete MXQv7 está pensado para ejecutarse en el runtime de la compañía, de modo que se usaría como cabecera de clasificación en un pipeline de cámara industrial o domótica donde el presupuesto de cómputo es mínimo (17,4 MB de pesos).
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar imágenes que no pertenecen a las clases de interés antes de pasar a un modelo mayor, aprovechando su bajo coste y su precisión top-1 de 0,8278.
- Etiquetado automático de conjuntos de datos internos: clasificar lotes de imágenes con las 1.000 clases de ImageNet para preanotar y luego revisar manualmente, reduciendo el trabajo de anotación.
- Monitorización de flujos de vídeo: clasificar fotogramas muestreados a baja frecuencia (por ejemplo, uno cada segundo) para detectar presencia de objetos o escenas concretas en aplicaciones de vigilancia o control de calidad.
- Benchmark de rendimiento de la toolchain de Mobilint: al incluir un run de release check con hashes de datos y de toolchain, sirve como caso de prueba reproducible para validar versiones del compilador y del runtime.
- Clasificación en dispositivos sin GPU: al ser una CNN de ~15 M de parámetros (dato no confirmado en la ficha) y 17,4 MB en MXQ, puede ejecutarse en CPU o NPU de bajo consumo donde un ViT o un modelo multimodal no cabría.
- Base para fine-tuning posterior: el checkpoint de timm subyacente puede reentrenarse en un dominio específico (por ejemplo, defectos de fabricación) y volver a convertirse a MXQ con la toolchain de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (validación, 50.000 muestras) | Top-1 accuracy | 0,8278 | `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000` |
| Retención respecto al checkpoint de referencia | Top-1 accuracy | 99,901 % | Calculado por el release check 1.5.1 |

No se han publicado en la información disponible resultados de otros benchmarks (ImageNet-ReaL, ImageNet-V2, robustez a corrupción, throughput o latencia). Los hashes de anotaciones y de lista de muestras del conjunto de evaluación están documentados en la ficha (`annotation_sha256` y `sample_list_sha256`), lo que permite reproducir la medición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 17,4 MB de pesos en MXQv7, la huella de memoria es muy reducida; el consumo real depende del runtime de Mobilint y del tamaño de lote.
- GPU recomendadas: no se especifican. El paquete está orientado a los aceleradores NPU de Mobilint (modos `single`, `multi`, `global4`, `global8`); para ejecución en GPU convencional habría que usar el checkpoint original de timm en PyTorch o exportarlo a ONNX.
- Cabe en GPU de consumo: sí, con enorme margen, dado el tamaño del binario; no se dan cifras de VRAM exactas.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7 (soporte declarado en la ficha); para el modelo original de timm, PyTorch, ONNX Runtime, TensorRT o cualquier runtime que cargue el checkpoint `timm/convnext_nano.in12k_ft_in1k`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/convnext_nano_in12k_ft_in1k | No disponible en la ficha (~15 M en la variante Nano de timm, no confirmado) | Imagen, resolución de entrenamiento típica 224x224 (no confirmada) | Top-1 ImageNet 0,8278 (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/convnext_nano.in12k_ft_in1k | No disponible en la ficha | Imagen | No disponible en la ficha (checkpoint de referencia del que deriva) | Apache-2.0 | Hugging Face, safetensors/PyTorch |
| ConvNeXt-Tiny (timm) | No disponible en la ficha | Imagen | No disponible en la ficha | Apache-2.0 | Hugging Face |
| ResNet-50 (timm) | No disponible en la ficha | Imagen | No disponible en la ficha | Apache-2.0 | Hugging Face |

La comparativa se limita a señalar la relación directa con el checkpoint de timm del que procede; no hay datos de benchmarks de los alternativos en la información proporcionada, por lo que no se ofrecen cifras comparativas.

## Limitaciones y advertencias

- Es un clasificador cerrado a las 1.000 clases de ImageNet: no responde a preguntas, no genera texto y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación en el sentido habitual no aplica, pero sí hay riesgo de clasificación errónea fuera de la distribución de ImageNet; la precisión top-1 de 0,8278 implica aproximadamente un 17 % de errores en la propia validación de ImageNet.
- Sesgos conocidos: los heredados del conjunto ImageNet-12k/ImageNet-1k (sesgo geográfico y cultural en las clases, desequilibrio entre categorías); la ficha no documenta un análisis de sesgo.
- Limitaciones de idioma: no aplica, el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; la ficha advierte de que la publicación no concede derechos adicionales y que los términos del conjunto de datos de entrenamiento (ImageNet-1k, ImageNet-12k) no se registraron en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- El formato MXQv7 es propietario de Mobilint: la portabilidad fuera de su toolchain y runtime no está garantizada y no se documenta en la ficha.
- El repositorio declara un tamaño de 0,0 GB pese a contener un binario de 17,4 MB; es una discrepancia de metadatos, no un problema del artefacto.
- No hay información sobre calibración de cuantización, precisión numérica (INT8/FP16) ni comportamiento en dominios distintos de ImageNet.
- El modelo se publicó con fecha de creación 2026-12-15 y cero descargas: no hay evidencia de uso en producción ni comunidad que lo valide.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_nano_in12k_ft_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/convnext_nano.in12k_ft_in1k/blob/f185680dbe452e7d20db71f4e5020b89fe708945/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_nano_in12k_ft_in1k
