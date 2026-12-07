# amazake13/Haas-ja-v1.0-onnx

## Resumen

Haas-ja-v1.0-onnx es la exportación no oficial a formato ONNX de Haas-ja-v1.0, un modelo de reconocimiento automático del habla (ASR) para japonés desarrollado por third-intelligence. La exportación la mantiene el usuario amazake13 y su objetivo es permitir la inferencia en CPU con onnxruntime sin necesidad de PyTorch, NeMo, Triton ni GPU, lo que facilita el despliegue en entornos ligeros y de bajos recursos.

El modelo subyacente emplea una arquitectura FastConformer como encoder y un decodificador TDT (Token-and-Duration Transducer), con aproximadamente 0,6 mil millones de parámetros. El encoder produce representaciones de 1024 dimensiones con un factor de submuestreo temporal de 8, y el decodificador combina una red de predicción con estados de atención Kimi Delta Attention y una cabeza conjunta que emite tanto tokens como duraciones.

La relevancia de esta ficha radica en que ofrece una vía práctica para integrar ASR japonés de calidad en producción sobre hardware modesto: el encoder en INT8 ocupa 652 MB y alcanza un factor de tiempo real de 0,033 en una CPU Apple M1, con un CER de 4,14 sobre el conjunto de test FLEURS ja. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (Token-and-Duration Transducer, decoder) |
| Parametros totales | ~0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; se recomienda segmentar por VAD) |
| Tipos de cuantizacion | float32 e INT8 (cuantizacion dinamica de onnxruntime, pesos QInt8) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder-model.onnx + .data, encoder-model.int8.onnx, decoder_joint-model.onnx, decoder_joint-model.int8.onnx); tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo base Haas-ja-v1.0 fue entrenado por third-intelligence sobre NVIDIA NeMo siguiendo la arquitectura Parakeet-TDT. El encoder es un FastConformer que transforma espectrogramas log-mel de 128 bins en secuencias de 1024 dimensiones con submuestreo temporal de factor 8. El decodificador TDT incluye una red de predicción cuyos estados internos son estados de Kimi Delta Attention empaquetados (dos tensores de forma [2, B, 20480]) y una cabeza conjunta que produce logits para 3072 tokens más un token blank y cinco clases de duración (0 a 4), lo que permite decodificación greedy con avance variable por frame.

La exportación a ONNX se realizó con la función `model.export()` de NeMo. Las capas de Kimi Delta Attention, que en el original usan kernels Triton de flash-linear-attention, se exportaron mediante una implementación pura en PyTorch del mismo cálculo (shim `fla-torch`). Los ficheros INT8 se generaron con `onnxruntime.quantization.quantize_dynamic`. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en japonés a partir de audio de 16 kHz (WAV PCM de 16 bits; otras frecuencias se remuestrean).
- Decodificación TDT con emisión conjunta de tokens y duraciones, lo que permite manejar velocidad de habla variable.
- Inferencia en CPU con onnxruntime, sin dependencia de PyTorch, NeMo, Triton ni GPU.
- Integración sencilla mediante la librería onnx-asr (`load_model`, `recognize`).
- Soporte de VAD para grabaciones largas mediante `model.with_vad(onnx_asr.load_vad("silero"))`.
- Manejo de kanji poco frecuentes mediante byte fallback de SentencePiece, con utilidad de restauración incluida en la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripción de audio japonés en servidores sin GPU: el encoder INT8 de 652 MB y el decodificador INT8 de 7,2 MB permiten ejecutar ASR en CPU con onnxruntime, adecuado para entornos cloud de bajo coste o dispositivos edge.
- Transcripción de reuniones y entrevistas: el modelo reconoce audio de 16 kHz y puede combinarse con VAD (Silero) para segmentar grabaciones largas y procesarlas por tramos.
- Indexación y búsqueda de contenido audiovisual: transcribir archivos de audio japoneses para generar índices textuales y habilitar búsqueda semántica sobre podcasts, vídeos o archivos de archivo.
- Atención al cliente y análisis de llamadas: transcribir conversaciones telefónicas en japonés para análisis de calidad, extracción de entidades y generación de resúmenes posteriores.
- Accesibilidad: generación de subtítulos en tiempo real o diferido para contenido en japonés, con un factor de tiempo real de 0,033 en M1 que deja margen para procesamiento concurrente.
- Pipelines de datos para entrenamiento de otros modelos: transcripción masiva de corpus de audio japonés para construir datasets de texto o para evaluación de sistemas TTS y de diálogo.
- Prototipado rápido y pruebas en CI: al no requerir GPU ni PyTorch, puede integrarse en contenedores ligeros y en flujos de integración continua para validar transcripciones de referencia.

