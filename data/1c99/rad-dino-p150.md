# 1c99/rad-dino-p150

## Resumen

rad-dino-p150 es un paquete de despliegue del modelo RAD-DINO de Microsoft Health Futures, adaptado para ejecutarse en hardware Tenstorrent p150. Se trata de un encoder de imágenes ViT-B/14 de 86,6 millones de parámetros, entrenado con auto-supervisión DINOv2 sobre radiografías de tórax, que produce embeddings de 768 dimensiones a partir de imágenes de entrada. El paquete, publicado por el usuario 1c99 mediante tt-model-manager 0.1.0, no modifica los pesos originales: los descarga de `microsoft/rad-dino` y los sirve a través de un servidor HTTP propio en el puerto 20000.

La relevancia de esta ficha radica en que muestra el patrón de empaquetado de modelos de visión para aceleradores Tenstorrent, con perfiles de servicio (`fast` y `accurate`) que ajustan la precisión de las matmuls y la atención. El modelo está pensado para investigación en representaciones de radiografías de tórax: recuperación de imágenes, clustering y entrenamiento de sondas lineales sobre los tokens CLS y de parche. Incluye además una sonda de regresión logística entrenada sobre 600 radiografías pediátricas del conjunto Kermany que devuelve una probabilidad de neumonía, aunque el propio autor advierte que no es un clasificador para atención clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (Vision Transformer, patch size 14) |
| Parametros totales | 86,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagen; entrada 518 x 518 px, hasta 50 Mpx y ratio de aspecto hasta 4) |
| Tipos de cuantizacion | bfloat8_b para matmuls de bloques transformer en perfil `fast`; bf16 en perfil `accurate`; activaciones bf16 con acumulacion fp32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, ~0,35 GB de descarga desde `microsoft/rad-dino`, commit `110cbc18d5133582e320b43d53bf5c44e410c936`); repo de 0,9 GB |

## Arquitectura y entrenamiento

RAD-DINO es un Vision Transformer de tipo B/14 con 86,6 millones de parámetros, entrenado con auto-supervisión DINOv2 sobre radiografías de tórax. El preprocesado sigue la receta del procesador original: la imagen se convierte a RGB, se redimensiona con interpolación bicúbica para que el lado corto mida 518 píxeles y se recorta al centro a 518 x 518. La salida es el embedding CLS de 768 valores tras la LayerNorm final y, opcionalmente, la rejilla de 37 x 37 tokens de parche de 768 valores cada uno (1369 x 768 en total), donde la fila `r * 37 + c` corresponde al parche de 14 x 14 píxeles en la posición (r, c) del recorte.

El paquete de 1c99 no reentrena ni modifica los pesos: los carga desde el repositorio de Microsoft y los ejecuta en hardware Tenstorrent p150 mediante tt-dit-server. Los perfiles de servicio controlan la precisión numérica: `fast` (por defecto) usa pesos bfloat8_b en las matmuls de los bloques transformer, mantiene patch embedding, LayerNorm y sesgos en bf16, ejecuta matmuls en HiFi3, atención en HiFi2 y LayerNorm en HiFi4, todo con acumulación fp32; `accurate` usa bf16 en todos los pesos y ejecuta matmuls, atención y LayerNorm en HiFi4 con acumulación fp32. La primera puesta en marcha compila kernels para el dispositivo, lo que tarda varios minutos. El paper de referencia es "Exploring Scalable Medical Image Encoders Beyond Text Supervision" (Nature Machine Intelligence, 2025; preprint arXiv:2401.10815).

## Capacidades

- Extracción de características de imágenes: devuelve el embedding CLS de 768 valores tras la LayerNorm final, recomendado por la model card original para clasificación, recuperación y clustering.
- Tokens de parche opcionales: mediante `return_patch_tokens: true` devuelve la rejilla 37 x 37 x 768 como `.npy` en base64 (float32, 4,2 MB antes de base64), útil para decoders y sondas densas.
- Sonda de neumonía incluida: regresión logística sobre el embedding CLS, entrenada con 600 radiografías pediátricas de tórax del conjunto Kermany, que devuelve `p_pneumonia` (se puede desactivar con `probe: false`).
- Preprocesado integrado: acepta JPEG o PNG de 8 bits, convierte gris a RGB, rechaza imágenes de 16 bits (hay que ventanearlas a 8 bits antes) y aplica el redimensionado y recorte de 518 x 518.
- Servidor HTTP propio: `POST /predict` para inferencia, `GET /health` e `GET /info` para estado del servidor y del dispositivo; `GET /v1/models` es un stub, no una API de chat compatible con OpenAI.
- Sin capacidades de texto, razonamiento, generación de código, tool calling ni agentes: es exclusivamente un encoder de imagen.
- Campos desconocidos en la petición devuelven 422.

## Casos de uso

