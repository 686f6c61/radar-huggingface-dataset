# ai-babai/gigaam-v4-onnx

## Resumen

GigaAM-v4 ONNX es una distribución optimizada para inferencia en CPU del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por el equipo GigaAM de Sber (Salute Developers) y empaquetado en formato ONNX por el usuario ai-babai. El modelo original es un sistema ASR bilingüe ruso-inglés; esta versión facilita su despliegue sin GPU mediante ONNX Runtime, con variantes de precisión FP32, FP16, INT8 e INT4.

La distribución ofrece tres modos de decodificación: CTC offline para texto formateado, RNN-T offline para texto formateado y crudo, y RNN-T en streaming con 640 ms de contexto futuro para transcripción parcial y final. Esta versatilidad permite cubrir tanto la transcripción de ficheros completos como la subtitulación en tiempo real, todo ello sobre hardware de consumo.

Es relevante porque democratiza el ASR de calidad para ruso e inglés en entornos sin GPU (servidores modestos, portátiles, dispositivos edge), con licencia MIT y paquetes experimentales para Apple Silicon vía Core ML. El repositorio ocupa 7,0 GB e incluye todos los grafos y utilidades de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR con cabezas CTC y RNN-T (encoder + decoder/predictor); detalles internos del encoder no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; CTC offline limitado a 30 s por utterance; Core ML CTC a ~16 s por utterance; streaming con chunks de 640 ms |
| Tipos de cuantizacion | FP32, FP16 (storage con cast a FP32 en CPU), INT8 (por defecto), INT4 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (múltiples grafos: encoder, advance, mel, step); tokenizadores SentencePiece; paquetes Core ML experimentales |
| Entrada de audio | WAV mono 16 kHz |
| Libreria de inferencia | onnxruntime; soporte sherpa-onnx |
| Tamano del repositorio | 7,0 GB |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un sistema ASR de la familia GigaAM entrenado por el equipo de Sber. La distribución ONNX expone dos familias de decodificación sobre el mismo encoder acústico: un cabezal CTC (Connectionist Temporal Classification) que produce texto formateado directamente, y un cabezal RNN-T (transducer) con predictor y joiner que permite tanto salida formateada como cruda. La variante de streaming emplea un grafo de paso (`stream_step`) que procesa chunks de 640 ms con contexto futuro fijo, habilitando transcripción incremental.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. La conversión a ONNX incluye optimizaciones de precisión: FP16 almacena selectivamente tensores y los convierte a FP32 para cómputo en CPU; INT8 es la precisión por defecto en los directorios de paquete existentes; INT4 reduce aún más el peso a costa de posible degradación. Los paquetes Core ML experimentales para Apple Silicon compilan el encoder FP16 de forma nativa, dejando las features mel y el grafo `advance` en CPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Decodificación CTC offline con salida de texto formateado.
- Decodificación RNN-T offline con doble salida: texto formateado (`e2e`) y texto crudo (`raw`).
- Streaming RNN-T con 640 ms de contexto futuro, generando texto parcial y final.
- Ejecución íntegra en CPU mediante ONNX Runtime, sin requisito de GPU.
- Cuantización INT8 e INT4 para reducir huella de memoria y latencia.
- Integración con sherpa-onnx (frontend NeMo CTC y previews nativos).
- Paquetes experimentales Core ML para Apple Silicon (encoder FP16 nativo).
- Procesamiento de audio WAV mono a 16 kHz; cliente Python con FFmpeg para decodificación de otros formatos.
- No soporta tool calling, agentes ni modalidades distintas al audio.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso o inglés: el modo RNN-T offline procesa utterances de hasta 30 s con salida formateada y cruda, adecuado para pipelines batch sobre ficheros WAV previamente segmentados.
- Subtitulado en tiempo real: el modo streaming RNN-T con 640 ms de contexto futuro permite emitir texto parcial mientras se habla y consolidarlo al cerrar cada chunk, útil en videoconferencias o retransmisiones.
- Asistentes de voz en dispositivos edge: al ejecutarse en CPU con INT8, puede desplegarse en mini-PC, Raspberry Pi o portátiles sin GPU para dictado offline sin enviar audio a la nube.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo histórico ruso/inglés con CTC offline para generar transcripciones indexables en motores de búsqueda o sistemas RAG.
- Atención al cliente telefónica: transcripción de grabaciones de llamadas en ruso con RNN-T offline, generando texto crudo para análisis de sentimiento y texto formateado para informes.
- Aplicaciones macOS nativas: los paquetes Core ML experimentales permiten integrar ASR en apps de Apple Silicon aprovechando el encoder FP16 nativo, con el resto del pipeline en CPU.
- Herramientas de accesibilidad: subtitulado en vivo de conversaciones presenciales en un portátil, usando streaming RNN-T y el cliente Python sobre ONNX Runtime.

