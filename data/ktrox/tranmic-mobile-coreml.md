# KTrox/tranmic-mobile-coreml

## Resumen

TranMic Mobile CoreML es un repositorio de pesos que agrupa cinco paquetes de modelos CoreML compilados para la app iOS TranMic Mobile (iOS 26, Apple Neural Engine). El autor es KTrox y el repositorio no contiene un modelo único, sino un conjunto de redes de voz y audio empaquetadas en archivos AppleArchive `.aar` comprimidos con LZFSE, que la aplicación descarga y descomprime en el primer arranque.

El conjunto cubre cinco funciones: mejora de voz y detección de actividad de habla (pack `iso`), bloqueo de voz del propietario y extracción de hablante objetivo (pack `voxlock`), conversión de voz en tiempo real a 24 kHz (pack `vc`), síntesis de voz con clonación offline (pack `tts`) y reconocimiento automático de habla chino-inglés basado en Qwen3-ASR 0.6B (pack `asr`).

Es relevante para desarrolladores de iOS que necesitan una cadena completa de procesamiento de voz offline ejecutada en el Neural Engine, con verificación SHA-256 y extracción nativa mediante `AppleArchive` sin dependencias de terceros. El tamaño total del repositorio es de 3,7 GB, aunque la descarga comprimida de los cinco paquetes suma 913,84 MB y el espacio extraído 974,50 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes neuronales CoreML (DFNet3, Silero VAD, SmartTurn, VoxLock, CAM++, MeanVC2 DiT, HiFT, Qwen3-ASR, MOSS-TTS); no disponible la arquitectura individual de cada submodelo |
| Parametros totales | No disponible en agregado; Qwen3-ASR 0.6B y MOSS-TTS-Nano-100M como referencias explícitas |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Embeddings int8 (`qwen3_asr_embed_int8.bin`); cuantización de los demás grafos no disponible |
| Idiomas soportados | Reconocimiento de habla chino e inglés (Qwen3-ASR); el resto de módulos no especifican idioma |
| Licencia | Apache-2.0 (con licencias upstream MIT y Apache-2.0) |
| Formato de pesos | `.mlmodelc` compilado para CoreML, empaquetado en `.aar` (AppleArchive LZFSE, bloques de 4 MB) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: distribuye pesos CoreML convertidos desde proyectos open source. Los cinco paquetes son: `iso` (DPDFNet16k, DeepFilterNet3_48k, SileroVAD, SmartTurnV32), `voxlock` (VoxLockEnroll, VoxLockChunk, CAMPlusPlus), `vc` (FastU2pp80ms, MeanVC2DiT40ms, Vocos16kNoISTFT40ms, MelBWE16to24k, CausalHiFT24kNoISTFT), `tts` (MossTTSGlobalMLState, MossTTSLocalFused, MossAudioDecoderMLState) y `asr` (Qwen3ASREncoder, Qwen3ASRDecoderMLState, `qwen3_asr_embed_int8.bin`).

Las innovaciones técnicas documentadas son de despliegue más que de entrenamiento: uso de `MLState` para estado recurrente en el decodificador de ASR y en el TTS, fusión de tres llamadas en el Neural Engine para la síntesis, vocoder causal HiFT a 24 kHz, adaptador causal de superresolución de mel de 16 a 24 kHz, predicción causal de F0 fusionada de Fun-CosyVoice3, y conversión de voz en flujo con ventanas de 40 ms y 80 ms. No se documentan volúmenes de tokens, composición de datasets ni etapas de RLHF o DPO.

## Capacidades

- Mejora de voz en streaming a 16 kHz y 48 kHz con DPDFNet y DeepFilterNet3.
- Detección de actividad de voz (Silero VAD) y detección semántica de fin de turno (SmartTurn v3.2).
- Extracción de hablante objetivo y bloqueo de voz del propietario (VoxLock) con verificación biométrica CAM++ (3D-Speaker).
- Conversión de voz en tiempo real con ventanas de 40 ms y 80 ms y salida a 24 kHz.
- Superresolución de mel de 16 kHz a 24 kHz y vocoder neuronal causal HiFT.
- Síntesis de voz offline con clonación, mediante MOSS-TTS-Nano-100M con estado `MLState`.
- Reconocimiento automático de habla bilingüe chino-inglés con Qwen3-ASR 0.6B.
- Ejecución íntegra en Apple Neural Engine en dispositivos iOS 26, sin conexión a red tras la primera descarga.
- Verificación de integridad por SHA-256 en streaming con `CryptoKit` y extracción atómica con `AppleArchive`.

## Casos de uso

