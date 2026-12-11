# FluidInference/fluidaudio-web

## Resumen

FluidAudio Web es un repositorio de pesos de modelos de voz empaquetados para inferencia íntegramente en el navegador mediante WebGPU y WebAssembly, desarrollado por FluidInference. No se trata de un único modelo, sino de una colección de nueve motores de audio agrupados por carpeta: detección de actividad de voz (Silero VAD v5), reconocimiento de habla (Parakeet TDT 0.6B v3, Nemotron 3.5 streaming ASR 0.6B, Parakeet EOU 120M, la cadena de transcripción de usuario de NVIDIA VoiceChat-11B y Whisper base), diarización de hablantes (Sortformer streaming 4spk v2.1) y síntesis de voz (Kokoro TTS 82M en inglés y en chino).

La propuesta diferencial es el formato: no hay ONNX ni onnxruntime. Cada motor es un forward pass escrito a mano en WebGPU, WASM o JavaScript que carga directamente los tensores desde ficheros `.bin` y, cuando corresponde, los desquantiza dentro del shader. Los pesos se extraen de los modelos originales y se verifican por paridad contra ellos antes de publicarse, lo que convierte al repositorio en una alternativa ligera para pipelines de audio en cliente sin dependencias de runtime nativo.

El repositorio ocupa 8,2 GB y tiene un uso muy bajo en Hugging Face (8 descargas, 0 likes), con licencia MIT. Su relevancia actual está en el despliegue de ASR, VAD, diarización y TTS sin servidor: privacidad por diseño, latencia de red nula y coste de infraestructura cero, a cambio de depender de las capacidades WebGPU del navegador del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección de motores: Silero VAD v5, Parakeet TDT 0.6B v3, Nemotron 3.5 streaming ASR 0.6B, Parakeet EOU 120M (FastConformer + RNNT causal), VoiceChat-11B user-transcription (609M FastConformer + RNNT), Whisper base, Sortformer streaming 4spk v2.1, Kokoro TTS 82M (inglés y chino) |
| Parámetros totales | Variable por motor: 82M (Kokoro), 120M (Parakeet EOU), 609M (VoiceChat STT), 0,6B (Parakeet TDT, Nemotron ASR); VAD y Sortformer no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (encoders de Parakeet, Nemotron y Sortformer), fp16 (encoders de Parakeet EOU y VoiceChat STT), fp32 (VAD, Whisper, Kokoro, decoders y cabeceras); desquantización en shader con escalas y paletas por tensor |
| Idiomas soportados | Nemotron 3.5 streaming ASR: 40 idiomas; Kokoro TTS: inglés y chino; resto de motores: no disponible |
| Licencia | MIT |
| Formato de pesos | `.bin` (tensores little-endian concatenados) + `manifest.json` con `name -> { dims, offset, len }` en elementos, no en bytes |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos ya entrenados por terceros (Silero, NVIDIA NeMo, OpenAI Whisper, Kokoro) en un formato de tensores planos optimizado para carga en navegador. La capa de innovación es de ingeniería de despliegue, no de modelado. Cada carpeta contiene un motor independiente con su propio forward pass: los encoders convolucionales de FastConformer y los bloques transformer se ejecutan en WebGPU o WASM según disponibilidad, y los decoders autorregresivos (RNNT, TDT, TTS) se implementan en JavaScript o WASM.

El esquema de cuantización es mixto y deliberado: los encoders, que concentran el coste computacional y de memoria, van en int8 o fp16, mientras que decoders y cabeceras se mantienen en fp32 para preservar precisión en la decodificación. La desquantización se realiza dentro del shader, de modo que los pesos permanecen comprimidos en memoria de GPU y se expanden por bloques durante el cálculo. Los pesos se extraen de los modelos de origen con scripts del repositorio `fluidaudio-web` (`scripts/`) y se validan por paridad numérica contra los originales antes de publicarse. No se documentan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni las fases de alineación (RLHF/DPO) de los modelos de origen.

## Capacidades

- Detección de actividad de voz en tiempo real con Silero VAD v5 a 16 kHz, pensada como etapa previa de segmentación.
- Reconocimiento de habla por lotes con Parakeet TDT 0.6B v3 y Whisper base.
- Reconocimiento de habla en streaming con Nemotron 3.5 streaming ASR 0.6B, con cobertura de 40 idiomas.
- Detección de fin de turno con Parakeet EOU 120M, orientada a agentes conversacionales que necesitan saber cuándo el usuario ha terminado de hablar.
- Transcripción de la voz del usuario en conversaciones de voz completas mediante la cadena VoiceChat-11B (609M FastConformer causal + RNNT).
- Diarización de hablantes en streaming para hasta 4 hablantes con Sortformer 4spk v2.1.
- Síntesis de voz con Kokoro TTS 82M en inglés y en chino.
- Inferencia en cliente sin servidor: WebGPU cuando está disponible, con caída a WebAssembly y JavaScript.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso: son modelos de audio, no LLM de propósito general.

## Casos de uso

