# mobilint/convnext_femto_ols_d1_in1k

## Resumen

`convnext_femto_ols_d1_in1k` es una exportación del modelo ConvNeXt-Femto de la librería `timm` (Hugging Face pytorch-image-models), publicada por Mobilint en formato MXQv7 para su plataforma de aceleración ARIES-RB. Se trata de un clasificador de imágenes puro, no de un modelo generativo: no es un transformer de lenguaje, sino una red convolucional moderna de la familia ConvNeXt en su variante más pequeña (Femto), entrenada sobre ImageNet-1k.

El interés de esta publicación no reside en la arquitectura en sí (que procede de timm), sino en que Mobilint distribuye el checkpoint ya compilado y verificado para su toolchain, con métricas de precisión medidas en el conjunto de validación completo de ImageNet (50 000 muestras) y soporte para varios modos de inferencia (`single`, `multi`, `global4`, `global8`). El artefacto pesa aproximadamente 6,5 MB (6 530 453 bytes), lo que lo sitúa en el rango de modelos ultraligeros aptos para dispositivos con recursos muy limitados.

La relevancia actual es acotada: se trata de un modelo de nicho, orientado a despliegues de clasificación de imágenes en hardware Movidius/Mobilint o en pipelines que necesiten un clasificador de 224x224 con precisión top-1 cercana al 79 % y huella mínima. La licencia Apache-2.0 del checkpoint de timm se mantiene, aunque la model card advierte de que la publicación no concede derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (familia de redes convolucionales modernas, variante Femto) |
| Parametros totales | no disponible (variante Femto de ConvNeXt; no se indica el recuento exacto en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes; sin idiomas) |
| Licencia | Apache-2.0 (checkpoint de timm; codigo timm Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB) y ONNX (segun tags) |

## Arquitectura y entrenamiento

ConvNeXt es una familia de redes convolucionales diseñadas para competir con Vision Transformers manteniendo la eficiencia de las CNN. La variante Femto es la de menor capacidad de la familia, pensada para entornos con presupuesto de cómputo muy ajustado. La model card indica que el entrenamiento se realizó sobre ImageNet-1k (según la fuente original de timm), con resolución de entrada estándar de 224x224 y el protocolo de entrenamiento de `timm` para la serie `d1_in1k`.

No se detallan en la información proporcionada el número de épocas, la composición exacta del dataset, ni si hubo técnicas de aumento de datos, destilación o ajuste fino adicional. Tampoco se documentan innovaciones técnicas propias de Mobilint más allá de la compilación al formato MXQv7 y la verificación de precisión en el release check 1.5.1 (run `20261205T111608Z-a2f59857`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Inferencia en modos `single`, `multi`, `global4` y `global8` sobre la plataforma ARIES-RB.
- Exportación a ONNX (según los tags del repositorio).
- Modelo puramente discriminativo: no genera texto, no razona, no ejecuta tool calling ni soporta agentes.
- No soporta visión generativa, audio, vídeo ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo ocupa unos 6,5 MB y puede ejecutarse en hardware con memoria muy limitada, lo que lo hace adecuado para cámaras inteligentes, sensores industriales o dispositivos IoT que necesiten etiquetar imágenes localmente sin conexión.
- Filtrado previo en pipelines de visión: como clasificador rápido de 1 000 clases, puede actuar como primera etapa para descartar o enrutar imágenes antes de modelos más pesados (detección, segmentación, VLM), reduciendo el coste computacional total.
- Moderación de contenido básica: clasificación de imágenes en categorías de ImageNet para triaje automático en plataformas con gran volumen de subidas, donde un modelo de 6,5 MB permite procesar muchas imágenes por segundo.
- Prototipado de modelos de visión en ARIES-RB: sirve como referencia verificada (top-1 0,78794 en ImageNet val) para validar el toolchain de compilación MXQv7 y comparar el rendimiento de los modos `single`, `multi`, `global4` y `global8`.
- Clasificación en aplicaciones móviles o embebidas: al ser un modelo Femto, puede integrarse en apps Android/iOS o en sistemas embebidos con NPU de baja potencia para tareas de reconocimiento de objetos cotidianos.
- Benchmarking de cuantización y compilación: el artefacto incluye SHA-256, tamaño exacto y métricas de retención (99,85 % de top-1 accuracy respecto al baseline), lo que lo convierte en un caso de prueba reproducible para evaluar pérdidas de precisión en pipelines de compresión.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,78794 (78,794 %) |
| Retencion respecto al baseline | Top-1 accuracy | 99,8505 % |

Los datos provienen del release check 1.5.1 (run `20261205T111608Z-a2f59857`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 pesa 6 530 453 bytes (unos 6,2 MiB), por lo que el modelo cabe holgadamente en cualquier GPU consumer o NPU.
- GPU recomendadas: no se especifican; el modelo está pensado para la plataforma ARIES-RB de Mobilint, no para GPU de propósito general.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del artefacto (aunque el formato MXQv7 requiere el runtime de Mobilint; la versión ONNX puede ejecutarse con ONNX Runtime en CPU/GPU).
- Opciones de despliegue: runtime de Mobilint para MXQv7; ONNX Runtime para la exportación ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext_femto_ols_d1_in1k (este) | no disponible (Femto) | Imagen 224x224 | Top-1 ImageNet 0,78794 | Apache-2.0 | Hugging Face (mobilint) y timm |
| convnext_femto (timm original) | no disponible (Femto) | Imagen 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| MobileNetV3-Small | ~2,5 M | Imagen 224x224 | ~0,674 top-1 (referencia habitual, no verificada aqui) | Apache-2.0 | timm / torchvision |
| EfficientNet-B0 | ~5,3 M | Imagen 224x224 | ~0,774 top-1 (referencia habitual, no verificada aqui) | Apache-2.0 | timm / torchvision |

Nota: los valores de MobileNetV3-Small y EfficientNet-B0 son referencias orientativas de la literatura y no proceden de la información proporcionada; se incluyen solo para contextualizar la categoría. La comparación directa con el checkpoint original de timm no está disponible porque la model card no publica la métrica del baseline.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1 000 clases de ImageNet-1k: no reconoce categorías fuera de ese conjunto ni localiza objetos (no es un detector).
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene sesgos conocidos de representación geográfica y cultural que se trasladan al clasificador.
- Precisión top-1 de ~78,8 %: insuficiente para aplicaciones críticas sin verificación humana o sin un modelo de mayor capacidad.
- La model card advierte de que la publicación no concede derechos adicionales sobre la licencia Apache-2.0 original de timm; el uso comercial está permitido por Apache-2.0, pero conviene revisar las condiciones del dataset de entrenamiento (ImageNet-1k), cuyos términos no se registraron en el onboarding.
- El formato principal MXQv7 está atado al runtime de Mobilint/ARIES-RB; fuera de esa plataforma habría que usar la exportación ONNX o el checkpoint original de timm.
- No se documentan esquemas de cuantización, latencias ni throughput, lo que dificulta estimar el rendimiento real en producción sin medirlo.
- Sin soporte de idiomas, agentes, tool calling ni razonamiento: no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_femto_ols_d1_in1k
- Checkpoint original de timm: https://huggingface.co/timm/convnext_femto_ols.d1_in1k/blob/16954408dffddcc0f68006660e4cf24e7804f07a/README.md
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_femto_ols_d1_in1k
