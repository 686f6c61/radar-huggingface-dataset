# LucaR84/cohere-transcribe-2.0-nano-onnx

## Resumen

cohere-transcribe-2.0-nano-onnx es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs. La conversión la firma el usuario LucaR84 y está pensada para inferencia en dispositivo con onnxruntime, concretamente para una bifurcación personal de la aplicación PocketPal AI. El modelo mantiene la licencia Apache 2.0 del original y no está afiliado ni respaldado por Cohere.

Se trata de un modelo encoder-decoder de tipo Conformer: un encoder de 24 capas Conformer con dimensión oculta 768 y un decoder autorregresivo de 4 capas con dimensión 1024, 8 cabezas de atención (4 para clave/valor) y un vocabulario de 16384 tokens. La conversión aplica cuantización dinámica int8 por canal a las matrices de pesos (MatMul y embedding de tokens), mientras que convoluciones, normalizaciones y softmax permanecen en float32. El repositorio ocupa 0,6 GB y consta de dos grafos ONNX: encoder (unos 500 MB) y decoder (unos 93 MB).

Es relevante porque demuestra un pipeline reproducible para llevar un modelo ASR multilingüe de Cohere a onnxruntime con cuantización int8, manteniendo una calidad prácticamente idéntica a la del modelo original según la verificación del autor. Cubre 14 idiomas y está orientado a reconocimiento de voz en local, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Conformer (encoder 24 capas, decoder 4 capas autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio en chunks de hasta 35 s; ventana de entrada de frames log-mel de 128 bandas |
| Tipos de cuantizacion | int8 dinámica por canal (MatMul y embedding de tokens); convoluciones, normas y softmax en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tokenizer.json, config.json y processor_config.json en JSON |

## Arquitectura y entrenamiento

El modelo original es un Conformer ASR de Cohere Labs (arquitectura cohere_asr_v2). El encoder procesa frames log-mel normalizados y produce las claves y valores de atención cruzada para cada capa del decoder; el decoder es autorregresivo, con 4 capas, dimensión oculta 1024, 8 cabezas de atención y 4 cabezas KV con dimensión de cabeza 128, y un vocabulario de 16384 tokens. La conversión se realizó desde los safetensors originales con transformers (cohere_asr_v2, versión 5.28 dev) y PyTorch en modo eager (el autor indica que sdpa en GPUs de Apple puede producir un primer token erróneo), exportada a ONNX opset 17 con torch.onnx y cuantizada después con la cuantización dinámica de onnxruntime.

El front-end de audio reproduce el procesador original sin dither: pre-énfasis 0.97, STFT centrada con n_fft 512, ventana Hann simétrica de 400 muestras, hop 160, espectro de potencia, 128 filtros mel Slaney de 0 a 8 kHz, logaritmo `log(x + 2^-24)` y normalización por clip sobre cada banda mel (media y desviación estándar muestral + 1e-5). La entrada es audio mono a 16 kHz; los audios de más de 30 s se dividen en fragmentos de como máximo 35 s en el punto más silencioso de 100 ms.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>`, fiable en clips de 4 s o más según el autor.
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Modo verbatim (token `<|verbatim|>`, conserva muletillas y repeticiones) o modo limpio (token `<|clean|>`, las elimina).
- Decodificación greedy token a token con caché de atención propia y cruzada.
- Entrada de audio mono a 16 kHz con troceado automático de clips largos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción en dispositivo en aplicaciones móviles: la conversión ONNX int8 con grafos de 500 MB y 93 MB permite ejecutar ASR local con onnxruntime en una bifurcación de PocketPal AI, sin enviar audio a la nube.
- Subtitulado y actas de reuniones multilingües: con 14 idiomas y detección automática (`<|unklang|>`), se puede transcribir audio de participantes que hablan lenguas distintas y unificar el resultado.
- Dictado por voz en herramientas de productividad: el modo `<|pnc|>` aporta puntuación y mayúsculas, lo que reduce el postprocesado necesario para insertar texto en editores.
- Transcripción de entrevistas y notas de voz: el troceado de clips largos en fragmentos de hasta 35 s en los puntos de silencio permite procesar grabaciones extensas sin cortes abruptos.
- Indexación y búsqueda de archivos de audio: transcribir una biblioteca de grabaciones para generar texto buscable, con la ventaja de que el modelo corre en local y no expone datos sensibles.
- Limpieza de transcripciones para publicación: el modo `<|clean|>` elimina muletillas y repeticiones, útil para generar texto legible a partir de grabaciones espontáneas.
- Prototipado de pipelines ASR en Python con onnxruntime: los dos grafos con entradas y salidas documentadas (features de entrada, claves/valores de atención cruzada y caché) permiten integrar el modelo en servicios propios sin dependencia de PyTorch.

## Benchmarks y rendimiento

La verificación del autor se realizó con onnxruntime en CPU sobre los 28 clips FLEURS del repositorio original (dos por idioma), comparando con las transcripciones de Cohere en samples.json:

| Prueba | Resultado |
|---|---|
| Grafos float32 frente a transcripciones de Cohere | 28/28 transcripciones idénticas |
| Grafos int8 frente a transcripciones de Cohere | 25/28 idénticas; 28/28 con la primera palabra idéntica |
| Tasa de error de palabra (WER) int8 frente a referencias FLEURS | +0,09 puntos sobre las salidas de Cohere |
| int8 con idioma detectado automáticamente | misma tasa de error que con idioma indicado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos int8 suman aproximadamente 0,6 GB en disco; el consumo en memoria en tiempo de ejecución es mayor por las activaciones y la caché KV, aunque no se dispone de cifras exactas en la información proporcionada.
- GPU recomendadas: no disponible; la verificación del autor se hizo en CPU con onnxruntime. Cualquier GPU compatible con onnxruntime (por ejemplo, series RTX o A100/H100) podría ejecutar los grafos, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: por el tamaño de los grafos (0,6 GB en int8), es previsible que quepa en GPUs de consumo con suficiente memoria, aunque no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Como referencia, el modelo base CohereLabs/cohere-transcribe-2.0-nano comparte arquitectura y licencia Apache 2.0, pero no se aportan cifras comparativas de rendimiento ni de contexto frente a alternativas ASR como Whisper.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| cohere-transcribe-2.0-nano-onnx (este) | no disponible | chunks de hasta 35 s | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | safetensors (transformers) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada ni respaldada por Cohere; cualquier problema de la conversión es responsabilidad del autor de la misma.
- La cuantización int8 introduce pequeñas diferencias: 3 de 28 transcripciones de verificación difieren del original en palabras sueltas o puntuación, con un aumento de 0,09 puntos de WER.
- El decoder es autorregresivo y greedy: no hay decodificación por haz ni mecanismos de corrección, lo que puede afectar a la calidad en audio ruidoso.
- La detección automática de idioma solo es fiable en clips de 4 s o más; en clips más cortos conviene indicar el idioma explícitamente.
- El troceado de audio largo se hace en fragmentos de hasta 35 s, lo que puede producir cortes en frases que crucen los límites de fragmento.
- El front-end exige audio mono a 16 kHz y reproduce el procesador original sin dither; desviaciones en el preprocesado pueden degradar la transcripción.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni comportamiento en dominios acústicos difíciles (ruido, acentos marcados).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución a Cohere y al autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LucaR84/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Scripts de conversión (export.py, verify.py): `tools/cohere-onnx/` en la bifurcación de PocketPal AI (no se proporciona URL directa en la información disponible)
