# litert-community/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 en formato LiteRT-LM es una conversión cuantizada del modelo multimodal omnímodo MiniCPM-o 5.5 de OpenBMB, publicada por la comunidad litert-community para ejecutarse localmente con el runtime LiteRT-LM de Google AI Edge. Se trata de un modelo de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, capaz de procesar texto, imagen y audio, y de generar tanto texto como voz (TTS con vocoder CosyVoice2 a 24 kHz).

El repositorio ofrece dos artefactos principales en formato `.litertlm`: `minicpm_o_5_5.litertlm` (20,7 GB), que integra en un único archivo el backbone híbrido Qwen3.5-MoE, el codificador de visión, el codificador de audio Whisper-medium, el decodificador TTS y el vocoder; y `MiniCPM-o-5_5_int4.litertlm` (19,5 GB), una conversión anterior orientada a entrada de texto/imagen/audio con salida de voz mediante un script externo. La relevancia actual reside en que permite ejecutar un modelo any-to-any de este tamaño de forma completamente local en Apple Silicon, con soporte de tool calling nativo y demostraciones de agentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5-MoE (backbone) + codificador de visión + codificador de audio Whisper-medium + decodificador TTS + vocoder CosyVoice2 24 kHz |
| Parametros totales | ~35B (35.000 millones) |
| Parametros activos | ~3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int4 (artefacto `MiniCPM-o-5_5_int4.litertlm`); cuantización del artefacto principal `minicpm_o_5_5.litertlm` no detallada explícitamente |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), convertido con LiteRT Torch |

## Arquitectura y entrenamiento

La conversión LiteRT-LM empaqueta un backbone MoE híbrido basado en Qwen3.5-MoE (35B totales, ~3B activos) junto con un codificador de visión, un codificador de audio Whisper-medium, un decodificador TTS y un vocoder CosyVoice2 a 24 kHz. Todo el pipeline multimodal reside en un único archivo `.litertlm` de 20,7 GB convertido con LiteRT Torch, lo que permite inferencia local any-to-any (texto, imagen, audio de entrada; texto y voz de salida).

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card del repositorio es una ficha de conversión y despliegue, no describe el proceso de entrenamiento original de OpenBMB.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen y audio; salida de texto y voz.
- Entrada de imagen: pipeline `image-text-to-text`, con soporte de hasta ocho imágenes por mensaje en el artefacto int4 (verificado por el autor).
- Entrada de audio: transcripción y comprensión de grabaciones en WAV, MP3 y FLAC (verificado en el artefacto int4).
- Salida de voz nativa: TTS integrado con vocoder CosyVoice2 a 24 kHz dentro del archivo `minicpm_o_5_5.litertlm`.
- Tool calling / function calling nativo (demostración `chrome` de control de Google Chrome por voz).
- Soporte de agentes con interrupción barge-in en la demo de voz.
- Capacidades omnímodas (any-to-any) y multimodales.
- Idiomas soportados: no disponible.

## Casos de uso

