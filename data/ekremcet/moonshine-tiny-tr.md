# ekremcet/moonshine-tiny-tr

## Resumen

Moonshine Tiny TR es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por el usuario ekremcet a partir del modelo base UsefulSensors/moonshine-tiny. Se trata de un encoder-decoder compacto de 20 millones de parámetros que hereda la arquitectura Moonshine y la adapta al turco mediante un tokenizador BPE propio de 8.192 tokens y un proceso de destilación con Whisper-Large como profesor para las etiquetas de puntuación y mayúsculas. El resultado es un modelo capaz de transcribir audio de 16 kHz de longitud variable sin el relleno fijo de 30 segundos que impone Whisper.

Su relevancia radica en la combinación de tamaño reducido, licencia MIT y distribución dual en PyTorch (safetensors) y ONNX cuantizado a INT8, lo que permite ejecutarlo en el navegador vía Transformers.js con WebGPU o WASM y en CPU a velocidades de 40 a 90 veces el tiempo real. Con 39 descargas y publicado a finales de 2026, es un modelo nicho orientado a aplicaciones de borde y transcripción en turco con puntuación y mayúsculas nativas.

La propuesta encaja en escenarios donde el coste por inferencia y la privacidad pesan más que la precisión absoluta: subtitulado local, asistentes de voz en navegador o procesamiento de audio en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (MoonshineForConditionalGeneration) |
| Parametros totales | 20.014.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones (max_position_embeddings del decoder); audio de entrada de longitud variable a 16 kHz |
| Tipos de cuantizacion | INT8/UINT8 (ONNX quantized), FP32 (ONNX y safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 77 MB), ONNX FP32 (encoder 31 MB, decoder 49 MB), ONNX INT8 (encoder 8,05 MB, decoder 13,40 MB) |

Detalles adicionales: d_model de 288, 6 capas de encoder y 6 de decoder, 8 cabezas de atención, tokenizador BPE turco de 8.192 tokens con soporte para ç, ğ, ı, İ, ö, ş, ü, apóstrofos y puntuación. Tamaño total del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, un encoder-decoder transformer pensado para ASR con entrada de forma de onda cruda y longitud variable, lo que elimina el padding fijo a 30 segundos característico de Whisper y reduce el coste computacional en clips cortos. El encoder procesa la señal de audio mediante tres capas convolucionales (conv1 a conv3) seguidas de 6 bloques transformer; el decoder consta de otros 6 bloques con atención cruzada y un tokenizador BPE turco de 8.192 entradas entrenado específicamente para este modelo.

El entrenamiento parte de los pesos preentrenados de UsefulSensors/moonshine-tiny (front-end acústico y bloques del transformer) y añade el tokenizador turco nuevo. El corpus combina datos reales y sintéticos: Common Voice 27 TR, YODAS2 TR, Khan Academy TR, el split de entrenamiento de FLEURS-TR, Alania CC-BY, dígitos y nombres sintéticos en turco, y etiquetas de puntuación destiladas de Whisper-Large (con filtro por acuerdo) sobre los splits de entrenamiento de ISSAI y MediaSpeech. Se aplican aumentos de datos como perturbación de velocidad (0,9x a 1,1x), simulación de micrófono y códec de banda estrecha a 8 kHz, mezcla de ruido de fondo con SNR entre 6 y 28 dB, jitter de ganancia y enmascaramiento temporal de la forma de onda. El proceso finaliza con promediado de pesos entre múltiples checkpoints.

## Capacidades

- Transcripción de voz a texto en turco con mayúsculas y puntuación nativas, sin postprocesado externo.
- Entrada de audio de 16 kHz mono de longitud variable, sin recorte ni padding a 30 segundos.
- Decodificación greedy y beam search (beam-4 documentado), con parámetros de penalización por repetición y n-gramas repetidos.
- Ejecución en navegador mediante Transformers.js con backends WebGPU y WASM.
- Inferencia en CPU con ONNX INT8 a velocidades de 40 a 90 veces el tiempo real.
- Soporte de caracteres turcos completos (ç, ğ, ı, İ, ö, ş, ü) y apóstrofos.
- Compatibilidad con el pipeline automatic-speech-recognition de transformers y con endpoints compatibles.
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado local en navegador: integración vía Transformers.js con WebGPU o WASM para transcribir audio del usuario sin enviar datos a un servidor, aprovechando los 21,45 MB del paquete INT8 y la licencia MIT.
- Asistentes de voz en aplicaciones web: dictado y comandos de voz en turco ejecutados en el cliente, con latencia de 90 a 200 ms por clip de 8 segundos en CPU.
- Transcripción de reuniones y notas de voz en dispositivos de borde: el modelo procesa audio de longitud variable a 16 kHz y produce texto con puntuación, adecuado para grabar y transcribir en movilidad sin GPU.
- Procesamiento por lotes de archivos de audio turcos en servidores sin GPU: el ONNX INT8 permite throughput alto en CPU, útil para pipelines de archivado o indexación de contenido audiovisual.
- Accesibilidad en tiempo real: generación de subtítulos para vídeo pregrabado o streaming de baja latencia en turco, con la ventaja de que el modelo no requiere padding fijo.
- Preprocesado para pipelines de NLP en turco: transcripción de encuestas, entrevistas o llamadas de atención al cliente antes de pasarlas a un modelo de lenguaje o a un sistema de análisis.
- Prototipado e investigación en ASR de bajo recurso: base ligera y reproducible para experimentos de destilación o ajuste fino en turco con requisitos de hardware mínimos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test turcos sellados (sin solapamiento de enunciados con el entrenamiento). WER y CER normalizados aplican minúsculas turcas (İ→i, I→ı) y eliminan puntuación; WER bruto conserva mayúsculas, apóstrofos y puntuación.

