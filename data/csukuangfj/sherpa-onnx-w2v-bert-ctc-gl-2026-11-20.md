# csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-2026-11-20

## Resumen

`csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-2026-11-20` es un export a ONNX del modelo de reconocimiento automático del habla (ASR) `proxectonos/w2v-bert-2.0-gl`, un ajuste fino en gallego de `facebook/w2v-bert-2.0` realizado por Proxecto Nós. El repositorio no contiene pesos entrenados desde cero, sino los artefactos listos para inferencia con sherpa-onnx: `model.onnx`, `model.weights`, `model.int8.onnx` y `tokens.txt`.

El modelo resuelve la transcripción de voz a texto en gallego mediante una cabeza CTC sobre la arquitectura w2v-BERT 2.0, con un factor de subsampling de 4 (frames de 10 ms del filterbank por frame de salida). Su relevancia práctica es que permite desplegar ASR en gallego en entornos de producción con onnxruntime, sin dependencias de PyTorch, y con una alternativa cuantizada a int8 para reducir huella de memoria.

El repo ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. La información disponible no incluye datos de entrenamiento propios del export ni métricas de evaluación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 con cabeza CTC (`Wav2Vec2BertForCTC`) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | fp32 (`model.onnx` + `model.weights`) e int8 (pesos MatMul cuantizados a uint8 en `model.int8.onnx`) |
| Idiomas soportados | gallego (`gl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.weights`, `model.int8.onnx`) y `tokens.txt` |
| Tamano del repositorio | 2,4 GB |
| Factor de subsampling | 4 (frames de 10 ms por frame de salida) |
| Entrada | `input_features` float32 `(N, T, 160)` y `input_lengths` int64 `(N,)` |
| Salida | `log_probs` float32 `(N, T_out, vocab_size)` y `log_probs_lengths` int64 `(N,)` |

## Arquitectura y entrenamiento

El modelo base es w2v-BERT 2.0 de Facebook/Meta, una arquitectura de tipo transformer para representaciones de audio auto-supervisadas, adaptada aquí con una cabeza de clasificación CTC (`Wav2Vec2BertForCTC`). El ajuste fino en gallego fue realizado por Proxecto Nós sobre el checkpoint `facebook/w2v-bert-2.0`. Este repositorio concreto es únicamente un export a ONNX para sherpa-onnx; no documenta el proceso de entrenamiento del ajuste fino ni el volumen de datos utilizado.

La extracción de características sigue el esquema de `SeamlessM4TFeatureExtractor`: 80 energías de filterbank Kaldi cada 10 ms sobre muestras escaladas a 16 bits, normalizadas a media cero y varianza unitaria por enunciado, con cada dos frames consecutivos concatenados en una fila (160 dimensiones). El grafo aplica un stride de 2 en el adaptador, dando el factor de subsampling 4. La salida `log_probs` está normalizada con log-softmax (versión 2 del metadata); el token blank es `<blk>`. El export admite cualquier otro checkpoint `Wav2Vec2BertForCTC` mediante `MODEL_ID=<id> ./run.sh` o `./export_onnx.py --model-id <id>`.

## Capacidades

- Reconocimiento automático del habla (ASR) en gallego con decodificación CTC.
- Inferencia por lotes con padding enmascarado por el grafo (`input_lengths`), con verificación de que el texto decodificado en lote coincide con la decodificación individual.
- Ejecución ligera con onnxruntime y kaldi-native-fbank, sin necesidad de PyTorch en producción.
- Cuantización int8 de los pesos MatMul para reducir el tamaño del modelo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- No se documentan capacidades de traducción, diarización ni puntuación automática.

## Casos de uso

- Transcripción de audio en gallego en aplicaciones web o móviles: el modelo recibe características de filterbank y devuelve log-probs CTC, integrándose con onnxruntime para transcripción en tiempo real o por lotes sin dependencias de PyTorch.
- Subtitulado automático de contenido audiovisual en gallego: la salida CTC puede decodificarse y alinearse con marcas temporales para generar subtítulos en plataformas de vídeo.
- Atención al cliente por voz en gallego: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando la licencia Apache 2.0 para uso comercial.
- Archivado y búsqueda de grabaciones: transcripción masiva de entrevistas, actas o archivos sonoros en gallego para indexación y búsqueda textual.
- Asistentes de voz y comandos por voz: integración en dispositivos con recursos limitados usando la variante int8 y onnxruntime.
- Investigación lingüística y corpus orales: generación de transcripciones para estudios de dialectología o evaluación de tecnologías del habla en gallego, con la ventaja de ser un modelo abierto y reproducible.
- Pipelines de accesibilidad: conversión de voz a texto en aplicaciones de accesibilidad para hablantes de gallego, desplegable en servidores modestos gracias a la cuantización int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,4 GB en disco en fp32, por lo que la inferencia en fp32 requiere del orden de varios GB de memoria, y la variante `model.int8.onnx` reduce sustancialmente la huella de los pesos MatMul.
- GPU recomendadas: no disponible; al ejecutarse con onnxruntime, es compatible con GPU NVIDIA (CUDA) y CPU, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible; por el tamaño del repo (2,4 GB) es plausible en GPUs de consumo con suficiente memoria, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: sherpa-onnx con onnxruntime y kaldi-native-fbank (el script `test_onnx.py` usa únicamente estas dos dependencias); también puede ejecutarse con onnxruntime directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-2026-11-20` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| `proxectonos/w2v-bert-2.0-gl` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (checkpoint original) |
| `facebook/w2v-bert-2.0` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base multilingüe) |

La información proporcionada no incluye métricas comparativas de rendimiento entre estos modelos; la diferencia principal es que este repositorio es un export ONNX listo para sherpa-onnx, mientras que los otros dos son checkpoints de transformers.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en gallego (`gl`); no soporta otros idiomas.
- No se han publicado métricas de precisión (WER/CER) en la información disponible, por lo que el rendimiento real en producción es desconocido.
- Al ser un modelo CTC, la calidad de la transcripción depende de la decodificación (greedy o con modelo de lenguaje externo) y de la calidad del audio de entrada.
- Riesgo de alucinación y errores en audio ruidoso, con acentos no representados en los datos de entrenamiento o con solapamiento de hablantes; no se documenta el conjunto de entrenamiento del ajuste fino.
- La cuantización int8 solo aplica a los pesos MatMul, por lo que la reducción de tamaño es parcial y puede afectar ligeramente la precisión.
- Es necesario respetar el formato exacto de `input_features` (80 filterbank Kaldi, normalización por enunciado, concatenación de dos frames) para obtener resultados correctos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de test (FLEURS, CC BY 4.0) si se redistribuyen.
- El repositorio no incluye documentación sobre latencia ni throughput, por lo que el dimensionamiento de infraestructura debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-w2v-bert-ctc-gl-2026-11-20
- Checkpoint original en gallego: https://huggingface.co/proxectonos/w2v-bert-2.0-gl
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de test FLEURS: https://huggingface.co/datasets/google/fleurs
- Resultado de búsqueda web (no relacionado con el modelo): https://aidevme.com/announcing-building-power-apps-canvas-apps-with-ai-the-complete-5-part-developer-guide/