## Benchmarks y rendimiento

Resultados sobre FLEURS ja test (650 utterances, subconjunto de asr-ja-bench v1.1). CER calculado con `cer_strict` de jacer v1.2. Factor de tiempo real medido en CPU Apple M1 con onnxruntime.

| Configuracion | CER | Real-time factor |
|---|---|---|
| Modelo original NeMo (PyTorch, CPU, float32) | 3,69 | 0,045 |
| float32 encoder + float32 decoder_joint | 3,69 (mismos tokens que el original en las 650) | 0,074 |
| INT8 encoder + float32 decoder_joint | 4,14 | 0,033 |
| INT8 encoder + INT8 decoder_joint | 4,19 | no disponible |
| onnx-asr 0.12, float32 | 3,69 (mismo texto, con `restore_bytes`) | no disponible |
| onnx-asr 0.12, `quantization="int8"` (ambos INT8) | 4,09 | no disponible |

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; en GPU, el encoder float32 ocupa 2,48 GB y el INT8 652 MB, más el decodificador (27,8 MB float32 o 7,2 MB INT8).
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con onnxruntime. Cualquier GPU con suficiente memoria podría ejecutar la versión ONNX si el runtime lo soporta, pero no se documenta.
- Consumer GPU: no es el objetivo; el modelo cabe holgadamente en cualquier GPU de consumo si se ejecuta en GPU, aunque la model card no lo valida.
- Despliegue: onnxruntime (CPU), onnx-asr (`pip install "onnx-asr[cpu,hub]"`), con opción de VAD Silero. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: factor de tiempo real de 0,033 con INT8 en M1 (unas 30 veces más rápido que tiempo real); 0,074 con float32. El modelo original en PyTorch CPU float32 marca 0,045.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS ja | Licencia | Formato |
|---|---|---|---|---|---|
| Haas-ja-v1.0-onnx (esta ficha) | ~0,6B | audio variable | 3,69 float32 / 4,14 INT8 | Apache-2.0 | ONNX |
| Haas-ja-v1.0 (original) | ~0,6B | audio variable | 3,69 | Apache-2.0 | NeMo/PyTorch |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | audio variable | no disponible para ja | no disponible | ONNX |

No se dispone en la información proporcionada de resultados comparativos con otros modelos ASR japoneses (por ejemplo, Whisper large-v3 o modelos específicos de japonés). Los datos de la comparativa con el original y con la exportación de parakeet se limitan a lo indicado en la model card.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- El CER sube de 3,69 (float32) a 4,14 (INT8 encoder) y 4,19 (INT8 completo); la cuantización introduce degradación medible.
- Los kanji poco frecuentes pueden aparecer como byte fallback de SentencePiece (`<0xE8>...`); es necesario aplicar `restore_bytes` para obtener texto legible (29 de 650 utterances en FLEURS ja).
- Para grabaciones largas se recomienda segmentar con VAD; no se documenta la longitud máxima de audio procesable de una vez.
- Es una exportación no oficial, no afiliada ni respaldada por third-intelligence; la calidad y el mantenimiento dependen de amazake13.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación específicos; consultar la model card original para limitaciones del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia y de los componentes de terceros (NeMo, SentencePiece).
- El rendimiento medido corresponde a CPU Apple M1; en otras CPUs los factores de tiempo real pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/amazake13/Haas-ja-v1.0-onnx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio de exportación: https://github.com/amazake13/perapera
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Exportación de referencia parakeet-tdt-0.6b-v2-onnx: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Métrica jacer: https://github.com/third-intelligence/jacer
