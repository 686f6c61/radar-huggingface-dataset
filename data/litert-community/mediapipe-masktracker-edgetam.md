# litert-community/MediaPipe-MaskTracker-EdgeTAM

## Resumen

MediaPipe Mask Tracker — EdgeTAM es un paquete de modelos de segmentación y seguimiento de objetos en vídeo, promptables y pensados para ejecución en dispositivo (on-device), convertidos por la comunidad litert-community a partir del checkpoint `facebook/EdgeTAM` de Meta (arXiv:2501.07256). Se distribuye como bundles `.task` de MediaPipe (alineados a 64 bytes) para la tarea MaskTracker, disponible desde MediaPipe v1.5.0, con variantes para CPU/GPU en FP16 (Android, iOS, macOS, Linux, Python y WebGPU) y variantes compiladas AOT para NPU/TPU/ANE (Google Tensor G5 y G6, Qualcomm y CoreAI).

EdgeTAM es una adaptación on-device de SAM 2 que combina un codificador de imagen RepViT-M1 con una atención de memoria 2D Spatial Perceiver. El modelo base se exporta sin reentrenamiento desde el checkpoint original de 1024×1024, generando versiones a 256×256, 512×512 y 1024×1024, con dos configuraciones de memoria (`m=2` y `m=7`). El objetivo es ofrecer segmentación de vídeo con prompts (puntos, cajas o máscaras) en tiempo real en dispositivos móviles y de borde, sin depender de la nube.

Es relevante ahora porque cubre el hueco de modelos SAM 2 de alta calidad ejecutables en hardware móvil con aceleración NPU/TPU, algo poco común en la familia SAM. El tamaño de los bundles (entre 34 MB y 49 MB por variante) los hace viables en aplicaciones de cámara, edición de vídeo móvil, realidad aumentada o análisis de vídeo en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 2 adaptado: codificador de imagen RepViT-M1 + atención de memoria 2D Spatial Perceiver |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana de memoria de vídeo configurable con `m=2` o `m=7`) |
| Tipos de cuantización | FP16 (CPU/GPU); compilación AOT para NPU/TPU/ANE |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MediaPipe `.task` (bundles alineados a 64 bytes) |
| Resolución de entrada | 256×256, 512×512 y 1024×1024 |
| Variantes de memoria | `m=2` y `m=7` |
| Tamaño por bundle | 34,48 MB (S256) a 49,10 MB (S1024 NPU Tensor G5) |
| Tamaño del repositorio | 2,0 GB |
| Modelo base | facebook/EdgeTAM (checkpoint `edgetam.pt`, SHA-256 `ed2d4850b8792c239689b043c47046ec239b6e808a3d9b6ae676c803fd8780df`) |
| Librería | mediapipe |
| Pipeline | mask-generation |

## Arquitectura y entrenamiento

El modelo es una adaptación de SAM 2 orientada a dispositivo, presentada en el artículo arXiv:2501.07256. Sustituye el codificador de imagen pesado de SAM 2 por un RepViT-M1, un backbone híbrido CNN-transformer diseñado para eficiencia móvil, y emplea una arquitectura de atención de memoria 2D Spatial Perceiver para propagar la identidad del objeto a lo largo de los fotogramas del vídeo. El resultado es un modelo de segmentación de vídeo promptable que mantiene la máscara de un objeto a través del tiempo con un coste computacional reducido.

Los bundles publicados en este repositorio se exportan sin reentrenamiento desde el checkpoint original de Meta a 1024×1024, usando el repositorio `facebookresearch/EdgeTAM` en el commit `7711e012a30a2402c4eaab637bdb00a521302c91`. Se generan tres resoluciones de entrada (256, 512 y 1024) y dos configuraciones de memoria (`m=2` y `m=7`), y se empaquetan en formato `.task` de MediaPipe para CPU/GPU (FP16) y para objetivos NPU/TPU/ANE compilados ahead-of-time. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo etapas de ajuste fino con refuerzo; esos datos corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Segmentación de objetos en imagen a partir de prompts (puntos, cajas o máscaras), en la línea de SAM 2.
- Seguimiento de objetos en vídeo (video object segmentation) propagando la máscara entre fotogramas mediante atención de memoria.
- Generación de máscaras de alta calidad a resoluciones de 256×256, 512×512 y 1024×1024.
- Ejecución on-device en Android, iOS, macOS, Linux, Python y Web (WebGPU).
- Aceleración por hardware específico: NPU/TPU/ANE en Google Tensor G5 y G6, Qualcomm y CoreAI (Apple).
- Configuración de memoria ajustable (`m=2` para menor coste, `m=7` para mayor retención temporal).
- Integración con la tarea MaskTracker de MediaPipe v1.5.0 o superior.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.

## Casos de uso

