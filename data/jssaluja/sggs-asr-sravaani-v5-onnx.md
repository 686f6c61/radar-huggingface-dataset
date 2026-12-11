# jssaluja/sggs-asr-sravaani-v5-onnx

## Resumen

sggs-asr-sravaani-v5-onnx es un modelo de reconocimiento automatico del habla (ASR) especializado en punyabi escrito en gurmuji, publicado por el usuario jssaluja. Se trata de la exportacion ONNX cuantizada dinamicamente a int8 del checkpoint promediado de un ajuste fino CTC sobre el modelo base ARTPARK-IISc/SraVaani-1.0, orientado especificamente al corpus del Sri Guru Granth Sahib (SGGS) y a grabaciones de kirtan y paath. El modelo esta pensado para inferencia en CPU, sin necesidad de GPU, y el grafo ONNX incluye el frontend de audio, el encoder y la cabeza CTC completa.

El modelo resuelve el problema de la transcripcion automatica de recitaciones y cantos religiosos sij en punyabi, un dominio con vocabulario especializado (vocabulario SentencePiece de 512 piezas derivado de Gurbani) y con caracteristicas acusticas particulares (canto, melodia, recitacion ritmica) que los modelos ASR genericos no cubren bien. La ventana de contexto no aplica en el sentido de los modelos de lenguaje: es un modelo acustico CTC que procesa audio a 16 kHz y emite 12,5 frames por segundo.

Es relevante ahora porque ofrece un artefacto compacto (0,7 GB en el repositorio, 673.914.980 bytes para el ONNX int8), listo para desplegar en CPU con onnxruntime, con metricas de WER/CER publicadas sobre un conjunto de desarrollo de 2.246 filas y con un enfoque de cuantizacion que reduce el coste de despliegue sin requerir hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CTC (basado en ARTPARK-IISc/SraVaani-1.0) con cabeza CTC; grafo ONNX que incluye frontend, encoder y cabeza |
| Parametros totales | no disponible (pesos int8 de 673.914.980 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio a 16 kHz mono float32 y emite 12,5 frames por segundo |
| Tipos de cuantizacion | int8 con cuantizacion dinamica sobre operadores MatMul |
| Idiomas soportados | pa, pan (punyabi, escritura gurmuji) |
| Licencia | no disponible |
| Formato de pesos | ONNX (sggs-asr-sravaani-v5.int8.onnx) y SentencePiece (bpe.model) |

## Arquitectura y entrenamiento

El modelo es un ASR acustico CTC construido sobre ARTPARK-IISc/SraVaani-1.0, con un vocabulario SentencePiece de 512 piezas especifico de Gurbani y una cabeza CTC de 513 clases (la clase en blanco es el ID 512, el ultimo). El checkpoint exportado es el promedio de las epocas 17, 18, 19, 20 y 21 del ajuste fino realizado en el repositorio jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first. El grafo ONNX integra el frontend de audio, el encoder y la cabeza CTC, de modo que la entrada es PCM mono float32 a 16 kHz (`audio`, forma `[1, samples]`) junto con `audio_len` (int64, `[1]`), y la salida son puntuaciones CTC a nivel de frame (`log_probs`) y el numero de frames validos (`out_len`).

La innovacion principal es la especializacion en el dominio SGGS: vocabulario derivado de Gurbani y ajuste fino sobre datos de kirtan y paath. La cuantizacion int8 es dinamica y se aplica sobre los operadores MatMul, lo que permite inferencia en CPU. No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo CTC). El modelo no realiza decodificacion con modelo de lenguaje ni alineamiento forzado.

## Capacidades

- Transcripcion de voz a texto en punyabi (gurmuji) a partir de audio mono a 16 kHz.
- Reconocimiento especializado en recitacion de Gurbani, kirtan y paath.
- Emision de texto acustico crudo mediante decodificacion CTC codiciosa (argmax por frame con colapso de repeticiones y eliminacion del token en blanco).
- Inferencia en CPU mediante onnxruntime (CPUExecutionProvider).
- No realiza alineamiento forzado ni genera marcas de tiempo por palabra.
- No incorpora modelo de lenguaje para decodificacion ni rescoring.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision ni audio mas alla del pipeline ASR descrito.

## Casos de uso

