# litert-community/MediaPipe-MaskTracker-EdgeTAM

## Resumen

MediaPipe MaskTracker-EdgeTAM es un paquete de modelos convertidos desde `facebook/EdgeTAM` para la tarea Mask Tracker de MediaPipe (v1.5.0 o superior). EdgeTAM es una adaptación para dispositivo del modelo SAM 2 de Meta, orientada a segmentación y seguimiento de objetos en vídeo con prompts, que combina un codificador de imagen RepViT-M1 con una arquitectura de atención de memoria 2D Spatial Perceiver. Los bundles incluidos se exportan sin reentrenamiento desde el checkpoint `edgetam.pt` de 1024×1024 de Meta, a resoluciones de 256×256, 512×512 y 1024×1024.

El modelo resuelve el problema de segmentación y tracking de objetos en vídeo en tiempo real directamente en el dispositivo, sin necesidad de enviar fotogramas a la nube. Es relevante porque permite integrar capacidades de segmentación promptable tipo SAM 2 en aplicaciones Android, iOS, macOS, web y Python, con variantes compiladas AOT para NPU/TPU/ANE (Google Tensor G5 y G6, Qualcomm, CoreAI) además de variantes FP16 para CPU/GPU/WebGPU. El repositorio ocupa 2,0 GB e incluye múltiples ficheros `.task` alineados a 64 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT-M1 (codificador de imagen) + 2D Spatial Perceiver memory attention (adaptación de SAM 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (CPU/GPU); compilación AOT para NPU/TPU/ANE |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MediaPipe `.task` (bundles alineados a 64 bytes); variantes FP16 y NPU/TPU/ANE |

## Arquitectura y entrenamiento

EdgeTAM es una adaptación on-device de SAM 2 que sustituye el codificador de imagen pesado por RepViT-M1 y emplea una arquitectura de atención de memoria 2D Spatial Perceiver para el seguimiento temporal entre fotogramas. El modelo base es `facebook/EdgeTAM` (arXiv:2501.07256), con checkpoint `edgetam.pt` de 1024×1024 (SHA-256 `ed2d4850b8792c239689b043c47046ec239b6e808a3d9b6ae676c803fd8780df`).

Los bundles de este repositorio se exportan sin reentrenamiento desde el checkpoint de Meta usando el repositorio `facebookresearch/EdgeTAM` (commit `7711e012a30a2402c4eaab637bdb00a521302c91`) a tres resoluciones (256×256, 512×512 y 1024×1024) y se empaquetan en formato `.task` de MediaPipe para CPU/GPU y para objetivos NPU/TPU/ANE compilados ahead-of-time. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO en el entrenamiento del modelo base.

## Capacidades

- Segmentación de objetos en vídeo con prompts (mask generation promptable).
- Seguimiento de objetos a lo largo de fotogramas mediante memoria temporal (2D Spatial Perceiver).
- Segmentación a tres resoluciones de entrada: 256×256, 512×512 y 1024×1024.
- Ejecución on-device en Android, iOS, macOS, Linux, web (WebGPU) y Python.
- Aceleración por GPU, NPU, TPU y ANE (CoreAI, Qualcomm, Google Tensor G5/G6).
- Variantes con distintos parámetros `m` (m=2 y m=7) que ajustan el compromiso entre tamaño y capacidad de memoria.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Edición de vídeo en móvil: el modelo permite seleccionar un objeto con un prompt y mantener su máscara a lo largo del clip, gracias a la memoria temporal de EdgeTAM, sin subir el vídeo a un servidor.
- Videollamadas con desenfoque o sustitución de fondo selectiva: la variante 256×256 o 512×512 en NPU/GPU permite segmentar a la persona en tiempo real en Android o iOS.
- Realidad aumentada: superponer elementos gráficos anclados a un objeto rastreado en la escena, usando la variante 512×512 `m=2` como punto de partida en CPU/GPU o WebGPU.
- Análisis deportivo o de vigilancia en el borde: seguir un balón, un vehículo o una persona en secuencias de vídeo capturadas por la cámara del dispositivo, con la variante 1024×1024 para mayor precisión.
- Aplicaciones de accesibilidad: resaltar o describir objetos seleccionados por el usuario en la cámara en directo, ejecutando el modelo en el NPU del terminal (Google Tensor G5/G6 o Qualcomm).
- Herramientas de anotación de datasets: generar máscaras de vídeo automáticamente en Python o en el navegador (WebGPU) para etiquetar objetos y acelerar la creación de datasets de segmentación.
- Automatización de flujos de edición en macOS: integrar el bundle en una app de escritorio que recorta o sigue objetos en vídeo usando el ANE/CoreAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los bundles FP16 ocupan entre 34,48 MB (256×256, m=2) y 45,52 MB (1024×1024, m=2); las variantes NPU/TPU ocupan entre 36,96 MB y 49,10 MB. El repositorio completo ocupa 2,0 GB.
- GPU recomendadas: no se especifican modelos concretos; las variantes FP16 están pensadas para CPU/GPU/WebGPU en Android, iOS, macOS, Linux y Python.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los bundles (decenas de MB), aunque no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: MediaPipe v1.5.0+ (tarea MaskTracker), con bundles `.task` para CPU/GPU/WebGPU y variantes AOT para NPU/TPU/ANE (Google Tensor G5/G6, Qualcomm, CoreAI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| MediaPipe-MaskTracker-EdgeTAM | Segmentación y tracking de vídeo on-device (RepViT-M1 + 2D Spatial Perceiver) | 256, 512, 1024 | Apache-2.0 | Bundles `.task` para MediaPipe (CPU/GPU/NPU/TPU/ANE) |
| facebook/EdgeTAM | Modelo base de segmentación y tracking de vídeo on-device | 1024 (checkpoint original) | Apache-2.0 | Pesos originales en Hugging Face y GitHub |
| SAM 2 (Meta) | Segmentación promptable de imagen y vídeo | Múltiples | Apache-2.0 (según versión) | Pesos y código en Meta; orientado a servidor/GPU |
| MobileSAM / variantes ligeras de SAM | Segmentación de imagen on-device | Variable | Apache-2.0 | Pesos y código en repositorios comunitarios |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión para segmentación y tracking; no genera texto ni procesa lenguaje, por lo que no sirve para tareas de NLP.
- No se han publicado benchmarks en la información disponible, por lo que no se puede verificar su precisión frente a SAM 2 u otras alternativas.
- Los bundles se exportan sin reentrenamiento desde el checkpoint de Meta; cualquier limitación del modelo base (sesgos del dataset de entrenamiento, degradación en escenas complejas, oclusiones prolongadas) se hereda.
- Las variantes NPU/TPU/ANE están compiladas AOT para SoCs concretos (Google Tensor G5 y G6, Qualcomm, CoreAI); no son portables a otros aceleradores sin recompilación.
- El parámetro `m` (m=2 o m=7) afecta al tamaño y a la capacidad de memoria temporal; elegir mal la variante puede degradar el seguimiento en secuencias largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de las dependencias de MediaPipe y del modelo base.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MediaPipe-MaskTracker-EdgeTAM
- Modelo base: https://huggingface.co/facebook/EdgeTAM
- Repositorio EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- Paper: https://arxiv.org/abs/2501.07256
- MediaPipe Solutions: https://developers.google.com/edge/mediapipe/solutions/
- MediaPipe Tasks: https://developers.google.com/edge/mediapipe/solutions/tasks
- MediaPipe GitHub: https://github.com/google-ai-edge/mediapipe