- Edición de vídeo móvil: el modelo permite seleccionar un objeto con un toque o una caja y mantener su máscara a lo largo del clip, lo que habilita recorte, sustitución de fondo o efectos de seguimiento directamente en el teléfono sin subir el vídeo a la nube.
- Realidad aumentada: superponer elementos gráficos anclados a un objeto o persona requiere una máscara estable por fotograma; la variante `m=7` a 512×512 ofrece mayor retención temporal para escenas con oclusiones.
- Videollamadas y conferencias: segmentación de la persona para difuminar o reemplazar el fondo en tiempo real, con la variante S256 o S512 en CPU/GPU para mantener la latencia baja en dispositivos de gama media.
- Análisis de vídeo en el borde: conteo y seguimiento de objetos en cámaras de vigilancia o industriales sin enviar flujo de vídeo a servidores, usando las variantes NPU de Tensor G5/G6 en dispositivos Pixel o Qualcomm en Android.
- Herramientas de accesibilidad: seguimiento de la mano o de un objeto señalado para control por gestos, aprovechando la segmentación promptable con puntos.
- Automatización de flujos de etiquetado: preanotación de vídeos para datasets de visión por computador, donde el modelo genera máscaras iniciales que luego se revisan manualmente.
- Aplicaciones de deporte y fitness: seguimiento de la silueta del atleta o del balón para métricas de movimiento, con la variante S1024 cuando se necesita precisión de contorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los bundles ocupan entre 34,48 MB y 49,10 MB en disco; el consumo en ejecución es del orden de decenas o pocos cientos de MB según resolución y backend, aunque no se proporcionan cifras oficiales de memoria en ejecución.
- GPU recomendadas: no aplica el concepto de GPU de servidor; el modelo está pensado para GPU integradas móviles (Adreno, Mali, Apple GPU vía Metal/WebGPU) y para NPU/TPU/ANE.
- Cabe en hardware consumer: sí, está diseñado específicamente para móviles y dispositivos de borde; las variantes NPU están compiladas para Google Tensor G5 (Pixel 10) y Tensor G6 (Pixel 11), además de Qualcomm y CoreAI.
- Opciones de despliegue: MediaPipe v1.5.0+ (tarea MaskTracker), con soporte en Android, iOS, macOS, Linux, Python y Web (WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Ejecución on-device | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe MaskTracker-EdgeTAM (este) | SAM 2 adaptado con RepViT-M1 | 256, 512, 1024 | Apache-2.0 | Sí (CPU/GPU/NPU/TPU/ANE) | Bundles `.task` en Hugging Face |
| facebook/EdgeTAM | SAM 2 adaptado con RepViT-M1 (original) | 1024 | Apache-2.0 | Parcial (checkpoint PyTorch) | Hugging Face y GitHub |
| SAM 2 (Meta) | Segmentación de vídeo promptable | 1024 | Apache-2.0 (según versión) | No orientado a móvil | Checkpoints oficiales |
| MobileSAM | SAM destilado para móvil | 1024 | Apache-2.0 | Sí (CPU/GPU móvil) | Repositorio oficial |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa ni genera texto, por lo que no sirve para tareas de lenguaje, razonamiento o agentes.
- La segmentación depende de la calidad del prompt inicial; prompts ambiguos o mal colocados degradan la máscara.
- El seguimiento en vídeo puede perder el objeto ante oclusiones largas, cambios bruscos de apariencia o salidas de plano; la variante `m=7` mitiga parcialmente este problema a costa de mayor coste.
- Las variantes NPU están compiladas para SoCs concretos (Tensor G5, Tensor G6, Qualcomm, CoreAI); no son portables entre plataformas sin recompilación.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base `facebook/EdgeTAM` y de MediaPipe para uso comercial en producción.
- El repositorio ocupa 2,0 GB por la acumulación de variantes; en producción conviene descargar solo el bundle necesario.
- No se han publicado benchmarks ni métricas de latencia en la información disponible, por lo que la evaluación de rendimiento debe hacerse en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/MediaPipe-MaskTracker-EdgeTAM
- Modelo base en Hugging Face: https://huggingface.co/facebook/EdgeTAM
- Repositorio GitHub de EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- Artículo arXiv: https://arxiv.org/abs/2501.07256
- Documentación de MediaPipe Mask Tracker: https://developers.google.com/edge/mediapipe/solutions/vision/mask_tracker
- Demo web en vivo: https://google-ai-edge.github.io/mediapipe-samples-web/#/vision/mask_tracker
- Ejemplo editable en StackBlitz: https://stackblitz.com/github/google-ai-edge/mediapipe-samples-web?file=src%2Ftasks%2Fmask-tracker.ts
- MediaPipe Solutions: https://developers.google.com/edge/mediapipe/solutions/
- Repositorio GitHub de MediaPipe: https://github.com/google-ai-edge/mediapipe
