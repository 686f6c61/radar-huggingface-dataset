# csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt

## Resumen

TinyASR Zipformer (pt) es una exportación a ONNX del modelo de reconocimiento automático del habla TinyASR de TelegramMessenger, realizada por csukuangfj para su uso con la librería sherpa-onnx. El modelo está orientado al reconocimiento de voz en portugués, derivado de un checkpoint multilingüe (inglés, español, italiano y portugués) publicado por el autor original.

La relevancia de esta ficha radica en que ofrece un pipeline ASR ligero y desplegable en local mediante ONNX Runtime, con versiones cuantizadas dinámicamente a int8 que reducen el coste computacional. Al estar publicado bajo licencia Apache 2.0, puede integrarse en aplicaciones comerciales y educativas sin restricciones significativas. El repositorio ocupa aproximadamente 0,5 GB e incluye los grafos exportados del encoder, decoder y joiner, así como el vocabulario convertido a `tokens.txt`.

La información disponible no detalla la arquitectura interna exacta, el número de parámetros ni la longitud de contexto, por lo que varios apartados de esta ficha reflejan datos no disponibles en la documentación publicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder, decoder y joiner exportados a ONNX); arquitectura exacta no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (grafos originales) e int8 (cuantización dinámica de ONNX Runtime) |
| Idiomas soportados | Portugués (`pt`); el checkpoint original cubre inglés, español, italiano y portugués |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` e `.int8.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint multilingüe `en-es-it-pt` de TelegramMessenger/TinyASR, con digest SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`. La exportación a ONNX se realiza con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que separa el modelo en encoder, decoder y joiner, y aplica cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32. También se convierte el `tokens.json` original a `tokens.txt`.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones específicas más allá de la propia exportación y cuantización del checkpoint original.

## Capacidades

- Reconocimiento automático del habla en portugués a partir de audio en PCM de 16 bits.
- Inferencia nativa mediante sherpa-onnx con soporte de TinyASR Zipformer (incorporado en el PR 4641 de k2-fsa/sherpa-onnx).
- Ejecución con ONNX Runtime, incluyendo variantes cuantizadas int8 para despliegues con recursos limitados.
- Transcripción de audio de entrada mono canal convertido a PCM de 16 bits, compatible con el formato de los audios de prueba del dataset Google FLEURS.
- Capacidad multilingüe limitada al conjunto original del checkpoint (inglés, español, italiano y portugués), aunque esta ficha se centra en la variante `pt`.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de notas de voz en portugués: el modelo puede procesar grabaciones PCM de 16 bits y generar texto plano para aplicaciones de mensajería o archivado de reuniones.
- Subtitulado offline de contenido en portugués: al ejecutarse con ONNX Runtime y sherpa-onnx, permite generar subtítulos sin conexión en equipos con CPU o GPU modestas, evitando enviar audio a servicios en la nube.
- Asistentes de voz locales para dispositivos embebidos: la versión int8 reduce el consumo de memoria, lo que facilita su integración en Raspberry Pi o mini-PC para comandos de voz en portugués.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real o diferida de conversaciones en portugués en aplicaciones de escritorio o móvil.
- Análisis de llamadas y atención al cliente: transcripción de audio de centros de contacto en portugués para su posterior análisis de sentimiento o extracción de entidades mediante pipelines adicionales.
- Investigación en ASR multilingüe: como referencia ligera y reproducible para comparar el rendimiento de la cuantización int8 frente a FP32 en tareas de reconocimiento de voz en portugués.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,5 GB e incluye grafos FP32 e int8, por lo que la memoria en ejecución será sustancialmente menor.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en GPU consumer (por ejemplo, RTX 3060, RTX 4090) o en CPU.
- Compatibilidad con GPU consumer: probable, dado el tamaño reducido del repositorio, aunque no hay datos oficiales de requisitos mínimos.
- Opciones de despliegue: sherpa-onnx (soporte nativo de TinyASR Zipformer desde el PR 4641), ONNX Runtime; vLLM, llama.cpp, Ollama y TGI no son aplicables a este modelo de ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt | Zipformer exportado a ONNX | no disponible | no disponible | Apache 2.0 | Hugging Face + sherpa-onnx |
| TelegramMessenger/TinyASR (checkpoint original en-es-it-pt) | TinyASR Zipformer en safetensors | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper small (OpenAI) | Transformer encoder-decoder | ~244 M | 30 s de audio por ventana | MIT | Hugging Face y múltiples runtimes |
| Vosk small en portugués | Kaldi-based | no disponible | no disponible | Apache 2.0 | Vosk |

La comparación directa de rendimiento no es posible con la información disponible; los modelos citados se incluyen como alternativas de la misma categoría de ASR ligero en portugués.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; al derivar de un checkpoint multilingüe entrenado con datos mayoritariamente europeos y de FLEURS, puede presentar peor rendimiento en variedades del portugués de Brasil o africanas.
- Riesgo de alucinación: no se han publicado métricas de error (WER); como en todo ASR, existe riesgo de transcripciones erróneas o inventadas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo está etiquetado como portugués, pero proviene de un checkpoint multilingüe; no se especifica si la variante `pt` está especializada o simplemente corresponde a la salida en portugués del modelo original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y la licencia del modelo base TelegramMessenger/TinyASR para confirmar compatibilidad.
- Caveat de producción: requiere una compilación de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); versiones anteriores no cargarán el modelo. Los audios deben convertirse a PCM de 16 bits mono antes de la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original en-es-it-pt: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs
