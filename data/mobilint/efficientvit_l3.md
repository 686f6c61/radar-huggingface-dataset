# mobilint/EfficientViT_L3

## Resumen

EfficientViT_L3 es una versión cuantizada y empaquetada en formato MXQv7 del modelo de clasificación de imágenes EfficientViT-L3 original de `timm` (`timm/efficientvit_l3.r224_in1k`), publicada por Mobilint dentro de su catálogo de modelos optimizados para su plataforma de aceleración Aries-RB. El modelo resuelve el problema de clasificación de imágenes sobre ImageNet (1.000 clases) con un coste computacional reducido gracias a la arquitectura EfficientViT, basada en atención lineal y convoluciones, diseñada para maximizar el rendimiento en hardware de borde.

La relevancia de esta publicación radica en que no es un modelo entrenado desde cero, sino un artefacto de despliegue: un binario MXQ de 346.451.612 bytes (aproximadamente 330 MB) que conserva el 99,82 % de la precisión top-1 del modelo base (0,85646 frente al valor de referencia de `timm`) y soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) sobre el runtime de Mobilint. Está pensado para integradores que despliegan clasificación de imágenes en NPUs Aries-RB, no para uso directo con librerías estándar de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT (atención lineal + convoluciones), variante L3, resolución 224 |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas ImageNet en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (binario de 346.451.612 bytes); el modelo base está en safetensors vía `timm` |

## Arquitectura y entrenamiento

El modelo deriva de `timm/efficientvit_l3.r224_in1k`, un EfficientViT-L3 preentrenado en ImageNet-1k a resolución 224x224. EfficientViT sustituye la atención cuadrática estándar por atención lineal con funciones de agregación por bloques (ReLU-based linear attention) combinada con convoluciones depthwise, lo que reduce el coste de atención de O(n²) a O(n) y permite escalar la resolución sin el coste típico de los ViT clásicos. La variante L3 es la de mayor capacidad de la familia EfficientViT de `timm`.

Mobilint no ha reentrenado el modelo: ha aplicado un pipeline de compilación y cuantización propio (toolchain con hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T091501Z-5a7594a4`) para generar el artefacto MXQv7. La validación se realizó sobre las 50.000 muestras de ImageNet val, obteniendo una top-1 accuracy de 0,85646, lo que supone una retención del 99,82 % respecto al modelo base. No se documenta en la información disponible el esquema exacto de cuantización (por ejemplo, INT8 simétrico por canal) ni los hiperparámetros de calibración.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Ejecución en hardware de borde/NPU mediante el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No incluye modo de visión generativo ni extracción de características expuesta en la model card.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se despliega en NPUs Aries-RB con el runtime de Mobilint para etiquetar imágenes localmente sin conexión, aprovechando que el binario MXQ ocupa unos 330 MB y no requiere GPU de servidor.
- Filtrado y moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías ImageNet permite descartar contenido no deseado antes de almacenarlo o procesarlo con modelos más costosos.
- Etiquetado automático de catálogos de producto: asignar una clase ImageNet a cada imagen de un inventario para enriquecer metadatos y mejorar la búsqueda, usando el modo `multi` para procesar lotes en paralelo.
- Preprocesado en pipelines de visión por computador: usar la predicción top-1 como señal de enrutamiento para decidir qué modelo especializado aplicar después (por ejemplo, detección de objetos o OCR).
- Monitorización industrial con cámaras: clasificar imágenes de líneas de producción en tiempo real en hardware embebido, aprovechando la eficiencia de EfficientViT frente a ViT estándar.
- Benchmarking de cuantización en plataformas propias: el modelo sirve como referencia reproducible (top-1 0,85646 sobre 50.000 muestras) para validar el toolchain de Mobilint y comparar modos `single`/`multi`/`global4`/`global8`.
- Prototipado de clasificadores personalizados: partir del modelo base `timm/efficientvit_l3.r224_in1k` para fine-tuning con `timm` y, una vez ajustado, recompilarlo a MXQ con el toolchain de Mobilint.

## Benchmarks y rendimiento

| Modelo | Dataset | Muestras | Métrica | Valor |
|---|---|---|---|---|
| EfficientViT_L3 (MXQv7, Mobilint) | ImageNet val | 50.000 | top-1 accuracy | 0,85646 |
| EfficientViT_L3 (base `timm`) | ImageNet val | 50.000 | top-1 accuracy (referencia) | no disponible en la información proporcionada |
| Retención tras cuantización | ImageNet val | 50.000 | retención top-1 | 99,82 % |

No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: el binario MXQ ocupa 346.451.612 bytes (unos 330 MB); la memoria de trabajo adicional depende del modo de ejecución y del runtime Aries-RB, no disponible.
- GPU recomendadas: no aplica; el artefacto está pensado para NPUs Aries-RB de Mobilint, no para GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable con `llama.cpp`, Ollama, vLLM ni TGI.
- Opciones de despliegue: runtime de Mobilint con el modelo en formato MXQv7 (modos `single`, `multi`, `global4`, `global8`). Para uso en GPU o CPU convencional habría que partir del modelo base `timm/efficientvit_l3.r224_in1k` en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT_L3 (MXQv7, Mobilint) | no disponible | imagen 224x224 | top-1 0,85646 en ImageNet val (50.000 muestras) | Apache 2.0 | Hugging Face (formato MXQv7) |
| `timm/efficientvit_l3.r224_in1k` | no disponible | imagen 224x224 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face / `timm` |
| Otras variantes EfficientViT de `timm` (L0-L2) | no disponible | imagen 224x224 | no disponible | Apache 2.0 | Hugging Face / `timm` |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, ViT, ConvNeXt o MobileNet).

## Limitaciones y advertencias

- El artefacto está acoplado al runtime y al hardware Aries-RB de Mobilint; no es portable a otros backends sin recompilación.
- La cuantización a MXQv7 introduce una pérdida de precisión del 0,18 % en top-1 respecto al modelo base; en dominios fuera de ImageNet el impacto puede ser mayor y no está medido.
- El modelo clasifica únicamente en las 1.000 clases de ImageNet; no es un clasificador de propósito general ni un modelo de visión-lenguaje.
- No se documentan sesgos específicos, pero al heredar el entrenamiento de ImageNet arrastra los sesgos de etiquetado y de representación de ese dataset.
- Riesgo de alucinación en el sentido de confianza excesiva: un clasificador siempre devuelve una de las 1.000 clases, incluso ante imágenes fuera de distribución; se recomienda umbralizar la probabilidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del runtime Aries-RB, que no se detallan en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La model card no especifica el esquema de cuantización ni los parámetros de calibración, lo que dificulta reproducir el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/EfficientViT_L3
- Modelo base en `timm`: https://huggingface.co/timm/efficientvit_l3.r224_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientViT_L3
