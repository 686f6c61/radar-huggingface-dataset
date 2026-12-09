# DanielCCCC1/Fun-ASR-Nano-ANE

## Resumen

Fun-ASR-Nano-ANE es una conversión comunitaria a Core ML del codificador (encoder) y el adaptador del modelo de reconocimiento de voz Fun-ASR-Nano, desarrollado originalmente por Tongyi Lab / FunAudioLLM y distribuido en formato GGUF. Esta versión, publicada por el usuario DanielCCCC1, no es un reconocedor de voz autónomo: contiene únicamente el encoder y el adaptador exportados para ejecutarse sobre la Apple Neural Engine (ANE) de los chips Apple Silicon, y se integra en la aplicación de transcripción Stet, que gestiona el decodificador Qwen3 a través de llama.cpp con backend Metal.

El modelo resuelve un problema muy concreto: acelerar la parte de codificación acústica de Fun-ASR-Nano en hardware Apple sin renunciar al decodificador existente. La conversión emplea coremltools 9.0 con cuantización de paleta uniforme de 8 bits (LUT8) sobre los pesos elegibles, lo que reduce la memoria neural atribuida de 1303 MiB (versión FP16) a 612 MiB en un M4 Pro, según la validación del autor. El paquete fuente LUT8 ocupa 235.801.560 bytes y el repositorio completo 0,7 GB.

