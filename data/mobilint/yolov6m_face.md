# mobilint/YOLOv6m_face

## Resumen

YOLOv6m_face es un modelo de detección de rostros derivado de YOLOv6 (variante media, "m") y adaptado específicamente para la tarea de face detection por el proyecto yolo-face de akanametov, empaquetado y validado por mobilint dentro de su formato MXQv7 para su plataforma ARIES-RB. El repositorio de Hugging Face distribuye el artefacto compilado (carpeta `aries-rb/`) junto con metadatos de la release check 1.5.1, no los pesos originales en PyTorch.

El modelo resuelve la detección de rostros en imágenes, evaluado sobre el conjunto WIDER FACE (protocolo hard AP), donde alcanza un hard_ap de 0,85397 sobre 3226 muestras de validación, con una retención del 98,27 % respecto al modelo de referencia tras la compilación. Su relevancia radica en que es un artefacto listo para despliegue en hardware de mobilint (formato MXQv7, modos `single`, `multi`, `global4` y `global8`), con trazabilidad completa de la build (hash de toolchain, SHA-256 del binario y hashes de anotaciones).

El tamaño del repositorio es de 0,1 GB y el binario MXQ pesa 55 649 681 bytes. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv6m (detector de una etapa, familia YOLO), adaptado a deteccion de rostros por yolo-face |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); etiquetas del repo: onnx, mobilint |
| Tamano del binario | 55 649 681 bytes (SHA-256 `4d3b49a56e8ebcd344854179d0f82ed2a3c727bc0232e153184d14152c36d477`) |
| Pipeline | object-detection (face-detection) |
| Libreria | mobilint |
| Dataset de evaluacion | WIDER FACE, split val (3226 muestras), protocolo `widerface/widerface-hard-ap@1` |

## Arquitectura y entrenamiento

YOLOv6m_face se basa en YOLOv6 en su variante media, un detector de objetos de una etapa de la familia YOLO. El modelo original procede del repositorio yolo-face de akanametov, que adapta la arquitectura YOLOv6 a la detección de rostros. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron técnicas de ajuste fino específicas (por ejemplo, reentrenamiento sobre WIDER FACE o datasets adicionales de caras).

La información disponible se centra en el proceso de compilación y validación de mobilint: el artefacto se compila con la toolchain `2ce0bc8a4676` (release 1.5.1, run `20261205T091501Z-ba3df128`) al formato MXQv7, con esquema de inferencia `all` y soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). La retención de precisión tras la compilación es del 98,27 % en hard_ap, lo que indica una pérdida mínima de exactitud respecto al modelo de referencia. La evaluación se realizó sobre 3226 muestras del split de validación de WIDER FACE, con hashes de anotaciones y de lista de muestras documentados para reproducibilidad.

## Capacidades

- Detección de rostros en imágenes (bounding boxes), evaluada con el protocolo hard AP de WIDER FACE.
- Inferencia en cuatro modos de ejecución del runtime de mobilint: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o reparto de carga en el hardware ARIES-RB.
- Artefacto precompilado y verificado (SHA-256, hashes de datos de evaluación), listo para despliegue sin conversión adicional en la plataforma de mobilint.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general (más allá de la detección de caras), tool calling, agentes ni multilingüismo.

## Casos de uso

- Control de acceso y verificación de presencia: el modelo detecta rostros en flujo de vídeo para activar sistemas de acceso o contar personas; su formato MXQv7 y los modos `multi`/`global4`/`global8` permiten repartir la inferencia en el hardware ARIES-RB.
- Anonimización de imágenes y vídeo: localizar caras antes de aplicar desenfoque o pixelado en pipelines de publicación de contenido, con un hard_ap de 0,854 en el conjunto hard de WIDER FACE, adecuado para escenas con rostros pequeños u ocluidos.
- Analítica de aforo y retail: conteo de personas y detección de caras en cámaras de tienda para métricas de ocupación, usando el modo `multi` para procesar varios flujos.
- Preprocesado para reconocimiento facial: generar recortes alineados de caras como etapa previa a un modelo de verificación de identidad.
- Moderación de contenido en plataformas: detectar la presencia de rostros para aplicar políticas de privacidad o revisión manual en imágenes subidas por usuarios.
- Sistemas de videovigilancia en borde: despliegue en dispositivos con acelerador de mobilint, aprovechando el binario compacto (55,6 MB) y la compilación verificada para entornos de producción con requisitos de trazabilidad.
- Investigación en detección de caras: uso como baseline reproducible, con hashes de evaluación y protocolo documentados, para comparar variantes de compilación o modos de ejecución.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / protocolo |
|---|---|---|
| hard_ap | 0,85397 | WIDER FACE val, 3226 muestras, `widerface/widerface-hard-ap@1` |
| Retencion de hard_ap tras compilacion | 98,27 % | Respecto al modelo de referencia |
| Release check | 1.5.1, run `20261205T091501Z-ba3df128` | Toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de easy_ap, medium_ap ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto es un binario MXQv7 de 55,6 MB pensado para el runtime de mobilint sobre hardware ARIES-RB, no para GPU convencional.
- GPU recomendadas: no disponible. El despliegue previsto es en la plataforma ARIES-RB de mobilint; no se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin conversión.
- Opciones de despliegue: runtime de mobilint (librería `mobilint`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv6m_face (mobilint) | no disponible | no aplica | hard_ap 0,85397 en WIDER FACE val | GPL-3.0 | Hugging Face (formato MXQv7) |
| YOLOv6m (original, yolo-face) | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub akanametov/yolo-face |
| Otros detectores de caras (RetinaFace, SCRFD, etc.) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso en productos propietarios o servicios comerciales cerrados requiere revisión legal y, en su caso, liberar el código derivado.
- El artefacto distribuido es un binario MXQv7 para el runtime de mobilint; no se ofrecen pesos en PyTorch, ONNX ni safetensors en este repositorio, lo que limita su uso fuera de la plataforma ARIES-RB.
- Solo se reporta hard_ap; no hay métricas de easy o medium, ni evaluación de falsos positivos en escenas sin caras.
- No se documentan sesgos demográficos, de iluminación, de pose ni de oclusión más allá de lo que implica el conjunto hard de WIDER FACE.
- Riesgo de alucinación no aplica (modelo de detección), pero sí riesgo de falsos positivos y falsos negativos en rostros pequeños, borrosos o parcialmente ocluidos.
- No se especifican requisitos de resolución de entrada, normalización ni umbrales de confianza; deben consultarse en el repositorio de yolo-face o en la documentación de mobilint.
- La fecha de creación del repositorio (2026-12-16) y el run de release check (2026-12-05) son posteriores a la fecha habitual de consulta; verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv6m_face
- Repositorio de referencia yolo-face: https://github.com/akanametov/yolo-face
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv6m_face
