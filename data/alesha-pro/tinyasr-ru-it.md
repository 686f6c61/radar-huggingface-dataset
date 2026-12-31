# alesha-pro/TinyASR-RU-IT

## Resumen

TinyASR-RU-IT es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario alesha-pro, consistente en un ajuste fino cuantizado en INT4 del modelo `en-ru-uk.tzf.gz` de TelegramMessenger/TinyASR. Está orientado a voz conversacional en ruso y a la alternancia de idiomas ruso-inglés típica del habla técnica y de TI, manteniendo además buen rendimiento en inglés y ucraniano. El modelo se distribuye como un reemplazo directo del archivo original, con el mismo nombre, formato y tokenizador, por lo que funciona sin cambios de código en el runtime oficial `dkaraush/tinyasr` (Rust, API C y WebAssembly).

Con un tamaño de 31,8 MiB en su versión INT4 y unos 253 MiB en pesos FP32 completos, está diseñado para inferencia en dispositivo (on-device) con muy baja latencia: alrededor de 36-40 ms por clip de 3-4 segundos en CPU Apple Silicon (M5 Pro), lo que supone unas 90-100 veces tiempo real con aproximadamente 100 MB de RAM. La arquitectura subyacente es de tipo Zipformer, según las etiquetas de la model card, y el modelo se entrenó con cuantización consciente (QAT) nativa, lo que permite ofrecer pesos INT4 listos para producción junto con los pesos FP32 para reentrenamiento posterior.

