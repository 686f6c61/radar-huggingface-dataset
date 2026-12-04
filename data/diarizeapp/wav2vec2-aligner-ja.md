# diarizeapp/wav2vec2-aligner-ja

## Resumen

`diarizeapp/wav2vec2-aligner-ja` es un export ONNX Runtime del modelo `reazon-research/japanese-wav2vec2-base-rs35kh`, preparado específicamente para realizar alineamiento forzado (forced alignment) CTC sobre audio en japones. Lo desarrolla el equipo de diarizeapp y se distribuye como un bundle autocontenido que incluye el grafo ONNX cuantizado a INT8, el vocabulario de 3004 tokens y un fichero de metadatos con el contrato de ejecucion y las metricas de paridad frente a la referencia en PyTorch.

El modelo no genera texto libre ni es un ASR de proposito general: su funcion es, dado un audio y una transcripcion conocida, devolver la posicion temporal de cada token o palabra. Esto lo hace util en pipelines de diarizacion, subtitulado, sincronizacion de transcripciones y evaluacion de sistemas de reconocimiento de voz. La base subyacente es un wav2vec2 de tamano base (arquitectura transformer convolucional + encoder) entrenado sobre corpus japones, reempaquetado aqui como ONNX INT8 para inferencia en CPU.

La relevancia actual del bundle es practica: reduce el modelo a 132,3 MB, mantiene una paridad casi exacta con la referencia FP32 (coseno de logits de 0,99961 y coincidencia de argmax del 100 % en la sonda de prueba) y mejora la latencia en CPU ARM64 de 2224,7 ms a 1755,6 ms en una sonda de 5 segundos. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder convolucional + transformer), cabecera CTC para alineamiento forzado |
| Parametros totales | no disponible (modelo base de wav2vec2; el autor no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; la sonda de referencia es de 5,0 s) |
| Tipos de cuantizacion | INT8 (solo MatMul) sobre grafo ONNX; referencia FP32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`, 132,3 MB) + `vocab.json` + `metadata.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2 de `reazon-research/japanese-wav2vec2-base-rs35kh`: un extractor de caracteristicas convolucional seguido de un encoder transformer que produce representaciones latentes del audio, sobre las que se aplica una cabeza CTC. El bundle exporta el grafo completo a ONNX Runtime con cuantizacion INT8 aplicada unicamente a las operaciones MatMul, lo que preserva la precision numerica del resto de capas y mantiene un coseno de logits de 0,99961 frente a la referencia FP32.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el modelo original es un modelo auto-supervisado de representacion del habla y la cabeza CTC se emplea para alineamiento, no para generacion. La innovacion tecnica destacable del bundle es el contrato de ejecucion documentado en `metadata.json` (incluye `blank_id=0` y `word_sep_id=3003`) y las metricas de paridad y latencia publicadas para CPU ARM64, que permiten validar la exportacion antes de desplegarla.

## Capacidades

- Alineamiento forzado CTC: dado un audio y una transcripcion, devuelve los frames o timestamps correspondientes a cada token.
- Segmentacion temporal a nivel de palabra y de token gracias al vocabulario de 3004 entradas con separador de palabra dedicado.
- Procesamiento de audio en japones; no cubre otros idiomas segun la informacion disponible.
- Inferencia en CPU via ONNX Runtime, con soporte para ARM64 y x86.
- No soporta tool calling ni function calling: no es un modelo generativo conversacional.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo.
- Integracion natural en pipelines de diarizacion y subtitulado que ya dispongan de transcripcion previa.

## Casos de uso

- Diarizacion con transcripcion alineada: el modelo toma el audio y la transcripcion producida por un ASR y devuelve los limites temporales de cada palabra, permitiendo asignar hablantes a segmentos con precision de frame. Es su proposito principal segun el autor.
- Generacion de subtitulos SRT/VTT sincronizados: a partir de una transcripcion japonesa, se obtienen timestamps por palabra o por linea para construir subtitulos con sincronizacion fina, sin reentrenar ningun modelo.
- Evaluacion de sistemas ASR: al alinear la hipotesis del ASR contra el audio de referencia se pueden calcular metricas de error temporal y detectar inserciones, omisiones o desplazamientos.
- Sincronizacion de transcripciones en archivos de reunion o podcasts: util para indexar y buscar por palabra dentro de grabaciones largas, ya que el alineador devuelve posiciones concretas por token.
- Investigacion en fonetica y prosodia: extraer duraciones de tokens y palabras para analisis cuantitativo del habla japonesa sin depender de un forced aligner propietario.
- Despliegue en entornos sin GPU: al ser un ONNX INT8 de 132,3 MB con latencia de 1755,6 ms para 5 s de audio en CPU ARM64, encaja en servidores modestos, dispositivos edge o contenedores ligeros.
- Preprocesado en pipelines de datos: alinear grandes lotes de audio y transcripcion antes de entrenar modelos de diarizacion o de reconocimiento de hablante.

