# mobilint/coatnet_nano_rw_224_sw_in1k

## Resumen

`coatnet_nano_rw_224_sw_in1k` es una redistribución del checkpoint CoAtNet-Nano de la librería `timm` (PyTorch Image Models), publicada por Mobilint en formato ONNX/MXQ para su toolchain de compilación y despliegue en hardware propio (etiqueta `aries-rb`). El modelo original es un clasificador de imágenes entrenado sobre ImageNet-1k con resolución de entrada de 224x224, variante "rw" (preentrenamiento con pesos de ImageNet-21k/weak labels en la nomenclatura de timm) y "sw" (sliding window attention en las etapas de atención).

CoAtNet combina convoluciones y atención (arquitectura híbrida ConvNet + Transformer) para lograr una relación precisión/coste favorable en clasificación de imágenes. La relevancia de esta ficha concreta no está en el modelo en sí, sino en que Mobilint lo empaqueta como artefacto compilado (MXQv7, 25,7 MB) con métricas de verificación de release sobre el conjunto de validación completo de ImageNet (50.000 muestras), alcanzando un top-1 de 0,81254.

Es un modelo de visión puro: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su uso previsto es la inferencia de clasificación de imágenes en el runtime de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (hibrida ConvNet + Transformer con atencion por ventana deslizante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX compilado por el toolchain de Mobilint); checkpoint original en timm |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que apila etapas convolucionales (bloques MBConv) seguidas de etapas de atención tipo Transformer, con atención por ventana deslizante en las etapas de atención para reducir el coste cuadrático. La variante "nano" es la de menor tamaño de la familia CoAtNet en timm, pensada para inferencia de bajo coste. El sufijo `224` indica resolución de entrada de 224x224 y `sw_in1k` indica pesos ajustados sobre ImageNet-1k tras un preentrenamiento previo (variante "rw" en timm).

Los datos de entrenamiento declarados en la model card son ImageNet-1k. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF/DPO (no aplica a un clasificador de imágenes). La innovación destacable de esta publicación es el empaquetado: el checkpoint se compila con el toolchain de Mobilint (release 1.5.1, hash `2ce0bc8a4676`) a formato MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), y se verifica contra el conjunto de validación completo de ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Entrada de imagen a 224x224 píxeles.
- Inferencia compilada para el runtime de Mobilint (etiqueta `aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión generativa, audio ni modo "thinking".
- Capacidades multilingües: no aplica (salida numérica de clases).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el runtime de la plataforma, por lo que se despliega directamente sin conversión adicional y con los modos `single`/`multi`/`global4`/`global8` seleccionables según el presupuesto de latencia.
- Filtrado y moderación de contenido visual: con un top-1 de 0,81254 sobre ImageNet-1k, el modelo sirve para descartar o etiquetar imágenes en pipelines de subida antes de un análisis más costoso.
- Etiquetado automático de catálogos de producto: clasificación en las 1.000 categorías de ImageNet como paso previo a un modelo específico de dominio o a una revisión humana.
- Clasificación en el borde (edge): el artefacto ocupa 25,7 MB y la variante nano está pensada para dispositivos con recursos limitados, lo que permite ejecutar clasificación local sin depender de la nube.
- Benchmark de referencia en el toolchain de Mobilint: el modelo se publica con métricas de retención (99,47 % de retención de top-1 respecto al checkpoint original), por lo que sirve para validar que una nueva versión del compilador no degrada la precisión.
- Preprocesado en pipelines de visión: usar la salida de clases como señal de enrutamiento hacia modelos especializados (por ejemplo, enviar imágenes de "perro" a un detector de razas).

## Benchmarks y rendimiento

Datos de la verificación de release 1.5.1 (run `20261205T111608Z-9093b236`, toolchain `2ce0bc8a4676`) sobre ImageNet, 50.000 muestras:

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,81254 |
| Retencion de top-1 respecto al original | 99,4663 % |
| Conjunto de evaluacion | imagenet/val/all-50000 |
| Protocolo | imagenet/imagenet-top1@1 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 25,7 MB, lo que sugiere un modelo pequeño, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El destino declarado es el runtime de Mobilint (`aries-rb`), no GPU de propósito general.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con CUDA ni con GPUs consumer.
- Opciones de despliegue: runtime de Mobilint con el toolchain 1.5.1 (formato MXQv7). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este artefacto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coatnet_nano_rw_224_sw_in1k (Mobilint) | no disponible | 224x224 | 0,81254 (verificado en release 1.5.1) | Apache-2.0 | Hugging Face, formato MXQv7 |
| coatnet_nano_rw_224.sw_in1k (timm, upstream) | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face, checkpoint timm |
| Otras variantes CoAtNet de timm (0, 1, 2, 3, 4) | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face, checkpoints timm |

La comparativa con alternativas de la misma categoría (por ejemplo, EfficientNet, ResNet o ConvNeXt en timm) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no es un modelo de lenguaje y no debe evaluarse como tal.
- Sesgos conocidos: no documentados en la información disponible. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y cobertura de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: entrada fija a 224x224; no hay soporte multilingüe porque no hay salida textual.
- Restricciones de licencia: Apache-2.0 para el código de timm y para el checkpoint según la model card. La model card advierte de que la publicación no concede derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding; conviene revisar los términos de ImageNet si el uso es comercial.
- Caveat de producción: el artefacto está compilado para el runtime de Mobilint; fuera de esa plataforma no hay garantía de ejecución. El campo `size` del repositorio figura como 0.0 GB pese a que el MXQ declara 25.762.572 bytes, lo que puede indicar un problema de empaquetado o de metadatos en el repo.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face (Mobilint): https://huggingface.co/mobilint/coatnet_nano_rw_224_sw_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/coatnet_nano_rw_224_sw_in1k
- SHA-256 del MXQ: `5ee88a655a571fe32760dfd473ddc80b40affea48bc111b6dd2abff290aeb3f9`
