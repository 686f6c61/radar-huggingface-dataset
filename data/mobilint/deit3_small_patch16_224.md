# mobilint/DeiT3_Small_Patch16_224

## Resumen

DeiT3_Small_Patch16_224 es una versión cuantizada y compilada del modelo de clasificación de imágenes DeiT III (Data-efficient image Transformer, tercera generación) en su variante Small con parches de 16x16 píxeles y resolución de entrada de 224x224. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, entrenado sobre ImageNet-1k, y esta ficha corresponde a la conversión publicada por Mobilint para su runtime propietario ARIES-RB, en formato MXQv7.

El modelo resuelve tareas de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia radica en que ofrece una implementación optimizada para despliegue en hardware de Mobilint (modos `single`, `multi`, `global4` y `global8`), con una precisión top-1 de 0,8144 sobre las 50.000 muestras de validación de ImageNet, lo que supone una retención del 100,1 % respecto al modelo base. El artefacto pesa aproximadamente 27 MB (27.063.963 bytes), lo que facilita su integración en dispositivos con recursos limitados.

Al tratarse de una conversión de un modelo de visión, no es un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su uso se limita a inferencia de clasificación de imágenes mediante el runtime de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT III, variante Small, patch 16, resolución 224) |
| Parametros totales | no disponible (el modelo base DeiT III Small ronda los 22 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (no aplica, modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto de 27.063.963 bytes, SHA-256 669e9a28e0cf8ddcb2a78440547e3bd0a29b7424ea3d996ffbebc80067dcdd26) |

## Arquitectura y entrenamiento

El modelo base es DeiT III Small, un Vision Transformer con parches de 16x16 píxeles y resolución de entrada de 224x224, procedente de `timm/deit3_small_patch16_224.fb_in1k`. DeiT III es la tercera iteración de la familia Data-efficient image Transformer, que emplea mecanismos de atención sobre secuencias de parches de imagen en lugar de convoluciones. El modelo original fue entrenado sobre ImageNet-1k; no se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset ni si se aplicó RLHF o DPO (no aplica en un modelo de visión).

La versión publicada por Mobilint es una conversión cuantizada y compilada en formato MXQv7 para el runtime ARIES-RB. El proceso de release check (versión 1.5.1, run `20261205T091500Z-9cace26f`, toolchain `2ce0bc8a4676`) evaluó el modelo sobre las 50.000 muestras de validación de ImageNet, obteniendo una precisión top-1 de 0,8144 y una retención del 100,1 % respecto al modelo base. Se soportan cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que permiten ajustar el esquema de inferencia según el hardware y los requisitos de latencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime ARIES-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Ejecución en formato MXQv7 con cuantización, orientada a despliegue en hardware de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, capacidades multilingües ni thinking mode, por ser un modelo de clasificación de imágenes.
- No dispone de ventana de contexto textual ni de procesamiento de audio.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen de entrada, con una precisión top-1 de 0,8144, adecuado para pipelines de etiquetado masivo en entornos controlados.
- Filtrado y moderación de contenido visual: integrado en un servicio de ingesta, permite descartar o etiquetar imágenes según categorías de ImageNet antes de un análisis más profundo.
- Organización de bibliotecas fotográficas: clasificación de grandes volúmenes de imágenes por categoría para indexación automática, aprovechando el reducido tamaño del artefacto (27 MB) y los modos de inferencia ajustables.
- Despliegue en dispositivos edge con hardware Mobilint: los modos `single`, `multi`, `global4` y `global8` permiten seleccionar el esquema de inferencia según las restricciones de latencia y recursos del dispositivo ARIES-RB.
- Preprocesado en pipelines de visión por computador: uso como extractor de etiquetas previo a etapas de detección, segmentación o búsqueda por similitud.
- Evaluación y benchmarking de hardware: el modelo sirve como referencia reproducible (release check 1.5.1, run `20261205T091500Z-9cace26f`) para medir rendimiento de la toolchain y del runtime en ImageNet.
- Prototipado de aplicaciones de clasificación: al ser un artefacto pequeño y con licencia Apache 2.0, es adecuado para pruebas de concepto en clasificación de imágenes sin requerir infraestructura de GPU de gran tamaño.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,8144 | Release check 1.5.1, run `20261205T091500Z-9cace26f`, toolchain `2ce0bc8a4676` |
| ImageNet (val) | Retención top-1 | 100,1 % | Respecto al modelo base |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 27.063.963 bytes (aproximadamente 27 MB), por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible; el modelo está orientado al runtime ARIES-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime ARIES-RB de Mobilint (librería `mobilint`), con modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT3_Small_Patch16_224 (esta ficha) | no disponible | no aplica | Top-1 ImageNet 0,8144 | Apache 2.0 | Hugging Face, formato MXQv7 |
| timm/deit3_small_patch16_224.fb_in1k (modelo base) | no disponible | no aplica | no disponible en la información | Apache 2.0 (según timm) | Hugging Face / timm |
| Otras variantes DeiT III (Small/Base) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas (por ejemplo, ViT o Swin en versiones equivalentes); los campos no confirmados se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar entrenado sobre ImageNet-1k, hereda los sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo se limita a errores de clasificación (aproximadamente un 18,6 % de error top-1 en ImageNet).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- Caveats para producción: el formato MXQv7 y la librería `mobilint` son propietarios, por lo que el despliegue está ligado al runtime ARIES-RB de Mobilint; no se indica compatibilidad con frameworks estándar como PyTorch, ONNX Runtime o TensorRT. El modelo solo cubre las 1.000 clases de ImageNet y no admite clases personalizadas sin reentrenamiento del modelo base.
- El número de descargas (7) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Small_Patch16_224
- Repositorio de modelos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Small_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/deit3_small_patch16_224.fb_in1k
