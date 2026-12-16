# mobilint/tf_efficientnetv2_b1_in1k

## Resumen

`tf_efficientnetv2_b1_in1k` es una conversión a formato MXQ del conocido clasificador de imágenes EfficientNetV2-B1, originalmente implementado en la librería `timm` (PyTorch Image Models) de Hugging Face. Lo publica el repositorio `mobilint` como parte de su colección de modelos empaquetados para su toolchain de compilación e inferencia (release check 1.5.1, toolchain `2ce0bc8a4676`). El modelo resuelve la tarea de clasificación de imágenes en 1.000 categorías (ImageNet-1k) con un coste computacional reducido, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que no es un modelo nuevo: es un artefacto derivado del checkpoint oficial de `timm`, recompilado a MXQv7 y validado contra el conjunto de validación completo de ImageNet (50.000 muestras), con una precisión top-1 medida de 0,79064 y una retención del 99,48 % respecto al modelo original. El repositorio ocupa aproximadamente 0,0 GB según los metadatos de Hugging Face, y el fichero MXQ pesa 10.982.956 bytes (unos 10,5 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2 (variante B1), red convolucional con bloques Fused-MBConv y MBConv |
| Parametros totales | no disponible (no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 10.982.956 bytes, SHA-256 `292c53fc6081735db66e28318e6dc3bcd2a05b656ab01a5d7f3b70662c61bf8a`) |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNetV2-B1, una red neuronal convolucional diseñada por Google Research y reimplementada en `timm`. EfficientNetV2 combina bloques Fused-MBConv en las primeras etapas con bloques MBConv con atención de tipo squeeze-and-excitation en las etapas posteriores, y emplea entrenamiento con progresión de resolución y regularización adaptativa. La variante B1 es un modelo de tamaño pequeño-medio orientado a un buen compromiso entre precisión y coste de inferencia.

El entrenamiento original se realizó sobre ImageNet-1k (1.000 clases), según declara la model card del checkpoint upstream. Esta publicación de `mobilint` no reentrena el modelo: toma el checkpoint de `timm`, lo compila a MXQv7 mediante su toolchain y ejecuta una verificación de release sobre el conjunto de validación de ImageNet (50.000 muestras). La compilación admite los modos de inferencia `single`, `multi`, `global4` y `global8`, pensados para distintas configuraciones de ejecución en el runtime de `mobilint`. No se documentan detalles de RLHF, DPO ni datos adicionales de entrenamiento, ya que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución optimizada mediante el formato MXQv7 y el toolchain de `mobilint` (release 1.5.1, toolchain `2ce0bc8a4676`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 clases de ImageNet con una precisión top-1 medida de 0,79064, adecuado para pipelines de etiquetado automático o filtrado previo.
- Moderación de contenido visual: como primera etapa de un pipeline, clasifica imágenes en categorías amplias antes de pasar a un modelo más específico o a revisión humana.
- Indexación y búsqueda de imágenes: genera etiquetas de clase para construir índices de búsqueda o para enriquecer metadatos en catálogos y archivos fotográficos.
- Clasificación en dispositivos con recursos limitados: el fichero MXQ de 10,5 MB y los modos `global4`/`global8` permiten desplegarlo en hardware con poca memoria o con varios núcleos de ejecución.
- Validación de pipelines de compilación: sirve como modelo de referencia para verificar que el toolchain de `mobilint` produce resultados correctos (retención del 99,48 % respecto al original).
- Prototipado rápido de aplicaciones de visión: al estar en formato MXQ y con modos de ejecución predefinidos, permite integrar un clasificador funcional sin necesidad de reentrenar ni convertir pesos.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías predefinidas cuando las clases coinciden con las de ImageNet o se ha hecho un ajuste fino previo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset de evaluación | ImageNet (validación, 50.000 muestras) |
| Top-1 accuracy | 0,79064 |
| Retención top-1 respecto al original | 99,484 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Release check | 1.5.1, run `20261205T111608Z-775e2704`, toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El fichero MXQ ocupa 10.982.956 bytes (aproximadamente 10,5 MB), lo que sugiere un requisito de memoria muy reducido, pero no se documenta la VRAM exacta.
- GPU recomendadas: no disponible. El modelo está empaquetado para el runtime de `mobilint` (modos `single`, `multi`, `global4`, `global8`), pero no se especifican GPU concretas compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime y toolchain de `mobilint` (formato MXQv7). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tf_efficientnetv2_b1_in1k` (esta ficha) | no disponible | no aplica | top-1 0,79064 en ImageNet | Apache-2.0 | Hugging Face (`mobilint/tf_efficientnetv2_b1_in1k`) |
| `timm/tf_efficientnetv2_b1.in1k` (upstream) | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (`timm/tf_efficientnetv2_b1.in1k`) |
| Otras variantes EfficientNetV2 (B0, B2, B3) | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 (timm) | Hugging Face (`timm`) |

La única comparativa documentada es frente al checkpoint upstream de `timm`, del que este modelo es una conversión: la retención del 99,48 % en top-1 indica una pérdida mínima por la compilación a MXQv7. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes de propósito general entrenado en ImageNet-1k; no es un modelo de lenguaje ni soporta tareas generativas, tool calling ni agentes.
- Riesgo de sesgo heredado del conjunto ImageNet-1k: las 1.000 clases y la distribución de las imágenes de entrenamiento condicionan los errores del modelo en dominios fuera de distribución.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: como todo clasificador, puede asignar una clase incorrecta cuando la imagen no pertenece a ninguna de las 1.000 categorías.
- La licencia Apache-2.0 del código de `timm` y del checkpoint permite uso comercial, pero la model card advierte de que no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el momento del onboarding; conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- El modelo está empaquetado para el runtime de `mobilint` en formato MXQv7; no se garantiza su carga directa en otros frameworks sin conversión.
- No se documentan esquemas de cuantización ni precisión numérica del fichero MXQ, lo que limita la evaluación de posibles pérdidas de precisión en otros dominios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el fichero de pesos ocupa aproximadamente 0,0 GB según los metadatos de Hugging Face, lo que sugiere una publicación reciente o de bajo uso.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_b1_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/tf_efficientnetv2_b1.in1k/blob/22fba6732703e4acd82cd67fd9f2a437f7b27d22/README.md
- Repositorio de código `timm`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_b1_in1k
