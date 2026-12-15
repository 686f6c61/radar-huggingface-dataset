# mobilint/mobilenetv2_120d_ra_in1k

## Resumen

`mobilint/mobilenetv2_120d_ra_in1k` es una conversión al formato MXQv7 del conocido clasificador de imágenes MobileNetV2-120d entrenado con receta RandAugment sobre ImageNet-1k, originalmente publicado por el proyecto `timm` (huggingface/pytorch-image-models). El modelo lo redistribuye Mobilint, una empresa centrada en aceleradores de inferencia (NPU), con el objetivo de ofrecer un checkpoint verificado y compilado para su toolchain y sus dispositivos Aries-RB.

Se trata de una red convolucional MobileNetV2 de ancho ampliado (factor 1.2, de ahí "120d") y resolución de entrada 224x224, pensada para clasificación de imágenes de 1000 clases con un coste computacional muy reducido. El checkpoint MXQ ocupa aproximadamente 7,3 MB y declara una precisión top-1 de 0,77156 sobre las 50 000 imágenes de validación de ImageNet-1k, con una retención del 99,84 % respecto al modelo original.

Su relevancia radica en que permite desplegar un clasificador de imágenes de calidad razonable en hardware de borde o NPUs de bajo consumo sin necesidad de recompilar desde PyTorch, y con una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con inverted residuals y depthwise separable convolutions), variante 120d |
| Parámetros totales | no disponible (no se indica en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (checkpoint); código timm Apache-2.0 |
| Formato de pesos | MXQv7 (tamaño 7 332 186 bytes; SHA-256 `fb9beea8...ad0900`) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV2 con factor de ancho 1.2 (120d), una red convolucional diseñada para inferencia eficiente en dispositivos con recursos limitados. Emplea bloques de *inverted residual* con convoluciones separables en profundidad y conexiones residuales lineales, lo que reduce drásticamente el número de operaciones y parámetros frente a arquitecturas como ResNet.

El entrenamiento se realizó sobre ImageNet-1k (1000 clases, 1,28 M de imágenes de entrenamiento) con la receta `ra_in1k` de `timm`, que incluye RandAugment, *mixup*/*cutmix* y otras técnicas de aumento de datos. El checkpoint publicado por Mobilint es una conversión del modelo original de `timm/mobilenetv2_120d.ra_in1k` al formato MXQv7 mediante su toolchain (release check 1.5.1, toolchain `2ce0bc8a4676`), verificada con un conjunto de evaluación de 50 000 muestras de ImageNet val.

La innovación principal de esta publicación no está en la arquitectura (que es la MobileNetV2 estándar de `timm`) sino en el empaquetado para NPU: el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8` permiten ejecutar el modelo con distintas configuraciones de paralelismo o agrupación de núcleos en los aceleradores Aries-RB de Mobilint.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 de 0,77156 en validación).
- Inferencia optimizada para NPUs Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en varios modos de compilación (`single`, `multi`, `global4`, `global8`) para adaptarse a distintos presupuestos de recursos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No incluye modo *thinking*, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cabe en 7,3 MB y está compilado para NPUs de bajo consumo, por lo que es adecuado para cámaras inteligentes, IoT industrial o wearables que necesiten etiquetar escenas o objetos localmente sin conexión a la nube.
- Filtrado y moderación automática de contenido visual: al ser un clasificador de 1000 clases con licencia Apache-2.0, puede integrarse en pipelines de subida de imágenes para detectar categorías sensibles antes de almacenarlas.
- Etiquetado previo en pipelines de datos: sirve como modelo de *pre-labeling* rápido para conjuntos de imágenes antes de un refinamiento manual o de un modelo mayor, reduciendo el coste de anotación.
- Sistemas de visión embebidos en robótica: con una latencia baja y un consumo reducido, puede ejecutarse en el bucle de percepción de un robot móvil para reconocimiento de objetos cotidianos.
- Prototipado y validación de hardware NPU: el checkpoint incluye verificación de precisión y hash, lo que lo hace útil como referencia para validar el toolchain de Mobilint o comparar el rendimiento de los modos `single`/`multi`/`global4`/`global8`.
- Aplicaciones de retail y logística: clasificación de productos, estanterías o paquetes en cámaras de bajo coste donde no es viable desplegar un modelo de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,77156 |
| Retención respecto al modelo original | Top-1 | 99,84 % |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint pesa 7,3 MB en MXQv7; el consumo real de memoria depende del runtime de Mobilint y del tamaño de lote, pero es del orden de decenas de MB.
- GPU recomendadas: no aplica; el formato MXQv7 está orientado a NPUs Aries-RB de Mobilint. Para ejecutar el modelo original de `timm` en GPU se necesitaría el checkpoint PyTorch, no este MXQ.
- Cabe en hardware de borde y en cualquier NPU/CPU moderna; no requiere GPU de gama alta.
- Opciones de despliegue: runtime de Mobilint para MXQv7 (modos `single`, `multi`, `global4`, `global8`); para el modelo original, PyTorch/`timm` o exportación a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv2_120d_ra_in1k (este) | no disponible | 224x224 | 0,77156 (MXQ verificada) | Apache-2.0 | MXQv7 en HF (Mobilint) |
| timm/mobilenetv2_120d.ra_in1k | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | PyTorch en HF (timm) |
| Otras MobileNetV2 de timm | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | PyTorch en HF (timm) |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas (ResNet-50, EfficientNet-B0, etc.).

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto ni descripciones.
- Riesgo de sesgo heredado del dataset ImageNet-1k (sesgos de género, raza y contexto geográfico en las etiquetas).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain/runtime; no es directamente portable a PyTorch, ONNX Runtime o llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el modelo original de `timm` y los términos del dataset ImageNet-1k deben respetarse según lo indicado en la model card (no se registraron términos específicos del dataset en el onboarding).
- No hay información sobre latencia, throughput ni consumo energético en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv2_120d_ra_in1k
- Modelo original en timm: https://huggingface.co/timm/mobilenetv2_120d.ra_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv2_120d_ra_in1k
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
