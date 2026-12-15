# leeyunjai/vapi-od

## Resumen

`leeyunjai/vapi-od` no es un modelo único, sino un repositorio agregado de 23,4 GB que empaqueta los pesos convertidos a OpenVINO IR y ONNX de todos los modelos que utiliza el proyecto educativo `edge-lab` del autor `leeyunjai`. Su propósito es servir como espejo de descarga para un kit de prácticas de IA que se ejecuta íntegramente en local, sin conexión a internet, sobre equipos de usuario final (principalmente Windows, a juzgar por el script de instalación `setup_deploy.ps1` mencionado en la model card).

El repositorio agrupa modelos muy heterogéneos organizados por carpetas: detección y análisis facial, segmentación de máscaras, visión con MediaPipe, mejora de imagen (U2Net, superresolución, estimación de profundidad), un VLM (Gemma 3 4B en INT4), embeddings de frases (multilingual-e5-small en INT8), OCR (EasyOCR), reconocimiento de voz (SenseVoiceSmall INT8 con VAD de Silero) y síntesis de voz (Supertonic 3 en INT8 y en formato original). Cada carpeta tiene su propia licencia, por lo que la licencia global se declara como "per-folder" con un enlace a un fichero NOTICE en GitHub.

Es relevante porque muestra un patrón de distribución reproducible para despliegues edge/offline: todo el pipeline (visión, voz, texto, embeddings) se entrega como artefactos preconvertidos listos para inferencia local, gestionados mediante un script de descarga selectiva que excluye los directorios de archivo y de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregado; contiene modelos CNN (MobileNetV2/V3, U2Net, SR-1032, Depth Anything V2 Small), VLM (Gemma 3 4B), embeddings (multilingual-e5-small), ASR (SenseVoiceSmall), TTS (Supertonic 3) y OCR (EasyOCR) |
| Parametros totales | No disponible como cifra única; el componente más grande es Gemma 3 4B (≈4 000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del componente; Gemma 3 4B tiene contexto largo, pero el valor exacto no se indica en la información proporcionada) |
| Tipos de cuantizacion | INT4 (Gemma 3 4B), INT8 (multilingual-e5-small, SenseVoiceSmall, Supertonic 3), modelos sin cuantizar en otras carpetas |
| Idiomas soportados | No disponible de forma explícita; los componentes incluyen modelos multilingües (multilingual-e5-small, SenseVoiceSmall) |
| Licencia | Per-folder: Apache-2.0, Gemma Terms of Use, MIT, FunASR Model License 1.1, OpenRAIL-M, según carpeta |
| Formato de pesos | OpenVINO IR y ONNX (mayoritariamente convertidos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: redistribuye artefactos ya entrenados por terceros y convertidos a formatos de inferencia local (OpenVINO IR y ONNX). La model card detalla la composición por carpetas: `face/` (detección facial, edad/género, expresión, orientación de cabeza, reidentificación facial, procedente de Open Model Zoo), `mask/` (clasificador de mascarilla con embedder MediaPipe MobileNetV3-Small), `mediapipe/` (face mesh, gestos de mano, puntos de postura), `gan/` (U2Net para eliminación de fondo, SR-1032 para superresolución, Depth Anything V2 Small para profundidad), `vlm/` (Gemma 3 4B en INT4), `embed/` (multilingual-e5-small en INT8), `backbone/` (MobileNetV2), `code/` (EasyOCR), `stt-sv/` (SenseVoiceSmall INT8 con sherpa-onnx y VAD de Silero), `tts-int8/` y `tts/` (Supertonic 3, este último solo como archivo de respaldo).

La innovación técnica relevante no está en los modelos en sí, sino en el mecanismo de distribución: el script `tools/fetch_models.py` descarga selectivamente las carpetas necesarias para la instalación, excluyendo `tts/` y `release/`. Este último contiene zips de distribución y un `latest.json` que no se descarga durante la instalación. Los modelos de detección de objetos, postura y regiones se distribuyen por separado en el repositorio `leeyunjai/easydetect` (Apache-2.0).

## Capacidades

- Detección y análisis facial: detección de rostro, estimación de edad y género, reconocimiento de expresiones, orientación de cabeza y reidentificación facial.
- Clasificación de mascarillas mediante embedder MobileNetV3-Small y clasificador.
- Visión con MediaPipe: face mesh con distancia y orientación, reconocimiento de gestos de mano, puntos de postura.
- Procesamiento de imagen: eliminación de fondo (U2Net), superresolución (SR-1032) y estimación de profundidad (Depth Anything V2 Small).
- Comprensión visual y respuesta a preguntas sobre imágenes mediante Gemma 3 4B en INT4.
- Búsqueda semántica sobre documentos mediante embeddings de frases con multilingual-e5-small en INT8.
- Reconocimiento de caracteres (OCR) con EasyOCR.
- Reconocimiento de voz con SenseVoiceSmall INT8 sobre sherpa-onnx, con detección de actividad de voz (Silero VAD).
- Síntesis de voz con Supertonic 3 en INT8.
- Extracción de características con MobileNetV2 como backbone para cuadernos de prácticas.
- Ejecución completamente offline en local, sin dependencia de servicios en la nube.

## Casos de uso

- Prácticas educativas de IA en local: el repositorio está diseñado para que estudiantes ejecuten pipelines completos de visión, voz y texto sin conexión a internet, usando los artefactos preconvertidos y el script `setup_deploy.ps1`.
- Aplicaciones de control de acceso o análisis de presencia: la carpeta `face/` permite detección de rostro, orientación de cabeza y reidentificación, adecuada para prototipos de verificación de identidad en entornos controlados.
- Asistente visual offline: combinando Gemma 3 4B en INT4 con los modelos de visión, se puede construir un asistente que responda preguntas sobre imágenes en un equipo sin GPU dedicada.
- Búsqueda semántica documental: multilingual-e5-small en INT8 permite indexar y recuperar documentos por significado en múltiples idiomas, con una huella de memoria reducida.
- Transcripción y dictado por voz: SenseVoiceSmall INT8 junto con Silero VAD permite transcribir audio en tiempo real o por lotes en local, con detección automática de segmentos de habla.
- Generación de voz para accesibilidad: Supertonic 3 en INT8 permite sintetizar locuciones a partir de texto para interfaces o contenidos educativos.
- Eliminación de fondo y mejora de imágenes: U2Net y SR-1032 permiten procesar fotografías para fondos transparentes o reescalado de calidad en aplicaciones de escritorio.
- Digitalización de documentos: EasyOCR permite extraer texto de imágenes escaneadas en un flujo local sin envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del componente. Gemma 3 4B en INT4 requiere aproximadamente 2,5-3 GB de VRAM; los modelos CNN (MobileNet, U2Net, Depth Anything V2 Small) suelen caber en menos de 1 GB; SenseVoiceSmall INT8 y Supertonic 3 INT8 son del orden de cientos de MB.
- GPU recomendadas: no disponible. El proyecto está orientado a ejecución local en CPU mediante OpenVINO y ONNX Runtime; puede acelerarse con GPU Intel (OpenVINO) o GPUs compatibles con ONNX Runtime.
- Cabe en GPU de consumo: sí, los componentes individuales caben en GPUs de consumo; Gemma 3 4B INT4 es el componente más exigente.
- Opciones de despliegue: OpenVINO Runtime y ONNX Runtime como formatos nativos del repositorio; sherpa-onnx para los modelos de voz; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | `leeyunjai/vapi-od` | `leeyunjai/easydetect` | Repositorio de modelos individuales (p. ej. Gemma 3 4B) |
|---|---|---|---|
| Tipo | Repositorio agregado de múltiples modelos | Repositorio de detección, postura y regiones | Modelo único |
| Tamaño | 23,4 GB | No disponible | Depende del modelo |
| Formatos | OpenVINO IR y ONNX | No disponible | Safetensors, GGUF, etc. |
| Licencia | Per-folder (Apache-2.0, Gemma, MIT, FunASR, OpenRAIL-M) | Apache-2.0 | Variable |
| Uso previsto | Kit educativo offline | Detección de objetos, postura y regiones | Inferencia general |

No disponible comparación detallada con alternativas equivalentes, ya que el repositorio es un agregado de propósito educativo sin métricas publicadas.

## Limitaciones y advertencias

- No es un modelo único: cualquier evaluación de rendimiento debe hacerse por componente, no sobre el repositorio global.
- Licencias heterogéneas: cada carpeta tiene su propia licencia; el uso comercial debe verificarse por separado, especialmente en `vlm/` (Gemma Terms of Use), `stt-sv/` (FunASR Model License 1.1) y `tts-int8/` (OpenRAIL-M con restricciones de uso).
- Riesgo de alucinación: aplica al componente Gemma 3 4B como VLM; los modelos CNN de visión y los de voz no generan texto libre.
- Limitaciones de idioma: no se especifican idiomas soportados de forma global; multilingual-e5-small y SenseVoiceSmall son multilingües, pero otros componentes pueden estar orientados al inglés o al coreano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dependencia de scripts del proyecto: la instalación y el despliegue dependen de `setup_deploy.ps1` y `tools/fetch_models.py` del repositorio `edge-lab`, lo que introduce acoplamiento con el proyecto.
- Tamaño del repositorio: 23,4 GB dificulta su descarga completa; se recomienda el script de descarga selectiva.
- Fecha de creación futura (2026-07-23) en los metadatos: conviene verificar la autenticidad y vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/vapi-od
- Repositorio del proyecto: https://github.com/themakerrobot/edge-lab
- Fichero de licencias: https://github.com/themakerrobot/edge-lab/blob/main/NOTICE
- Repositorio complementario de detección: https://huggingface.co/leeyunjai/easydetect
