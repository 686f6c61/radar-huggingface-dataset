# lineofflight/pocket-tts-coreml

## Resumen

Pocket TTS Core ML es una conversión a Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, orientada a ejecución local en Macs con Apple Silicon. El paquete lo publica el usuario independiente `lineofflight` y reutiliza la receta de conversión del proyecto FluidInference (repositorio `mobius`), añadiendo idiomas y revisiones que los packs de FluidInference no cubren: neerlandés, francés de 6 capas, inglés de octubre de 2026 y los modelos de español, portugués, alemán e italiano publicados por Kyutai a partir de octubre de 2026.

El modelo base es un TTS de Kyutai con arquitectura de transformer de 6 capas más un decoder Mimi (codec neuronal) que convierte latentes en audio a 24 kHz. La conversión divide la inferencia en cuatro submodelos Core ML (`cond_prefill_ane`, `flowlm_step_ane`, `flow_decoder_fused` y `mimi_decoder`), de modo que el flujo completo —prefill de la voz, paso autorregresivo del transformer, decoder de flujo con 8 pasos de Euler y decodificación Mimi— se ejecuta en el dispositivo sin dependencias de Python.

Su relevancia es práctica: permite integrar un TTS multilingüe de calidad en aplicaciones macOS nativas (o en herramientas de agentes de código) sin enviar texto a la nube y sin GPU dedicada, con packs de unos 500 MB por idioma. La licencia es CC BY 4.0, lo que facilita el uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (FlowLM) + decoder de flujo con 8 pasos de Euler + decoder Mimi (codec neuronal) |
| Parametros totales | no disponible (repo de 3,4 GB con 7 packs; cada pack ~496-499 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en float32 para embeddings y constantes; cómputo en float16 en los tres primeros submodelos y float32 en Mimi |
| Idiomas soportados | neerlandés, francés, inglés, español, portugués, alemán, italiano |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlmodelc` (Core ML compilado), `.safetensors` para snapshots de voz, `.bin` float32 para embeddings y tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo base de Kyutai es un TTS en dos etapas. La primera es un transformer de 6 capas que, condicionado por el texto tokenizado y por un snapshot de KV-cache de la voz, genera latentes de 32 dimensiones paso a paso; la segunda es un decoder de flujo que refina cada latente con 8 pasos de Euler y un decoder Mimi que lo convierte en 80 ms de audio a 24 kHz. La conversión a Core ML separa estas etapas en cuatro grafos: `cond_prefill_ane` (prefill de claves y valores de la voz y el texto en una sola llamada), `flowlm_step_ane` (un frame por llamada, con salida `is_eos` para detener la generación), `flow_decoder_fused` (los 8 pasos de Euler fusionados) y `mimi_decoder` (latente a audio con 24 tensores de estado).

Los pesos provienen de `kyutai/pocket-tts-without-voice-cloning` en la revisión `a7056f50`, verificados por sha256, y los tokenizers y voces son ficheros de Kyutai copiados sin cambios. La conversión usó la receta `models/tts/pocket_tts/coreml` del repositorio `mobius` de FluidInference (Apache-2.0), rama `feat/pocket-tts-flowlm-ane` en el commit `210d6b6d`, con torch 2.9.1, coremltools 9.0 y `pocket-tts` 4.0.1, compilado con `xcrun coremlc` de Xcode 27.1. No se detallan en la información disponible los datos de entrenamiento originales de Kyutai (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: neerlandés, francés, inglés, español, portugués, alemán e italiano.
- Ejecución completamente local en Apple Silicon mediante Core ML, sin llamadas a servicios externos.
- Soporte de múltiples voces: 27 voces compartidas más la voz `daan` en varios packs, mediante snapshots de KV-cache en `.safetensors`.
- Detección de fin de secuencia integrada en el transformer (`is_eos`), lo que permite generar audio de longitud variable sin heurísticas externas.
- Tokenizer SentencePiece específico por idioma, incluido en cada pack.
- Salida de audio a 24 kHz en formato float32.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; el modelo es exclusivamente TTS.

## Casos de uso

- **Lectura de código y documentación en herramientas de agentes**: el pack está pensado explícitamente como "speech tool for coding agents" en Mac; un agente puede narrar resultados de compilación, diffs o explicaciones mientras el desarrollador trabaja en otro contexto.
- **Accesibilidad en aplicaciones macOS nativas**: integración directa vía Core ML en apps Swift para leer contenido de pantalla o documentos, sin depender de la nube y con latencia local.
- **Asistentes de voz offline**: un asistente de escritorio puede sintetizar respuestas en neerlandés, francés o inglés sin conexión, útil en entornos con requisitos de privacidad.
- **Generación de audiolibros o podcasts multilingües**: los packs de español, portugués, alemán e italiano permiten producir narraciones en varios idiomas con las mismas 27 voces, manteniendo consistencia de timbre entre idiomas.
- **Prototipado de interfaces conversacionales**: al ejecutarse en un Mac de desarrollo sin GPU dedicada, permite iterar sobre UX de voz antes de desplegar en servidores.
- **Localización de contenido**: conversión de guiones en inglés a audio en francés o neerlandés usando el mismo pipeline, útil para equipos que publican material en varios mercados europeos.
- **Sistemas de anuncios o notificaciones habladas**: integración en utilidades de línea de comandos o apps de menú que necesitan leer mensajes cortos con baja latencia y sin coste por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, RTF) ni comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- **VRAM/espacio**: cada pack ocupa entre 496 y 499 MB; el repositorio completo son 3,4 GB. Al ejecutarse en Core ML sobre Apple Silicon, la memoria se comparte con el sistema (memoria unificada), no hay VRAM dedicada.
- **GPU recomendadas**: Apple Silicon (M1 y posteriores). Los submodelos con sufijo `_ane` están diseñados para la Neural Engine; el resto se ejecuta en GPU/CPU según la política de Core ML.
- **Consumer GPU**: no aplica a GPU NVIDIA/AMD; el formato `.mlmodelc` es específico del ecosistema Apple. No hay indicación de que exista versión GGUF o para llama.cpp.
- **Opciones de despliegue**: Core ML nativo (Swift, Objective-C, Python con `coremltools`), integración en apps macOS/iOS. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pocket TTS Core ML (este) | no disponible (6 capas) | no disponible | 7 | CC BY 4.0 | Core ML |
| FluidInference/pocket-tts-coreml v2.1 | no disponible (6 capas) | no disponible | inglés, francés (sin 6 capas), español/portugués/alemán/italiano (abril 2026) | no disponible en la información | Core ML |
| kyutai/pocket-tts-without-voice-cloning | no disponible (6 capas) | no disponible | varios (incluye los 7 de este pack) | no disponible en la información | safetensors |

La diferencia principal frente a los packs de FluidInference es la cobertura de idiomas y revisiones: este repositorio añade neerlandés, francés de 6 capas, inglés de octubre de 2026 y las versiones de octubre de 2026 de español, portugués, alemán e italiano. La estructura de nombres y formas de tensores es idéntica a la de FluidInference `v2.1`, lo que facilita sustituir unos packs por otros en una integración existente.

## Limitaciones y advertencias

- **Exclusivo de Apple Silicon**: los `.mlmodelc` no son portables a Linux, Windows ni GPU NVIDIA; no hay conversión a GGUF ni ONNX en la información disponible.
- **Modelo derivado, no original**: los pesos son de Kyutai; los sesgos y limitaciones del modelo base se heredan. No se documentan evaluaciones de sesgo ni de alucinación (en TTS, errores de pronunciación o prosodia).
- **Sin clonación de voz**: el modelo base es la variante `without-voice-cloning`; las voces disponibles son las 27 predefinidas más `daan`, no voces arbitrarias del usuario.
- **Idiomas limitados a siete**: no se cubren otras lenguas; para idiomas fuera de la lista no hay tokenizer ni pack.
- **Licencia CC BY 4.0**: permite uso comercial, pero exige atribución a Kyutai y al autor de la conversión; conviene revisar también la licencia del modelo base y de la receta `mobius` (Apache-2.0) al redistribuir.
- **Repositorio con 0 descargas y 0 likes**: sin validación comunitaria; la calidad de la conversión no está contrastada por terceros.
- **Documentación incompleta**: no hay datos de parámetros totales, contexto, latencia ni benchmarks; la evaluación en producción requiere pruebas propias.
- **Dependencia de versiones concretas**: la receta se validó con torch 2.9.1, coremltools 9.0 y Xcode 27.1; reproducir la conversión con otras versiones puede requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lineofflight/pocket-tts-coreml
- Modelo base (Kyutai): https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Packs de referencia de FluidInference: https://huggingface.co/FluidInference/pocket-tts-coreml
- Receta de conversión `mobius`: https://github.com/FluidInference/mobius
