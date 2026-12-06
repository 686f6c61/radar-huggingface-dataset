# dan-el-7/qwen3-asr-0.6b-qnn

## Resumen

Qwen3-ASR-0.6B-QNN es una compilación del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Alibaba Qwen, empaquetada por el desarrollador independiente dan-el-7 para ejecutarse sobre la NPU Hexagon de los procesadores Snapdragon mediante el execution provider QNN de ONNX Runtime. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales de Qwen, convertidos a fp16 y exportados con formas estáticas para que el grafo sea compatible con el compilador de Qualcomm.

El paquete resuelve un problema muy concreto: ejecutar ASR de calidad en el propio dispositivo Android, sin conexión y sin GPU dedicada, aprovechando el acelerador neuronal integrado en el SoC. Está pensado para la aplicación Anywhere Transcript, que descarga automáticamente el binario correspondiente a la generación de Hexagon del teléfono.

La relevancia es doble: por un lado demuestra que un decoder transformer de 0,6 mil millones de parámetros con caché KV estática puede compilarse a context binaries de QNN; por otro, publica cifras de latencia medidas con Qualcomm AI Hub sobre un Galaxy S25 (Snapdragon 8 Elite), con un rendimiento aproximado de 8 veces tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder transformer tipo Qwen3 (exportado a grafos ONNX estáticos para QNN) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 s por fragmento; caché KV estática de 512 posiciones (prefill de 128 tokens, decode de 1 token) |
| Tipos de cuantizacion | fp16 (paquetes publicados); W8A16 probado y descartado por colapso de la salida |
| Idiomas soportados | No disponible en la informacion proporcionada (el paquete incluye prompts de idioma forzado en `qwen3asr.json`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX + binarios QNN context (`encoder.onnx`/`.bin`, `prefill.onnx`, `decode.onnx`/`.bin`), embeddings en `embed_tokens.f16` y tabla `tokens.bin` |

## Arquitectura y entrenamiento

El modelo original Qwen3-ASR-0.6B combina un encoder de audio con un decoder autorregresivo de la familia Qwen3. En esta compilación el encoder consume ventanas de 8 segundos con mel de forma `(1,128,800)` y máscara de claves `(1,104)`, produciendo embeddings de audio `(1,104,1024)`. El decoder se divide en dos grafos que comparten un único conjunto de pesos: `prefill`, que procesa 128 tokens de una vez, y `decode`, que añade un token y devuelve el token greedy. La caché KV es estática, de 512 posiciones.

No hay entrenamiento adicional ni ajuste fino: la model card indica explícitamente que los pesos son los de Qwen, sin cambios salvo la conversión a fp16 y la exportación con formas estáticas. La innovación técnica está en el despliegue, no en el aprendizaje: los context binaries están ligados a una generación concreta de Hexagon (v69, v73, v75, v79 y v81), de modo que existe un zip por familia de chip. La decodificación es greedy y, según el autor, produce exactamente los mismos tokens que el modelo de referencia en `transformers`.

## Capacidades

- Reconocimiento automático del habla (transcripción) sobre audio de 8 segundos por ventana, con decodificación greedy.
- Ejecución totalmente offline en la NPU Hexagon del teléfono, sin conexión a red ni servidores externos.
- Selección de idioma mediante prompts de idioma forzado incluidos en la configuración del paquete.
- Integración con ONNX Runtime mediante el execution provider QNN.
- Empaquetado por generación de chip (v69 a v81), lo que permite descargar solo el binario compatible con el dispositivo.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Transcripción offline en Android: la aplicación Anywhere Transcript descarga el zip correspondiente al chip y transcribe audio en el propio dispositivo, sin enviar datos a la nube, lo que resulta adecuado para contenido sensible o entornos sin conectividad.
- Notas de voz y reuniones: con ventanas de 8 s y un rendimiento cercano a 8 veces tiempo real en Snapdragon 8 Elite, permite transcribir grabaciones largas en segundo plano mientras el usuario sigue usando el teléfono.
- Subtitulado local de contenido multimedia: al ejecutarse en la NPU y no en la CPU, deja libres los núcleos de aplicación para la reproducción de vídeo y reduce el consumo energético frente a una inferencia en CPU.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios con dificultades auditivas o motoras, con la ventaja de que el procesamiento no sale del dispositivo.
- Cumplimiento normativo y privacidad: sectores como sanidad, legal o educación pueden transcribir entrevistas o clases sin transferir audio a terceros, apoyándose en la licencia Apache-2.0 para integrarlo en productos propios.
- Investigación en ASR embebido: sirve como referencia reproducible para medir el coste de compilar un decoder transformer de 0,6 B en QNN, comparar generaciones de Hexagon y evaluar el impacto de fp16 frente a W8A16.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER LibriSpeech test-clean | 1,63 % | Export fp32 de los mismos grafos, 100 utterances |
| WER LibriSpeech test-other | 4,72 % | Export fp32 de los mismos grafos, 100 utterances |
| Latencia encoder | 10,4 ms por ventana de 8 s | Galaxy S25 (Snapdragon 8 Elite), todo en NPU, medido por Qualcomm AI Hub |
| Latencia prefill | 36 ms por 128 tokens | Mismo dispositivo y configuración |
| Latencia decode | 31 ms por token | Mismo dispositivo y configuración |
| Rendimiento global | Aproximadamente 8 veces tiempo real | Voz típica, mismo dispositivo |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos ASR (por ejemplo, MMLU, HumanEval o GSM8K no aplican a esta tarea).

## Requisitos de hardware

- NPU Hexagon de una de las generaciones soportadas: v69 (Snapdragon 8 Gen 1 / 8+ Gen 1), v73 (Snapdragon 8 Gen 2 / 8s Gen 3), v75 (Snapdragon 8 Gen 3), v79 (Snapdragon 8 Elite) o v81 (Snapdragon 8 Elite Gen 5).
- No se ejecuta en GPU de escritorio ni en CPU genérica a través de estos paquetes: los context binaries están ligados a la generación de Hexagon.
- Tamaño del repositorio: 9,5 GB, repartido entre los cinco zips por familia de chip; cada dispositivo descarga solo el suyo.
- Memoria: no disponible en la información proporcionada; la caché KV estática es de 512 posiciones y los embeddings ocupan 151936 × 1024 en fp16.
- Despliegue: ONNX Runtime con el execution provider QNN dentro de una aplicación Android; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput medidos en Snapdragon 8 Elite: 10,4 ms por ventana de encoder, 36 ms por prefill de 128 tokens y 31 ms por token de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-QNN (este) | 0,6 B | Ventana de 8 s, caché KV de 512 | NPU Hexagon v69-v81 | Apache-2.0 | Hugging Face, 5 zips por chip |
| Qwen3-ASR-0.6B-hf (base) | 0,6 B | No disponible | GPU/CPU con transformers | Apache-2.0 | Hugging Face |
| Whisper small | 244 M | Ventanas de 30 s | CPU/GPU, múltiples runtimes | MIT | Hugging Face, amplia adopción |
| Whisper large-v3 | 1,55 B | Ventanas de 30 s | GPU preferentemente | MIT | Hugging Face |

La comparación con Whisper es orientativa por categoría (ASR de tamaño pequeño-medio); no se dispone de cifras de WER comparativas entre ambos modelos en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado a una generación concreta de Hexagon: un zip descargado para el chip equivocado no funcionará.
- Solo se publican pesos fp16; el intento con W8A16 (8 bits) provocó colapso de la salida, por lo que no hay una vía de cuantización más agresiva validada.
- La decodificación es greedy y con formas estáticas, lo que limita la flexibilidad frente al modelo de referencia (sin beam search ni longitudes dinámicas).
- El procesamiento se realiza en ventanas de 8 s, de modo que la transcripción de audio largo requiere segmentación y ensamblaje externos.
- Los idiomas soportados no se detallan en la información disponible; la selección depende de prompts de idioma forzado incluidos en la configuración.
- No hay datos publicados sobre sesgos, tasa de alucinación ni robustez ante ruido, acentos o solapamiento de hablantes.
- El autor no está afiliado ni respaldado por Qwen ni por Qualcomm; el soporte y el mantenimiento dependen de un único desarrollador.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar el archivo `LICENSE` incluido y las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dan-el-7/qwen3-asr-0.6b-qnn
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Aplicación Anywhere Transcript: https://github.com/dan-el-7/anywhere-transcript
