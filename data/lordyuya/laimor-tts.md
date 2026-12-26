# LordYuya/laimor-tts

## Resumen

Laimor TTS es un paquete de síntesis de voz en inglés con tres voces, publicado por Luminux XD y construido sobre el modelo Chotu-TTS v0.3 (`KingNish/Chotu-TTS-v0.3`, licencia Apache-2.0). El repositorio no entrena un modelo nuevo: redistribuye los pesos ONNX de Chotu-TTS junto con una capa de aplicación propia (servidor FastAPI, interfaz web, CLI, Docker) y tres embeddings de hablante masculinos de 224 dimensiones.

El paquete incluye tres variantes de pesos ONNX Runtime (`int8_mm`, `int8_all` y `fp32`) de entre 1,0 y 3,5 MB, lo que lo hace ejecutable en CPU con un tiempo de carga de 0,17 a 0,32 segundos y un factor de tiempo real (RTF) entre 0,012 y 0,167 según variante. Es relevante para desarrolladores que necesiten un TTS ligero, desplegable en un contenedor pequeño y con API compatible con OpenAI (`/v1/audio/speech`), sin dependencia de GPU.

La exposición de voces está limitada a tres identificadores fijos (`laimorus`, `axiom` y `orion`); no hay clonación de voz zero-shot ni aceptación de audio de referencia arbitrario, porque Chotu-TTS v0.3 trabaja con vectores de hablante fijos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS subyacente Chotu-TTS v0.3, exportado a ONNX Runtime) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (entrada de texto por frase; streaming por chunks) |
| Tipos de cuantización | `int8_mm` (por defecto, ~1,2 MB), `int8_all` (~1,0 MB), `fp32` (~3,5 MB) |
| Idiomas soportados | Inglés (en); acentos US English y UK English |
| Licencia | Apache-2.0 en los pesos (metadatos del repo); capa de aplicación Luminux XD bajo MIT |
| Formato de pesos | ONNX Runtime; embeddings de hablante en float32 binario (224 dimensiones); vocabulario en `vocab.json` |
| Frecuencia de muestreo de salida | 24 kHz mono, PCM 16 bits con signo |
| Voces disponibles | 3 (`laimorus` / `am_michael`, `axiom` / `am_adam`, `orion` / `bm_lewis`) |
| Runtime de referencia | `chotu-tts[onnx]==0.3.2` con `onnxruntime`, Python >= 3.10 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de Chotu-TTS v0.3 ni su proceso de entrenamiento: no se especifican número de capas, tipo de decoder, tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF o DPO. Lo que sí se detalla es el empaquetado de inferencia: los pesos se distribuyen como grafos ONNX Runtime en tres variantes de precisión, con un vocabulario (`assets/model/vocab.json`) y tres embeddings de hablante de 224 valores float32 en `assets/voices/*.bin`.

La innovación del paquete es de capa de aplicación, no de modelado. La síntesis se expone mediante FastAPI con los endpoints `/api/voices`, `/api/synthesize`, `/api/stream`, `/health` y `/v1/audio/speech` (compatible con la API de audio de OpenAI). El endpoint `/api/stream` emite Server-Sent Events con chunks PCM de 16 bits con signo, little-endian y mono a 24 kHz, codificados en base64; las pruebas verifican que la salida en streaming coincide exactamente con la de lote (`max_diff = 0.000000`) en las tres variantes. También se incluye una UI web con selección de voz, reproducción de previsualizaciones y reproducción por Web Audio sobre el flujo SSE.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida WAV o PCM crudo (`audio/L16; rate=24000; channels=1`, big-endian en `/v1/audio/speech`).
- Tres perfiles de voz masculinos fijos: dos con acento estadounidense (`laimorus`, `axiom`) y uno con acento británico (`orion`).
- Streaming de audio por chunks mediante SSE en `/api/stream`, con equivalencia exacta respecto a la síntesis por lotes.
- API compatible con OpenAI en `/v1/audio/speech` (`model`, `input`, `voice`, `response_format`).
- Autenticación opcional por bearer token (`LAIMOR_API_KEY`).
- Ejecución en CPU sin GPU, con carga de modelo inferior a 0,35 segundos.
- Interfaz web integrada, CLI (`cli.py`) y tests automatizados (`pytest -v`, 6 tests).
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni clonación de voz.

## Casos de uso

- Locución de avisos y notificaciones en aplicaciones: el modelo sintetiza frases cortas en CPU con RTF de 0,012 a 0,015 en `int8_all` y `fp32`, lo que permite generar mensajes bajo demanda en un servicio sin GPU.
- Narración de contenido en streaming: el endpoint `/api/stream` entrega chunks PCM a 24 kHz conforme se generan, adecuado para leer respuestas de un asistente en el navegador con Web Audio y baja latencia percibida.
- Sustitución directa de la API de audio de OpenAI: el endpoint `/v1/audio/speech` acepta el mismo contrato (`model`, `input`, `voice`, `response_format`), por lo que clientes existentes pueden apuntar a este servicio cambiando la URL base.
- Prototipado de asistentes conversacionales: los tres perfiles de voz y la UI web permiten evaluar tono y acento (US frente a UK) antes de integrar el servicio en un producto.
- Despliegue en entornos con recursos muy limitados: los grafos ONNX ocupan entre 1,0 y 3,5 MB, caben en imágenes Docker pequeñas y el `Dockerfile` incluido escucha en el puerto 7860 como usuario no root, listo para Hugging Face Spaces o Render.
- Generación por lotes de previsualizaciones y clips: la CLI (`python cli.py "texto" --voice orion --out speech.wav`) permite producir WAV desde scripts sin levantar el servidor, útil en pipelines de contenido o pruebas de regresión.
- Servicio interno con control de acceso: activando `LAIMOR_API_KEY`, el servicio exige `Authorization: Bearer` en las peticiones, lo que facilita exponerlo tras un gateway en una red corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de síntesis (MOS, WER, MCD) en la información disponible. Los únicos datos medidos son pruebas de humo en CPU con `chotu-tts[onnx]==0.3.2`:

