# myjellylabs/Swan-1.0

## Resumen

Swan 1.0 es un modelo de texto a voz (TTS) de pesos abiertos desarrollado por MyJellyLabs, con 2.290.004.544 parametros (aproximadamente 2,29 mil millones). Forma parte de la serie Bird del autor, junto a Swift 1.0 y Wren 1.0, y se distribuye bajo licencia Apache-2.0. El modelo se construye sobre la arquitectura tokenizer-free de latentes continuos de OpenBMB VoxCPM2, que combina un MiniCPM-4-1B, un modulo LocDiT y un AudioVAE V2 que realiza superresolucion de 16 kHz a 48 kHz.

El objetivo principal de Swan 1.0 es cubrir carencias del checkpoint base en el ambito del hindi, el hinglish y el ingles indio: reduce la tasa de error de palabras (WER) en hindi hasta el 19,70 % en MiniMax-MLS-test, corrige artefactos de inicio de frase y mejora la prosodia del hinglish y del ingles indio. Para ello emplea condicionamiento por metadatos de emocion y estilo de atencion al cliente, repeticion de datos con licencias CC-BY-4.0 y Apache-2.0, y fusion WiSE-FT a 0,80x que preserva las capacidades de diseno de voz en ingles, chino e hindi, ademas de los 30 idiomas base.

El modelo es relevante ahora porque ofrece sintesis de voz a 48 kHz con clonacion zero-shot, diseno de voz mediante descripciones en lenguaje natural y streaming en tiempo real, todo con pesos abiertos y licencia permisiva. Ademas incluye modos de velocidad (fast, balanced y studio) y soporte de despliegue en vLLM-Omni, Nano-vLLM-VoxCPM y llama.cpp-omni, lo que lo hace apto tanto para agentes de voz de baja latencia como para produccion de audio de calidad de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 tokenizer-free de latentes continuos (MiniCPM-4-1B + LocDiT + AudioVAE V2 16 kHz a 48 kHz) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, BF16 (por defecto en Ampere+), GGUF Q8_0 para BaseLM y F16 para acustica (via llama.cpp-omni); se desaconseja Q4_K_M en utterances largas |
| Idiomas soportados | hi, en, zh y multilingue (30 idiomas base heredados de VoxCPM2) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json + audiovae.pth); GGUF via conversion |

## Arquitectura y entrenamiento

Swan 1.0 reutiliza la arquitectura VoxCPM2 de OpenBMB, que no emplea tokenizador discreto sino latentes continuos. El componente linguistico es un MiniCPM-4-1B, seguido de un modulo LocDiT y de un AudioVAE V2 que realiza superresolucion desde 16 kHz hasta 48 kHz, lo que permite generar audio con calidad de estudio. El modelo conserva el layout nativo de safetensors de VoxCPM2, lo que facilita su ejecucion directa en frameworks como vLLM-Omni.

El ajuste fino se centra en hindi, hinglish e ingles indio: se entrena sobre 18 hablantes de hindi de estudio balanceados por genero, 251 hablantes de hinglish y datos limpios de ingles indio (svarah_indian_en), con recorte de silencios inferior a 0,5 s para mitigar artefactos de inicio y desbocamiento del token de fin de secuencia (EOS). Se aplica condicionamiento por metadatos de emocion y estilo de atencion al cliente, repeticion de datos con licencias CC-BY-4.0 y Apache-2.0, y una fusion WiSE-FT a 0,80x para evitar el olvido catastrofico de las capacidades de diseno de voz en ingles, chino e hindi. Cada release incluye una auditoria objetiva anti-olvido con whisper-small que mide CER/WER antes y despues en hindi, hinglish, ingles indio, ingles global, diseno de voz en chino, clonacion zero-shot y espanol.

## Capacidades