Su relevancia actual radica en cubrir un nicho concreto: transcripción local, privada y de baja latencia de conversaciones en ruso con terminología técnica en inglés, un caso mal cubierto por modelos ASR multilingües genéricos y por modelos de servidor de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (según etiquetas de la model card) |
| Parámetros totales | no disponible (el nombre del modelo sugiere ~32M, no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (QAT nativo); pesos FP32 completos incluidos |
| Idiomas soportados | ruso (ru), inglés (en), ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf.gz` (INT4, formato del runtime tinyasr) y `safetensors` (FP32 en `fp32/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Zipformer del modelo original TelegramMessenger/TinyASR, un encoder ASR compacto pensado para ejecución en dispositivo. El ajuste fino se realizó con cuantización consciente del entrenamiento (QAT) nativa, de modo que los pesos INT4 resultantes mantienen la precisión sin necesidad de cuantización posterior. El repositorio incluye también los pesos FP32 completos (`fp32/model.safetensors`) con `config.json`, `tokens.json`, la cabeza de fin de turno y el tokenizador, con la misma estructura que `checkpoints/float32/en-ru-uk` del modelo base, lo que permite continuar el entrenamiento con la receta `train/` original.

Los datos de entrenamiento provienen de conjuntos abiertos con licencias CC-BY, Apache-2.0 y MIT, entre ellos YODAS, LibriSpeech y SOVA RuDevices, además de voz multilingüe sintética generada con Fun-CosyVoice 3 y Qwen3-TTS. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset. El objetivo del ajuste fue mejorar el habla conversacional en ruso y la alternancia ruso-inglés en contextos técnicos, preservando o mejorando el rendimiento en inglés y ucraniano.

## Capacidades

- Reconocimiento automático del habla en ruso, inglés y ucraniano, con paso explícito del idioma (por ejemplo, `ru` para ruso con términos en inglés).
- Manejo de code-switching ruso-inglés: los términos técnicos en inglés dentro de habla rusa se mantienen en alfabeto latino con mayor frecuencia que en el modelo original.
- Salida con puntuación, mayúsculas y marcas de tiempo por palabra, igual que el modelo base.
- Soporte de hotwords personalizadas (hasta 2.000 términos con `tinyasr-server`) para mejorar el reconocimiento de terminología de TI y nombres propios.
- Compatibilidad directa con el runtime oficial `dkaraush/tinyasr` en Rust, API C y WebAssembly.
- Exposición como API local compatible con OpenAI (`POST /v1/audio/transcriptions`) mediante `tinyasr-server`.
- No se mencionan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado local en macOS: integración con aplicaciones como Hex Dev mediante la API compatible con OpenAI de `tinyasr-server`, transcribiendo voz en ruso con términos técnicos en inglés sin enviar audio a la nube.
- Transcripción de reuniones técnicas en ruso: el modelo mantiene los términos de TI en inglés en alfabeto latino, lo que reduce la necesidad de corrección manual en notas de ingeniería.
- Asistentes de voz en dispositivo: con ~100 MB de RAM y ~90× tiempo real, puede ejecutarse en portátiles y dispositivos con recursos limitados para dictado o comandos por voz.
- Subtitulado y transcripción de contenido bilingüe ruso-inglés: útil para vídeos técnicos, tutoriales o pódcasts donde se mezclan ambos idiomas.
- Atención al cliente en ruso con terminología técnica: la mejora de -2,14 pp de WER en habla técnica RU+EN frente al modelo original lo hace adecuado para transcripción de soporte técnico.
- Pipeline de transcripción privada en entornos sanitarios o legales: al ejecutarse localmente, evita el envío de audio sensible a servicios externos.
- Base para ajuste fino adicional: los pesos FP32 incluidos permiten continuar el entrenamiento con la receta oficial para dominios específicos.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo original `en-ru-uk` de TelegramMessenger/TinyASR, ambos con el mismo motor y máquina (Apple M5 Pro), beam 4 y sin hotwords:

| Benchmark | Modelo original | TinyASR-RU-IT | Diferencia |
|---|---|---|---|
| WER en code-switching RU+EN (CS-FLEURS) | 22,62 % | 17,54 % | -5,08 pp |
| WER en ruso conversacional | no disponible | no disponible | -0,61 pp |
| WER en habla técnica RU+EN conversacional | no disponible | no disponible | -2,14 pp |
| WER en ruso leído (FLEURS RU) | 5,86 % | 6,05 % | +0,19 pp |
| Inglés y ucraniano | no disponible | no disponible | mejora frente al original |
| Latencia (M5 Pro, 4 hilos, clips de 3-4 s) | no disponible | 36,1 ms mediana (39,6 ms con 65 hotwords) | ~90-100× tiempo real |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 100 MB de RAM en inferencia con el modelo INT4.
- GPU recomendadas: el modelo está pensado para CPU; no se especifican requisitos de GPU. Funciona en CPU Apple Silicon (M5 Pro probado) con 4 hilos.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátiles y dispositivos embebidos, dado su tamaño de 31,8 MiB.
- Opciones de despliegue: runtime oficial `dkaraush/tinyasr` (Rust, API C, WebAssembly), `tinyasr-server` como API compatible con OpenAI, y exportación a `.tzf.gz` desde los pesos FP32 mediante la receta de entrenamiento.
- Latencia y throughput: 36,1 ms de mediana para clips de 3-4 s (39,6 ms con 65 hotwords), unas 90-100 veces tiempo real en Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| TinyASR-RU-IT | ASR Zipformer INT4 | ru, en, uk | 31,8 MiB (INT4) / 253 MiB (FP32) | Apache-2.0 | Ajuste fino con QAT orientado a code-switching RU+EN |
| TelegramMessenger/TinyASR (en-ru-uk) | ASR Zipformer | ru, en, uk | no disponible en la información | Apache-2.0 | Modelo base; peor WER en code-switching (22,62 % vs 17,54 %) |
| Whisper (variantes pequeñas) | ASR transformer | multilingüe | no disponible en la información | MIT | Referencia común, pero sin datos comparativos en la información disponible |

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada más allá del modelo base.

## Limitaciones y advertencias

- Es un modelo pequeño de 31,8 MiB; no iguala a modelos de servidor de ~1 GB en audio difícil, según reconoce la model card.
- El rendimiento en ruso leído empeora ligeramente frente al modelo original (+0,19 pp de WER en FLEURS RU), como contrapartida a la mejora en habla conversacional y bilingüe.
- Requiere pasar el idioma explícitamente; no se documenta detección automática de idioma.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución; el modelo base también es Apache-2.0.
- El modelo está pensado para ejecución en dispositivo con el runtime tinyasr; no es compatible directamente con frameworks como vLLM, llama.cpp u Ollama, que no soportan el formato `.tzf.gz`.
- La información sobre número de parámetros, contexto y composición exacta del dataset no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/TinyASR-RU-IT
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime oficial: https://github.com/dkaraush/tinyasr
- Servidor compatible con OpenAI: https://github.com/alesha-pro/tinyasr-server
- Guía de configuración en Hex (macOS): https://github.com/alesha-pro/tinyasr-server#setup-in-hex-macos
