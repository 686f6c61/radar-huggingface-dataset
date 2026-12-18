# estebanstifli/Chotu-TTS-v0.3-GGUF

## Resumen

Chotu-TTS v0.3 GGUF es una conversión a formato GGUF del modelo de síntesis de voz Chotu-TTS v0.3, desarrollado originalmente por KingNish y empaquetado por estebanstifli para su uso en audio.cpp, una implementación nativa en C++/GGML de modelos de audio de la comunidad. El modelo resuelve la generación de voz a partir de texto (text-to-speech) en inglés, con salida mono a 24 kHz, y está pensado para inferencia offline en CPU sin necesidad de Python ni ONNX Runtime.

La relevancia de este paquete radica en que permite ejecutar TTS de forma completamente nativa en C++ mediante GGML, con soporte de streaming y voces integradas, lo que facilita su integración en aplicaciones de escritorio o sistemas embebidos. La conversión es sin pérdida (FP32) desde el checkpoint ONNX original, no una cuantización ni un fine-tune. El paquete incluye 232 inicializadores, la especificación del modelo, configuración de runtime, vocabulario y ocho vectores de voz.

Es importante señalar que se trata de una integración experimental en CPU, pendiente de fusión en el PR de audio.cpp, y que requiere una build específica de audio.cpp con el modelo `chotu_tts` habilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS nativo para audio.cpp/GGML) |
| Parametros totales | 884.817 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (conversión sin pérdida; cuantización fuera del alcance validado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `chotu-tts-v0.3-f32.gguf`, 3.691.648 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original en la documentación proporcionada. El paquete GGUF es una conversión directa del checkpoint ONNX FP32 de KingNish/Chotu-TTS-v0.3 (revisión `1af3810a58e16ab40b0585a3601f8b1fe97d27fd`), realizada con el conversor nativo `audiocpp_gguf`. El GGUF embebe 232 inicializadores, la especificación del modelo, configuración de runtime, vocabulario y ocho vectores de voz.

El modelo utiliza eSpeak-ng como frontend de grafema-a-fonema (G2P) para la conversión de texto a fonemas, siguiendo el fallback de Misaki. La validación local contra la cabeza del PR de audio.cpp (`1644adeb`) confirma que 271 casos de componentes y 10.210 artefactos de tensores y estado permanecen idénticos byte a byte, y que 36 salidas de sesión registradas también son idénticas. Se verificó la igualdad PCM entre inferencia offline y streaming. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni técnicas de alineación (RLHF/DPO).

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida mono a 24 kHz.
- Inferencia offline y en streaming.
- Ocho voces integradas: seis voces estadounidenses (`af_heart` por defecto, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`) y dos británicas (`bf_emma`, `bm_lewis`).
- Chunking de texto largo gestionado por el framework.
- Contrato de lista de fonemas (`phonemes`) como lista JSON de cadenas, una por frase, con precedencia sobre el texto.
- No soporta clonación de voz, ni sobrescritura de velocidad/estilo, ni inferencia en GPU, WASM o cuantizada (fuera del alcance validado).

## Casos de uso

- **Asistentes de voz offline en escritorio:** el modelo puede generar voz en inglés sin conexión a red ni dependencias de Python, integrándose en aplicaciones nativas C++ mediante audio.cpp con inferencia en CPU.
- **Lectura de texto en streaming:** gracias al soporte de streaming y al chunking de texto largo del framework, es adecuado para leer documentos o respuestas de un LLM en tiempo real con baja latencia en CPU.
- **Sistemas embebidos y dispositivos sin GPU:** al ejecutarse en CPU con un archivo GGUF de apenas 3,7 MB, puede desplegarse en entornos con recursos muy limitados donde no hay aceleración por hardware.
- **Integración en pipelines de audio nativos:** el paquete expone rutas CLI y HTTP (WAV/SSE) probadas en Windows x64 CPU, lo que permite integrarlo como servicio local de TTS en aplicaciones de escritorio.
- **Prototipado de interfaces conversacionales:** las ocho voces integradas permiten generar diálogos multi-voz en inglés para pruebas de UX o demos sin necesidad de servicios en la nube.
- **Aplicaciones de accesibilidad:** conversión de texto a voz para lectores de pantalla o notificaciones habladas en inglés, con control de voz mediante `voice_id`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La validación reportada se limita a pruebas de equivalencia numérica y de artefactos (271 casos de componentes, 10.210 artefactos byte-idénticos, 36 salidas de sesión idénticas, igualdad PCM offline/streaming y seis pares Python/nativo con fonemas idénticos), que no constituyen una métrica de calidad perceptual.

## Requisitos de hardware

- **VRAM estimada:** no aplica; la inferencia validada es en CPU (FP32). El archivo GGUF ocupa 3.691.648 bytes (aproximadamente 3,7 MB).
- **GPU recomendadas:** no disponible; la inferencia en GPU está fuera del alcance validado del paquete.
- **Consumer GPU:** no aplica en el alcance validado (solo CPU).
- **Opciones de despliegue:** audio.cpp con el modelo `chotu_tts` habilitado (build con `AUDIOCPP_MODEL_SET=custom` y `AUDIOCPP_MODELS=chotu_tts`), usando CLI (`audiocpp_cli`) o rutas HTTP (WAV/SSE). Requiere eSpeak-ng nativo y sus datos como dependencia separada para el G2P.
- **Latencia y throughput:** no disponible. La documentación indica que la inferencia se validó con `--backend cpu --threads 1` en Windows x64, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del mismo ecosistema, el modelo base KingNish/Chotu-TTS-v0.3 es el checkpoint ONNX original del que deriva este paquete GGUF, pero no se han facilitado datos comparativos de parámetros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- Integración experimental en CPU; el PR de audio.cpp (#1735) está pendiente de fusión. Las releases estándar sin soporte para Chotu no pueden cargar el modelo.
- Requiere una build específica de audio.cpp (commit `def3c5f0a9eafcb1d9d73524cc1c04b3b1cd2220` o posterior) para el contrato de lista de fonemas.
- Solo inglés; no hay soporte multilingüe.
- La inferencia en GPU, WASM y cuantizada está fuera del alcance validado.
- No soporta clonación de voz ni sobrescritura de velocidad o estilo.
- eSpeak-ng nativo y sus datos son dependencias separadas con licencia propia, no redistribuidas en el paquete.
- El frontend nativo sigue el fallback de eSpeak de Misaki, no su pipeline completo de léxico/POS en Python; la pronunciación y los límites de chunk pueden diferir de la demo original.
- La inferencia multiplataforma permanece sin verificar (solo se probó en Windows x64 CPU).
- La licencia Apache-2.0 se hereda del modelo original; los pesos, vocabulario y voces provienen del checkpoint de KingNish y este repositorio solo los reempaqueta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/estebanstifli/Chotu-TTS-v0.3-GGUF
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- PR de audio.cpp #1735: https://github.com/0xShug0/audio.cpp/pull/1735
- Guía de runtime/build de Chotu-TTS: https://github.com/estebanstifli/audio.cpp/blob/codex/chotu-tts/docs/models/chotu_tts.md
- Configuración de eSpeak nativo: https://github.com/0xShug0/audio.cpp/blob/main/docs/espeak_phonemizer.md