- Sintesis de voz a 48 kHz con calidad de estudio mediante latentes continuos y superresolucion AudioVAE V2.
- Diseno de voz multilingue en ingles, chino e hindi: se antepone una descripcion en lenguaje natural entre parentesis ASCII al inicio del texto (por ejemplo, "(warm, natural conversational female Hindi voice)").
- Clonacion de voz zero-shot mediante referencia aislada (`reference_wav_path`) y clonacion por continuacion.
- Streaming en tiempo real por fragmentos de 48 kHz mediante `generate_streaming()`, con streaming unidireccional por trozos de frase.
- Modos de velocidad predefinidos: `fast` (6 pasos, cfg 1,8), `balanced` (8 pasos, cfg 2,0) y `studio` (10 pasos, cfg 2,0).
- Presets de estilo para atencion al cliente: `support_female_hi`, `support_male_hi`, `cheerful_hi`, `empathetic_hi`, `support_indian_en` y `zh_gentle`.
- Soporte multilingue con 30 idiomas base heredados de VoxCPM2, con enfasis en hindi, hinglish, ingles indio, ingles global y chino.
- Auditoria anti-olvido incluida en cada release (`eval_samples/asr_antiforgetting_report.json`).
- No se documenta soporte de tool calling ni de razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atencion al cliente en hindi y hinglish: el modelo incorpora presets como `support_female_hi` y `support_male_hi` y esta ajustado sobre 18 hablantes de hindi y 251 de hinglish, lo que permite gestionar conversaciones de soporte con prosodia natural y sin artefactos de inicio.
- Agentes de voz en tiempo real: el modo `fast` (6 pasos, cfg 1,8) junto con `generate_streaming()` y el despliegue en vLLM-Omni (RTF aproximado de 0,132) posibilitan respuestas de baja latencia en asistentes conversacionales.
- Locucion y narracion en hindi e ingles indio: el modo `studio` (10 pasos) y la salida a 48 kHz permiten generar audio de calidad de estudio para audiolibros, anuncios o contenido editorial.
- Clonacion de voz para marcas o personajes: la clonacion zero-shot con `reference_wav_path` permite replicar una voz concreta a partir de una muestra, util en doblaje, videojuegos o avatares corporativos.
- Diseno de voz sin muestra de referencia: la descripcion en lenguaje natural (por ejemplo, "(A young woman, gentle and sweet voice)" o su equivalente en chino) permite crear voces nuevas para prototipado rapido o produccion.
- Despliegue en edge y CPU: la conversion a GGUF con Q8_0 para el BaseLM y F16 para la parte acustica mediante llama.cpp-omni permite ejecutar el modelo en Apple Silicon o en CPU, util para demos locales y dispositivos sin GPU dedicada.
- Auditoria de calidad y regresion: el informe `asr_antiforgetting_report.json` con whisper-small permite medir CER/WER antes y despues en varios idiomas, lo que sirve para validar actualizaciones del modelo en pipelines de CI.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER en hindi (MiniMax-MLS-test) | 19,70 % | Checkpoint base de VoxCPM2; Swan 1.0 se ajusta para reducirlo |
| RTF en vLLM-Omni | ~0,132 | Servido multiusuario con `/v1/audio/speech` |
| RTF en Nano-vLLM-VoxCPM | ~0,13 | GPU Ampere, Ada y Hopper, una sola GPU |
| Pasos de inferencia | 6 / 8 / 10 | Modos fast, balanced y studio respectivamente |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de texto a voz y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,29 mil millones de parametros en BF16 o FP16 el peso ronda los 4,6 GB, por lo que se estima un consumo de VRAM de aproximadamente 5 a 8 GB segun el modo y el backend.
- GPU recomendadas: Ampere o superior (A100, H100, RTX 4090, RTX 3090) para BF16 nativo; en Tesla T4 (sm_75) es necesario descargar el snapshot y cambiar `"dtype"` a `"float16"` en `config.json` para evitar la emulacion software de BF16.
- Compatibilidad con GPU de consumo: si, el modelo cabe en GPUs de consumo con al menos 8 GB de VRAM en FP16, aunque el rendimiento depende del backend.
- Opciones de despliegue: vLLM-Omni (`vllm serve myjellylabs/Swan-1.0 --omni`), Nano-vLLM-VoxCPM (aceleracion en una sola GPU), llama.cpp-omni para edge, CPU y Apple Silicon (GGUF Q8_0 BaseLM + F16 acustico) y la libreria `voxcpm>=2.0.2` en PyTorch.
- Latencia y throughput: RTF de aproximadamente 0,132 en vLLM-Omni y de aproximadamente 0,13 en Nano-vLLM-VoxCPM en GPUs Ampere, Ada y Hopper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swan 1.0 (MyJellyLabs) | 2,29 B | no disponible | 30 idiomas base (enfasis hi, en, zh) | Apache-2.0 | Hugging Face, vLLM-Omni, llama.cpp-omni |
| VoxCPM2 (OpenBMB) | no disponible (base de Swan 1.0) | no disponible | multilingue | Apache-2.0 | Hugging Face, GitHub |
| Swift 1.0 (MyJellyLabs) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Wren 1.0 (MyJellyLabs) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La informacion disponible no incluye especificaciones detalladas de Swift 1.0 ni de Wren 1.0, mas alla de que forman parte de la misma serie Bird y comparten licencia Apache-2.0. No se dispone de datos de benchmarks comparativos con otros modelos TTS de la competencia.

## Limitaciones y advertencias

- El modelo esta especializado en hindi, hinglish e ingles indio; el rendimiento en otros idiomas depende de las capacidades heredadas de VoxCPM2 y puede degradarse.
- Riesgo de alucinacion acustica y de artefactos de inicio o desbocamiento del token EOS en utterances largas, especialmente con cuantizaciones agresivas como Q4_K_M; se recomienda Q8_0 para el BaseLM en GGUF.
- En GPUs anteriores a Ampere (por ejemplo, Tesla T4 con sm_75) es necesario ajustar manualmente el dtype a float16 para evitar la emulacion software de BF16, lo que puede afectar al rendimiento.
- La clonacion de voz y el diseno de voz pueden emplearse para suplantacion de identidad; es responsabilidad del usuario cumplir la normativa aplicable sobre sintesis de voz y consentimiento.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo se construye sobre pesos de OpenBMB VoxCPM2, por lo que conviene revisar las atribuciones requeridas por dicho proyecto.
- No se documentan sesgos especificos mas alla de los derivados de los datos de entrenamiento (18 hablantes de hindi, 251 de hinglish y datos de ingles indio), lo que puede limitar la diversidad de voces y acentos.
- No dispone de soporte de tool calling ni de razonamiento multi-paso; su uso esta limitado a sintesis de voz.
- El numero de descargas y likes en Hugging Face es cero en el momento de la consulta, lo que indica una adopcion todavia muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Swan-1.0
- Repositorio OpenBMB VoxCPM: https://github.com/OpenBMB/VoxCPM
- Modelo base OpenBMB VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Nano-vLLM-VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
