# ArifiLabs/Whisper-Large-v3-Turbo-GGUF

## Resumen

Whisper-Large-v3-Turbo-GGUF es una conversión a formato GGUF del modelo OpenAI whisper-large-v3-turbo, una variante depurada del sistema de reconocimiento automático del habla de OpenAI con 808.903.808 parámetros y 4 capas de decodificador. La publicación la mantiene ArifiLabs y está pensada para su uso con su runtime nativo en C++20 llama-voice.cpp, que ejecuta la inferencia sin dependencias de Python.

El problema que resuelve es el despliegue local de transcripción multilingüe con bajo consumo de VRAM: el archivo Q5_0 ocupa 581,8 MiB y, mediante la opción --lazy-whisper-stt, permanece con 0 MiB de VRAM en reposo, cargándose solo cuando una petición requiere un idioma fuera de los 14 principales cubiertos por Cohere Transcribe 2.0 Nano. La model card reporta cobertura de 99 idiomas y una velocidad de 4,0x tiempo real en audio corto de 3,18 s por HTTP y de 30 a 45x en audio largo, con 0,0 % de WER en la prueba citada.

Es relevante ahora porque permite integrar ASR multilingüe en servidores con GPU compartida sin reservar memoria de forma permanente, y porque el proyecto que lo soporta (llama-voice.cpp) ha anunciado su sustitución por un motor Vulkan llamado Sada, dejando este repositorio como archivo histórico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, variante turbo con 4 capas de decodificador) |
| Parámetros totales | 808.903.808 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q5_0 (único archivo publicado) |
| Idiomas soportados | 99 idiomas (según la model card; lista no detallada) |
| Licencia | MIT (pesos); runtime y scripts de conversión: MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de OpenAI whisper-large-v3-turbo, una versión podada de Whisper Large v3 en la que el decodificador se reduce a 4 capas, lo que rebaja el número de parámetros a 808.903.808 frente a las 32 capas del decodificador estándar. Mantiene el esquema encoder-decoder con atención completa habitual en Whisper, orientado a transcripción y traducción de voz.

ArifiLabs no ha realizado entrenamiento adicional: la aportación es la conversión a GGUF en cuantización Q5_0 y su integración con llama-voice.cpp mediante la opción --lazy-whisper-stt, que mantiene el modelo descargado en disco con 0 MiB de VRAM ocupada hasta que se necesita. La model card indica que la prueba de verificación se ejecutó sobre llama-voice.cpp v0.7.3 con caché KV en F16. No se dispone de datos sobre el conjunto de entrenamiento, el número de tokens, ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas según la model card.
- Transcripción de audio corto y largo: la model card reporta 4,0x tiempo real en audio de 3,18 s por HTTP y entre 30x y 45x en audio largo.
- Carga perezosa: 0 MiB de VRAM en reposo hasta que se invoca; pensado como respaldo multilingüe junto a un modelo principal de 14 idiomas.
- Ejecución nativa en C++20 sin Python mediante llama-voice-cli y llama-voice-server.
- No se indica soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- La model card no detalla capacidades de traducción ni diarización; solo se documenta ASR multilingüe.

## Casos de uso

- Transcripción multilingüe en servidores con GPU compartida: el modelo se mantiene en disco con 0 MiB de VRAM en reposo y se carga solo cuando llega una petición en un idioma no cubierto por el modelo principal, por lo que no compite por memoria con otras cargas.
- Respaldo de idiomas minoritarios en pipelines de subtitulado: con 99 idiomas declarados, actúa como fallback cuando el modelo principal de 14 idiomas no reconoce el idioma detectado.
- Servicios de transcripción de audio largo: la model card reporta entre 30x y 45x tiempo real en audio largo, lo que permite procesar horas de grabación en pocos minutos por GPU.
- Dictado y comandos de voz en aplicaciones de escritorio: el empaquetado GGUF de 581,8 MiB y el runtime C++ sin Python simplifican la distribución en binarios portables.
- Archivado de reuniones y llamadas: transcripción por lotes mediante llama-voice-server en modo HTTP con latencia de 3,18 s para clips cortos.
- Demos y evaluación comparativa de motores ASR: el repositorio incluye un comparador de audio en vivo con 25 modelos, útil para validar calidad y latencia antes de adoptar un modelo en producción.

## Benchmarks y rendimiento

La model card reporta una única medición de ingeniería, no una batería de benchmarks estándar:

| Métrica | Valor | Condiciones |
|---|---|---|
| Velocidad en audio corto | 4,0x tiempo real (3,18 s por HTTP) | llama-voice.cpp v0.7.3, audio de 3,18 s |
| Velocidad en audio largo | 30x a 45x tiempo real | llama-voice.cpp v0.7.3 |
| WER | 0,0 % | Prueba citada en la model card, sin detalle del conjunto |
| Tamaño del archivo Q5_0 | 581,8 MiB | Caché KV en F16 |
| VRAM en reposo | 0 MiB | Con --lazy-whisper-stt |

No se han publicado resultados de benchmarks estándar (LibriSpeech, Common Voice, FLEURS, MMLU u otros) en la información disponible. El 0,0 % de WER debe interpretarse como una prueba interna sin conjunto de evaluación documentado.

## Requisitos de hardware

- VRAM en inferencia: el archivo Q5_0 ocupa 581,8 MiB; con caché KV en F16 y activaciones el consumo pico es del orden de 1 a 2 GB, aunque la model card no publica una cifra pico medida.
- VRAM en reposo: 0 MiB con --lazy-whisper-stt.
- GPU recomendadas: no disponible en la documentación; el runtime es C++20 con backend de GPU no especificado en la ficha (el proyecto sucesor Sada menciona Vulkan).
- Cabe en GPU de consumo: con 581,8 MiB de pesos, cualquier GPU con 2 GB o más de VRAM debería poder cargarlo; no se confirma en la información disponible.
- Despliegue: llama-voice-cli y llama-voice-server (v0.7.3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,18 s por petición HTTP en audio de 3,18 s (4,0x tiempo real) y 30x a 45x en audio largo, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Whisper-Large-v3-Turbo-GGUF (ArifiLabs) | 808.903.808 | 99 | GGUF Q5_0, 581,8 MiB | MIT (pesos) | Carga perezosa con 0 MiB de VRAM en reposo vía llama-voice.cpp |
| openai/whisper-large-v3-turbo | 808.903.808 | 99 | safetensors (original) | MIT | Modelo base; requiere PyTorch o transformers |
| Cohere-Transcribe-2.0-Nano-GGUF | no disponible | 14 | GGUF | no disponible | Recomendado por el autor como primario por latencia hasta 10x menor en comandos cortos |
| Whisper Large v3 (original) | no disponible en la información | 99 | safetensors / GGUF | MIT | Decodificador de 32 capas frente a 4 en la variante turbo; más pesado |

## Limitaciones y advertencias

- Repositorio en fase de archivo histórico: la model card anuncia que llama-voice.cpp será sustituido por el motor Sada y que este repositorio se mantendrá como archivo marcado.
- La licencia MIT cubre los pesos, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, con posibles restricciones para uso comercial que deben revisarse antes de producción.
- El WER de 0,0 % reportado carece de conjunto de evaluación documentado; no debe extrapolarse a dominio general, ruido de fondo, acentos o audio telefónico.
- No hay lista publicada de los 99 idiomas soportados ni métricas por idioma; el rendimiento en idiomas minoritarios no está verificado.
- Riesgo de alucinación típico de Whisper en silencios, música o audio con ruido: la model card no documenta mitigaciones.
- La integración verificada es solo con llama-voice.cpp v0.7.3; no se confirma compatibilidad con otros runners GGUF.
- La documentación de la arquitectura de atención y del manejo de contexto largo no está disponible; el límite efectivo de audio procesable no se especifica.
- El proyecto sugiere usar Cohere Transcribe 2.0 Nano como modelo primario; este Whisper está pensado como respaldo, con mayor latencia en comandos cortos.
- No se documentan sesgos lingüísticos, de género o de acento en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
