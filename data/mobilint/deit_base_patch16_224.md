# mobilint/DeiT_Base_Patch16_224

## Resumen

DeiT_Base_Patch16_224 es una versión cuantizada y empaquetada en formato MXQ del conocido modelo de clasificación de imágenes DeiT-Base (Data-efficient image Transformer) de 86 millones de parámetros, publicado por Mobilint dentro de su catálogo de modelos optimizados para su hardware NPU ARIES-RB. El modelo original, disponible en `timm/deit_base_patch16_224.fb_in1k`, es un transformer de visión con parches de 16x16 y resolución de entrada de 224x224, entrenado en ImageNet-1k.

Esta ficha corresponde concretamente a la variante cuantizada por Mobilint (variante `c0923-asym-gptaq`, formato MXQv7), que ocupa unos 93,8 MB y mantiene una precisión top-1 de 0,81968 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,98 % respecto al modelo base. Es relevante para desarrolladores que despliegan clasificación de imágenes en hardware edge o en aceleradores de Mobilint, ya que ofrece pesos ya cuantizados y verificados con una cadena de herramientas concreta.

No se trata de un modelo generativo ni multimodal: es un clasificador de imágenes puro (pipeline `image-classification`) con 1.000 clases de ImageNet, pensado para inferencia eficiente en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo DeiT, patch 16x16, resolución 224x224 |
| Parametros totales | ~86 M (modelo base DeiT-Base; no se indica el recuento exacto tras cuantizar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización asimétrica GPTAQ (variante `c0923-asym-gptaq`), formato MXQv7 |
| Idiomas soportados | No disponible (modelo de visión; etiquetas de clase en inglés estándar de ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el modelo base está en safetensors/PyTorch vía `timm` |
| Tamano del repositorio | 1,4 GB |
| Tamano del artefacto MXQ | 93.849.547 bytes (~93,8 MB) |
| Modos de core soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `817dd7fc74baf6306d08a9ac29d9f716c7448aaf3af3a7007ea3074e2b4a5581` |

## Arquitectura y entrenamiento

El modelo base es DeiT-Base, un Vision Transformer con 12 capas, dimensión de embedding 768, 12 cabezas de atención y parches de 16x16 sobre entradas de 224x224, tal como se distribuye en `timm/deit_base_patch16_224.fb_in1k`. DeiT (Data-efficient image Transformer) se entrenó originalmente con destilación de un profesor convolucional (RegNet) para reducir la dependencia de datasets propietarios masivos, y en esta variante `fb_in1k` procede del entrenamiento publicado por Facebook AI en ImageNet-1k.

Esta versión concreta de Mobilint no reentrena el modelo: aplica un proceso de cuantización asimétrica (GPTAQ) y compilación para el runtime de su NPU ARIES-RB, generando un artefacto MXQv7. La model card documenta la verificación de release (release 1.5.1, run `20261205T091501Z-87aea2f6`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet. No se proporcionan detalles sobre el dataset de calibración de la cuantización, el número de tokens (no aplica) ni procesos de RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes de 224x224 píxeles con normalización estándar de ImageNet.
- Ejecución en los cuatro modos de core documentados: `single`, `multi`, `global4` y `global8`, orientados a distintos modos de paralelismo o agregación en el acelerador ARIES-RB.
- Artefacto ya cuantizado y verificado, listo para el runtime de Mobilint sin necesidad de recompilar.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de visión conversacional ni de extracción de características documentada en la model card (aunque el backbone ViT subyacente podría usarse como extractor, no se documenta en esta ficha).

## Casos de uso

- Moderación de contenido visual en pipelines de subida: el modelo clasifica cada imagen en una de las 1.000 categorías de ImageNet, lo que permite filtrar categorías sensibles o no permitidas antes de almacenar el contenido, con un artefacto de 93,8 MB apto para despliegue en edge.
- Etiquetado automático de catálogos de producto: para comercio electrónico, clasificar fotografías de producto en categorías amplias (animales, vehículos, electrodomésticos, etc.) como paso previo a un clasificador fino específico del dominio.
- Clasificación en dispositivos edge con NPU ARIES-RB: al estar compilado en MXQv7 con modos `single`/`multi`/`global4`/`global8`, es adecuado para cámaras inteligentes o gateways industriales que ejecutan inferencia local sin GPU.
- Filtrado previo en pipelines de visión por computador: usar la salida top-1/top-k como etapa de enrutamiento para decidir qué imágenes requieren un modelo más pesado (detección, segmentación o un VLM) y cuáles se resuelven con este clasificador.
- Monitorización de flotas o procesos industriales: clasificar capturas de cámara en categorías genéricas para detectar presencia de objetos (personas, vehículos, herramientas) en escenarios donde no se requiere un detector con bounding boxes.
- Benchmarking de cuantización: servir como referencia reproducible para validar la retención de precisión (99,98 % top-1) de la toolchain de Mobilint frente al modelo `timm` original en tareas de clasificación estándar.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la verificación de release de Mobilint sobre ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet val, 50.000 muestras) | 0,81968 |
| Retencion de top-1 respecto al modelo base | 99,9829 % |
| Protocolo de evaluacion | `imagenet/imagenet-top1@1` |
| Release / run | 1.5.1 / `20261205T091501Z-87aea2f6` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa ~93,8 MB, por lo que el modelo cuantizado es muy ligero en memoria (el modelo base en fp32 rondaría ~344 MB de pesos).
- GPU recomendadas: no se documentan GPU concretas; el artefacto está orientado al acelerador NPU ARIES-RB de Mobilint.
- Cabe en GPU consumer: sí, el modelo base DeiT-Base (86 M de parámetros) es ejecutable en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) usando `timm` o PyTorch, aunque esta variante MXQ requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) para el artefacto MXQv7; para el modelo base, `timm`/PyTorch, y en su caso exportación a ONNX (la etiqueta `onnx` aparece en el repositorio) o formatos como GGUF no están documentados para esta variante.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet (referencia) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT_Base_Patch16_224 (esta ficha) | ~86 M | 224x224 | 0,81968 (verificado en release check) | Apache-2.0 | MXQv7 para runtime Mobilint |
| timm/deit_base_patch16_224.fb_in1k (modelo base) | ~86 M | 224x224 | No disponible en la informacion (referencia del base) | Apache-2.0 | PyTorch/safetensors via timm |
| ViT-Base/16 (Google, imagenet21k) | ~86 M | 224x224 | No disponible en la informacion | Apache-2.0 | PyTorch/safetensors |
| ResNet-50 | ~25 M | 224x224 | No disponible en la informacion | Apache-2.0 | Multiples formatos |