- Transcripción offline bilingüe chino-inglés en apps de notas de voz: el pack `asr` con Qwen3-ASR 0.6B permite dictado sin conexión en el Neural Engine, evitando enviar audio a servidores.
- Llamadas y reuniones con cancelación de ruido: los módulos DPDFNet16k y DeepFilterNet3_48k procesan audio en streaming y reducen ruido de fondo antes de la codificación o el ASR.
- Segmentación de turnos en asistentes conversacionales: SileroVAD y SmartTurn v3.2 detectan el final de intervención del usuario, lo que reduce latencia percibida en diálogos multi-turno.
- Autenticación por voz en el dispositivo: VoxLock y CAM++ permiten enrolar y verificar la voz del propietario localmente, sin almacenar el voiceprint en servidor.
- Anonimización o transformación de voz en tiempo real: el pack `vc` con MeanVC2DiT40ms y CausalHiFT24kNoISTFT convierte la voz del usuario con latencia de ventana de 40 ms, útil en llamadas o grabaciones.
- Lectura de texto a voz con voz clonada offline: el pack `tts` con MOSS-TTS-Nano-100M sintetiza voz en el dispositivo, adecuado para accesibilidad y lectura de contenidos sin red.
- Extracción de una voz concreta en grabaciones con múltiples hablantes: VoxLockChunk aísla al hablante objetivo antes de pasar el audio al ASR o al módulo de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: iOS 26 con Apple Neural Engine; los grafos son `.mlmodelc` compilados para CoreML, no ejecutables en GPU NVIDIA ni CPU x86.
- Almacenamiento: 913,84 MB de descarga comprimida y 974,50 MB extraídos para los cinco paquetes; el repositorio completo ocupa 3,7 GB.
- Memoria: no disponible; el tamaño de cada grafo individual no se detalla, aunque el pack `asr` extrae 638,71 MB y el `tts` 157,64 MB.
- GPU recomendadas: no aplica; el despliegue es en Neural Engine de iPhone/iPad compatibles con iOS 26.
- Opciones de despliegue: app iOS nativa con `AppleArchive` y `CryptoKit`; verificación en macOS con `aa extract -i packs/pack_iso.aar -d /tmp/verify_iso`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño de ventanas de 40 ms y 80 ms en el módulo `vc` sugiere procesamiento en tiempo real, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranMic Mobile CoreML (este repositorio) | Conjunto de modelos CoreML para voz y audio en iOS | No disponible en agregado; Qwen3-ASR 0.6B y MOSS-TTS-Nano-100M como componentes | No disponible | Apache-2.0 | Hugging Face, formato `.aar`/`.mlmodelc` |
| Qwen3-ASR 0.6B (componente upstream) | ASR | 0.6B | No disponible | Apache-2.0 | Hugging Face, pesos originales |
| MOSS-TTS-Nano-100M (componente upstream) | TTS | 100M | No disponible | Apache-2.0 | Hugging Face, pesos originales |
| Silero VAD (componente upstream) | VAD | No disponible | No disponible | MIT | GitHub y Hugging Face |

No se dispone de datos de benchmarks ni de comparativas de rendimiento entre este paquete y alternativas equivalentes de voz en iOS.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; es un conjunto de redes de audio y voz para una app iOS concreta.
- Dependencia fuerte de plataforma: los `.mlmodelc` requieren CoreML y Apple Neural Engine en iOS 26; no hay pesos en safetensors ni GGUF para otros entornos.
- El repositorio no incluye voiceprints, bancos de voces ni grabaciones de referencia; cualquier función de clonación o bloqueo de voz requiere que el usuario aporte su propia referencia.
- El ASR está documentado para chino e inglés; el rendimiento en otros idiomas no está disponible.
- Riesgo de alucinación en la transcripción de Qwen3-ASR y en la síntesis de MOSS-TTS no cuantificado en la documentación.
- La licencia agregada es Apache-2.0, pero cada componente mantiene su licencia upstream (MIT en Silero VAD y Vocos, Apache-2.0 en el resto); conviene revisar cada una para uso comercial.
- Los módulos de conversión de voz y bloqueo de voz implican tratamiento de datos biométricos; el cumplimiento normativo (RGPD, consentimiento) recae en la aplicación que los integre.
- No se documentan límites de longitud de audio, latencia máxima ni consumo energético en dispositivos concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KTrox/tranmic-mobile-coreml
- Qwen3-ASR (upstream): https://huggingface.co/Qwen/Qwen3-ASR
- MOSS-TTS (upstream): https://huggingface.co/OpenMOSS/MOSS-TTS
- Silero VAD (upstream): https://github.com/snakers4/silero-vad
- 3D-Speaker CAM++ (upstream): https://huggingface.co/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Vocos (upstream): https://github.com/charactr-platform/vocos
