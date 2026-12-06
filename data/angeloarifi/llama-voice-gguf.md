# angeloarifi/llama-voice-gguf

## Resumen

llama-voice-gguf es un paquete de modelos preconvertidos a formato GGUF para el motor de voz ArifiLabs/llama-voice.cpp, una implementación en C++20 sobre ggml que unifica síntesis de voz (TTS), reconocimiento de voz (STT), detección neuronal de actividad de voz (VAD), detección de palabra de activación (wake-word), biometría de hablante y diarización sin dependencias de Python en tiempo de ejecución. El repositorio, publicado por el usuario angeloarifi, no contiene un modelo único entrenado desde cero, sino una colección de conversiones de pesos de terceros con licencias permisivas (MIT y Apache-2.0) empaquetadas para su uso directo con la CLI del motor.

El paquete reúne siete archivos que cubren el stack de voz completo: Silero VAD v5 (1,2 MiB) para detección de actividad de voz, openWakeWord (4,7 MiB) para wake-word en streaming, Wespeaker ResNet34-LM (12,7 MiB) para verificación de hablante de 256 dimensiones, tres variantes cuantizadas de Whisper Tiny (Q5_0 de 36,9 MiB, Q8_0 de 42,8 MiB y F16 de 75,4 MiB) para STT en 99 idiomas, y Kokoro-82M en F16 (216 MiB) para TTS multilingüe con 54 voces embebidas. El tamaño total del repositorio es de 0,4 GB y el recuento de parámetros reportado en safetensors (97.325.144) corresponde a la suma agregada de los componentes, no a una red única.

Su relevancia actual reside en la posibilidad de desplegar una pila de voz completa en producción sin runtime de Python, con huella de memoria reducida y checksums SHA-256 publicados para verificación de integridad. Está pensado para entornos embebidos, aplicaciones de escritorio y despliegues en el borde donde el coste de un stack Python (PyTorch, transformers, etc.) resulta prohibitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: VAD neuronal (Silero), wake-word (openWakeWord), ResNet34 (Wespeaker), transformer encoder-decoder (Whisper Tiny), TTS (Kokoro-82M); runtime ggml/C++20 |
| Parametros totales | 97.325.144 (suma agregada de todos los componentes del pack) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio; Whisper Tiny usa ventanas de 30 s) |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 (Whisper Tiny); F16 (Wespeaker, Kokoro); pesos nativos en Silero y openWakeWord |
| Idiomas soportados | STT: 99 idiomas (Whisper Tiny); TTS: 9 idiomas (Kokoro-82M); resto de componentes: independientes del idioma |
| Licencia | Apache-2.0 (repo); componentes individuales MIT y Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: es un pack de conversiones GGUF de pesos upstream. Cada componente conserva la arquitectura de su modelo original: Silero VAD v5 es una red neuronal ligera para detección de voz con barge-in; openWakeWord es un detector en streaming que incluye el modelo hey_jarvis y otros cuatro; Wespeaker ResNet34-LM produce embeddings de hablante de 256 dimensiones para verificación, enrollment y diarización; Whisper Tiny es un transformer encoder-decoder de OpenAI para transcripción con marcas de tiempo y exportación a SRT/VTT; y Kokoro-82M es un modelo TTS de 82 millones de parámetros con 54 voces embebidas y soporte para 9 idiomas.

La innovación técnica no está en el entrenamiento sino en el empaquetado y el runtime: llama-voice.cpp implementa el motor en C++20 sobre ggml, sin dependencias de Python, y la CLI permite descargar presets individuales o el starter-pack completo con un solo comando. No se dispone de información sobre datasets, número de tokens de entrenamiento ni procesos de RLHF/DPO en la información proporcionada, ya que corresponden a los modelos upstream y no se detallan en la model card de este repositorio.

## Capacidades

- Síntesis de voz (TTS) multilingüe con Kokoro-82M: 54 voces embebidas y 9 idiomas.
- Reconocimiento de voz (STT) en 99 idiomas con Whisper Tiny, incluyendo marcas de tiempo y exportación a SRT/VTT.
- Detección neuronal de actividad de voz (VAD) con Silero VAD v5, con soporte de barge-in y 207x tiempo real en CPU según la model card.
- Detección de palabra de activación (wake-word) en streaming con openWakeWord (hey_jarvis y otros cuatro).
- Verificación de hablante, enrollment y diarización con Wespeaker ResNet34-LM (embeddings de 256 dimensiones).
- Ejecución sin runtime de Python gracias al motor C++20 sobre ggml.
- Descarga selectiva de componentes mediante la CLI (presets individuales o starter-pack).
- Verificación de integridad mediante checksums SHA-256 publicados.

## Casos de uso