- Transcripcion de recitaciones de Gurbani: el modelo convierte grabaciones de paath en texto gurmuji, aprovechando su vocabulario especializado de 512 piezas y su ajuste fino sobre 1.569 filas de desarrollo de paath (WER 0,1213).
- Archivado y busqueda de kirtan: permite generar transcripciones de grabaciones de kirtan (677 filas de desarrollo, WER 0,1839) para indexar y buscar contenido en archivos religiosos.
- Herramientas de accesibilidad para comunidades punyabihablantes: subtitulado o transcripcion de discursos y recitaciones en gurmuji en entornos sin GPU, gracias a la inferencia en CPU.
- Despliegue en dispositivos de borde: el artefacto int8 (673.914.980 bytes) y la dependencia unicamente de onnxruntime permiten ejecutarlo en servidores modestos o equipos de sobremesa sin acelerador.
- Preprocesamiento de corpus para investigacion linguistica: generar transcripciones automaticas de audio en punyabi para su posterior revision humana y anotacion.
- Filtrado de contenido musical: el modelo emite texto en muy pocos clips de un conjunto de validacion solo musical (2 de 117), lo que permite usarlo como filtro para separar recitacion de musica instrumental.
- Prototipado rapido de pipelines ASR en punyabi: la API ONNX sencilla (entrada `audio` y `audio_len`, salida `log_probs` y `out_len`) facilita la integracion en scripts de Python con sentencepiece y numpy.

## Benchmarks y rendimiento

Las metricas publicadas corresponden al checkpoint PyTorch promediado, no a la exportacion ONNX int8, tal como advierte el autor.

| Conjunto | Filas | WER | CER | CCER | NCER |
|---|---|---|---|---|---|
| Desarrollo global | 2.246 | 0,1303 | 0,0418 | 0,0480 | 0,0281 |
| Kirtan | 677 | 0,1839 | 0,0778 | 0,0881 | 0,0772 |
| Paath | 1.569 | 0,1213 | 0,0358 | 0,0412 | 0,0198 |

En un conjunto de validacion solo musical, el checkpoint PyTorch emitio texto en 2 de 117 clips. No se han publicado resultados de benchmarks del export ONNX int8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; el modelo esta disenado para CPU. En GPU, el peso int8 de 673.914.980 bytes requiere al menos ~0,7 GB de memoria solo para pesos, mas activaciones y buffers de audio.
- GPU recomendadas: no especificadas por el autor; al ser un export ONNX para CPU, cualquier GPU compatible con onnxruntime (por ejemplo, con GPUExecutionProvider) podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU consumer: si, en terminos de memoria, aunque el objetivo declarado es CPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sggs-asr-sravaani-v5-onnx | no disponible (673.914.980 bytes int8) | no aplica (audio 16 kHz, 12,5 fps) | WER 0,1303 global en desarrollo (PyTorch) | no disponible | Hugging Face, ONNX |
| ARTPARK-IISc/SraVaani-1.0 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos ASR genericos multilingues (p. ej. Whisper) | no disponible en la informacion | no aplica | no disponible para punyabi en esta ficha | no disponible | no disponible |

No se dispone de datos comparativos directos de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas son del checkpoint PyTorch, no del export ONNX int8; el rendimiento del modelo cuantizado puede diferir.
- El modelo emite texto acustico crudo; debe contrastarse con el texto real de Gurbani antes de mostrarse a usuarios.
- No realiza alineamiento forzado ni marcas de tiempo por palabra.
- No incorpora decodificacion con modelo de lenguaje, lo que limita la correccion de errores contextuales.
- El rendimiento en kirtan (WER 0,1839) es notablemente peor que en paath (WER 0,1213), por lo que el canto con melodia es un punto debil.
- El modelo esta limitado al punyabi en gurmuji; no soporta otros idiomas.
- La licencia no esta disponible, por lo que el uso comercial queda sin clarificar.
- Riesgo de alucinacion o emision de texto espurio en audio no vocal: en validacion musical emitio texto en 2 de 117 clips.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx
- Modelo base del ajuste fino: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Modelo original SraVaani: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Repositorio de entrenamiento (rama referenciada): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first/tree/1f022c4d84b9938cfe703e9626bf23d4fa129eff
