# ferran-artero/stt_ca-es_conformer_transducer_large-onnx

## Resumen

Conversión a ONNX del modelo de reconocimiento automático del habla (ASR) `projecte-aina/stt_ca-es_conformer_transducer_large`, desarrollado originalmente por el Projecte AINA (Language Technologies Unit del Barcelona Supercomputing Center) a partir de `nvidia/stt_es_conformer_transducer_large`. El modelo realiza transcripción de voz en catalán (incluyendo valenciano y balear) y castellano mediante una arquitectura Conformer-Transducer (RNN-T).

La aportación de esta ficha es la exportación a formato ONNX en dos piezas (encoder y decoder+joint) y la cuantización de los pesos del encoder a 8 bits (esquema MatMulNBits con bloques de 64), lo que reduce el encoder de 481 MB a 191 MB manteniendo las activaciones en float32. El objetivo es ejecutar el reconocimiento de voz directamente en el navegador con `onnxruntime-web`, aunque también funciona con `onnxruntime` en Python o Node.

Es relevante porque permite ASR de calidad en cliente sin servidor, con WER en torno al 9-10 % en pruebas con acentos valenciano y balear, y con paridad exacta de resultados entre la ejecución WASM en navegador y Python. Es el motor de la herramienta abierta Subtitula't, orientada a generar subtítulos en catalán localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Transducer (RNN-T), encoder Conformer + decoder LSTM + joint |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio procesada por tramos; salida del encoder con una trama cada 40 ms) |
| Tipos de cuantizacion | float32 y q8w (pesos a 8 bits con MatMulNBits, bloques de 64; activaciones float32) |
| Idiomas soportados | catalan (valenciano, balear) y castellano (ca, es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.q8w.onnx, encoder.onnx, decoder_joint.onnx); tokens SentencePiece en tokens.txt |

## Arquitectura y entrenamiento

El modelo es un Conformer-Transducer (RNN-T): un encoder Conformer que procesa espectrogramas log-mel de 80 bandas a 16 kHz y produce representaciones de 512 dimensiones con una trama cada 40 ms, un decoder LSTM con estados de 640 dimensiones y una capa joint que emite logits sobre un vocabulario de 257 símbolos (256 piezas SentencePiece más el token blank en el índice 256). La decodificación es greedy, con un máximo de 10 símbolos por trama y transición a la trama siguiente cuando gana el blank sin actualizar estado ni último token.

El preprocesado replica el de NeMo: preénfasis 0,97, ventana de Hann de 400 muestras, n_fft 512, salto de 160, 80 bandas mel, `log(x + 2^-24)` y normalización por banda. El paquete incluye `mel_fb.npy` y `finestra.npy` para reproducir exactamente el espectrograma, además de una copia de Silero VAD v5 (MIT) con la que se ha validado el motor. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO; el modelo base deriva de `nvidia/stt_es_conformer_transducer_large` y fue adaptado por el Projecte AINA al catalán y castellano.

## Capacidades

- Reconocimiento automático del habla (ASR) en catalán y castellano, con cobertura de variantes valenciana y balear.
- Transcripción con marcas de tiempo a nivel de palabra (la implementación de referencia de Subtitula't genera "paraules amb temps").
- Ejecución en navegador mediante `onnxruntime-web` (WASM multihilo) y en Python o Node mediante `onnxruntime`.
- Detección de actividad de voz (VAD) integrada a través de Silero VAD v5 incluido en el paquete.
- Decodificación greedy sobre transducer con gestión de estados LSTM por trama.
- No soporta tool calling, agentes, visión, audio generativo ni modos de razonamiento; es un modelo exclusivamente de transcripción.

## Casos de uso

- Subtitulado en navegador: integrar el encoder `q8w` y el `decoder_joint` con `onnxruntime-web` para generar subtítulos en catalán de vídeos o audio del usuario sin enviar datos a un servidor, como hace Subtitula't.
- Transcripción de reuniones y notas de voz en catalán/castellano: procesar audio de 16 kHz, aplicar VAD para segmentar y transcribir con marcas de tiempo por palabra para alinear con el audio.
- Accesibilidad web: añadir subtítulos en tiempo real o diferidos a contenidos audiovisuales en catalán dentro de una aplicación web progresiva, aprovechando la ejecución WASM.
- Procesado por lotes en Python: usar `onnxruntime` con el encoder en float32 o q8w para transcribir archivos de audio en pipelines de datos (por ejemplo, corpus de entrevistas o archivos de radio).
- Investigación en dialectología: analizar transcripciones de habla valenciana y balear con un modelo ajustado a esas variantes, teniendo en cuenta que normaliza algunas formas dialectales.
- Integración en aplicaciones de atención al ciudadano: transcripción local de consultas orales en catalán y castellano en administraciones públicas, con la ventaja de que el audio no sale del dispositivo.
- Validación de calidad de ASR: usar el par encoder float32 / q8w para comparar impacto de cuantización en WER con datos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER sobre 38 frases grabadas, 19 en valenciano y 19 en balear):