| Conjunto de test | Clips | Beam-4 WER norm. | Beam-4 CER norm. | Greedy WER norm. | Greedy CER norm. | Beam-4 WER bruto |
|---|---:|---:|---:|---:|---:|---:|
| FLEURS-TR test | 743 | 17,66% | 5,20% | 20,39% | 6,13% | 25,83% |
| Common Voice 27 TR test | 833 | 16,68% | 4,76% | 20,72% | 6,34% | 22,40% |
| MediaSpeech-TR test (TV) | 251 | 19,63% | 6,70% | 22,86% | 8,00% | 20,48% |
| ISSAI Turkish test | 796 | 18,65% | 6,14% | 22,13% | 7,61% | 18,85% |

Rendimiento en CPU con ONNX INT8: entre 90 y 200 ms de extremo a extremo para un clip turco de 8,16 s, lo que equivale a un RTF de 0,011 a 0,025 (40x a 90x tiempo real). El ONNX FP32 reproduce token a token la decodificación greedy de PyTorch.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el paquete INT8 ONNX ocupa 21,45 MB en disco y puede residir íntegramente en memoria de sistema o en caché de navegador.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU moderna. En GPU, cualquier tarjeta con soporte WebGPU (por ejemplo, RTX 4090, A100 o H100) ejecuta el modelo con enorme holgura, pero el cuello de botella es el audio, no el modelo.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU reciente; también en dispositivos móviles vía WASM.
- Opciones de despliegue: transformers (PyTorch), Transformers.js (WebGPU/WASM), ONNX Runtime, y cualquier runtime compatible con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 90 a 200 ms por clip de 8,16 s en CPU con INT8 (RTF 0,011 a 0,025); en GPU la latencia sería menor, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Moonshine Tiny TR | 20,0 M | 512 posiciones; audio variable 16 kHz | Turco | MIT | ASR de borde, ONNX INT8, navegador |
| UsefulSensors/moonshine-tiny (base) | ~27 M (tiny original) | Audio variable 16 kHz | Inglés | MIT | ASR de borde en inglés |
| Whisper tiny | 39 M | 30 s fijos | Multilingüe (99 idiomas) | MIT | ASR generalista con padding fijo |
| Whisper small | 244 M | 30 s fijos | Multilingüe | MIT | ASR de mayor precisión, más coste |

Frente a Whisper tiny, Moonshine Tiny TR ofrece un tokenizador turco específico y entrada de audio sin padding fijo, a costa de perder cobertura multilingüe. Frente a Whisper small, es aproximadamente 12 veces menor y mucho más rápido en CPU, con una penalización esperable en WER que no se puede cuantificar con los datos disponibles. No se dispone de cifras de benchmarks de los modelos comparados en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Solo soporta turco; no es un modelo multilingüe y fallará o producirá salidas degradadas en otros idiomas.
- El WER bruto es notablemente superior al normalizado (por ejemplo, 25,83% frente a 17,66% en FLEURS-TR), lo que indica que la puntuación y las mayúsculas no son perfectas.
- Riesgo de alucinación en audio con ruido, música o habla no turca; el modelo puede generar texto plausible sin correspondencia acústica.
- El contexto del decoder está limitado a 512 posiciones, lo que acota la duración de las transcripciones por pasada.
- No se documentan sesgos específicos, pero al entrenarse con corpus abiertos (Common Voice, FLEURS, MediaSpeech) puede heredar sesgos de dominio, acento y género de esas fuentes.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- Modelo con pocas descargas (39) y sin validación externa independiente; los benchmarks son autoinformados.
- No apto para tareas de tool calling, agentes, visión ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/moonshine-tiny-tr
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio Moonshine (referencia de arquitectura): no disponible en la información proporcionada
- Paper de Moonshine: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