La comparativa se limita a arquitecturas de tamaño comparable; no se dispone de cifras de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se incluyen valores numéricos para ellos.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no reconoce categorías fuera de ese conjunto y no genera descripciones ni respuestas en lenguaje natural.
- Riesgo de error en clases visualmente próximas y en imágenes fuera de dominio (ilustraciones, imágenes médicas, satelitales, baja resolución), habitual en modelos entrenados solo con ImageNet-1k.
- Sesgos conocidos de ImageNet: desbalance de clases, sesgos geográficos y culturales en la recolección de datos; no se documenta ningún análisis de sesgo específico para esta variante.
- El artefacto MXQv7 está atado al runtime y a la toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`); no es portable a otros frameworks sin reprocesar el modelo base.
- No se documenta el dataset de calibración de la cuantización ni el impacto por clase de la cuantización asimétrica; la retención global del 99,98 % no garantiza el mismo comportamiento en todas las clases.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos del modelo base `timm/deit_base_patch16_224.fb_in1k` por si añade condiciones adicionales.
- No hay información sobre latencia, throughput ni consumo energético en el hardware objetivo, por lo que no se puede garantizar un SLA de producción sin medirlo en el dispositivo real.
- El repositorio tiene 11 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Base_Patch16_224
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Base_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/deit_base_patch16_224.fb_in1k