| Variante | Tiempo de carga | RTF (menor es más rápido) | Stream frente a lote |
|---|---|---|---|
| `int8_mm` (por defecto) | ~0,32 s | 0,012 – 0,167 | Exacto (`max_diff = 0.000000`) |
| `int8_all` | ~0,22 s | 0,012 – 0,015 | Exacto (`max_diff = 0.000000`) |
| `fp32` | ~0,17 s | 0,012 – 0,014 | Exacto (`max_diff = 0.000000`) |

Las tres variantes y las tres voces se verificaron de extremo a extremo; los 6 tests automatizados pasan, cubriendo registro de voces, tamaños de embedding, síntesis real con las tres voces, equivalencia stream-lote, endpoints de FastAPI, errores de validación 422 y autenticación bearer opcional.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está verificada en CPU con ONNX Runtime.
- Huella de disco de los pesos: ~1,0 MB (`int8_all`), ~1,2 MB (`int8_mm`) y ~3,5 MB (`fp32`), más vocabulario y embeddings de hablante.
- GPU: no se requieren ni se documenta soporte GPU; cualquier CPU capaz de ejecutar Python 3.10 y ONNX Runtime es suficiente.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU y contenedores de pocos cientos de MB.
- Despliegue: servidor FastAPI con Uvicorn (`uvicorn app:app --host 127.0.0.1 --port 7860`), Docker (`Dockerfile` no root en el puerto 7860), Hugging Face Spaces (Docker) y Render (`render.yaml` con health check `/health`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: RTF de 0,012 a 0,015 en `int8_all` y `fp32` (unos 67 a 83 segundos de audio por segundo de cómputo en el mejor caso) y de hasta 0,167 en `int8_mm`; el tiempo de carga del grafo es de 0,17 a 0,32 segundos. No se aportan cifras de concurrencia ni de throughput con múltiples peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Contexto / entrada | Licencia | Despliegue en CPU |
|---|---|---|---|---|---|
| Laimor TTS (este) | TTS inglés, 3 voces fijas | 1,0 – 3,5 MB (ONNX) | Texto por frase; streaming SSE | Apache-2.0 (pesos) / MIT (capa app) | Sí, verificado; RTF 0,012 – 0,167 |
| Chotu-TTS v0.3 (`KingNish/Chotu-TTS-v0.3`) | Modelo base TTS | No disponible | Vectores de hablante de 224 dimensiones | Apache-2.0 | Sí (es el motor de Laimor TTS) |
| Piper TTS | TTS ligero en ONNX | No disponible | Voces fijas por modelo | No disponible | Sí |
| Coqui XTTS v2 | TTS multilingüe con clonación | No disponible | Audio de referencia para clonación | No disponible (uso comercial restringido) | Parcial |

La comparación cuantitativa de calidad (MOS o WER) no está disponible en la información proporcionada. La diferencia principal de Laimor TTS frente a su modelo base es el empaquetado: API compatible con OpenAI, streaming SSE, UI web, CLI, Docker y pruebas automatizadas, con un conjunto cerrado de tres voces.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte de otros idiomas, y las tres voces son masculinas y de acento US o UK.
- Sin clonación de voz: Chotu-TTS v0.3 usa vectores de hablante fijos de 224 dimensiones y no acepta audio de referencia arbitrario ni realiza clonación zero-shot. La referencia de estilo a un personaje de anime se usó únicamente como guía estética y no se reproduce ni se redistribuye el MP3 original.
- Voces cerradas: la API y la UI solo exponen `laimorus`, `axiom` y `orion`; no se documenta cómo añadir embeddings de hablante adicionales.
- Riesgo de alucinación y artefactos de pronunciación: no hay datos publicados sobre precisión en nombres propios, siglas, números ni texto fuera de inglés; conviene validar la salida antes de usarla en producción.
- Sin métricas de calidad publicadas: no hay MOS, WER ni comparativas objetivas frente a otros TTS, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- Variabilidad de rendimiento: `int8_mm` muestra un RTF de hasta 0,167, diez veces peor que `int8_all` y `fp32` en el mejor caso; si la latencia es crítica, conviene evaluar las variantes `int8_all` o `fp32`.
- Licencias mixtas: los pesos de Chotu-TTS v0.3 son Apache-2.0 (por eso el repo declara `apache-2.0`), mientras que la capa de aplicación de Luminux XD es MIT. Hay que conservar `NOTICE` y `THIRD_PARTY_LICENSE_APACHE-2.0.txt` al redistribuir.
- Seguridad: la autenticación por bearer token es opcional y está desactivada si no se define `LAIMOR_API_KEY`; no se documentan límites de tasa, CORS ni validación de tamaño de entrada más allá de los errores 422.
- Repositorio recién creado (26 de diciembre de 2026): sin historial de mantenimiento ni soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LordYuya/laimor-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/LordYuya/laimor-tts-demo
- Modelo base en Hugging Face: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Repositorio del paquete de inferencia Chotu-TTS: https://github.com/KingNish24/chotu-tts
