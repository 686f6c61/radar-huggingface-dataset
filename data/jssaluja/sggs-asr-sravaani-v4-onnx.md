# jssaluja/sggs-asr-sravaani-v4-onnx

## Resumen

sggs-asr-sravaani-v4-onnx es un modelo de reconocimiento automatico del habla (ASR) para punyabi en escritura gurmuji, publicado por el usuario jssaluja en Hugging Face. Se trata de una exportacion a ONNX con cuantizacion dinamica int8 del checkpoint promediado del modelo `jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246`, que a su vez es un ajuste fino unicamente con cabeza CTC del modelo base ARTPARK-IISc/SraVaani-1.0, equipado con un vocabulario SentencePiece de 512 piezas orientado a texto de Gurbani (el corpus del Guru Granth Sahib).

El modelo resuelve un problema muy concreto: la transcripcion de audio religioso en punyabi, incluyendo recitaciones (paath) y cantos devocionales (kirtan), con un vocabulario adaptado a la ortografia y terminologia de las escrituras sijs. El encoder de SraVaani produce 12,5 fotogramas por segundo y el grafo ONNX incluye el frontend de audio, el encoder y la cabeza CTC, de modo que la inferencia se realiza en un unico paso sobre CPU.

Su relevancia practica radica en el formato: un unico fichero ONNX de aproximadamente 641 MB (0,6 GB de repositorio) cuantizado dinamicamente en int8, pensado para ejecutarse en CPU sin GPU, lo que facilita su despliegue en entornos con recursos limitados. El modelo es puramente acustico: no incorpora decodificacion con modelo de lenguaje ni alineamiento forzado, y sus metricas publicadas corresponden al checkpoint PyTorch original, no a la exportacion int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder CTC (basado en ARTPARK-IISc/SraVaani-1.0), exportado a ONNX |
| Parametros totales | no disponible (pesos int8 de 641.036.230 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio mono a 16.000 Hz, entrada de longitud variable `[1, samples]`) |
| Tipos de cuantizacion | int8 dinamica sobre operadores MatMul |
| Idiomas soportados | punyabi (pa, pan), escritura gurmuji |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.int8.onnx`) + tokenizador SentencePiece (`bpe.model`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer con cabeza CTC, derivado de ARTPARK-IISc/SraVaani-1.0, ajustado con un vocabulario SentencePiece de 512 piezas especifico de Gurbani y una cabeza CTC de 513 clases (el ID de blank es 512, el ultimo). El grafo ONNX integra el frontend de audio, el encoder y la cabeza CTC; acepta PCM mono float32 a 16.000 Hz como tensor `audio` de forma `[1, samples]` y una longitud `audio_len` de tipo int64, y devuelve `log_probs` (puntuaciones CTC por fotograma) y `out_len` (numero de fotogramas validos). El encoder emite 12,5 fotogramas por segundo.

El ajuste fino se realizo sobre el repositorio de entrenamiento `sravaani-sggs-ncer-train-210202-epochs-21-test-2246`, promediando los checkpoints de las epocas 17 a 21. No se detalla en la informacion disponible el volumen de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). La exportacion aplica cuantizacion dinamica int8 sobre las MatMul, orientada a inferencia en CPU. El modelo es exclusivamente acustico: no realiza decodificacion con modelo de lenguaje ni alineamiento forzado, y no calcula marcas de tiempo por palabra.

## Capacidades

- Reconocimiento automatico del habla en punyabi (gurmuji) sobre audio mono a 16.000 Hz.
- Transcripcion de recitaciones religiosas (paath) y cantos devocionales (kirtan) gracias al vocabulario SentencePiece de 512 piezas adaptado a Gurbani.
- Decodificacion CTC codiciosa (argmax por fotograma con colapso de repeticiones y eliminacion del blank 512), tal como se documenta en el ejemplo de inferencia.
- Inferencia en CPU mediante onnxruntime con el proveedor `CPUExecutionProvider`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- No realiza decodificacion con modelo de lenguaje ni alineamiento forzado; no genera marcas de tiempo.

## Casos de uso

- Transcripcion de recitaciones de Gurbani: el modelo convierte audio de paath en texto gurmuji, aprovechando el vocabulario especifico y las metricas de WER 0,1198 y CER 0,0359 reportadas en el conjunto de desarrollo de paath (1.569 filas).
- Archivo y digitalizacion de grabaciones de kirtan: permite generar transcripciones de cantos devocionales, un dominio donde el WER sube a 0,1928 y el CER a 0,0792, por lo que resulta adecuado como primer borrador sujeto a revision.
- Despliegue en servidores sin GPU: al ser un ONNX int8 de 641 MB ejecutable con onnxruntime en CPU, encaja en entornos de bajo coste o en el borde (edge) donde no hay acelerador disponible.
- Herramientas de accesibilidad para comunidades punyabihablantes: subtitulado o transcripcion de contenido religioso para personas con dificultades auditivas, con la advertencia de que la salida debe contrastarse con el texto real de Gurbani.
- Indexacion y busqueda de sermonos y discursos: transcribir audio para alimentar un indice de texto que permita busqueda posterior por fragmentos, asumiendo que no se obtienen marcas de tiempo.
- Investigacion en ASR de bajos recursos: sirve como punto de partida o referencia para experimentos con punyabi y dominios religiosos, dado que el modelo base y el repositorio de entrenamiento son publicos.
- Filtrado de audio musical: en el conjunto de validacion solo musica, el checkpoint PyTorch emitio texto en 4 de 117 clips, lo que permite usar el modelo para descartar segmentos no hablados en pipelines de preprocesado.

## Benchmarks y rendimiento

Las metricas publicadas corresponden al checkpoint PyTorch promediado, no a la exportacion int8 ONNX.

| Conjunto | Filas | WER | CER | CCER | NCER |
|---|---|---|---|---|---|
| Desarrollo global | 2.246 | 0,1302 | 0,0421 | 0,0480 | 0,0305 |
| Kirtan | 677 | 0,1928 | 0,0792 | 0,0881 | 0,0821 |
| Paath | 1.569 | 0,1198 | 0,0359 | 0,0411 | 0,0217 |

En el conjunto de validacion solo musica, el checkpoint PyTorch emitio texto en 4 de 117 clips. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR, ni mediciones de la exportacion int8.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el fichero ONNX ocupa aproximadamente 641 MB en disco y en memoria.
- GPU recomendadas: no disponibles; el modelo esta disenado para `CPUExecutionProvider`. Podria ejecutarse en GPU mediante onnxruntime con proveedores CUDA, pero no se documenta ni se han publicado mediciones.
- GPU de consumo: irrelevante para el caso de uso previsto, ya que la inferencia objetivo es en CPU.
- Opciones de despliegue: onnxruntime (Python), con dependencias `huggingface_hub`, `onnxruntime`, `sentencepiece`, `soundfile`, `scipy` y `numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| sggs-asr-sravaani-v4-onnx | ASR CTC transformer (ONNX int8) | pa, pan (gurmuji) | audio 16 kHz longitud variable | no disponible | ONNX + SentencePiece |
| ARTPARK-IISc/SraVaani-1.0 | ASR (modelo base) | multiple indio (segun model card) | no disponible | no disponible | pesos PyTorch |
| jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246 | ASR CTC ajustado (checkpoint fuente) | pa, pan | audio 16 kHz | no disponible | pesos PyTorch |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa; la unica referencia son las metricas del checkpoint fuente recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- La salida es texto acustico en bruto y debe contrastarse con el texto real de Gurbani antes de mostrarse a usuarios; el propio autor lo advierte.
- Las metricas publicadas pertenecen al checkpoint PyTorch, no a la exportacion int8; el impacto de la cuantizacion en la precision no se ha medido.
- El modelo no realiza decodificacion con modelo de lenguaje ni alineamiento forzado, y no genera marcas de tiempo por palabra.
- Rendimiento degradado en kirtan (WER 0,1928) frente a paath (WER 0,1198), por lo que el dominio musical es mas propenso a errores.
- Emite texto espurio en algunos clips puramente musicales (4 de 117 en validacion), lo que exige filtrado posterior en pipelines de produccion.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Solo cubre punyabi en gurmuji; no soporta otros idiomas ni escrituras.
- No se detallan sesgos conocidos, composicion del dataset ni riesgos de alucinacion mas alla de la naturaleza del decodificado CTC.
- El modelo esta pensado para CPU; no hay datos de latencia ni throughput para planificar capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-onnx
- Repositorio de entrenamiento (checkpoint fuente): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246/tree/807fea5c62f431c8b6c34e62175997c65c19c2e2
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
