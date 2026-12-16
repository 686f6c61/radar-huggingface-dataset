# mobilint/EfficientViT_B2

## Resumen

EfficientViT_B2 es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes EfficientViT-B2, publicado por Mobilint a partir del checkpoint original de `timm/efficientvit_b2.r224_in1k`. El modelo resuelve la tarea de clasificación de imágenes sobre las 1000 clases de ImageNet, con una entrada estándar de 224x224 píxeles. Mobilint lo distribuye como artefacto compilado para su acelerador Aries-RB, no como pesos entrenables.

La relevancia de esta ficha es práctica: se trata de un artefacto de despliegue (un archivo MXQ de 39,4 MB) con métricas de verificación de release publicadas, no de un modelo base para fine-tuning. El checkpoint de referencia en `timm` es un EfficientViT de la familia de vision transformers eficientes, pero la model card no detalla la arquitectura interna ni el recuento de parámetros del checkpoint original.

La información disponible es escasa en cuanto a detalles de entrenamiento, licencia de uso comercial más allá de Apache 2.0 y requisitos de hardware fuera del ecosistema Mobilint. Todo lo que no aparece en la model card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (variante B2), vision transformer eficiente; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | cuantizacion propietaria MXQv7; modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base en `timm` usa safetensors/PyTorch |
| Resolucion de entrada | 224x224 (segun el identificador `r224_in1k` del checkpoint base) |
| Tamano del artefacto | 39.431.541 bytes (aproximadamente 39,4 MB) |
| SHA-256 | `b7901d19f2f6592bb23cebe68e45a29aa762843fe8d42ac114a881cac200b85b` |
| Pipeline | image-classification |
| Libreria | mobilint |

## Arquitectura y entrenamiento

EfficientViT_B2 deriva de `timm/efficientvit_b2.r224_in1k`, un modelo de la familia EfficientViT orientada a clasificación de imágenes en ImageNet-1k a 224x224. La model card no documenta el número de capas, dimensiones de atención, número de parámetros ni detalles del dataset de entrenamiento original (número de tokens, composición, técnicas de aumento de datos o regularización). Tampoco indica si hubo destilación, recorte de canales o cualquier otra técnica de compresión más allá de la cuantización.

La innovación técnica relevante en esta publicación no está en la arquitectura, sino en el proceso de empaquetado y verificación: Mobilint compila el checkpoint a su formato MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, y publica una verificación de release (release 1.5.1, run `20261205T091500Z-ebc80d9d`, toolchain `2ce0bc8a4676`) con métricas de precisión y hashes de integridad. El campo `retention_percent` indica una retención de top-1 del 98,38 % respecto al modelo de referencia, lo que sugiere una pérdida de precisión de aproximadamente 1,6 puntos porcentuales tras la cuantización.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia sobre entradas de 224x224 píxeles.
- Ejecución en el acelerador Aries-RB de Mobilint en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente de visión.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües ni de procesamiento de lenguaje.
- No incluye modo de razonamiento (thinking), visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQ está compilado y verificado para este acelerador, por lo que puede desplegarse directamente sin conversión adicional, con una precisión top-1 de 0,80822 en ImageNet.
- Etiquetado automático de catálogos de producto: con 1000 clases ImageNet, el modelo sirve como clasificador genérico para preetiquetar imágenes en pipelines de datos antes de una revisión humana.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en categorías amplias para descartar o priorizar revisiones.
- Sistemas de visión embebidos: el tamaño del artefacto (39,4 MB) y los modos `global4`/`global8` permiten ajustar el compromiso entre latencia y precisión en dispositivos con recursos limitados.
- Componente de extracción de características en pipelines de búsqueda visual: el modelo puede usarse como clasificador previo para enrutar imágenes hacia modelos más especializados.
- Validación de releases y control de calidad de modelos: los hashes SHA-256 y las métricas de retención publicadas permiten verificar integridad y regresión de precisión en cada nueva compilación.
- Benchmarking de cuantización: comparar la precisión del artefacto MXQ frente al checkpoint `timm` original para evaluar el impacto de la cuantización en un caso concreto.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,80822 | ImageNet | 50.000 |
| Retencion top-1 respecto al modelo base | 98,38 % | ImageNet | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa 39,4 MB en disco, pero la model card no indica requisitos de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `mobilint` con el runtime de Aries-RB. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT_B2 (Mobilint, MXQ) | no disponible | 224x224 | top-1 0,80822 en ImageNet | Apache 2.0 | Hugging Face, formato MXQ |
| timm/efficientvit_b2.r224_in1k | no disponible | 224x224 | no disponible en esta ficha | Apache 2.0 (segun repositorio timm) | Hugging Face / timm, PyTorch |
| Otras variantes EfficientViT (B0, B1, B3) | no disponibles | 224x224 | no disponibles | Apache 2.0 (segun repositorio timm) | Hugging Face / timm |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, ResNet o ViT) de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y cobertura de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de las 1000 categorías de ImageNet.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales del runtime o del formato MXQ propietario de Mobilint.
- El artefacto está compilado para el acelerador Aries-RB; no es portable a otros backends sin herramientas de conversión no documentadas.
- La cuantización implica una pérdida de precisión de aproximadamente 1,6 puntos porcentuales en top-1 respecto al modelo base (retención del 98,38 %).
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta la planificación de despliegue en producción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientViT_B2
- Repositorio de artefactos Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientViT_B2
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Checkpoint base en Hugging Face: https://huggingface.co/timm/efficientvit_b2.r224_in1k
