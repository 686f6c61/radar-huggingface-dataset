# leeyunjai/edge-lab

## Resumen

`leeyunjai/edge-lab` es un repositorio de modelos de inferencia local orientado a la educación, mantenido por el usuario leeyunjai y vinculado al proyecto de código abierto [edge-lab](https://github.com/themakerrobot/edge-lab). No se trata de un modelo único, sino de una colección de artefactos preconvertidos a OpenVINO IR y ONNX que el proyecto utiliza para impartir prácticas de IA sin conexión a internet. El repositorio agrupa detectores de rostro, segmentación de fondo, estimación de profundidad, un VLM (Gemma 3 4B en INT4), embeddings multilingües, un modelo de reconocimiento de voz y un sintetizador de voz, entre otros componentes.

La relevancia de este repositorio es logística más que algorítmica: centraliza los pesos que un pipeline educativo descarga mediante `tools/fetch_models.py` y empaqueta en distribuciones (`release/`) listas para ejecutar. El tamaño del repositorio (23,4 GB) refleja la suma de todos esos artefactos, no el de un modelo individual. La licencia es heterogénea: cada carpeta declara su propia licencia (Apache-2.0, MIT, Gemma Terms of Use, FunASR Model License 1.1 y OpenRAIL-M), de ahí la etiqueta `per-folder` y el enlace a un fichero `NOTICE` en el repositorio de GitHub.

No hay información publicada sobre arquitectura propia, número de parámetros del conjunto ni longitud de contexto. Los datos disponibles describen los componentes individuales, no un modelo entrenado por el autor. Cualquier evaluación de capacidades debe hacerse componente a componente, consultando las fichas originales de cada modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: CNN (MobileNetV2, MobileNetV3-Small, U2Net, SR-1032), transformer multimodal (Gemma 3 4B), encoder de frases (multilingual-e5-small), ASR (SenseVoiceSmall), TTS (Supertonic 3), VAD (Silero) |
| Parametros totales | No disponible (agregado de varios modelos; Gemma 3 4B aporta ~4B, el resto son modelos pequeños) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible a nivel de repositorio; depende del componente (Gemma 3 4B tiene su propia ventana, no especificada aquí) |
| Tipos de cuantizacion | INT4 (Gemma 3 4B), INT8 (multilingual-e5-small, SenseVoiceSmall, Supertonic 3), FP32/FP16 en los artefactos OpenVINO IR y ONNX restantes |
| Idiomas soportados | No disponible a nivel de repositorio; multilingual-e5-small es multilingüe, SenseVoiceSmall cubre varios idiomas asiáticos y europeos según su ficha original |
| Licencia | Por carpeta (`per-folder`): Apache-2.0, MIT, Gemma Terms of Use, FunASR Model License 1.1, OpenRAIL-M |
| Formato de pesos | OpenVINO IR, ONNX (y artefactos auxiliares de MediaPipe) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos de terceros ya entrenados y, en algunos casos, convertidos y cuantizados por el autor. La estructura por carpetas refleja la función de cada artefacto: `face/` contiene detectores y clasificadores de Open Model Zoo (detección facial, edad/género, expresión, orientación de cabeza, reidentificación `reidentification-0095`); `mask/` combina un embedder MediaPipe MobileNetV3-Small con un clasificador propio para detección de mascarilla; `mediapipe/` aporta face mesh y landmarks de mano/postura; `gan/` incluye U2Net para eliminación de fondo, SR-1032 para superresolución y Depth Anything V2 Small para profundidad; `vlm/` empaqueta Gemma 3 4B en INT4; `embed/` contiene multilingual-e5-small en INT8; `backbone/` expone MobileNetV2 como extractor de características para cuadernos didácticos; `code/` integra easyocr; `stt-sv/` combina SenseVoiceSmall INT8 con Silero VAD bajo sherpa-onnx; y `tts-int8/` y `tts/` contienen Supertonic 3 en INT8 y en su versión original.

No se documentan en la información disponible detalles sobre datasets de entrenamiento, número de tokens, procesos de RLHF/DPO ni innovaciones técnicas propias. Las conversiones a OpenVINO IR y ONNX y las cuantizaciones INT4/INT8 son el principal valor técnico añadido por el autor, junto con la integración en un pipeline de instalación (`setup_deploy.ps1`) y empaquetado (`release/`).

## Capacidades

- Detección y análisis facial: rostro, edad y género, expresión, orientación de cabeza y reidentificación (carpeta `face/`).
- Detección de mascarilla quirúrgica mediante embedder MobileNetV3-Small más clasificador (`mask/`).
- Face mesh con estimación de distancia y orientación, landmarks de mano y postura (`mediapipe/`).
- Eliminación de fondo con U2Net, superresolución con SR-1032 y estimación de profundidad con Depth Anything V2 Small (`gan/`).
- Respuesta visual a preguntas (VQA) con Gemma 3 4B en INT4 (`vlm/`).
- Embeddings de frases multilingües con multilingual-e5-small INT8 para búsqueda y recuperación aumentada (`embed/`).
- Extracción de características genéricas con MobileNetV2 (`backbone/`).
- Reconocimiento óptico de caracteres con easyocr (`code/`).
- Reconocimiento de voz con SenseVoiceSmall INT8 y detección de actividad de voz con Silero VAD sobre sherpa-onnx (`stt-sv/`).
- Síntesis de voz con Supertonic 3 INT8 (`tts-int8/`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Aula de IA sin conexión: el docente instala el paquete con `setup_deploy.ps1`, que descarga todos los artefactos salvo `tts/` y `release/`, y los alumnos ejecutan prácticas de visión, voz y VQA en local sin depender de la nube.
- Distribución offline para entornos restringidos: `release/latest.json` y los zips de `release/` permiten desplegar el conjunto completo en equipos sin acceso a internet, útil en laboratorios escolares o instalaciones aisladas.
- Demostración de VQA con Gemma 3 4B INT4: el componente `vlm/` permite construir una práctica de pregunta-respuesta sobre imágenes con un modelo de 4B parámetros cuantizado a INT4, viable en hardware de gama media.
- Búsqueda semántica local: `embed/` con multilingual-e5-small INT8 sirve para indexar apuntes o documentación y responder consultas por similitud sin salir del equipo.
- Transcripción y subtitulado de clases: la combinación de SenseVoiceSmall INT8 con Silero VAD en `stt-sv/` permite segmentar voz y transcribir grabaciones localmente.
- Lectura de documentos escaneados: `code/` con easyocr extrae texto de imágenes y PDFs rasterizados en un flujo educativo de digitalización.
- Procesado de imagen para prácticas de visión: `gan/` (U2Net, SR-1032, Depth Anything V2 Small) cubre ejercicios de segmentación, superresolución y profundidad monocular.
- Análisis de presencia y expresión en el aula: `face/` y `mediapipe/` permiten experimentar con detección facial, landmarks y reidentificación en un contexto controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible a nivel agregado. Como referencia, Gemma 3 4B en INT4 requiere aproximadamente 2,5–3 GB de VRAM solo para pesos; el resto de componentes son modelos pequeños (MobileNet, U2Net, SenseVoiceSmall INT8, Supertonic 3 INT8) que caben en pocos cientos de MB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer con 6–8 GB (RTX 3060, RTX 4060) debería alojar el componente VLM en INT4; el resto de artefactos puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores para el bloque VLM; los modelos pequeños funcionan en CPU.
- Opciones de despliegue: OpenVINO Runtime (formato nativo de los artefactos IR), ONNX Runtime, sherpa-onnx para ASR y VAD, y el propio pipeline del proyecto edge-lab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. `edge-lab` no es un modelo único sino un repositorio agregador de artefactos de terceros, por lo que una comparativa directa exigiría comparar cada componente con su alternativa correspondiente (por ejemplo, Gemma 3 4B frente a Qwen2.5-VL 3B, o SenseVoiceSmall frente a Whisper Small), datos que no se proporcionan en la información disponible.

## Limitaciones y advertencias

- Licencia heterogénea: cada carpeta tiene su propia licencia; es obligatorio revisar el fichero `NOTICE` del repositorio de GitHub antes de cualquier uso, especialmente para uso comercial.
- El componente `vlm/` (Gemma 3 4B) se rige por los Gemma Terms of Use, con restricciones de uso distintas a Apache-2.0.
- `tts-int8/` y `tts/` están bajo OpenRAIL-M, que impone restricciones de uso; además, `tts-int8/` incluye un `MODIFICATIONS.md` que documenta cambios respecto al original.
- `stt-sv/` incluye SenseVoiceSmall bajo FunASR Model License 1.1, con condiciones propias distintas a las del VAD de Silero (MIT).
- El repositorio no publica métricas de sesgo, alucinación ni evaluación de calidad para ninguno de sus componentes.
- No se documentan idiomas soportados ni cobertura lingüística a nivel agregado; debe consultarse cada modelo original.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El tamaño total de 23,4 GB implica un coste de descarga y almacenamiento considerable para un uso educativo.
- Al ser artefactos convertidos y cuantizados por un tercero, pueden existir degradaciones de precisión respecto a los pesos originales no documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leeyunjai/edge-lab
- Proyecto edge-lab en GitHub: https://github.com/themakerrobot/edge-lab
- Fichero de licencias (NOTICE): https://github.com/themakerrobot/edge-lab/blob/main/NOTICE
- Repositorio complementario easydetect: https://huggingface.co/leeyunjai/easydetect
