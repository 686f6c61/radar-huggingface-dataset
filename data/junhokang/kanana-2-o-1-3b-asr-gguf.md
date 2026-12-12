# JunhoKang/kanana-2-o-1.3b-asr-gguf

## Resumen

Kanana-2-o ASR GGUF es una adaptación empaquetada del modelo multimodal `kakaocorp/kanana-2-o-1.3b` de KAKAO Corp., orientada a reconocimiento automático de habla (ASR) en coreano y ejecutada íntegramente en un teléfono Android mediante Termux. El paquete lo publica el usuario JunhoKang y combina una torre de audio (pesos en PyTorch, 254 MB) con un decodificador de texto cuantizado en GGUF Q4_K_M (903 MB), más una pequeña biblioteca nativa aarch64 (`decoder.so`, 47 KB) basada en llama.cpp. No requiere red en tiempo de inferencia.

El modelo resuelve el caso de transcripción de voz en coreano sin conexión, incluyendo diarización de hablantes, en hardware móvil de gama alta. La arquitectura del decodificador es `step35` (32 capas, contexto de 32K tokens según la model card), con 1.455.663.936 parámetros totales en el modelo base. La torre de audio procesa la señal y el decodificador cuantizado genera la transcripción.

Es relevante porque demuestra un pipeline ASR completo en dispositivo, con métricas medidas sobre un Galaxy Z Fold8 Ultra (SM-F976N) en Termux y solo CPU: RTF de 1,33–1,70 en modo normal y 1,86–2,96 en modo diarización, con picos de RSS de 1,88–2,8 GiB. La licencia es la Kanana Open License (no estándar, marcada como `other`), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto `step35` (32 capas) + torre de audio multimodal; runtime nativo basado en llama.cpp |
| Parametros totales | 1.455.663.936 (modelo base); decodificador GGUF de 356 tensores |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (decodificador) |
| Tipos de cuantizacion | Q4_K_M (decodificador GGUF); torre de audio en pesos PyTorch sin cuantizar |
| Idiomas soportados | Coreano (`ko`); prompt de diarización también en inglés (`en`) |
| Licencia | Kanana Open License (`license: other`, `license_name: kanana-open-license`) |
| Formato de pesos | GGUF (decodificador) + PyTorch state dict `.pt` (torre de audio) + biblioteca nativa `.so` aarch64 |

## Arquitectura y entrenamiento

El paquete es una adaptación de inferencia, no un reentrenamiento: parte de la revisión `5112669c1f031c13c2e648c23fdaaa6e33ad88e3` de `kakaocorp/kanana-2-o-1.3b`. La señal de audio pasa por la torre de audio de Kanana (pesos en `audio_pack/weights.pt`, 254 MB, con configuración, filtros mel y token ids de prompt) y a continuación el decodificador de texto cuantizado genera la transcripción. El decodificador se convirtió a GGUF Q4_K_M (356 tensores, 32 capas, contexto de 32K) y se ejecuta mediante una biblioteca nativa `decoder.so` de 47 KB escrita en C++ sobre llama.cpp, expuesta a Python vía ctypes (`mobile.py`).

El prompt de transcripción en modo normal es fijo (`audio_pack/prompt.json`); el modo multihablante se expone mediante `--diarize`, que usa los prompts de `audio_pack/prompts.json`. Para diarización, `decoder.cpp` añade `open_decoder_ex` (contexto configurable) y `transcribe_ex` (máximo de tokens configurable), manteniendo las funciones originales como envoltorios. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El codificador de visión del modelo base no está incluido.

## Capacidades

- Reconocimiento automático de habla en coreano, con salida de transcripción fluida y sin puntuación.
- Diarización de hablantes con marcas de hablante y timestamps por intervención (formato `[speaker_N | inicio~fin | texto]`).
- Procesamiento por trozos configurable (`--chunk-length`, 1–60 s en modo normal; 10–300 s en diarización, por defecto 120 s).
- Ejecución completamente offline en el dispositivo, sin llamadas de red en inferencia.
- Limpieza conservadora de artefactos del decodificador (líneas repetidas y solapamientos), con listado de líneas eliminadas en stderr.
- Soporte de prompt de diarización en coreano e inglés (`--prompt-lang`).
- No se documentan tool calling, function calling, razonamiento multi-paso, visión ni audio más allá del pipeline ASR.

## Casos de uso

