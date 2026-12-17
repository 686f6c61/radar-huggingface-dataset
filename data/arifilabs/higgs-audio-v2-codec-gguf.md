# ArifiLabs/Higgs-Audio-V2-Codec-GGUF

## Resumen

Higgs Audio V2 Codec GGUF es una conversión a formato GGUF del tokenizador de audio `bosonai/higgs-audio-v2-tokenizer` de Boson AI, realizada por ArifiLabs para su runtime nativo en C++20/ggml llamado `llama-voice.cpp`. El repositorio agrupa dos componentes complementarios: un vocoder DAC de 24 kHz y 8 codebooks (decoder) que reconstruye audio a partir de tokens discretos, y un encoder que combina DAC acústico con HuBERT semántico a 16 kHz para convertir clips de voz en perfiles reutilizables `.voice`.

El problema que resuelve es la dependencia de Python y PyTorch en pipelines de síntesis de voz neuronales: el decoder `higgs-dac-decoder-f16.gguf` ocupa 42,7 MiB, alcanza 282,5x tiempo real en Vulkan con una correlación coseno de 0,99986 frente a la referencia F32, y es compartido por los modelos TTS `OmniVoice-GGUF` (más de 600 idiomas) y `Reverb-TTS-GGUF`, ambos de ArifiLabs. El encoder `higgs-codec-encoder-f16.gguf` (316,5 MiB) habilita clonación zero-shot de voz a partir de clips limpios de 5 a 15 segundos.

