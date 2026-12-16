# bonsaiai/siglip2-base-patch16-224

## Resumen

`bonsaiai/siglip2-base-patch16-224` es una conversión cuantizada del modelo SigLIP 2 Base de Google (`google/siglip2-base-patch16-224`), publicada por el usuario bonsaiai para ejecutarse exclusivamente en unidades de procesamiento neuronal (NPU) mediante el runtime `bonsaiai`. No es un modelo de transformers, llama.cpp ni ONNX: los pesos están exportados en formatos específicos para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73/v81) y ggml-hexagon.

El modelo original resuelve tareas de clasificación de imágenes zero-shot y generación de embeddings conjuntos de imagen (224 x 224) y texto en un mismo espacio semántico, con etiquetas en cualquier idioma. La relevancia de esta ficha radica en que demuestra un patrón de despliegue en NPU de bajo consumo (0,5-1 GB de memoria en ejecución) para modelos de visión-lenguaje, algo poco habitual en el ecosistema open source.

Los pesos completos del modelo base suman 374.597.376 parámetros y el repositorio ocupa 2,7 GB, aunque cada máquina descarga solo la carpeta correspondiente a su NPU (entre 0,43 GB y 0,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language encoder dual (SigLIP 2), ViT patch16 con resolución 224 x 224 |
| Parametros totales | 374.597.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportaciones cuantizadas para NPU (AMD IRON, Core AI, QNN, ggml-hexagon); no se detallan bits por carpeta |
| Idiomas soportados | No disponible (el modelo base admite etiquetas zero-shot en cualquier idioma según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formatos propietarios de NPU: `amd-xdna2` (IRON), `coreai`, `qnn-v73`/`qnn-v81`, `ggml-hexagon` (GGUF) |

## Arquitectura y entrenamiento

SigLIP 2 Base es un modelo de visión-lenguaje de arquitectura dual encoder: un Vision Transformer con parches de 16 x 16 a 224 x 224 de resolución y un encoder de texto, entrenados con la función de pérdida sigmoidea de SigLIP para alinear embeddings de imagen y texto en un espacio común. El modelo base fue desarrollado por Google y publicado bajo licencia Apache-2.0.

Esta ficha no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión de bonsaiai no reentrena el modelo: exporta los pesos cuantizados del checkpoint `google/siglip2-base-patch16-224` (commit `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2`) a formatos que el runtime `bonsaiai` ejecuta directamente sobre NPU, sin compilación previa en el caso de QNN y con compilación en el primer arranque para Core AI en Mac.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas arbitrarias, potencialmente en cualquier idioma.
- Generación de embeddings de imagen (224 x 224) y de texto en un espacio compartido, útil para búsqueda y recuperación multimodal.
- Ejecución en NPU sin conversión previa por parte del usuario: el runtime selecciona la carpeta adecuada según el hardware.
- Soporte de múltiples backends de NPU: AMD XDNA2 (Ryzen AI Strix Point y posteriores), Apple Neural Engine (Core AI en macOS 27+), Qualcomm Hexagon QNN v73/v81 y ggml-hexagon (GGUF).
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso ni agentes: el pipeline es exclusivamente de clasificación zero-shot y embeddings.
- No se documentan capacidades de audio ni de visión más allá de la codificación de imágenes a 224 x 224.

## Casos de uso

- Clasificación automática de imágenes en dispositivos locales: el modelo permite etiquetar fotos con categorías definidas por el usuario sin conexión a la nube, aprovechando la NPU para minimizar consumo energético en portátiles Ryzen AI o Mac.
- Búsqueda semántica multimodal en aplicaciones de escritorio: los embeddings conjuntos de imagen y texto permiten indexar una biblioteca de imágenes y recuperarlas mediante consultas en lenguaje natural, ejecutando la inferencia en la NPU del equipo.
- Moderación de contenido en el borde: clasificación zero-shot de imágenes subidas por usuarios en aplicaciones de escritorio o dispositivos Windows on Arm, con etiquetas configurables según la política de cada producto.
- Organización de archivos y galerías personales: etiquetado automático de fotografías por temas, objetos o escenas usando etiquetas en el idioma del usuario, sin enviar datos a servidores externos.
- Filtrado previo en pipelines de visión: primera etapa de clasificación rápida en NPU para descartar o enrutar imágenes antes de pasarlas a modelos más grandes en GPU o CPU.
- Prototipado de aplicaciones de visión en Mac y Windows on Arm: validar ideas de producto con un modelo de 374 M de parámetros que cabe en 0,5-1 GB de memoria y se ejecuta en hardware de consumo, antes de invertir en infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base `google/siglip2-base-patch16-224` para consultar métricas de rendimiento; esta ficha no reproduce dichos datos.

## Requisitos de hardware

- Memoria en ejecución según la model card: 0,5 GB en Apple Neural Engine (Core AI), 0,8 GB en AMD XDNA2 y 1 GB en Qualcomm Hexagon (QNN y ggml-hexagon).
- Máquina mínima indicada: 8 GB de memoria en todos los casos.
- Hardware objetivo: NPUs integradas, no GPUs. AMD Ryzen AI con XDNA2 (Strix Point y posteriores), Apple Neural Engine en Mac con Core AI (macOS 27 o superior), Qualcomm Hexagon en Snapdragon X (qnn-v73) y Snapdragon X2 (qnn-v81) bajo Windows on Arm.
- No se indica compatibilidad con GPUs de consumo (RTX 4090, etc.) ni con GPU de datacenter (A100, H100): el runtime `bonsaiai` está orientado a NPU.
- Opciones de despliegue: únicamente el runtime `bonsaiai` (repositorio en GitHub). No es compatible con vLLM, llama.cpp, Ollama ni TGI según la propia model card.
- Descarga por máquina: 0,43 GB en ggml-hexagon, 0,77 GB en Core AI, 0,78 GB en QNN y 0,8 GB en AMD XDNA2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/siglip2-base-patch16-224 | 374,6 M | No disponible | NPU (AMD, Apple, Qualcomm) | Apache-2.0 | Hugging Face, runtime bonsaiai |
| google/siglip2-base-patch16-224 | 374,6 M | No disponible | GPU/CPU (transformers) | Apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 (variantes de Google) | No disponible en esta ficha | No disponible | GPU/CPU | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva esta conversión, ya que la información proporcionada no incluye datos de alternativas de otros autores.

## Limitaciones y advertencias

- Los archivos solo funcionan con el runtime `bonsaiai`; no son cargables con transformers, llama.cpp ni ONNX, y el `config.json` del repositorio no es una configuración de transformers.
- El soporte de Windows mediante XRT para AMD XDNA2 está marcado como "not checked yet" en la model card.
- Core AI requiere macOS 27 o superior; en Mac sin carpeta específica de chip, la primera ejecución compila el modelo.
- La cuantización introduce pérdida de precisión respecto al modelo base; no se documenta el impacto exacto en métricas de clasificación.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma específicas en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución al modelo base de Google.
- El número de descargas (91) y likes (0) sugiere un proyecto reciente y poco adoptado; conviene validar el runtime en producción antes de depender de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/siglip2-base-patch16-224
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
