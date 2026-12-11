# istupakov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por el equipo de Salute Developers (Sber). La exportación la mantiene el desarrollador independiente istupakov dentro del ecosistema onnx-asr, una librería de inferencia ASR basada en ONNX Runtime. El modelo resuelve el problema de transcripción de voz multilingüe en 21 idiomas, con especial cobertura de lenguas eslavas, túrquicas y del Cáucaso, además de las principales lenguas europeas.

La arquitectura es del tipo encoder RNN-T (Recurrent Neural Network Transducer) con dos cabezas de decodificación que comparten un único encoder: una para transcripción en bruto y otra para transcripción E2E con puntuación, mayúsculas y normalización de texto. El modelo permite selección automática de idioma o especificar uno o varios idiomas de forma explícita, y admite inferencia cuantizada a int8 para CPU.

Su relevancia actual radica en que ofrece una alternativa ligera, portable y desplegable en CPU mediante ONNX Runtime para transcripción multilingüe, sin necesidad de GPU ni de frameworks de deep learning pesados. El repositorio ocupa 3,9 GB e incluye los pesos en FP32 y sus variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RNN-T (transducer) con dos cabezas de decodificacion compartiendo encoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (exportacion original) e int8 dinamica (UINT8 para MatMul/Gemm y DynamicQuantizeLSTM en los predictores RNN-T) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20, exportado con Dynamo); ficheros `.onnx`, `.onnx.data` e `.int8.onnx` |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T, una arquitectura clásica de ASR que combina un encoder acústico con un predictor (decodificador autorregresivo) y una red conjunta que produce la distribución sobre el vocabulario. En esta exportación, un único encoder alimenta dos cabezas RNN-T independientes: una genera transcripción en bruto y la otra produce salida E2E con puntuación, capitalización y normalización de texto. Los predictores RNN-T emplean capas LSTM, que en la variante cuantizada se exportan como DynamicQuantizeLSTM.

La exportación se realiza en FP32 con Dynamo y opset 20, e incluye el encoder compartido, ambas cabezas RNN-T, los vocabularios y un `config.json`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base ai-sage/GigaAM-Multilingual-v2 y no se detallan en la model card de esta exportación.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas.
- Selección automática de idioma o especificación explícita de uno o varios idiomas (combinables con guion, p. ej. `"ru-en"`).
- Transcripción en bruto (sin formato) mediante la cabeza `gigaam-multilingual-v2-rnnt`.
- Transcripción E2E con puntuación, mayúsculas y normalización de texto mediante la cabeza `gigaam-multilingual-v2-e2e-rnnt`.
- Inferencia cuantizada a int8 dinámica para CPU (`quantization="int8"`).
- Procesamiento por lotes con una configuración de idioma común para todas las grabaciones del lote.
- Alias de idioma: `"kz"` aceptado como equivalente de `"kk"` (kazajo).
- No soporta tool calling, agentes ni visión; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz multilingües: el modelo puede procesar audio en varios idiomas y, con la cabeza E2E, entregar texto ya puntuado y con mayúsculas, lo que reduce el postprocesado.
- Subtitulado y accesibilidad: generación de subtítulos para vídeo en lenguas eslavas y túrquicas (ruso, kazajo, kirguís, uzbeko, tártaro) donde otros modelos ASR tienen cobertura limitada.
- Atención al cliente por voz: transcripción de llamadas en ruso e inglés con selección automática de idioma, desplegable en CPU sin GPU dedicada.
- Archivado y búsqueda de audio: indexación de grandes volúmenes de grabaciones mediante inferencia int8 en CPU, adecuada para pipelines de bajo coste.
- Aplicaciones de escritorio y edge: al ser ONNX y funcionar en CPU, puede integrarse en aplicaciones locales sin dependencias de CUDA.
- Investigación lingüística: transcripción de corpus en lenguas del Cáucaso y Asia Central (georgiano, armenio, azerí, tayiko, turcomano) para análisis y anotación.
- Fine-tuning y reexportación: el wrapper `GigaamASR` permite exportar checkpoints propios ajustados a ONNX, facilitando dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable gracias a ONNX Runtime; la variante int8 dinámica reduce el uso de memoria y acelera la inferencia en CPU.
- VRAM estimada para GPU: no disponible (el modelo está pensado para CPU, aunque ONNX Runtime puede ejecutarse en GPU si se configura el provider correspondiente).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del repo (3,9 GB) incluye FP32 e int8, por lo que la variante int8 es la más adecuada para entornos con memoria limitada.
- Opciones de despliegue: onnx-asr (`pip install "onnx-asr[cpu,hub]"`), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX (este) | RNN-T | 21 | MIT | ONNX | Exportación CPU-friendly con dos cabezas (bruto y E2E) |
| Whisper (OpenAI) | Encoder-decoder transformer | ~99 | MIT | PyTorch, GGUF, ONNX (comunitario) | Mayor cobertura de idiomas, requiere más recursos |
| Vosk | Kaldi/ASR clásico | Variable por modelo | Apache 2.0 | Kaldi/ONNX | Ligero para CPU, cobertura lingüística fragmentada |
| NeMo (NVIDIA) | Conformer/transducer | Variable | Apache 2.0 | PyTorch, ONNX | Enfoque en GPU, ecosistema más pesado |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos del modelo en la información proporcionada.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados.
- La configuración de idioma se aplica a todo el lote; no permite idioma distinto por grabación en una misma llamada.
- Cobertura desigual entre idiomas: la documentación no detalla el rendimiento por lengua, por lo que la calidad en lenguas minoritarias (p. ej. tayiko, turcomano, bashkir) no está garantizada.
- La exportación depende de onnx-asr y de la versión de ONNX Runtime; cambios en opset o providers pueden afectar a la compatibilidad.
- El fichero `.onnx.data` del encoder debe mantenerse junto al `.onnx`; su omisión rompe la carga.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base ai-sage/GigaAM-Multilingual-v2 para el checkpoint original.
- No es un modelo generativo de texto: no admite instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de conversión: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
- Documentación onnx-asr: https://istupakov.github.io/onnx-asr/
