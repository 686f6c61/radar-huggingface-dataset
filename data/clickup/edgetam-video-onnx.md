# clickup/edgetam-video-onnx

## Resumen

`clickup/edgetam-video-onnx` es un export a ONNX en precisión fp32 del pipeline de vídeo de EdgeTAM, el modelo "Track Anything" de Meta presentado en CVPR 2025 para segmentación y seguimiento de objetos en vídeo en dispositivos. El repositorio lo publica ClickUp para uso interno en su función "Remove background on video" de Creative Studio, y contiene los cuatro grafos principales del pipeline (vision encoder, mask decoder, memory attention y memory encoder), más dos ficheros propios de ClickUp: un decoder alternativo con los cuatro tokens de máscara y un binario con dos tensores extraídos del checkpoint original.

El modelo no es un modelo de lenguaje, sino un modelo de visión para segmentación de vídeo: recibe un fotograma de 1×3×1024×1024 y point prompts (clics) y produce máscaras de 256×256 logits, puntuaciones IoU y object pointers. Su relevancia radica en que permite ejecutar el pipeline completo de EdgeTAM en entornos con runtime ONNX (navegador, Node, edge) sin depender de PyTorch, con un tamaño total de repositorio de aproximadamente 0,1 GB.

El modelo base es `yonigozlan/EdgeTAM-hf` (conversión a Hugging Face Transformers del EdgeTAM original de Meta), y la exportación ONNX procede de `jax-image-tools/edgetam-video-onnx`. La licencia es Apache-2.0, heredada de la liberación original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de segmentación de vídeo EdgeTAM (vision encoder + prompt encoder/mask decoder + memory attention + memory encoder) |
| Parametros totales | No disponible (el repo pesa ~0,1 GB en fp32; el checkpoint base `model.safetensors` de `yonigozlan/EdgeTAM-hf` pesa 55.912.824 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; ventana temporal de memoria de 7 posiciones según `memory_temporal_positional_encoding` con forma 7×1×1×64) |
| Tipos de cuantizacion | No disponible (export en fp32; el tag `base_model:quantized` sugiere cuantización en el modelo base, pero no se detalla) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) + `constants.json` + `memory_tensors.bin` (float32 little-endian) |

## Arquitectura y entrenamiento

EdgeTAM es una evolución de SAM 2 orientada a dispositivos ("On-Device Track Anything Model", C. Zhou et al., CVPR 2025, Meta). El pipeline consta de cuatro grafos ONNX independientes: `vision_encoder.onnx` (19,8 MB) transforma el fotograma 1×3×1024×1024 en feature maps y sus position encodings; `mask_decoder.onnx` (17,8 MB) recibe las features condicionadas y point prompts y devuelve la mejor de tres máscaras (`pred_masks`, 256×256 logits; `high_res_masks`), su IoU, el object pointer y el object score; `memory_attention.onnx` (20,9 MB) cruza las features actuales con el memory bank; y `memory_encoder.onnx` (6,7 MB) convierte las features y una máscara predicha en tokens de memoria. El memory bank no es un grafo: se ensambla en TypeScript en el cliente de ClickUp.

ClickUp añade dos ficheros propios. `mask_decoder_tokens.onnx` (21,9 MB) es el prompt encoder y mask decoder exportados conservando los cuatro tokens de máscara, con salidas `masks` (1×1×4×256×256 logits), `iou_scores` (1×1×4), `object_pointers` (1×1×4×256) y `object_score_logits`, de modo que el llamante decide entre el token de máscara única (para dos o más puntos) y el mejor de tres. `memory_tensors.bin` (2.816 bytes) contiene dos tensores extraídos sin modificar del checkpoint `yonigozlan/EdgeTAM-hf`: `memory_temporal_positional_encoding` (forma 7×1×1×64) y `no_memory_embedding` (forma 1×1×256), con SHA-256 verificable por tensor. No se dispone de datos sobre el dataset de entrenamiento, número de tokens ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Segmentación de vídeo guiada por clics (point prompts), con seguimiento del objeto a lo largo de un clip.
- Generación de máscaras de alta resolución (logits 256×256) y puntuaciones IoU para selección de máscara.
- Mantenimiento de memoria temporal entre fotogramas mediante memory attention y memory encoder (ventana temporal de 7 posiciones).
- Object pointers y object score logits para asociación y confianza del objeto seguido.
- Ejecución en runtime ONNX (navegador, Node.js, edge), sin dependencias de PyTorch.
- Verificación de integridad por SHA-256 de cada grafo y de cada tensor de memoria.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general más allá de segmentación ni multilingüismo.

## Casos de uso

