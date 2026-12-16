# mobilint/swinv2_tiny_window8_256_ms_in1k

## Resumen

`mobilint/swinv2_tiny_window8_256_ms_in1k` es una conversión y compilación del checkpoint de clasificación de imágenes `timm/swinv2_tiny_window8_256.ms_in1k`, publicado por Mobilint para su cadena de herramientas (librería `mobilint`, formato MXQv7, modo de aceleración Aries-RB). No es un modelo entrenado por Mobilint: reproduce la arquitectura Swin Transformer V2 en su variante "tiny" con ventana de atención de 8×8 y resolución de entrada de 256×256, preentrenada en ImageNet-1k (1.000 clases, etiquetas "ms" de ImageNet-1k de torchvision).

El interés del artefacto es de despliegue: el repositorio contiene el grafo compilado (MXQ) listo para inferencia en hardware/compilador de Mobilint, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), y publica una verificación de precisión reproducible sobre las 50.000 imágenes de validación de ImageNet con un top-1 de 0,81698. El tamaño del binario MXQ es de 40.242.705 bytes (unos 40 MB), coherente con un modelo de ~28-29 M de parámetros en precisión reducida.

Es relevante para desarrolladores que necesitan un clasificador de imágenes de bajo coste y precisión competitiva (≈81,7 % top-1) desplegable en edge o en aceleradores de Mobilint, con licencia permisiva y trazabilidad completa de compilación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (transformer jerárquico con atención por ventanas desplazadas), variante tiny, ventana 8, entrada 256×256 |
| Parametros totales | no disponible en la información proporcionada (la variante SwinV2-Tiny de timm ronda los 28-29 M, dato no confirmado aquí) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256×256) |
| Tipos de cuantizacion | no disponible (el artefacto es un MXQv7 compilado; no se detallan precisiones internas) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes; sin capacidades lingüísticas) |
| Licencia | MIT (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (compilado para la librería `mobilint` / Aries-RB); el checkpoint original de timm es PyTorch/safetensors |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `fe354b3202fcf4007b915d481d14c68977d21559e5dd84159a620501d1eb12bf` |
| Tamaño del artefacto | 40.242.705 bytes (≈40 MB) |
| Toolchain de compilación | hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-25960eaa` |

## Arquitectura y entrenamiento

El modelo subyacente es un Swin Transformer V2 en configuración tiny: un transformer jerárquico que particiona la imagen en parches y aplica auto-atención restringida a ventanas locales de 8×8, con ventanas desplazadas entre bloques para permitir comunicación entre regiones. Frente a Swin V1, la V2 introduce mejoras de estabilidad de entrenamiento y escalado de la atención (rescalado coseno de la similitud y log-spaced continuous position bias), lo que permite entrenar y usar ventanas de mayor tamaño; en esta variante se mantiene la ventana de 8 y una resolución de entrada de 256×256. El prefijo `ms` indica que el checkpoint se entrenó con las etiquetas "multi-scale"/"ms" de ImageNet-1k de torchvision, y `in1k` confirma el conjunto de datos.

Los datos de entrenamiento declarados en la model card son ImageNet-1k; no se documenta en esta información el número exacto de épocas, el pipeline de aumento de datos ni si hubo fases de destilación o recorte (timm suele aplicar recorte por destilación en algunos checkpoints, pero no se confirma aquí). Tampoco se documenta ningún ajuste posterior (RLHF/DPO no aplican a un clasificador). La "innovación" del repositorio no está en el entrenamiento sino en la compilación: el grafo se exporta a MXQv7 y se valida con una comprobación de release reproducible que mide la retención de precisión respecto al modelo de referencia (99,84 % de retención en top-1).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,81698 sobre 50.000 muestras de validación).
- Extracción de características visuales intermedias (el backbone SwinV2 puede reutilizarse para tareas downstream, aunque el artefacto MXQ está orientado a clasificación).
- Inferencia compilada para la librería `mobilint` en modo Aries-RB, con cuatro esquemas de ejecución (`single`, `multi`, `global4`, `global8`) que permiten ajustar el reparto de cómputo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo de visión.
- No tiene capacidades multilingües ni de visión-lenguaje (no genera descripciones ni responde preguntas sobre la imagen).
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en edge: el artefacto de ~40 MB y la arquitectura tiny permiten ejecutar inferencia en dispositivos con recursos limitados usando la librería `mobilint`, con la ventaja de un grafo ya compilado y verificado.
- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar o etiquetar contenido en pipelines de subida de usuarios, con un top-1 de ~81,7 % como primera capa de cribado.
- Etiquetado automático de catálogos: preetiquetar imágenes de producto o inventario con las clases ImageNet y revisión humana posterior, reduciendo el coste de anotación manual.
- Filtrado y deduplicación de datasets: usar las predicciones y los embeddings del backbone para detectar imágenes mal etiquetadas o duplicadas en conjuntos de entrenamiento de otros modelos.
- Prototipado de sistemas de visión en hardware Mobilint: validar el flujo de compilación MXQ y los modos `single`/`multi`/`global4`/`global8` antes de portar modelos propios a la misma toolchain.
- Benchmark de referencia en producción: emplear el top-1 publicado (0,81698) y el SHA-256 del artefacto como línea base reproducible para comparar regresiones tras actualizaciones de toolchain o de cuantización.
- Clasificación en tiempo casi real en cámaras o sistemas embebidos: con entrada 256×256 y un modelo tiny, la latencia es baja incluso en aceleradores modestos, apta para tareas de conteo, control de calidad visual o detección de escenas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,81698 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-25960eaa` |
| ImageNet-1k | Retención de top-1 | 99,84 % | — | Respecto al checkpoint de referencia tras compilación |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQ ocupa ~40 MB, por lo que la huella en memoria es del orden de decenas de MB más los buffers de activación de una entrada 256×256.
- GPU recomendadas: no se especifican; el artefacto está compilado para la toolchain de Mobilint (Aries-RB), no para CUDA genérica.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (modelo tiny), pero no hay confirmación de que el formato MXQv7 sea ejecutable en GPUs consumer estándar; para ello habría que usar el checkpoint original de timm en PyTorch.
- Opciones de despliegue: librería `mobilint` con el MXQv7 proporcionado; alternativamente, el checkpoint `timm/swinv2_tiny_window8_256.ms_in1k` en PyTorch/timm, exportable a ONNX (el tag `onnx` aparece en el repositorio) y ejecutable con ONNX Runtime, TensorRT o similar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/swinv2_tiny_window8_256_ms_in1k | no disponible (~28-29 M según variante timm, no confirmado) | 256×256 | 0,81698 (medido en release check) | MIT | MXQv7 compilado; checkpoint original en timm |
| timm/swinv2_tiny_window8_256.ms_in1k | no disponible | 256×256 | no disponible en esta información | MIT (checkpoint) / Apache-2.0 (código) | PyTorch/safetensors en Hugging Face |
| Otras variantes SwinV2 de timm (small, base) | mayores | 256×256 | no disponible en esta información | MIT / Apache-2.0 | PyTorch/safetensors |
| Clasificadores CNN ligeros tipo ResNet-50 / EfficientNet-B0 | ~25 M / ~5 M | 224×224 | no disponible en esta información | variables | PyTorch, ONNX |

La comparativa cuantitativa con alternativas no puede completarse con los datos disponibles; solo se confirma que este artefacto reproduce el checkpoint de timm con una retención del 99,84 % en top-1.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no describe imágenes, no responde preguntas y no detecta objetos con cajas; cualquier uso fuera de esas clases requiere reentrenamiento o extracción de características.
- Riesgo de sesgo heredado de ImageNet-1k: sesgos de representación por clase, sesgo geográfico y de dominio; el rendimiento puede caer en imágenes fuera de distribución (iluminación, dominios médicos, satélite, etc.).
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de falsos positivos con alta confianza en clases visualmente próximas.
- La licencia del checkpoint es MIT según la model card, mientras que el código de timm es Apache-2.0; la publicación de Mobilint no concede derechos adicionales y conviene revisar los términos del dataset ImageNet-1k para usos comerciales.
- El artefacto está atado a la toolchain de Mobilint (release 1.5.1, hash `2ce0bc8a4676`) y al formato MXQv7: no es portable a otros runtimes sin reconvertir desde el checkpoint original.
- Los modos `single`, `multi`, `global4` y `global8` pueden producir pequeñas diferencias numéricas; la métrica publicada corresponde a un modo concreto no detallado en la información disponible.
- No hay información sobre cuantización interna ni sobre degradación en precisión más allá de la retención global de top-1.
- El repositorio figura con 0 descargas y 0 likes y fue creado en diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/swinv2_tiny_window8_256_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/swinv2_tiny_window8_256.ms_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_tiny_window8_256_ms_in1k
- README de referencia del checkpoint: https://huggingface.co/timm/swinv2_tiny_window8_256.ms_in1k/blob/9fc48f948b7a735e67e0a06a9fd5a57d9f5b26e2/README.md
