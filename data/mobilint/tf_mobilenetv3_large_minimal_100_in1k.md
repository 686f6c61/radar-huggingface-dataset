# mobilint/tf_mobilenetv3_large_minimal_100_in1k

## Resumen

`mobilint/tf_mobilenetv3_large_minimal_100_in1k` es una conversión y empaquetado del checkpoint `tf_mobilenetv3_large_minimal_100.in1k` de la librería `timm` (PyTorch Image Models), publicado por Mobilint para su plataforma de aceleración NPU `aries-rb`. Se trata de un clasificador de imágenes basado en MobileNetV3-Large en su variante "minimal" (sin capas de atención squeeze-excitation ni bloques de expansión completos, lo que reduce el coste computacional), entrenado sobre ImageNet-1k y distribuido en formato propietario MXQv7 en lugar de los habituales safetensors o GGUF.

El modelo no es un modelo generativo ni un LLM: es una red convolucional ligera de propósito específico para clasificación de imágenes en 1.000 clases. Su relevancia radica en que Mobilint lo publica como artefacto verificado de su toolchain (release check 1.5.1) con métricas reproducibles (71,6 % top-1 sobre las 50.000 imágenes de validación de ImageNet) y soporte para varios modos de ejecución en hardware NPU (`single`, `multi`, `global4`, `global8`), lo que lo hace útil como referencia para despliegue en dispositivos de borde con aceleradores Aries.

La información disponible no incluye detalles sobre el número exacto de parámetros, longitud de contexto (no aplica a un clasificador de imágenes) ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3-Large (variante minimal, sin squeeze-excitation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; el toolchain compila con `inference_scheme: all`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamano 4.956.986 bytes; SHA-256 `8f94ce006107163965de40a104a481f6200695e596418d8f4aa07aedc3dede06`) |

## Arquitectura y entrenamiento

El modelo subyacente es MobileNetV3-Large en su configuración "minimal", una red convolucional profunda con bloques invertidos residuales y funciones de activación Hard-Swish. La variante minimal de `timm` omite los módulos de squeeze-and-excitation y reduce el número de canales en comparación con la versión estándar, lo que rebaja el coste computacional a cambio de una ligera pérdida de precisión. La entrada es una imagen RGB redimensionada al tamaño estándar de ImageNet (no se especifica en la información disponible el tamaño exacto de entrada, aunque en `timm` suele ser 224×224).

El entrenamiento se realizó sobre ImageNet-1k, según la model card del autor original (`timm/tf_mobilenetv3_large_minimal_100.in1k`). No se dispone de información sobre el número de épocas, la composición exacta del dataset, técnicas de aumento de datos ni si se aplicó destilación o regularización específica. La conversión a MXQv7 la realiza Mobilint con su toolchain (hash `2ce0bc8a4676`) y el modelo soporta cuatro modos de ejecución en la NPU Aries: `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para NPU Aries de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código ni matemáticas (es un clasificador puro).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no hay componente textual).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Aries: el modelo se carga en formato MXQv7 y se ejecuta en los modos `single`, `multi`, `global4` o `global8` según el presupuesto de latencia y el número de núcleos disponibles, lo que permite integrarlo en cámaras inteligentes o sensores industriales con recursos limitados.
- Filtrado previo en pipelines de visión: al tener solo ~5 MB de pesos, puede actuar como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más pesados, reduciendo el coste computacional en servidores de inferencia.
- Clasificación de productos en línea de producción: con una precisión top-1 del 71,6 % sobre ImageNet, es adecuado para categorías visualmente distinguibles (por ejemplo, distinguir tipos de piezas o envases) donde no se requiere precisión de estado del arte.
- Prototipado rápido de modelos de visión en `timm`: al ser un checkpoint estándar de `timm`, los desarrolladores pueden usarlo como línea base para comparar arquitecturas ligeras antes de entrenar modelos propios.
- Validación de toolchains de compilación: el artefacto incluye un release check con métricas reproducibles (top-1 0,71598 sobre 50.000 muestras) y hash SHA-256, lo que lo convierte en una referencia útil para verificar que una cadena de compilación a MXQv7 no degrada la precisión (retención del 99,09 % respecto al modelo original).
- Docencia y experimentación con modelos ligeros: por su tamaño reducido y su licencia Apache-2.0, es adecuado para prácticas de despliegue de CNNs en hardware heterogéneo sin preocupaciones de licencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,71598 |
| ImageNet-1k (val, 50.000 muestras) | Retencion respecto al original | 99,09 % |

Los datos provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-ce52e099`, toolchain `2ce0bc8a4676`). No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 4,96 MB en formato MXQv7, por lo que el consumo de memoria es muy reducido (del orden de decenas de MB incluyendo buffers de activación, aunque no se especifica).
- GPU recomendadas: no aplica; el modelo está empaquetado para la NPU Aries de Mobilint (`aries-rb`), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; al estar en formato MXQv7 propietario, no se puede cargar directamente en PyTorch, ONNX Runtime ni llama.cpp sin reconvertir al checkpoint original de `timm`.
- Opciones de despliegue: runtime de Mobilint para Aries (`mobilint` library, modos `single`, `multi`, `global4`, `global8`). Para despliegue en GPU o CPU sería necesario usar el checkpoint original `timm/tf_mobilenetv3_large_minimal_100.in1k` en PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| `mobilint/tf_mobilenetv3_large_minimal_100_in1k` | no disponible | no aplica | 0,71598 | Apache-2.0 | MXQv7 |
| `timm/tf_mobilenetv3_large_minimal_100.in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch (safetensors/bin) |
| MobileNetV3-Large estandar (referencia) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | varios |

La comparativa se limita al checkpoint original de `timm` del que deriva este artefacto. No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no genera texto ni responde preguntas, por lo que no debe evaluarse como un LLM.
- Precisión top-1 del 71,6 %, inferior a la de modelos de visión de estado del arte (ViT, ConvNeXt); puede ser insuficiente en tareas que requieran alta exactitud.
- El formato MXQv7 es propietario de Mobilint y solo es utilizable con su runtime y hardware Aries; no hay garantía de portabilidad a otras plataformas.
- La información disponible no detalla el tamaño exacto de entrada, los hiperparámetros de entrenamiento ni el dataset más allá de "imagenet-1k".
- La licencia Apache-2.0 del checkpoint original de `timm` se mantiene, pero la model card advierte de que "publication grants no additional rights"; conviene revisar los términos del dataset ImageNet para usos comerciales.
- No se han registrado términos específicos del dataset en el onboarding (`No dataset terms finding was recorded at onboarding`), lo que supone un riesgo de compliance a verificar antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.
- Riesgo de sesgo heredado de ImageNet-1k (clases desbalanceadas, sesgos geográficos y culturales en las anotaciones).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_mobilenetv3_large_minimal_100_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/tf_mobilenetv3_large_minimal_100.in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_mobilenetv3_large_minimal_100_in1k
