# debdut/fun-asr-nano-2512-coreml-mixed_4_8_tight

## Resumen

Fun-ASR-Nano-2512 (CoreML ANE `mixed_4_8_tight`) es una exportación optimizada para Apple Neural Engine y Metal del modelo de reconocimiento automático de voz Fun-ASR-Nano-2512, desarrollado originalmente por FunAudioLLM. El paquete, publicado por el usuario debdut, convierte el encoder SAN-M de 70 capas a formato CoreML con cuantización W8A16 y el decodificador Qwen3-0.6B a un formato mixto Q4/Q8 (`mixed_4_8_tight`, 5,50 bits de media), con un tamaño total de 982,95 MB.

El objetivo es ejecutar ASR multilingüe de forma local en hardware Apple (Mac con chip de la serie M, iPhone, iPad) aprovechando la Neural Engine, sin depender de servicios en la nube. Mantiene las capacidades del modelo original: 12 idiomas (chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi), refuerzo de hotwords mediante plantilla de chat de Qwen3 e inyección de contexto. Su relevancia actual radica en que demuestra que un pipeline ASR híbrido encoder-decoder puede caber en menos de 1 GB y alcanzar más de 30x de velocidad en tiempo real sobre ANE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M de 70 capas (CoreML ANE, W8A16) + decoder Qwen3-0.6B cuantizado (mixed_4_8_tight, Q4/Q8 group-64) |
| Parametros totales | No disponible (decoder Qwen3 de 0,6B; total del paquete no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio: max_t=500 frames (~30 s de audio por chunk); contexto de texto del decoder no disponible |
| Tipos de cuantizacion | Encoder W8A16; decoder mixed_4_8_tight (media 5,50 bits, grupos de 64) |
| Idiomas soportados | zh, en, ja, ko, yue, vi, id, th, ms, tl, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (.mlmodelc para encoder), decoder_metal.bin/.json, feature_extractor.safetensors |

## Arquitectura y entrenamiento

La arquitectura es híbrida: un encoder SAN-M (Self-Attention Network con módulos de memoria) de 70 capas dividido en dos ficheros CoreML (`encoder_ane_0.mlmodelc` con las capas 0-34 y `in_dim=560`, y `encoder_ane_1.mlmodelc` con las capas 35-69 más `final_layernorm` y el proyector `linear_1/2`), seguido de un decodificador basado en Qwen3-0.6B. El encoder procesa ventanas de hasta 500 frames (aproximadamente 30 segundos de audio) y el decodificador genera la transcripción con soporte de plantilla de chat para hotwords y contexto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO en el modelo original; la model card de esta exportación no los detalla. La innovación técnica destacable de esta versión es la exportación dual: el encoder se ejecuta íntegramente en la Apple Neural Engine en W8A16 y el decoder en Metal con cuantización mixta Q4/Q8 por grupos de 64, lo que reduce el paquete a 982,95 MB manteniendo el soporte multilingüe y de hotwords.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 12 idiomas: chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi.
- Refuerzo de hotwords mediante la plantilla de chat de Qwen3, útil para sesgar el reconocimiento hacia términos específicos del dominio.
- Inyección de contexto para mejorar la transcripción con información previa.
- Procesamiento por chunks de hasta 30 segundos de audio (max_t=500).
- Ejecución local en Apple Neural Engine y Metal, sin conexión a red.
- No se ha documentado soporte de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local en Mac: dictado y transcripción de reuniones en chips de la serie M aprovechando la ANE, con latencia baja y sin enviar audio a la nube.
- Aplicaciones iOS/iPadOS de notas de voz: integración del paquete CoreML en apps nativas para transcribir grabaciones de hasta 30 segundos por chunk en 12 idiomas.
- Subtitulado de contenido multilingüe: generación de subtítulos en inglés, chino, japonés o coreano con el refuerzo de hotwords para nombres propios y jerga técnica.
- Atención al cliente con vocabulario específico: uso de hotwords y contexto para transcribir llamadas con nombres de producto, códigos o terminología de dominio.
- Investigación en ASR eficiente: banco de pruebas para estudiar el impacto de la cuantización mixta Q4/Q8 en WER/CER frente al modelo original.
- Pipelines de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos Apple, con procesamiento 100 % local por privacidad.
- Análisis de audio en entornos sin conectividad: grabaciones de campo en árabe, hindi o tailandés procesadas íntegramente en el dispositivo.

## Benchmarks y rendimiento

Evaluación sobre FLEURS con 8 muestras por idioma (en, hi, th, zh):

| Metrica | Valor |
|---|---|
| Tiempo de carga (primera compilación ANE) | 37,215 s |
| RTFx global | 32,56x |
| Inglés (en) WER / CER | 3,85 % / 1,09 % (33,64x RTFx) |
| Chino (zh) CER | 15,74 % (45,71x RTFx) |
| WER / CER global | 68,38 % / 60,36 % |

El WER/CER global elevado (68,38 % / 60,36 %) indica que el rendimiento en hindi y tailandés es muy inferior al de inglés y chino en esta evaluación reducida de 8 muestras por idioma. No se han publicado resultados comparativos con el modelo original en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: 982,95 MB, por lo que cabe en dispositivos Apple con varios GB de memoria unificada.
- Ejecución en Apple Neural Engine (encoder) y Metal (decoder); requiere hardware Apple con ANE (chips de la serie M, A-series recientes).
- No está diseñado para GPU NVIDIA ni para ejecución en CPU x86; no hay versiones GGUF ni ONNX en este repositorio.
- Despliegue mediante CoreML en macOS/iOS; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Tiempo de carga inicial de 37,215 s por compilación de la ANE; throughput medido de 32,56x RTFx global.
- VRAM/RAM exacta no disponible; el tamaño del paquete sugiere que funciona en dispositivos con al menos 4-8 GB de memoria unificada, aunque no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (CoreML, esta versión) | Decoder 0,6B + encoder SAN-M | ~30 s por chunk | 12 | Apache 2.0 | CoreML + Metal |
| Fun-ASR-Nano-2512 (original) | No disponible | No disponible | 12 | Apache 2.0 | No disponible |
| Whisper large-v3 | 1,55B | 30 s | ~99 | MIT | PyTorch/GGUF/ONNX |
| Whisper small | 244M | 30 s | ~99 | MIT | PyTorch/GGUF/ONNX |

La ventaja de esta exportación frente a Whisper es la ejecución nativa en ANE con un paquete inferior a 1 GB y soporte de hotwords/contexto; Whisper ofrece más idiomas y mayor ecosistema de despliegue (GGUF, ONNX). No hay datos de benchmarks comparativos directos en la información disponible.

## Limitaciones y advertencias

- El WER/CER global de 68,38 % / 60,36 % en FLEURS es muy alto; el rendimiento en hindi y tailandés es pobre en la evaluación publicada.
- La evaluación se basa en solo 8 muestras por idioma, por lo que las cifras tienen alta varianza y no son concluyentes.
- Ventana de audio limitada a ~30 segundos por chunk (max_t=500); audios más largos requieren segmentación externa.
- Requiere hardware Apple con Neural Engine; no es portable a GPU NVIDIA ni CPU x86 sin reexportación.
- Tiempo de carga inicial de 37,2 s por compilación de la ANE, inaceptable en escenarios de arranque frecuente.
- No se documentan sesgos específicos, pero al ser una cuantización agresiva (media 5,50 bits) puede degradar la precisión respecto al modelo original.
- Riesgo de alucinación en segmentos de audio con ruido o silencio no cuantificado en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo original y esta exportación no incluyen garantías ni evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de mantenimiento o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/fun-asr-nano-2512-coreml-mixed_4_8_tight
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Organización FunAudioLLM: https://huggingface.co/FunAudioLLM
