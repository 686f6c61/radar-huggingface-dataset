# mahwizzzz/Urdu-Streaming-Zipformer-20M

## Resumen

Urdu-Streaming-Zipformer-20M es un modelo de reconocimiento automático del habla (ASR) de tipo streaming desarrollado por el usuario mahwizzzz y publicado en Hugging Face. Se trata de un modelo Zipformer de aproximadamente 20 millones de parámetros, especializado en urdu (con soporte secundario de inglés), diseñado para ser desplegado mediante sherpa-onnx y exportado en formato ONNX. Su propósito es ofrecer transcripción de voz en tiempo real en entornos de bajos recursos.

El modelo parte del checkpoint base `desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small`, un Zipformer streaming entrenado sobre LibriSpeech, que ha sido adaptado al urdu. La arquitectura es un transducer (RNN-T) stateless con encoder Zipformer, lo que permite decodificación incremental por chunks y un consumo de memoria contenido.

Su relevancia radica en la escasez de modelos ASR streaming ligeros para urdu: la mayoría de soluciones open source para este idioma son modelos offline de mayor tamaño o dependen de APIs propietarias. Este modelo, con licencia CC-BY-4.0 y formato ONNX, está pensado para integrarse en aplicaciones de transcripción en vivo, subtitulado y asistentes de voz. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer streaming con transducer stateless (RNN-T), encoder Zipformer |
| Parámetros totales | ~20M (según nombre del modelo; no se detalla desglose) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks; ventana de atención limitada por configuración Zipformer) |
| Tipos de cuantización | no disponible (exportación ONNX; cuantización int8 posible vía sherpa-onnx) |
| Idiomas soportados | ur (urdu), en (inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (repo de 0.7 GB, librería sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer, una variante de encoder transformer con atención lineal y downsampling jerárquico, combinada con un decodificador transducer stateless (RNN-T sin estado recurrente explícito). Esta configuración es habitual en icefall (el framework de entrenamiento de k2/icefall) y está optimizada para streaming: el encoder procesa chunks de audio de forma incremental, con un estado limitado que permite baja latencia sin necesidad de reprocesar todo el audio.

El checkpoint base es `desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small`, entrenado originalmente sobre LibriSpeech (inglés). La adaptación al urdu implica un fine-tuning sobre datos de habla en urdu, aunque la información proporcionada no detalla el número de horas, la composición del dataset ni si se aplicó regularización o técnicas de transferencia específicas. No se dispone de información sobre RLHF, DPO ni innovaciones adicionales más allá del propio diseño Zipformer streaming y la exportación a ONNX para sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en urdu en modo streaming, con procesamiento incremental por chunks.
- Soporte secundario de inglés, heredado del checkpoint base y del fine-tuning.
- Decodificación en tiempo real con baja latencia, adecuada para aplicaciones interactivas.
- Exportación a ONNX e integración con sherpa-onnx, lo que permite despliegue en CPU y dispositivos de borde.
- Modelo ligero (~20M parámetros), apto para entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento extendido.
- Capacidades multilingües limitadas a urdu e inglés; no se indica soporte de code-switching explícito.

## Casos de uso

- Subtitulado en vivo de emisiones o reuniones en urdu: el modelo procesa audio en streaming y genera transcripciones incrementales con latencia baja, adecuado para sobreimpresionar subtítulos en directo.
- Transcripción de llamadas de atención al cliente: al ser streaming y ligero, puede desplegarse en servidores modestos para transcribir conversaciones en urdu en tiempo real y alimentar sistemas de análisis.
- Asistentes de voz en urdu para dispositivos de borde: su tamaño (~20M parámetros) y formato ONNX permiten ejecución en CPU o hardware embebido mediante sherpa-onnx, sin GPU dedicada.
- Indexación y búsqueda de contenido audiovisual en urdu: transcripción por lotes de archivos de audio para generar índices buscables y metadatos.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo real en aplicaciones de videollamada o streaming.
- Dictado por voz en aplicaciones de productividad: integración en editores de texto o formularios para entrada por voz en urdu, con reconocimiento incremental.
- Moderación y análisis de contenido hablado: transcripción de audio generado por usuarios para detección de contenido sensible en plataformas que operan en urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, un modelo de ~20M parámetros en ONNX ocupa típicamente menos de 1 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos. Para streaming en tiempo real, una GPU integrada o una RTX de gama baja podría bastar.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo (incluso GTX 1050 o superior), aunque no se confirma en la documentación.
- Opciones de despliegue: sherpa-onnx (principal, según la librería declarada), ONNX Runtime; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Streaming |
|---|---|---|---|---|---|---|
| Urdu-Streaming-Zipformer-20M | ~20M | no disponible | ur, en | CC-BY-4.0 | ONNX | Sí |
| Whisper small (OpenAI) | ~244M | 30 s por ventana | multilingüe (incl. ur) | MIT | PyTorch, ONNX, GGUF | No (offline por chunks) |
| Vosk urdu (modelos Kaldi) | variable (no disponible) | no disponible | ur | Apache 2.0 (según modelo) | Kaldi/ONNX | Sí (parcial) |

La comparación con Whisper small es relevante por tamaño y cobertura de urdu: Whisper es mucho mayor (~244M) y no está diseñado para streaming nativo, mientras que este Zipformer prioriza latencia y ligereza. Los modelos Vosk para urdu ofrecen streaming pero con arquitecturas Kaldi más antiguas y rendimiento variable. No se dispone de datos de benchmarks comparativos para cuantificar diferencias de WER.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Sin benchmarks publicados: no hay métricas de WER ni comparativas oficiales, lo que dificulta evaluar su calidad frente a alternativas.
- Idiomas limitados a urdu e inglés; no se documenta manejo de code-switching ni de otras lenguas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el dataset de fine-tuning o vocabulario técnico.
- Sesgos potenciales derivados de los datos de entrenamiento (no documentados), que pueden afectar a variedades dialectales del urdu.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia.
- Modelo pequeño (~20M): menor precisión esperada que modelos ASR de mayor tamaño en condiciones acústicas difíciles.
- No se documentan limitaciones específicas de contexto ni latencia; la información sobre el entrenamiento es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mahwizzzz/Urdu-Streaming-Zipformer-20M
- Modelo base: https://huggingface.co/desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small
- sherpa-onnx (librería de despliegue): https://github.com/k2-fsa/sherpa-onnx
- icefall (framework de entrenamiento): https://github.com/k2-fsa/icefall