- Recuperación de radiografías por similitud: indexar los embeddings CLS de un archivo de radiografías de tórax y usar búsqueda vectorial para encontrar estudios visualmente similares; el embedding de 768 dimensiones está pensado precisamente para recuperación y clustering.
- Clustering no supervisado de estudios: agrupar radiografías por fenotipos visuales sin etiquetas, aprovechando que el encoder se entrenó con DINOv2 auto-supervisado sobre imágenes de tórax.
- Entrenamiento de sondas lineales: congelar el encoder y entrenar clasificadores ligeros sobre el CLS o sobre los tokens de parche para tareas como detección de hallazgos; la sonda de neumonía incluida sirve como ejemplo de este flujo.
- Segmentación y decodificación densa: usar los 1369 tokens de parche (37 x 37) como entrada de decoders ligeros para localización o segmentación de regiones de interés en la radiografía.
- Investigación de representaciones médicas sin supervisión textual: comparar representaciones de RAD-DINO frente a encoders entrenados con texto en tareas de transferencia, tal como plantea el paper de referencia.
- Validación de pipelines de despliegue en Tenstorrent: usar el paquete como referencia de integración de tt-model-manager, perfiles de servicio y servidor HTTP propio para modelos de visión en p150.
- Filtrado preliminar en conjuntos de investigación: aplicar la sonda de neumonía incluida para separar casos en un corpus de estudio, siempre con la advertencia de que no es una herramienta clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este paquete no incluye métricas de evaluación; remite a la model card original de `microsoft/rad-dino` y al paper arXiv:2401.10815 para los detalles de entrenamiento y evaluación. El único dato numérico de comportamiento es el ejemplo de respuesta del perfil `fast` sobre la imagen de muestra (CLS con norma L2 de 15,854 y `p_pneumonia` de 0,970), que no constituye un benchmark.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (el paquete está etiquetado como `p150` y el servidor usa el backend `tt`); no se documenta ejecución en GPU convencional.
- Almacenamiento: 0,35 GB libres para la descarga de pesos de `microsoft/rad-dino`; el repositorio del paquete ocupa 0,9 GB.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker y acceso al hardware p150; alternativa sin CLI: `tt-model serve 1c99/rad-dino-p150`.
- Despliegue: `tt serve 1c99/rad-dino-p150` descarga la imagen Docker y los pesos al caché de Hugging Face (no están dentro de la imagen) y arranca el servidor HTTP en el puerto 20000 o el siguiente libre.
- Compilación inicial: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Perfiles: `fast` (por defecto, pesos bfloat8_b en matmuls) y `accurate` (bf16 en todo, HiFi4), seleccionables con `--profile`.
- Latencia y throughput: la respuesta incluye un bloque `timing_ms` con desglose de decode, lock_wait, preprocess, model_call, probe y total, pero no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rad-dino-p150 (este paquete) | 86,6 M | Imagen 518 x 518 (hasta 50 Mpx) | Extracción de características de radiografía de tórax | MIT | Solo Tenstorrent p150, servidor HTTP propio |
| microsoft/rad-dino | 86,6 M | Imagen 518 x 518 | Extracción de características de radiografía de tórax | MIT | Hugging Face, pesos originales en safetensors |
| Encoders médicos entrenados con texto (categoría del paper) | no disponible | no disponible | Representaciones de imagen médica | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base `microsoft/rad-dino`: mismos pesos y misma arquitectura, pero el paquete de 1c99 añade el servidor HTTP, el preprocesado integrado, la sonda de neumonía y la ejecución en p150. No se dispone de datos de benchmarks para comparar el rendimiento numérico entre ambos ni frente a otros encoders médicos.

## Limitaciones y advertencias

- La sonda de neumonía incluida se entrenó con solo 600 radiografías pediátricas del conjunto Kermany; la propia model card advierte que demuestra separación de dos clases en un conjunto público y que no es un clasificador para atención clínica.
- El modelo es un encoder de imagen: no genera texto, no responde preguntas y no tiene capacidades de chat, tool calling ni agentes.
- El servidor expone una API propia (`POST /predict`), no una API compatible con OpenAI; `GET /v1/models` es solo un stub.
- Las imágenes de 16 bits se rechazan; es necesario ventanearlas a 8 bits antes de enviarlas. Solo se aceptan JPEG y PNG de 8 bits.
- Los campos desconocidos en la petición devuelven 422, lo que exige ajustar los clientes al esquema exacto.
- La ejecución está restringida al hardware Tenstorrent p150; no hay soporte documentado para GPU o CPU convencionales en este paquete.
- La primera puesta en marcha requiere compilar kernels (varios minutos), lo que afecta a despliegues con arranque frecuente.
- La licencia MIT permite uso comercial de los pesos, pero el uso clínico de la sonda de neumonía no está respaldado por validación clínica.
- No se publican benchmarks ni métricas de evaluación en este paquete; cualquier afirmación de rendimiento debe contrastarse con el paper y la model card originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/rad-dino-p150
- Modelo base: https://huggingface.co/microsoft/rad-dino
- Paper (Nature Machine Intelligence, 2025): https://www.nature.com/articles/s42256-024-00965-w
- Preprint: https://arxiv.org/abs/2401.10815
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
