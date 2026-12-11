# framadhita/simak-asr-50m-turboctc

## Resumen

SimakASR-TurboCTC-50m es un modelo de reconocimiento automático del habla (ASR) en indonesio, desarrollado por el usuario framadhita, adaptado de la arquitectura Granite 5.0 TurboCTC (arXiv:2609.20104). Su rasgo diferencial es que está disenado especificamente para transcripcion en tiempo real (streaming), con una arquitectura de conformer híbrida causal por chunks que no requiere mirar hacia el futuro mas alla del chunk activo, lo que permite latencia acotada y memoria constante en flujos de audio en vivo.

El modelo cuenta con 50.866.304 parametros totales (aproximadamente 50 millones) y un tamano de repositorio de solo 0,2 GB, lo que lo posiciona como una opcion extremadamente ligera para despliegue en CPU, dispositivos edge y GPUs de consumo. Se ha entrenado exclusivamente con voz en indonesio proveniente de GigaSpeech 2 y Mozilla Common Voice, y se distribuye bajo licencia Apache 2.0.

La relevancia actual del modelo radica en su enfoque de causalidad estricta en todas las etapas del pipeline (frontend acustico, convoluciones depthwise y atencion), con un presupuesto de streaming bien definido: chunks de 640 ms de latencia y una ventana de contexto izquierdo de 10,24 segundos. Esto lo hace adecuado para aplicaciones de transcripcion en directo donde los modelos ASR offline convencionales no pueden operar con restricciones de latencia y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal por chunks (chunk-wise hybrid causal), 10 capas, hidden dim 512, 8 cabezas de atencion de 64 dim, FFN expansion 2x (dim interna 1.024) |
| Parametros totales | 50.866.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de contexto izquierdo de 128 frames (10,24 s); chunk activo de 8 frames de salida a 12,5 Hz (640 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer con 10 capas y un esquema de subsampling temporal de 4x repartido entre las capas 1 y 2 (de 50 Hz a 12,5 Hz). La innovacion principal es la conversion de todo el pipeline a causal estricto para streaming: STFT con padding solo izquierdo, floor dinamico de rango mediante maximo acumulado causal, normalizacion CMVN incremental y deltas causales con ventana de regresion hacia atras. Las convoluciones depthwise de las capas Conformer usan padding solo izquierdo y una cache de frontera rodante que almacena los `kernel_size - 1` frames previos, haciendo que el procesamiento por chunks sea matematicamente equivalente al procesamiento completo de la secuencia.

La atencion es hibrida: bidireccional dentro de cada chunk (para preservar contexto acustico y fonetico local) y causal entre chunks (las queries del chunk c solo atienden a chunks ≤ c). Se mantiene una KV cache con un limite fijo de chunks pasados (15 chunks + 1 actual = 128 frames), lo que acota el coste de atencion y la memoria en streams largos. Los tamanos de chunk se alinean al subsampling (4x antes de la capa 1, 2x antes de la capa 2) para que todas las capas operen sobre la misma unidad temporal fisica. Se conservan los embeddings posicionales relativos de Shaw. La decodificacion CTC es stateful: solo se conserva el ultimo token emitido entre chunks, permitiendo emision incremental de subpalabras en indonesio con memoria constante.

El entrenamiento se realizo exclusivamente con voz en indonesio de GigaSpeech 2 y Mozilla Common Voice. No se dispone de informacion sobre el numero total de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR CTC).

## Capacidades