- **Chat multimodal local en terminal:** el artefacto `minicpm_o_5_5.litertlm` incluye la demo `chat` que permite conversaciones con texto, imágenes y audio completamente en local, sin depender de APIs externas, gracias a que todo el pipeline está empaquetado en un solo archivo.
- **Asistente de voz con control de aplicaciones:** la demo `chrome` permite controlar Google Chrome por voz con tool calling nativo e interrupción barge-in; en la sesión grabada por el autor se obtuvieron 10/10 turnos correctos con latencia de primera respuesta de 2,8–4,7 s en un Apple M5 Max.
- **Análisis de pantalla y preguntas sobre contenido visual:** la demo `screen` permite formular preguntas sobre la pantalla; útil para soporte técnico, accesibilidad y automatización de escritorio.
- **Atención al cliente con voz y visión:** combinando entrada de audio e imagen con salida TTS, el modelo puede gestionar conversaciones multi-turno donde el cliente envía capturas o fotos y pregunta verbalmente, con respuestas habladas.
- **Transcripción y análisis de grabaciones:** el artefacto int4 acepta WAV, MP3 y FLAC como adjuntos y puede responder preguntas sobre el contenido hablado, útil para actas de reuniones o análisis de llamadas.
- **Asistente omnímodo en Apple Silicon:** con 36 GB+ de memoria unificada (verificado en M5 Max), el modelo cabe en un portátil de gama alta y permite despliegues locales con `litert serve` y API compatible con OpenAI.
- **Agentes de voz con function calling:** el soporte de tool calling nativo permite orquestar acciones (abrir páginas, ejecutar operaciones) a partir de comandos de voz en un flujo de agente multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: mínimo 36 GB en Apple Silicon (verificado en Apple M5 Max de 36 GB). Carga en frío (sin caché): 34,8 s con 12,2 GB de RSS pico y 0 MB de swap; carga con caché caliente: 6,8 s con 3,0 GB de RSS pico.
- Espacio en disco: ~40 GB libres (20,7 GB del modelo + ~19 GB de caché de pesos compilados para GPU; se puede omitir con `--cache_dir=:nocache`).
- GPU recomendadas: Apple Silicon (M5 Max verificado); prebuilt wheels para Linux y Windows no están publicadas todavía (construcción desde fuente con Bazel).
- Cabe en GPU de consumidor: sí, en Apple Silicon con 36 GB+ de memoria unificada; no hay datos para GPUs NVIDIA de consumidor.
- Opciones de despliegue: `litert-lm==0.21.0` (artefacto int4), wheel independiente `litert_minicpm_o_5_5-0.1.0` para macOS arm64, `litert serve` con API compatible con OpenAI mediante plugin, y construcción desde fuente con Bazel en Linux/macOS/Windows.
- Latencia y throughput: latencia de primera respuesta de 2,8–4,7 s en un Apple M5 Max con caché de pesos caliente en la demo de voz (10 turnos). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (LiteRT-LM, esta ficha) | ~35B totales, ~3B activos | no disponible | Texto, imagen, audio; salida texto + voz | Apache-2.0 | Hugging Face (litert-community), LiteRT-LM |
| Qwen3.5-MoE | no disponible | no disponible | Texto (backbone del modelo) | no disponible | no disponible |
| Whisper-medium (codificador de audio) | no disponible | no disponible | Audio a texto | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos del mismo tamaño y categoría.

## Limitaciones y advertencias

- La documentación disponible es una ficha de conversión y despliegue; no detalla sesgos, datos de entrenamiento ni evaluación de calidad.
- Riesgo de alucinación: no evaluado en la información disponible; aplica el caveat habitual de los modelos multimodales en tareas de percepción visual y auditiva.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin verificación adicional.
- Longitud de contexto no disponible: puede limitar conversaciones largas o documentos extensos.
- Requisitos de hardware exigentes: mínimo 36 GB de memoria unificada en Apple Silicon; no hay wheels prebuilt para Linux/Windows (construcción desde fuente con Bazel).
- El artefacto int4 requiere `litert-lm==0.21.0` y un script externo (`talk.py`) para salida de voz; el artefacto principal de 20,7 GB lo integra.
- La wheel de macOS es una "preview wheel" (0.1.0) y la instalación con `pip` desde URL es recomendada para evitar cuarentena de Gatekeeper.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base de OpenBMB.
- La demo `chrome` requiere Google Chrome, auriculares y `sox` (instalado con `brew install sox`); se recomienda `--auto_approve_actions` solo en entornos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MiniCPM-o-5_5
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio de demos y código: https://github.com/google-ai-edge/litert-samples/tree/main/models/openbmb/minicpm_o_5_5
- Release preview `minicpm-o-5.5-v0.1.0`: https://github.com/google-ai-edge/litert-samples/releases/tag/minicpm-o-5.5-v0.1.0
- Vídeo demo (1080p, 24 MB): https://github.com/google-ai-edge/litert-samples/releases/download/minicpm-o-5.5-v0.1.0/minicpm_o_5_5_chrome_demo_1080p.mp4
- Documentación del plugin `litert serve`: https://github.com/google-ai-edge/litert-samples/tree/main/models/openbmb/minicpm_o_5_5/plugin
- Guía de compilación desde fuente: https://github.com/google-ai-edge/litert-samples/tree/main/models/openbmb/minicpm_o_5_5/examples
- LiteRT Torch: https://github.com/google-ai-edge/litert-torch
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