La relevancia actual reside en que permite ejecutar ASR de calidad en portátiles y equipos de sobremesa Apple sin GPU dedicada, manteniendo el decodificador en GGUF Q4_K_M. No se realizó ningún entrenamiento ni ajuste fino: la conversión cambia el formato de ejecución y la disposición del grafo, pero no los pesos preentrenados. Soporta chino, inglés y japonés, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder y adaptador de Fun-ASR-Nano exportados a Core ML (ML Program, LUT8); decodificador Qwen3-0.6B en GGUF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (buckets de frames: 64, 128, 256, 512) |
| Tipos de cuantizacion | LUT8 (paleta uniforme de 8 bits, umbral de peso 2048) en el encoder; Q4_K_M en el decodificador Qwen3-0.6B |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (encoder y adaptador) + GGUF (decodificador Qwen3-0.6B Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Fun-ASR-Nano, un sistema ASR compuesto por un encoder acústico y un decodificador basado en Qwen3-0.6B. En esta conversión solo se exporta el encoder y el adaptador a formato Core ML, con un contrato de interfaz denominado `nano-gguf-ane-v1-buckets`. El grafo recibe tres entradas (`positioned_features`, `valid_mask`, `attention_bias`) y produce `audio_embeds` con forma `[1, 1024, 1, frames]`. El host (la aplicación Stet) se encarga de las características de frontend, la codificación posicional, las máscaras y el recorte de longitud. El grafo no es intercambiable con un encoder CTC de SenseVoice.

No hubo entrenamiento ni ajuste fino. La exportación se realizó con coremltools 9.0, torch 2.9.0, gguf 0.19.0 y numpy 2.5.5, usando los scripts de conversión de Stet. Tras la exportación, coremltools aplicó una cuantización de paleta uniforme de 8 bits sobre los pesos elegibles con umbral 2048, sin modificar la precisión de las activaciones ni la interfaz del modelo. El repositorio distribuye intencionadamente solo el `.mlpackage` fuente, sin `.mlmodelc` específicos de dispositivo: Stet compila localmente en el equipo del usuario y prepara los cuatro buckets de longitud en la ruta de instalación final.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, inglés y japonés, como parte del pipeline Fun-ASR-Nano.
- Codificación acústica acelerada por la Apple Neural Engine mediante Core ML.
- Integración con el decodificador Qwen3-0.6B Q4_K_M a través de llama.cpp con backend Metal.
- Procesamiento por buckets de frames (64, 128, 256, 512) para adaptar la longitud de la entrada.
- Verificación de integridad mediante SHA-256 de cada archivo del manifiesto y del encoder fuente.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo: es un componente de un pipeline ASR.
- No incluye VAD ni encoder de fallback CPU; estos siguen siendo descargas GGUF separadas.

## Casos de uso

- Transcripción local en portátiles Apple Silicon: el encoder se ejecuta en la ANE y el decodificador en Metal, permitiendo dictado y transcripción sin conexión en equipos M1/M2/M3/M4 con macOS 15 o superior.
- Subtitulado de reuniones y clases en chino, inglés o japonés: el pipeline completo permite transcribir audio de forma privada, sin enviar datos a servicios en la nube, aprovechando los buckets de 64 a 512 frames para distintas duraciones.
- Integración en la aplicación Stet: los usuarios de esta herramienta pueden importar el repositorio en los ajustes de transcripción y activar la aceleración por ANE manteniendo los assets GGUF estándar de CPU como respaldo.
- Investigación sobre eficiencia energética en ASR: la reducción de 1303 MiB a 612 MiB de memoria neural en M4 Pro permite medir el impacto de la cuantización LUT8 en el consumo y la latencia frente a la versión FP16.
- Desarrollo de asistentes de voz embebidos: al ejecutarse localmente y con licencia Apache-2.0, puede integrarse en aplicaciones de escritorio macOS que requieran transcripción en tiempo real sin dependencias externas.
- Evaluación comparativa de backends: útil para comparar la precisión y latencia de la ANE frente a CPU/GPU en el mismo modelo base, dado que el autor reporta transcripciones idénticas en 12 clips cortos de mandarín con ambos encoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una validación cualitativa: en un M4 Pro con macOS 27.2.1, el encoder caliente consume 612 MiB de memoria neural frente a 1303 MiB de la versión FP16, y ambos encoders produjeron transcripciones idénticas en 12 clips cortos de mandarín (11 sintetizados y una grabación original). No hay datos de WER, latencia ni throughput.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon (M1 o superior); requiere macOS 15 o superior.
- Memoria neural: aproximadamente 612 MiB para el encoder LUT8 caliente en M4 Pro (frente a 1303 MiB en FP16).
- Almacenamiento: repositorio de 0,7 GB; el paquete fuente LUT8 ocupa 235.801.560 bytes.
- Decodificador: Qwen3-0.6B en GGUF Q4_K_M, ejecutado mediante llama.cpp con Metal.
- No cabe en GPU consumer NVIDIA ni en CPU x86: es exclusivo de Apple Silicon.
- Despliegue: aplicación Stet con la implementación ANE compatible (PR #236 del repositorio de Stet); no se distribuye `.mlmodelc` precompilado.
- La primera preparación (compilación local del `.mlpackage` y generación de los cuatro buckets) puede tardar varios minutos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Fun-ASR-Nano-ANE (esta ficha) | no disponible | no disponible (buckets 64-512 frames) | zh, en, ja | Apache-2.0 | Core ML + GGUF / Apple Silicon |
| Fun-ASR-Nano-GGUF (modelo base) | no disponible | no disponible | zh, en, ja | Apache-2.0 | GGUF / CPU, GPU |
| Fun-ASR-Nano-2512 (upstream) | no disponible | no disponible | zh, en, ja | Apache-2.0 | pesos originales / varios |
| Whisper (variantes) | 39M-1.55B | 30 s de audio | multilingue | MIT | varios / CPU, GPU, ANE via conversiones |

La comparación con Whisper es orientativa: no se dispone de datos de rendimiento de Fun-ASR-Nano en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un reconocedor de voz autónomo: solo contiene encoder y adaptador; requiere el decodificador Qwen3 y la aplicación Stet.
- No es una versión oficial de FunAudioLLM; es una conversión comunitaria sin entrenamiento ni ajuste fino.
- Validación limitada: solo se probaron 12 clips cortos de mandarín en un M4 Pro; otros chips, grabaciones largas y precisión multilingüe requieren evaluación independiente.
- El grafo no es intercambiable con un encoder CTC de SenseVoice.
- Requiere macOS 15+ y Apple Silicon; no funciona en otros sistemas.
- La primera preparación puede tardar varios minutos y debe mantenerse el equipo inactivo en transcripción.
- Riesgo de alucinación y errores propios del modelo ASR subyacente; no se han publicado evaluaciones de sesgo.
- Aunque la licencia es Apache-2.0, deben respetarse los avisos de atribución de `LICENSE` y `NOTICE` y el crédito a Tongyi Lab / FunAudioLLM.
- El repositorio no incluye `.mlmodelc` específicos de dispositivo; la compilación local es obligatoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanielCCCC1/Fun-ASR-Nano-ANE
- Modelo base GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Modelo upstream: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Implementación ANE de Stet (PR #236): https://github.com/DengNaichen/Stet/pull/236
- Scripts de conversión: https://github.com/DengNaichen/Stet/tree/088ad48/scripts/funasr-nano-ane