- Reconocimiento automatico del habla en indonesio con transcripcion incremental por chunks.
- Streaming en tiempo real con latencia acotada de 640 ms por chunk y sin lookahead futuro.
- Memoria constante en streams de audio de duracion arbitraria gracias a la KV cache acotada y la cache de convolucion.
- Decodificacion CTC greedy stateful con emision incremental de subpalabras.
- Disenado para inferencia eficiente en CPU, dispositivos edge y GPUs de consumo.
- Soporte de audio en vivo con contexto izquierdo de hasta 10,24 segundos.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio multimodal ni modo de razonamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Subtitulado en directo de retransmisiones en indonesio: el modelo emite subpalabras cada 640 ms, adecuado para generar subtitulos con retardo minimo en emisiones de video o eventos.
- Transcripcion de reuniones y llamadas en tiempo real: la ventana de contexto izquierdo de 10,24 s permite mantener coherencia en conversaciones multi-turno sin acumular memoria.
- Asistentes de voz en dispositivos edge: con 50 M de parametros y 0,2 GB de pesos, puede ejecutarse en CPUs y dispositivos de recursos limitados para comandos de voz en indonesio.
- Dictado y notas de voz en aplicaciones moviles: la arquitectura causal y el bajo coste computacional permiten transcripcion on-device sin conexion a servidores.
- Analisis de centros de llamadas en indonesio: procesamiento de streams de audio de larga duracion con memoria constante para transcripcion y posterior analisis.
- Accesibilidad para personas con discapacidad auditiva en contenido en indonesio: generacion de subtitulos incrementales en tiempo real con latencia predecible.
- Integracion en pipelines de transcripcion por lotes: el modelo puede operar en modo chunk-wise para procesar grandes volumenes de audio con bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (50 M de parametros, pesos de 0,2 GB en el repositorio); las necesidades reales dependen de la cuantizacion y del runtime.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 4090, A100 o H100, aunque el modelo esta sobredimensionado para ellas; su objetivo principal es CPU y edge.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en GPUs integradas.
- Opciones de despliegue: el modelo requiere `custom_code` (arquitectura propia), por lo que no es compatible directamente con llama.cpp, Ollama o vLLM sin adaptacion. El despliegue habitual seria mediante la libreria `transformers` con `trust_remote_code=True` o el runtime propio del autor.
- Latencia y throughput estimados: latencia de chunk de 640 ms por diseno; no se dispone de cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Streaming nativo |
|---|---|---|---|---|---|
| SimakASR-TurboCTC-50m | 50,9 M | 10,24 s de contexto izquierdo | Indonesio | Apache 2.0 | Si (causal por chunks) |
| Whisper small | 244 M | 30 s | Multilingue | MIT | No (offline) |
| Whisper tiny | 39 M | 30 s | Multilingue | MIT | No (offline) |
| Wav2Vec2 base | 95 M | no disponible | Multilingue (fine-tuning) | Apache 2.0 | No (offline) |

La comparativa con Whisper y Wav2Vec2 es orientativa por tamano y categoria (ASR ligero); no se dispone de datos de rendimiento comparativo publicados para SimakASR-TurboCTC-50m. La ventaja diferencial del modelo es el streaming causal nativo con memoria constante, frente al procesamiento offline por ventanas de Whisper.

## Limitaciones y advertencias

- Entrenado exclusivamente en indonesio; no se garantiza un rendimiento adecuado en otros idiomas.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en WER/CER es desconocido.
- La latencia de 640 ms por chunk puede ser insuficiente para aplicaciones que requieran latencia sub-100 ms.
- El contexto izquierdo esta acotado a 10,24 s; no puede aprovechar contexto mas alla de esa ventana en streams largos.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo del autor y revisar su seguridad antes de desplegar en produccion.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en GigaSpeech 2 o Common Voice, o dominios muy especificos (medico, legal, tecnico).
- No se dispone de informacion sobre sesgos demograficos o dialectales del modelo.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo derivado de Granite 5.0 TurboCTC conviene verificar las condiciones de la obra original.
- El modelo tiene muy pocas descargas (96) y un solo like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/framadhita/simak-asr-50m-turboctc
- Paper de referencia (Granite 5.0 TurboCTC): https://arxiv.org/abs/2609.20104
- Dataset de entrenamiento: https://huggingface.co/datasets/framadhita/indo-asr-shar
- GigaSpeech 2: no disponible en la informacion proporcionada
- Mozilla Common Voice: no disponible en la informacion proporcionada