## Benchmarks y rendimiento

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | CPU ARM64 p50 (sonda 5,0 s) | Tamano |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 2224,7 ms | no disponible |
| INT8 MatMul-only (`wav2vec2_aligner_int8.onnx`) | 0,99961 | 100,00 % | 1755,6 ms | 132,3 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el bundle esta pensado para inferencia en CPU mediante ONNX Runtime. En GPU se puede ejecutar con el provider CUDA de ONNX Runtime, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; al ser un modelo base y un grafo INT8 de 132,3 MB, cabria en cualquier GPU consumer con suficiente memoria para el provider de ONNX Runtime, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, en la practica cualquier GPU con al menos unos pocos GB libres, aunque la via recomendada por el autor es CPU.
- Opciones de despliegue: ONNX Runtime (CPU y ARM64 es el escenario validado), con posibilidad de usar los execution providers de CUDA, DirectML o CoreML segun la plataforma.
- Latencia: p50 de 1755,6 ms en CPU ARM64 para una sonda de 5,0 s con el build INT8; la referencia FP32 tarda 2224,7 ms en el mismo hardware.
- Throughput: no disponible mas alla de la sonda de 5 s publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-ja` | no disponible (base) | no disponible | Alineamiento forzado CTC en japones, ONNX INT8 | Apache 2.0 | Hugging Face |
| `reazon-research/japanese-wav2vec2-base-rs35kh` | base wav2vec2 | no disponible | Modelo base japones del que deriva este bundle | no disponible en la informacion | Hugging Face |
| Whisper (variantes) | desde tiny hasta large | 30 s por ventana | ASR generativo multilingue con timestamps aproximados | MIT | Hugging Face, OpenAI |
| MFA (Montreal Forced Aligner) | no aplica (basado en GMM-HMM) | no aplica | Alineamiento forzado clasico, requiere diccionario y modelo acustico | MIT | GitHub |

La comparativa con Whisper es pertinente porque Whisper tambien produce timestamps, pero lo hace de forma aproximada y como subproducto de la decodificacion, mientras que este bundle esta especializado en alineamiento exacto contra una transcripcion dada. Frente a MFA, el bundle evita depender de diccionarios foneticos y modelos acusticos separados, a costa de necesitar una transcripcion previa.

## Limitaciones y advertencias

- Solo soporta japones; no hay evidencia de funcionamiento en otros idiomas.
- Requiere una transcripcion de entrada: no transcribe audio por si mismo.
- El recuento de parametros, la ventana de audio maxima y el throughput no estan documentados por el autor.
- La cuantizacion INT8 se aplica solo a MatMul; otras capas permanecen en su precision original, lo que limita el ahorro adicional pero preserva la paridad.
- Riesgo de desalineacion en audio con ruido, solapamiento de hablantes o transcripciones con errores; el alineador CTC puede fallar si la transcripcion no corresponde al audio.
- No se han publicado evaluaciones de sesgo; al derivar de un corpus japones, puede reflejar las caracteristicas del dataset original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `reazon-research/japanese-wav2vec2-base-rs35kh` antes de redistribuir.
- El bundle tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- Verificar el SHA-256 del fichero ONNX (`fdd19ffdb969deb980e298a919836407932d206148349381af3c79ab180d5e03`) antes de desplegar para garantizar la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-ja
- Modelo base: https://huggingface.co/reazon-research/japanese-wav2vec2-base-rs35kh
- ONNX Runtime: https://onnxruntime.ai/
- Repositorio de wav2vec2 (Facebook AI Research): https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
- Paper de wav2vec 2.0: https://arxiv.org/abs/2006.11477