- Eliminación de fondo en vídeo (caso real de ClickUp Creative Studio): el pipeline sigue el objeto seleccionado con un clic a lo largo del clip y genera máscaras por fotograma que se usan para recortar el fondo en `@time-loop/scene-studio-plugin-erase`.
- Edición de vídeo en navegador: al estar exportado a ONNX, el modelo puede ejecutarse en cliente sin servidor GPU, integrándose en herramientas web de recorte, rotoscopia o sustitución de fondo.
- Rotoscopia asistida: un único clic inicial permite obtener la máscara del objeto en todos los fotogramas, reduciendo el trabajo manual de anotación en postproducción.
- Anonimización de personas en vídeo: seguimiento de caras o cuerpos seleccionados para aplicar desenfoque o pixelado por fotograma en pipelines de privacidad.
- Anotación automática de datasets de vídeo: generación de máscaras pseudo-etiquetas para entrenar modelos de segmentación o detección, con IoU scores para filtrar fotogramas de baja confianza.
- Seguimiento de producto en vídeo comercial: aislar un producto seleccionado a lo largo de un plano para insertarlo en composiciones o generar miniaturas consistentes.
- Pipelines de visión en edge: despliegue en dispositivos con runtime ONNX (por ejemplo, Node.js en servidor ligero o WebAssembly en navegador) donde PyTorch no es viable, gracias al tamaño de ~0,1 GB del conjunto de grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el conjunto de grafos fp32 ocupa ~87 MB en disco (vision encoder 19,8 MB, mask decoder 17,8 MB, memory attention 20,9 MB, memory encoder 6,7 MB, decoder con tokens 21,9 MB), por lo que la huella en memoria es pequeña y compatible con GPU consumer y ejecución en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es apto para GPUs consumer (RTX 3060/4060 o superiores) y para CPU, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, por el tamaño de los grafos (inferencia en fp32 de menos de 100 MB de pesos).
- Opciones de despliegue: ONNX Runtime (navegador vía WebAssembly/WebGPU, Node.js, Python); el autor cita `browser-onnx-tools` de TheJacksonLaboratory para el export a ONNX; también es posible partir del modelo base `yonigozlan/EdgeTAM-hf` con Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clickup/edgetam-video-onnx` | Segmentación de vídeo ONNX (EdgeTAM) | No disponible (~87 MB en grafos fp32) | Memoria temporal de 7 posiciones | Apache-2.0 | Hugging Face (ONNX) |
| `yonigozlan/EdgeTAM-hf` | EdgeTAM en Transformers (modelo base) | Checkpoint de 55,9 MB | Memoria temporal de 7 posiciones | Apache-2.0 | Hugging Face (safetensors) |
| `jax-image-tools/edgetam-video-onnx` | Export ONNX original del pipeline de vídeo | No disponible | Memoria temporal de 7 posiciones | Apache-2.0 | Hugging Face (ONNX) |
| SAM 2 (Meta) | Segmentación de vídeo | No disponible en la información | No disponible | Apache-2.0 (según liberación de Meta) | Repositorio de Meta |

La comparativa se limita a variantes del mismo modelo (EdgeTAM) y a SAM 2 como referencia de la familia; no se dispone de datos de benchmarks ni de parámetros de SAM 2 en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- El repositorio es una copia de uso interno de ClickUp: los ficheros de `jax-image-tools/edgetam-video-onnx` se mantienen sin cambios y "un nuevo export es una nueva revisión"; no hay garantía de mantenimiento ni de soporte comunitario (0 descargas, 0 likes en el momento de la ficha).
- El memory bank no está incluido como grafo: debe ensamblarse en el cliente (en ClickUp, en TypeScript), lo que añade complejidad de integración.
- Los dos tensores de memoria (`memory_temporal_positional_encoding` y `no_memory_embedding`) se extraen manualmente del checkpoint base por offset de bytes; cualquier cambio de checkpoint invalida los offsets y hashes.
- `mask_decoder_tokens.onnx` es un export propio de ClickUp con lógica de selección de token delegada al llamante; no es un artefacto oficial de Meta ni de `jax-image-tools`.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica en sentido estricto a un modelo de segmentación), rendimiento en dominios concretos ni límites de resolución más allá de la entrada fija 1×3×1024×1024.
- Licencia Apache-2.0: permite uso comercial con atribución; se debe conservar el aviso de licencia y crédito a Meta (C. Zhou et al., CVPR 2025) y a `jax-image-tools`.
- La ventana temporal de memoria es de 7 posiciones, lo que puede limitar el seguimiento en clips con oclusiones prolongadas o cambios bruscos de apariencia.
- No se han publicado benchmarks en la información disponible, por lo que no se puede avalar el rendimiento frente a SAM 2 u otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/clickup/edgetam-video-onnx
- Modelo base: https://huggingface.co/yonigozlan/EdgeTAM-hf
- Export ONNX original: https://huggingface.co/jax-image-tools/edgetam-video-onnx
- Repositorio EdgeTAM de Meta: https://github.com/facebookresearch/EdgeTAM
- Herramienta de export: https://github.com/TheJacksonLaboratory/browser-onnx-tools
- Paper: C. Zhou et al., "EdgeTAM: On-Device Track Anything Model", CVPR 2025 (referenciado en la model card; sin URL directa en la información proporcionada)
- ClickUp: https://clickup.com/