| Configuracion | WER 38 frases |
|---|---|
| NeMo → ONNX float32 | 9,9 % |
| Encoder q8w (este) | 9,4 % – 10,2 % según la decodificación |
| Motor completo de Subtitula't (VAD + rescate de frases) | 9,4 % en frases; 7,0 % en un vídeo de noticias en balear con música (2,8 min) |

No se han publicado resultados de benchmarks estándar (MMLU, Common Voice, Fleurs, etc.) en la información disponible. La model card indica que la ejecución en navegador (WASM multihilo) produce exactamente el mismo resultado que con `onnxruntime` en Python.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder q8w ocupa 191 MB y el decoder_joint 17 MB, por lo que el peso en memoria de los pesos es de unos 208 MB más activaciones y buffers de espectrograma.
- GPU recomendadas: no disponible; el diseño está orientado a CPU y navegador. En servidor, cualquier GPU con suficiente memoria para los pesos y activaciones puede ejecutar `onnxruntime` con backend CUDA o TensorRT.
- Cabe en GPU de consumo: sí, con amplio margen (pesos q8w de ~208 MB); también en CPU y en navegador mediante WASM.
- Opciones de despliegue: `onnxruntime-web` (navegador, WASM multihilo), `onnxruntime` en Python y Node; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este formato de modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la salida del encoder es una trama cada 40 ms de audio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ferran-artero/stt_ca-es_conformer_transducer_large-onnx (este) | Conformer-Transducer (RNN-T) | ca, es | ONNX (q8w y float32) | CC-BY-4.0 | Hugging Face, repo de 0,7 GB |
| projecte-aina/stt_ca-es_conformer_transducer_large | Conformer-Transducer (RNN-T) | ca, es | NeMo (no ONNX) | CC-BY-4.0 | Hugging Face |
| nvidia/stt_es_conformer_transducer_large | Conformer-Transducer (RNN-T) | es | NeMo | no disponible en la información | Hugging Face |

El modelo base de AINA y el de NVIDIA comparten arquitectura y procedencia, pero no están exportados a ONNX ni cuantizados para navegador. No se dispone de comparativas de rendimiento con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y normalización dialectal: el modelo normaliza algunas formas dialectales, por ejemplo "varen" → "van", lo que puede afectar a transcripciones que requieran fidelidad literal al habla valenciana o balear.
- Riesgo de alucinación en ASR: no se documenta, pero como todo modelo transducer puede producir sustituciones o inserciones en audio ruidoso; la model card reporta 7,0 % de WER en un vídeo con música usando el motor completo con VAD.
- Limitaciones de idioma: cobertura declarada solo para catalán y castellano; no hay datos de rendimiento en otras lenguas.
- Restricciones de licencia: CC-BY-4.0 exige atribución al Projecte AINA y al autor de la conversión; el componente Silero VAD tiene licencia MIT separada.
- Caveat de producción: la cuantización q8w introduce una variación de WER de hasta ~0,8 puntos respecto a float32 según la decodificación; para aplicaciones sensibles puede preferirse `encoder.onnx` en float32 (481 MB).
- El paquete incluye ficheros auxiliares (`mel_fb.npy`, `finestra.npy`, `tokens.txt`, `config.json`) necesarios para reproducir el preprocesado; no son opcionales.
- El modelo está pensado para decodificación greedy; no se documentan modos de decodificación con haz (beam search) ni LM externo.

## Enlaces

- Hugging Face: https://huggingface.co/ferran-artero/stt_ca-es_conformer_transducer_large-onnx
- Modelo base: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- Modelo NVIDIA de referencia: https://huggingface.co/nvidia/stt_es_conformer_transducer_large
- Repositorio Subtitula't: https://github.com/ferran-artero/subtitula-t
- Motor de referencia en Python: https://github.com/ferran-artero/subtitula-t/tree/main/eines/motor_ref
- Motor en JavaScript: https://github.com/ferran-artero/subtitula-t/tree/main/web/js/motor
- Conversión de modelos: https://github.com/ferran-artero/subtitula-t/tree/main/eines/models
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