- Asistentes de voz en el borde: combinación de openWakeWord, Silero VAD, Whisper Tiny y Kokoro-82M para construir un asistente por voz completo que corre íntegramente en CPU sin Python, adecuado para dispositivos embebidos y Raspberry Pi.
- Transcripción de reuniones con diarización: Whisper Tiny genera la transcripción con marcas de tiempo y Wespeaker ResNet34-LM separa a los hablantes, permitiendo actas automáticas con atribución de intervenciones.
- Subtitulado automático de vídeo: la exportación nativa a SRT/VTT de Whisper Tiny facilita integrar el modelo en pipelines de postproducción para generar subtítulos en 99 idiomas.
- Atención al cliente telefónica: el VAD de Silero gestiona el barge-in y la detección de turno, mientras Whisper y Kokoro cubren la transcripción y la respuesta hablada, con Wespeaker para identificar clientes recurrentes.
- Control por voz de aplicaciones de escritorio: la wake-word en streaming y la baja huella de memoria (menos de 5 MiB para wake-word y VAD) permiten mantener el detector siempre activo sin consumo apreciable de VRAM.
- Lectura de textos largos (accesibilidad): Kokoro-82M en F16 (216 MiB) sintetiza voz de calidad de estudio en 9 idiomas para lectores de pantalla y aplicaciones de accesibilidad, con despliegue local sin dependencias de la nube.
- Verificación biométrica en autenticación: los embeddings de 256 dimensiones de Wespeaker permiten enrollment y verificación de hablante en aplicaciones de banca o control de acceso con procesamiento local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona una cifra de rendimiento para Silero VAD v5 (207x tiempo real en CPU y 0 VRAM), que se recoge en la tabla de especificaciones pero no constituye una comparativa de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, etc.).

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 0,4 GB en disco; en inferencia, Silero VAD y openWakeWord declaran 0 VRAM (ejecución en CPU), Wespeaker F16 requiere aproximadamente 13 MiB, Whisper Tiny entre 37 y 76 MiB según cuantización, y Kokoro-82M F16 unos 216 MiB. El conjunto cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el motor está optimizado para CPU y no requiere GPU dedicada. Para despliegues de alto throughput se puede usar cualquier GPU moderna (RTX 3060 en adelante, A100, H100) sin que sea un requisito.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU sola.
- Opciones de despliegue: llama-voice.cpp (CLI llama-voice-cli) es el runtime de referencia; al ser formato GGUF, los componentes individuales pueden cargarse también con llama.cpp en la medida en que el runtime soporte las arquitecturas correspondientes.
- Latencia y throughput: Silero VAD declara 207x tiempo real en CPU; no se dispone de cifras de latencia o throughput para el resto de componentes en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| llama-voice-gguf (este pack) | Pack de voz completo (TTS+STT+VAD+wake-word+diarización) | 97,3 M agregados | STT 99 / TTS 9 | Apache-2.0 (repo), MIT/Apache-2.0 (componentes) | GGUF | Sin dependencias de Python; runtime C++20 |
| Whisper (OpenAI), familia completa | STT | 39 M – 1,55 B | 99 | MIT | PyTorch, GGUF (community) | Referencia en STT; el pack incluye solo la variante Tiny |
| Kokoro-82M (hexgrad) | TTS | 82 M | 9 | Apache-2.0 | PyTorch, GGUF | Modelo TTS de referencia en tamaño pequeño; incluido en el pack |
| Piper (rhasspy) | TTS | Variable (VITS) | Decenas | MIT | ONNX | Alternativa TTS ligera para el borde; no incluye STT ni diarización |

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado por el autor: es un pack de conversiones de pesos de terceros; los méritos y limitaciones corresponden a los modelos upstream.
- Whisper Tiny es la variante más pequeña de la familia Whisper y presenta una tasa de error notablemente superior a las variantes medium o large, especialmente en audio con ruido o acentos marcados; no es adecuado para transcripción de alta precisión en producción sin validación previa.
- Kokoro-82M, pese a su calidad, es un modelo TTS pequeño: puede presentar artefactos en textos largos, nombres propios y idiomas con poca representación en sus 9 idiomas soportados.
- El recuento de parámetros reportado (97,3 M) es una suma agregada de componentes heterogéneos y no debe interpretarse como el tamaño de una red única.
- No se detallan sesgos conocidos, riesgos de alucinación específicos ni evaluaciones de robustez en la información proporcionada; deben consultarse las model cards de cada modelo upstream.
- La licencia del repositorio es Apache-2.0, pero cada componente conserva su licencia original (MIT o Apache-2.0); es responsabilidad del integrador verificar el cumplimiento en uso comercial, especialmente en lo relativo a las voces de Kokoro y a los modelos de wake-word.
- El proyecto depende del runtime llama-voice.cpp de ArifiLabs; la madurez, el soporte y la hoja de ruta del motor condicionan la viabilidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; conviene auditar los checksums SHA-256 antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/angeloarifi/llama-voice-gguf
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Silero VAD: https://github.com/snakers4/silero-vad
- openWakeWord: https://github.com/dscripka/openWakeWord
- Wespeaker: https://github.com/wenet-e2e/wespeaker
- Whisper Tiny: https://huggingface.co/openai/whisper-tiny
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
