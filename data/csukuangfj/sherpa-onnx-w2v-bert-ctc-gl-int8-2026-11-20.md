# csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-int8-2026-11-20

## Resumen

El modelo `csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-int8-2026-11-20` es una exportación a ONNX del checkpoint `proxectonos/w2v-bert-2.0-gl`, un ajuste fino en gallego del modelo multilingüe `facebook/w2v-bert-2.0` realizado por Proxecto Nós. Lo publica csukuangfj, autor de la herramienta sherpa-onnx, con el objetivo de ofrecer un modelo de reconocimiento automático del habla (ASR) listo para desplegar en producción mediante ONNX Runtime, sin necesidad de depender de PyTorch ni de las clases de Transformers.

La arquitectura subyacente es w2v-BERT 2.0, un modelo de tipo transformer con preentrenamiento autosupervisado (wav2vec 2.0 combinado con BERT) y una cabeza CTC (`Wav2Vec2BertForCTC`) para la transcripción directa. El paquete incluye los pesos en fp32 (`model.onnx` junto a `model.weights`) y una versión cuantizada a int8 (`model.int8.onnx`), además del vocabulario `tokens.txt`. El repositorio ocupa 2,6 GB.

Su relevancia radica en que cubre una lengua de bajos recursos como el gallego con un modelo abierto (Apache 2.0) y un formato de inferencia ligero y portable, lo que facilita integrarlo en aplicaciones de subtitulado, transcripción y asistentes de voz en gallego sobre infraestructura modestia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 con cabeza CTC (`Wav2Vec2BertForCTC`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; factor de submuestreo 4 sobre tramas de 10 ms) |
| Tipos de cuantizacion | fp32 (`model.onnx` + `model.weights`) e int8 (pesos MatMul en uint8, `model.int8.onnx`) |
| Idiomas soportados | gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.weights`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un transformer preentrenado de forma autosupervisada que combina el enmascaramiento de wav2vec 2.0 con objetivos tipo BERT sobre representaciones de audio. Proxecto Nós lo ajustó para gallego con una cabeza CTC, dando lugar a `proxectonos/w2v-bert-2.0-gl`, que es el checkpoint exportado aquí.

La exportación a ONNX mantiene la extracción de características propia de `SeamlessM4TFeatureExtractor`: 80 energías de filtro Kaldi por cada 10 ms, normalizadas a media cero y varianza unitaria por enunciado, y con dos tramas consecutivas unidas en una fila. El grafo aplica un submuestreo de factor 4 (dos tramas por fila y stride 2 del adaptador), y devuelve `log_probs` normalizados con log-softmax, con el token de relleno `<blk>` como blank. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un modelo ASR, el ajuste es supervisado con transcripciones.

## Capacidades

- Reconocimiento automático del habla en gallego a partir de audio de 16 kHz.
- Salida CTC con probabilidades logarítmicas por trama y longitudes válidas, apta para decodificación greedy o con decodificador externo.
- Procesamiento por lotes con padding enmascarado por el propio grafo (`input_lengths`).
- Inferencia ligera mediante ONNX Runtime y extracción de características con kaldi-native-fbank.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad monolingüe: únicamente gallego.

## Casos de uso

- Subtitulado automático de vídeo y audio en gallego: el modelo transcribe directamente la señal con bajo coste computacional gracias a la versión int8, adecuado para pipelines de postproducción.
- Transcripción de reuniones y entrevistas: la salida CTC por lotes permite procesar grabaciones completas y alinear las transcripciones con marcas temporales.
- Asistentes de voz para administración pública gallega: al ser Apache 2.0, puede integrarse en servicios institucionales sin restricciones de licencia.
- Indexación y búsqueda de archivos audiovisuales: la transcripción generada permite construir índices de texto sobre archivos de audio y vídeo.
- Aplicaciones móviles y de borde: el formato ONNX int8 y la dependencia exclusiva de ONNX Runtime facilitan el despliegue en dispositivos sin GPU.
- Accesibilidad: generación de subtítulos en directo para personas con discapacidad auditiva en contenidos en gallego.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para comparar sistemas ASR en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe un script de prueba (`run.sh` y `test_onnx.py`) que decodifica las primeras grabaciones del conjunto de test gallego de FLEURS y comprueba que la decodificación por lotes coincide con la decodificación individual, sin aportar métricas de error (WER/CER).

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 2,6 GB, por lo que la versión int8 debería caber en GPUs consumer con 4-6 GB de memoria.
- GPU recomendadas: no especificadas; cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) es válida.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más usando la variante int8.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) mediante sherpa-onnx; también puede ejecutarse en CPU con la versión int8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (w2v-bert-2.0-gl ONNX) | no disponible | no disponible | gallego | Apache 2.0 | ONNX fp32/int8 |
| `proxectonos/w2v-bert-2.0-gl` | no disponible | no disponible | gallego | Apache 2.0 | PyTorch/safetensors (no confirmado) |
| `facebook/w2v-bert-2.0` | no disponible | no disponible | multilingüe | no disponible en la informacion | PyTorch |
| Whisper (variantes) | no disponible | no disponible | multilingüe | MIT (no confirmado en la informacion) | múltiples |

Los datos de parámetros y contexto de los modelos comparables no están disponibles en la información proporcionada, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- Modelo monolingüe en gallego: no transcribe otros idiomas ni cambia de lengua automáticamente.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o solapamiento de hablantes.
- Sesgos derivados de los datos de ajuste fino de Proxecto Nós, no documentados en la información disponible.
- La cuantización int8 puede degradar ligeramente la precisión respecto a fp32; conviene validar el WER en el dominio de uso.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar los avisos de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan métricas de calidad ni límites de longitud de audio.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-int8-2026-11-20
- Checkpoint base: https://huggingface.co/proxectonos/w2v-bert-2.0-gl
- Modelo original: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de prueba: https://huggingface.co/datasets/google/fleurs
- sherpa-onnx: no disponible en la información proporcionada.