## Benchmarks y rendimiento

La model card declara la métrica WER como referencia, pero no se han publicado resultados numéricos de benchmarks (WER, MMLU, HumanEval, GSM8K ni equivalentes de ASR) en la información disponible. Tampoco se proporcionan cifras de latencia o throughput.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. La memoria RAM necesaria depende del paquete: FP32 ocupa más, INT8 e INT4 reducen la huella de forma significativa (el repositorio completo son 7,0 GB, pero un único paquete es una fracción).
- GPU: no requerida. El diseño está orientado a CPU; no se documenta soporte CUDA en esta distribución.
- Consumer GPU: no aplica; el objetivo es ejecución sin GPU.
- Apple Silicon: paquetes Core ML experimentales para encoder FP16 nativo (CTC ~16 s por utterance; streaming con chunk de 640 ms).
- Despliegue: ONNX Runtime (Python 3.12), sherpa-onnx, clientes Python incluidos (`ctc_transcribe.py`, `rnnt_transcribe.py`), integración con transcribe-rs mediante `vocab.txt`.
- Dependencias de referencia: Python 3.12.11, FFmpeg 8.1, `huggingface_hub==1.3.5`, `hf-xet==1.8.0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idiomas | Decodificación | Formatos | Licencia | Ejecución CPU |
|---|---|---|---|---|---|
| GigaAM-v4 ONNX (este) | ru, en | CTC, RNN-T offline, RNN-T streaming | ONNX, Core ML | MIT | Sí (INT8/INT4) |
| GigaAM-v4 original (ai-sage) | ru, en | CTC, RNN-T | PyTorch (checkpoints) | no disponible en la información | No documentado |
| Whisper (OpenAI) | multilingüe | seq2seq | múltiples | MIT | Sí (vía ggml/ONNX) |
| Vosk | multilingüe | Kaldi/CTC | varios | Apache 2.0 | Sí |

La comparación con Whisper o Vosk es orientativa por categoría (ASR ejecutable en CPU); no se dispone de cifras de WER comparativas en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no es multilingüe general.
- El CTC offline está limitado a utterances de hasta 30 s; el paquete Core ML CTC a ~16 s por utterance.
- El streaming tiene un contexto futuro fijo de 640 ms, lo que introduce latencia inherente en la salida parcial.
- INT4 puede degradar la precisión respecto a INT8/FP32; conviene validar WER en el dominio objetivo.
- FP16 en CPU se almacena en FP16 pero se castea a FP32 para cómputo, por lo que ahorra memoria pero no acelera necesariamente la inferencia.
- Los paquetes Core ML para Apple Silicon son experimentales y dependen de un preview fijado de sherpa-onnx.
- No se dispone de datos sobre sesgos, tasa de alucinación ni robustez ante ruido o acentos en la información proporcionada.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base ai-sage/GigaAM-v4 y de las dependencias (sherpa-onnx, ONNX Runtime).
- Requiere audio WAV mono 16 kHz como entrada directa; otros formatos necesitan conversión previa con FFmpeg.

## Enlaces

- Hugging Face: https://huggingface.co/ai-babai/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Código fuente original: https://github.com/salute-developers/GigaAM
- Proyecto y clientes de inferencia: https://github.com/ai-babai/gigaam-onnx
- Comprobaciones de plataforma: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/compatibility/precision-platforms.md
- Paquete CTC: https://huggingface.co/ai-babai/gigaam-v4-onnx/tree/main/ctc-e2e
- Paquete RNN-T offline: https://huggingface.co/ai-babai/gigaam-v4-onnx/tree/main/rnnt
- Paquete RNN-T streaming: https://huggingface.co/ai-babai/gigaam-v4-onnx/tree/main/rnnt-streaming-640ms
- Preview sherpa-onnx fijado (streaming): https://github.com/ai-babai/sherpa-onnx/tree/4ce634bd4104a586e78c0f368b85e93d41a6cc3d
- Preview sherpa-onnx fijado (offline): https://github.com/ai-babai/sherpa-onnx/tree/d83bc72e344bf8458ecec8b98d02b251187309c4
