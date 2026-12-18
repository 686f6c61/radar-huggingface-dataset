# debdut/nemotron-3.5-asr-streaming-0.6b-coreml-mixed_4_8_tight

## Resumen

`debdut/nemotron-3.5-asr-streaming-0.6b-coreml-mixed_4_8_tight` es una conversion a CoreML del modelo de reconocimiento automatico del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el usuario debdut. El modelo original es un sistema ASR streaming de NVIDIA basado en arquitectura FastConformer-RNNT con 0,6 mil millones de parametros, disenado para transcripcion en tiempo real con baja latencia y soporte multilingue. Esta variante concreta empaqueta el encoder en formato CoreML optimizado para la Neural Engine (ANE) de Apple con cuantizacion mixta W8/W4, y mantiene el decoder en un binario Metal separado.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de ASR streaming de NVIDIA en hardware Apple (ANE + GPU Metal), algo poco habitual en el ecosistema open source, donde la mayoria de conversiones CoreML de modelos ASR se limitan a modelos pequenos tipo Whisper. El repositorio ocupa aproximadamente 0,6 GB y no presenta descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer + decoder RNN-T), variante streaming con ventana deslizante |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con `sliding_window=57` y `lookahead` configurable en [0, 3, 6, 13]) |
| Tipos de cuantizacion | Mixta W8/W4 (encoder ANE); decoder en Metal sin cuantizacion especificada |
| Idiomas soportados | Multilingue: en, hi, ja, zh; europeos/arabes via `prompt_dictionary`; bn, kn, ml, mr, ta, te, th fuera de vocabulario SentencePiece |
| Licencia | no disponible |
| Formato de pesos | CoreML (`pre_encode.mlmodelc`, `encoder_ane_0..2.mlmodelc`) + Metal (`decoder_metal.bin`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR streaming de NVIDIA basado en FastConformer-RNNT. FastConformer es una variante eficiente del Conformer (que combina auto-atencion y convoluciones) optimizada para secuencias largas de audio mediante atencion con ventana deslizante. El decoder es de tipo RNN-T (Recurrent Neural Network Transducer), que permite transcripcion incremental sin necesidad de segmentar el audio en trozos fijos.

La variante publicada por debdut es una conversion a CoreML para ejecucion en Apple Neural Engine. El encoder se divide en tres submodelos `encoder_ane_0..2.mlmodelc` con cuantizacion mixta W8/W4, mientras que el decoder se mantiene como binario Metal. Se conservan las capacidades de streaming del modelo original: ventana deslizante de 57 frames, `lookahead` configurable en [0, 3, 6, 13] y condicionamiento por idioma mediante prompt (`--lang`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens de audio, ni si hubo etapas de ajuste fino o RLHF.

## Capacidades

- Reconocimiento automatico del habla en streaming con baja latencia (modo `--stream`).
- Transcripcion multilingue: ingles, hindi, japones y chino como idiomas principales; otros idiomas europeos y arabes mediante `prompt_dictionary`.
- Condicionamiento por idioma mediante prompt (`--lang`), util para desambiguar transcripciones en audio multilingue.
- Control de latencia mediante `lookahead` configurable (0, 3, 6 o 13 frames), permitiendo intercambiar precision por velocidad.
- Ejecucion en Apple Neural Engine (encoder) y GPU Metal (decoder), sin necesidad de GPU NVIDIA.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones macOS/iOS: el modelo puede integrarse en apps nativas de Apple para dictado o subtitulado en directo, aprovechando la ANE para reducir consumo energetico y liberar la CPU.
- Subtitulado de reuniones y videollamadas: con `sliding_window=57` y `lookahead` bajo (0 o 3), el modelo produce transcripciones incrementales adecuadas para subtitulos casi en directo en ingles, hindi, japones o chino.
- Asistentes de voz offline en dispositivos Apple: al ejecutarse en CoreML sin dependencias de nube, permite dictado y comandos de voz en local, relevante para privacidad y escenarios sin conectividad.
- Transcripcion de contenido multimedia en pipelines de edicion: integrable en herramientas de postproduccion en macOS para generar transcripciones con marcas temporales y alimentar busqueda por texto en archivos de audio/video.
- Accesibilidad: generacion de subtitulos automaticos para personas con discapacidad auditiva en apps de Apple, con soporte multilingue para comunidades que hablan hindi, japones o chino.
- Investigacion en ASR eficiente: el modelo sirve como referencia para estudiar el impacto de la cuantizacion mixta W8/W4 en la precision de un FastConformer-RNNT al portarlo a ANE, comparando con la version original en PyTorch.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Tamano en disco | 566,9 MB | Bundle del encoder ANE |
| Tiempo de carga | 11,46 s | — |
| RTFx | 70,8 | Factor de tiempo real (velocidad relativa a tiempo real) |

No se han publicado resultados de benchmarks de precision (WER, CER) en la informacion disponible. La unica metrica de rendimiento proporcionada es el RTFx de 70,8 y el tiempo de carga de 11,46 s para el bundle del encoder.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle del encoder ocupa 566,9 MB en disco; en ejecucion, el modelo completo (encoder ANE + decoder Metal) requiere aproximadamente 1-2 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Neural Engine; no es compatible con GPU NVIDIA ni AMD en su forma actual CoreML.
- Cabe en hardware consumer: si, en cualquier Mac con Apple Silicon o iPhone/iPad recientes con ANE.
- Opciones de despliegue: CoreML (`coremltools`), con `compute_units=ct.ComputeUnit.ALL` para usar ANE + GPU + CPU; el decoder Metal requiere el runtime Metal de Apple. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 70,8 en el encoder ANE segun el autor; no se proporcionan cifras de latencia extremo a extremo ni throughput del decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-ASR-Streaming-0.6B (CoreML, este) | 0,6B | Streaming, sliding_window=57, lookahead 0-13 | Multilingue (en, hi, ja, zh + otros) | no disponible | CoreML + Metal |
| Whisper large-v3 | 1,55B | No streaming nativo (segmentado) | ~99 idiomas | MIT | PyTorch, GGUF, CoreML (terceros) |
| NVIDIA Parakeet-TDT / RNNT | ~0,6B | Streaming segun variante | Principalmente ingles | CC-BY-4.0 (segun variante) | PyTorch, ONNX |
| FunASR / SenseVoice | ~0,2-1B | Streaming segun variante | Chino, ingles, multilingue | Apache 2.0 / MIT (variable) | PyTorch, ONNX |

La ventaja principal de esta variante frente a Whisper es el streaming nativo con latencia controlable y la ejecucion en ANE; frente a los modelos NVIDIA originales en PyTorch, la ventaja es el despliegue local en Apple Silicon sin dependencias de CUDA.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` antes de usarlo en produccion.
- Idiomas fuera de vocabulario: bengali, kannada, malayalam, marathi, tamil, telugu y tailandes no estan cubiertos por el vocabulario SentencePiece, por lo que no se transcribiran correctamente.
- Precision no verificada: no se han publicado metricas de WER/CER para esta conversion cuantizada W8/W4, por lo que se desconoce la degradacion respecto al modelo original.
- Dependencia de Apple: solo funciona en hardware Apple con CoreML y Metal; no es portable a Linux, Windows ni servidores con GPU NVIDIA.
- Requiere aplicar `prompt_projector` en el host: segun la model card, el bundle del encoder ANE necesita un paso adicional en el codigo del host, lo que anade complejidad de integracion.
- Riesgo de alucinacion en ASR: como cualquier modelo RNNT, puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos no vistos o cambios de idioma dentro de una misma frase.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/nemotron-3.5-asr-streaming-0.6b-coreml-mixed_4_8_tight
- Modelo base: `nvidia/nemotron-3.5-asr-streaming-0.6b` (referenciado en la model card, sin URL directa proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