- Subtitulado en vivo dentro del navegador: encadenar Silero VAD, Nemotron streaming ASR y un renderizador de subtítulos permite transcribir audio de una videollamada o de un vídeo sin enviar muestras a ningún servidor, lo que simplifica el cumplimiento de RGPD.
- Dictado por voz en aplicaciones web: Parakeet TDT 0.6B v3 con encoder int8 ofrece transcripción de alta calidad en una sola pasada, adecuada para editores de texto, CRM o formularios clínicos donde el audio no debe salir del dispositivo.
- Agentes de voz conversacionales: la combinación de VAD, Parakeet EOU 120M para detección de fin de turno y Kokoro TTS 82M permite construir un bucle de voz completo en el cliente, con latencia de red eliminada en las tres etapas.
- Actas de reuniones con separación de hablantes: Sortformer 4spk v2.1 etiqueta hasta cuatro participantes en streaming y la transcripción se alinea con cada etiqueta, útil para herramientas de notas que procesan la reunión localmente.
- Accesibilidad y lectura de contenido: Kokoro TTS 82M en inglés y chino permite leer en voz alta artículos, correos o interfaces sin depender de APIs de terceros, con coste marginal nulo por usuario.
- Transcripción de conversaciones de voz para analítica: la cadena VoiceChat-11B user-transcription está diseñada específicamente para aislar y transcribir la voz del usuario en grabaciones de asistentes de voz, lo que facilita la evaluación de calidad de agentes desplegados.
- Procesamiento por lotes en el edge: un servicio web que recibe ficheros de audio y los procesa en el navegador del operador evita costes de GPU en servidor, a cambio de depender del hardware del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, latencia, RTF ni comparaciones numéricas con los modelos de origen; solo indica que los pesos se verifican por paridad contra los originales antes de publicarse.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 8,2 GB, pero cada motor se carga por separado. Los motores ligeros (VAD, Kokoro 82M, Parakeet EOU 120M) caben en unos pocos cientos de MB; Parakeet TDT y Nemotron rondan los 0,6B parámetros con encoder int8; VoiceChat STT (609M) es el más exigente de los de tamaño medio.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU estable (Chrome/Edge en Windows, macOS con Metal). Para los motores de 0,6B en adelante conviene una GPU dedicada; las integradas pueden funcionar con latencia mayor.
- Cabe en GPU de consumo: sí, todos los motores individuales caben en GPUs de consumo recientes; el conjunto completo no está pensado para cargarse de una vez.
- Opciones de despliegue: el repositorio está diseñado para el runtime propio de `fluidaudio-web` (WebGPU/WASM/JS). No se distribuyen artefactos ONNX ni GGUF, por lo que vLLM, llama.cpp, Ollama y TGI no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FluidAudio Web | Colección de motores de audio | 82M–0,6B por motor | No disponible | MIT | `.bin` + manifest propio |
| whisper.cpp | Runtime de Whisper | 39M–1,55B según variante | 30 s por ventana | MIT | GGML/GGUF |
| Transformers.js | Runtime ONNX en navegador | Según modelo | Según modelo | Apache-2.0 | ONNX |
| sherpa-onnx | Runtime de ASR/TTS en varios lenguajes | Según modelo | Según modelo | Apache-2.0 | ONNX |

FluidAudio Web se distingue de whisper.cpp y sherpa-onnx por evitar ONNX y por integrar VAD, ASR, diarización y TTS bajo una misma interfaz de tensores; a cambio, su ecosistema es mucho más reducido (8 descargas, 0 likes) y no ofrece el catálogo de modelos de las alternativas.

## Limitaciones y advertencias

- Proyecto con adopción mínima: 8 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa y riesgo de abandono.
- No es un modelo único: quien espere un checkpoint monolítico debe elegir carpeta y motor, y asumir la integración manual del forward pass correspondiente.
- Dependencia de WebGPU: la aceleración por GPU en navegador no está disponible de forma uniforme en todos los navegadores y sistemas; la caída a WASM reduce el rendimiento de forma significativa.
- Idiomas: solo Nemotron 3.5 declara 40 idiomas y Kokoro cubre inglés y chino; para el resto de motores no se especifica cobertura lingüística.
- Licencia MIT sobre los pesos empaquetados, pero la procedencia de los modelos de origen (Silero, NVIDIA NeMo, Whisper, Kokoro) puede imponer condiciones adicionales que no se detallan en la model card; conviene verificar cada modelo original antes de un uso comercial.
- Riesgo de alucinación en la transcripción: los decoders RNNT/TDT y Whisper pueden generar texto plausible en segmentos con ruido o silencio, especialmente sin una etapa VAD previa.
- Sin benchmarks publicados: no hay evidencia numérica de paridad de calidad frente a los modelos originales más allá de la afirmación de verificación por paridad.
- Sesgos: no documentados en la información disponible; los sesgos de los modelos de origen en ASR y TTS (acentos, variedades dialectales, género en la síntesis) se heredan sin evaluación específica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FluidInference/fluidaudio-web
- Repositorio de código: https://github.com/FluidInference/fluidaudio-web