- Transcripción de clases y conferencias en coreano: con `--chunk-length 30` y una ventana de contexto de 32K en el decodificador, se transcriben grabaciones por tramos sin conexión; en el dispositivo medido, una grabación de 10 minutos tarda aproximadamente 13–15 minutos.
- Actas de reuniones con varios participantes: `--diarize` etiqueta cada intervención con hablante y timestamps, útil para generar resúmenes por participante; conviene usar ventanas de 120 s para mantener la coherencia de los identificadores dentro de cada bloque.
- Notas de voz en movilidad: al ejecutarse en Termux sobre un teléfono arm64 con solo CPU, permite transcribir grabaciones en entornos sin conectividad, como desplazamientos o zonas sin cobertura.
- Entrevistas y cuestionarios pregunta-respuesta: el benchmark de diarización con cuatro cambios de hablante (0→1→0→1→0) en 120 s muestra que el modelo separa turnos de forma utilizable, aunque con RTF de 2,96.
- Subtitulado offline de material audiovisual coreano: el flujo acepta ficheros de audio vía `ffmpeg` y guarda la salida en `out/<nombre>_KANANA.txt`, integrable en un script de postproceso.
- Archivado y búsqueda de audio histórico: la transcripción local evita enviar material sensible a servicios en la nube, con un pico de memoria de aproximadamente 2,8 GB en modo normal.
- Prototipado de ASR en Android: el paquete incluye `build_decoder.sh`, `llama.tar.gz` y `rebuild_so.sh` para recompilar `decoder.so` contra las bibliotecas de llama.cpp ya construidas, lo que facilita adaptar el runtime a otros targets.

## Benchmarks y rendimiento

Mediciones del autor en Samsung Galaxy Z Fold8 Ultra (SM-F976N), Android 16, Termux, solo CPU:

| Prueba | Audio | Tiempo total (incluye carga) | RTF | Pico RSS |
|---|---|---|---|---|
| Modo normal, clase en coreano | 30 s | 45,8 s | no disponible | ~2,8 GB |
| Modo normal, mismo clip repetido | 120 s | 164,8 s | no disponible | ~2,8 GB |
| Modo normal (rango medido) | 30 s | 39,8–51,0 s | 1,33–1,70 | ~2,4–2,8 GiB |
| `--diarize`, un hablante | 60 s | 111,8 s | 1,86 | 1,88 GiB |
| `--diarize`, 2 hablantes, 4 cambios | 120 s | 354,8 s | 2,96 | 2,40 GiB |

El rendimiento global en modo normal es de aproximadamente 0,65–0,76× tiempo real. En calidad, el autor reporta coreano fluido con errores ocasionales (una palabra corrupta y una duplicada en unos 200 caracteres) y ausencia de puntuación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni WER/CER) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de RSS de aproximadamente 2,4–2,8 GiB en modo normal y 1,88–2,40 GiB en diarización; el paquete completo ocupa 1,3 GB en disco.
- Hardware validado: smartphone arm64 (Samsung Galaxy Z Fold8 Ultra) con Termux y solo CPU; `decoder.so` está compilado para Android aarch64.
- GPU: no se documenta uso de GPU; el runtime es nativo sobre CPU. Para otros targets hay que recompilar con `build_decoder.sh` (requiere `cmake` y `clang++`) o `rebuild_so.sh`.
- Cabe en hardware de consumo: sí, en teléfonos Android arm64 con al menos ~3 GB de RAM libre; no se documenta compatibilidad con GPU de consumo tipo RTX 4090.
- Opciones de despliegue: Termux con `ffmpeg`, Python 3.13, `torch` y `numpy` (y `transformers` solo para la ruta de respaldo); runtime propio basado en llama.cpp. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 0,65–0,76× tiempo real en modo normal; RTF de 1,86 en diarización de un hablante y 2,96 en dos hablantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-o ASR GGUF (este paquete) | 1,46 B (base) | 32K | ASR coreano on-device + diarización | Kanana Open License | Hugging Face (repo de 1,3 GB) |
| kakaocorp/kanana-2-o-1.3b (base) | 1,46 B | no disponible | Modelo multimodal completo (incluye visión) | Kanana Open License | Hugging Face |
| Whisper (variantes de OpenAI) | no disponible en la información | no disponible | ASR multilingüe | MIT (según versiones) | no disponible en la información |
| Alternativas ASR coreanas on-device | no disponible | no disponible | ASR | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano en transcripción (`--lang ko`); el prompt de diarización admite coreano e inglés, pero no se documenta ASR en otros idiomas.
- La salida no incluye puntuación y puede contener errores puntuales (palabras corruptas o duplicadas).
- En diarización, una interjección breve de otro hablante puede fusionarse con la línea del hablante principal.
- En grabaciones más largas que la ventana (120 s por defecto), los identificadores `speaker_N` solo son consistentes dentro de cada bloque, aunque los timestamps se mantienen continuos.
- El codificador de visión del modelo base no está incluido, por lo que no hay capacidades visuales en este paquete.
- La licencia Kanana Open License es no estándar; el uso comercial requiere revisar sus términos, ya que el modelo está marcado como `license: other`.
- El rendimiento está medido en un dispositivo concreto (Galaxy Z Fold8 Ultra) y solo CPU; en hardware inferior el RTF puede degradarse.
- `decoder.so` está compilado para Android aarch64; otros targets requieren recompilación manual.
- No se documentan sesgos específicos ni tasas de alucinación medidas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revisión del modelo base citada: `5112669c1f031c13c2e648c23fdaaa6e33ad88e3`
- llama.cpp (runtime subyacente): https://github.com/ggml-org/llama.cpp
- Termux: https://termux.dev
- No se han encontrado en la información disponible papers, blogs ni demos adicionales.