El modelo base tiene 163.087.744 parámetros según los metadatos del Hub y el repositorio completo ocupa aproximadamente 0,5 GB. Es relevante porque demuestra que un codec neuronal de audio de calidad de producción puede ejecutarse íntegramente en C++ sobre `ggml`, sin stack Python, integrándose en aplicaciones locales y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio: decoder DAC (24 kHz, 8 codebooks) y encoder DAC acustico + HuBERT semantico (16 kHz, RVQ) |
| Parametros totales | 163.087.744 (metadatos del Hub, conjunto del tokenizador base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 y F32 (GGUF) |
| Idiomas soportados | no disponible (el codec es independiente del idioma; los modelos TTS que lo usan cubren mas de 600 idiomas) |
| Licencia | Boson Higgs Audio 2 Community License (basada en Meta Llama 3 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El componente decoder es un vocoder DAC (Descript Audio Codec) de 24 kHz que opera sobre 8 codebooks de tokens discretos generados por los modelos TTS. El componente encoder combina un codificador acústico DAC con un codificador semántico HuBERT a 16 kHz y cuantización vectorial residual (RVQ), produciendo representaciones compactas que se almacenan como perfiles `.voice` para clonación zero-shot. La conversión a GGUF se realizó mediante los scripts `tools/convert_reverb_gguf.py` y `tools/convert_higgs_encoder_gguf.py` del repositorio `ArifiLabs/llama-voice.cpp`, y la inferencia nativa se implementa en `src/models/higgs_dac.cpp` y `src/models/higgs_encoder.cpp`.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO en el modelo original `bosonai/higgs-audio-v2-tokenizer`. La innovación técnica destacable de esta conversión es la paridad numérica verificada con la referencia F32 (correlación coseno de 0,99986 en el decoder F16) manteniendo una velocidad de 282,5x tiempo real en Vulkan y cero dependencias de Python o PyTorch.

## Capacidades

- Reconstrucción de audio a 24 kHz a partir de 8 codebooks de tokens Higgs Audio V2 (vocoder DAC).
- Codificación de clips de voz limpios de 5 a 15 segundos en perfiles `.voice` reutilizables para clonación zero-shot.
- Codificación acústica DAC y semántica HuBERT con RVQ a 16 kHz.
- Inferencia nativa en C++20 sobre `ggml`, sin Python ni PyTorch.
- Aceleración por Vulkan (282,5x tiempo real en el decoder F16).
- Integración directa con los modelos TTS `OmniVoice-GGUF` (más de 600 idiomas) y `Reverb-TTS-GGUF`.
- No es un modelo de lenguaje: no realiza generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Síntesis de voz local sin Python: usar `llama-voice-cli` con `OmniVoice-GGUF` y `higgs-dac-decoder-f16.gguf` para generar audio WAV a partir de texto en aplicaciones de escritorio o servidores sin stack Python, aprovechando el runtime C++ nativo.
- Clonación zero-shot de voz: codificar un clip de referencia de 5 a 15 segundos con `higgs-codec-encoder-f16.gguf` para obtener un perfil `.voice` y reutilizarlo en síntesis posteriores con el mismo hablante.
- Integración en pipelines de accesibilidad: generar locuciones en más de 600 idiomas con `OmniVoice-GGUF` y el vocoder compartido para lectores de pantalla o sistemas de texto a voz embebidos.
- Despliegue en dispositivos con recursos limitados: el decoder F16 de 42,7 MiB cabe en memoria de GPUs integradas o sistemas embebidos con Vulkan, permitiendo TTS neuronal en tiempo real sin GPU dedicada.
- Evaluación y conversión de modelos de audio: usar el decoder F32 (85,2 MiB) como referencia bit-exacta para validar conversiones GGUF propias o comparar calidad frente a la implementación original en PyTorch.
- Investigación en codecs neuronales: emplear el encoder y el decoder como banco de pruebas reproducible en C++ para estudiar cuantización RVQ, paridad numérica y latencia en distintos backends `ggml`.
- Prototipado de asistentes de voz offline: combinar el cloner `.voice` con los modelos TTS para construir asistentes conversacionales locales con voz personalizada y sin dependencias de red.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del autor:

| Metrica | Valor |
|---|---|
| Velocidad del decoder F16 en Vulkan | 282,5x tiempo real |
| Paridad del decoder F16 frente a F32 | Correlación coseno de 0,99986 |
| Paridad del decoder F32 | Bit-exacta frente a la referencia |
| Tamano del decoder F16 | 42,7 MiB |
| Tamano del decoder F32 | 85,2 MiB |
| Tamano del encoder F16 | 316,5 MiB |

No se han publicado resultados de benchmarks estandarizados (como MMLU, HumanEval o GSM8K) en la información disponible, al tratarse de un codec de audio y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MiB para el decoder F16 (42,7 MiB de pesos) y aproximadamente 350 MiB para el encoder F16 (316,5 MiB de pesos), más buffers de trabajo de `ggml`.
- GPU recomendadas: cualquier GPU con soporte Vulkan para aceleración; el autor reporta 282,5x tiempo real en Vulkan sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, el decoder F16 cabe holgadamente en cualquier GPU de consumo e incluso en GPUs integradas; el encoder F16 también cabe en GPUs de consumo con 1 GB o más de VRAM.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20/ggml con `llama-voice-cli`), con descarga integrada mediante `--download higgs-dac` y `--download higgs-encoder`.
- Latencia y throughput estimados: 282,5x tiempo real en Vulkan para el decoder F16 según el autor; no se reportan cifras para el encoder ni para backends distintos de Vulkan.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ArifiLabs/Higgs-Audio-V2-Codec-GGUF | Codec de audio GGUF (decoder DAC + encoder HuBERT) | 163.087.744 (tokenizador base) | no aplica | 282,5x RT en Vulkan, cos 0,99986 vs F32 | Boson Higgs Audio 2 Community License | Hugging Face (0 descargas, 0 likes) |
| bosonai/higgs-audio-v2-tokenizer | Tokenizador de audio original (PyTorch) | 163.087.744 | no aplica | no disponible | Boson Higgs Audio 2 Community License | Hugging Face |
| Descript Audio Codec (DAC) | Codec de audio neuronal | no disponible | no aplica | no disponible | MIT (según el proyecto original) | GitHub / Hugging Face |

La comparativa con otros codecs GGUF de audio no está disponible en la información proporcionada. La ventaja diferencial de esta conversión frente al tokenizador original es la ejecución nativa en C++ sin Python ni PyTorch y la paridad numérica verificada; su desventaja es la ausencia de tracción comunitaria (0 descargas y 0 likes en el momento de la consulta).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un codec de audio, los sesgos dependerán del modelo TTS que genere los tokens y de los datos de entrenamiento del tokenizador original.
- Riesgo de alucinación: no aplica en el sentido habitual; el decoder reconstruye audio a partir de tokens y el encoder produce representaciones, sin generación libre de contenido.
- Limitaciones de contexto o idioma: el codec es independiente del idioma, pero los modelos TTS asociados determinan la cobertura lingüística; no se especifican idiomas propios del codec.
- Restricciones de licencia: la Boson Higgs Audio 2 Community License está basada en la Meta Llama 3 Community License y puede imponer condiciones para uso comercial; es necesario revisar el texto completo en el archivo `LICENSE` del repositorio antes de desplegar en producción.
- El encoder está pensado para clips limpios de 5 a 15 segundos; clips más largos o con ruido pueden degradar la calidad del perfil `.voice`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- El runtime `llama-voice.cpp` es un proyecto de ArifiLabs; la estabilidad y el soporte a largo plazo no están garantizados por la información disponible.
- La inferencia acelerada reportada (282,5x tiempo real) se midió en Vulkan; el rendimiento en CPU u otros backends no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Modelo base: https://huggingface.co/bosonai/higgs-audio-v2-tokenizer
- Runtime nativo: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Modelo TTS asociado (OmniVoice-GGUF): https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Modelo TTS asociado (Reverb-TTS-GGUF): https://huggingface.co/ArifiLabs/Reverb-TTS-GGUF
