# failed09/bashkir-lm-4m

## Resumen

Bashkir LM 4M es un modelo de lenguaje causal compacto (3.876.609 parametros) desarrollado por el usuario failed09, disenado especificamente para el idioma bashkir (codigo ISO 639-1: `ba`). Su proposito no es la generacion libre de texto, sino la puntuacion y reranking de candidatos: seleccionar transcripciones de voz, ordenar sugerencias de teclado y elegir variantes ortograficas en funcion del contexto.

El modelo se distribuye en formatos ONNX (INT8 y FP16) y LiteRT/TFLite, con un tokenizador SentencePiece Unigram de 12.288 piezas compartido entre todas las variantes. Su ventana de contexto es muy limitada (48 tokens, incluido BOS), lo que lo hace adecuado para tareas locales de desambiguacion mas que para generacion de documentos. La variante INT8 ocupa 4,06 MB, lo que permite despliegue en CPU, moviles y entornos sin GPU.

Es relevante ahora porque demuestra un patron de uso practico para lenguas de bajos recursos: un modelo diminuto entrenado solo con texto escrito en bashkir que mejora la precision de un sistema ASR (reduciendo el WER del 16,76% al 14,80% en el conjunto de prueba publicado) sin necesidad de infraestructura de inferencia pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder con cabeza de frontera de palabra (word boundary head) |
| Parametros totales | 3.876.609 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 tokens (incluido BOS) |
| Tipos de cuantizacion | INT8 (ONNX y LiteRT), FP16 (ONNX), FP32 (referencia de 15,52 MB, excluida del repo) |
| Idiomas soportados | bashkir (`ba`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), LiteRT/TFLite, SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 4 capas, 4 cabezas de atencion, anchura 256 y anchura feed-forward 768, con posiciones absolutas aprendidas. Los embeddings de entrada y salida comparten matriz con dimension 96. El tokenizador es SentencePiece Unigram con 12.288 piezas, byte fallback, y tokens especiales PAD 0, BOS 1, EOS 2 y UNK 3.

La innovacion principal es la cabeza `word_end_logits`, que estima si el siguiente token inicia una nueva palabra, comienza con puntuacion seleccionada o termina la frase. Durante la puntuacion, el runtime suma la log-probabilidad de frontera de palabra a la suma de log-probabilidades de los tokens de la palabra; para frases incluye el token EOS. Cuando el contexto se llena, se abre una nueva ventana con BOS y los 47 tokens mas recientes.

El entrenamiento se realizo sobre texto general escrito en bashkir, incluyendo noticias y texto de tipo dialogico. El modelo aprende simultaneamente a predecir el siguiente token y si la palabra actual esta completa. No se indica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Puntuacion y reranking de transcripciones de voz (rescoring de candidatos ASR).
- Ranking de sugerencias de teclado: completado de palabras, sugerencias de swipe y correccion ortografica.
- Seleccion de variantes ortograficas segun el contexto de la frase.
- Prediccion de siguiente token y deteccion de frontera de palabra.
- Inferencia offline en CPU con ONNX Runtime o LiteRT.
- Soporte de decodificacion con cache de key/value reutilizable en LiteRT (`decode_batch` avanza cuatro ramas cacheadas en tres slots).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Rescoring de transcripciones ASR: dado un conjunto de candidatos generados por un reconocedor (por ejemplo, beam search de un modelo CTC o RNN-T), el modelo puntua cada transcripcion completa con EOS y elige la mas coherente. En el benchmark publicado reduce el WER del 16,76% al 14,80% sobre 718 clips de bashkir.
- Correccion ortografica contextual: para una frase candidata con posibles variantes ortograficas, el modelo puntua cada variante en contexto y selecciona la mejor, como en la correccion `плинарь` a `пленар` y `киртеп` a `кертеп`.
- Teclado movil predictivo: integrado via LiteRT en un teclado de Android, ordena las sugerencias de completado y swipe. Tras "Мин кисә өйгә", el modelo INT8 situa `килдем` en primer lugar con -5,465 frente a `килде` (-8,189), `килдек` (-8,224) y `килдең` (-10,795).
- Desambiguacion morfologica en bashkir: al distinguir formas verbales como `ҡайттың` ("volviste") frente a `ҡайттым` ("volvi"), el modelo usa el contexto de la frase para elegir la concordancia correcta con `ашайым` ("como").
- Filtrado de candidatos en pipelines de reconocimiento de voz embebido: al ocupar 4,06 MB en INT8, puede ejecutarse en el mismo dispositivo que el reconocedor sin requerir conectividad.
- Ranking de texto en aplicaciones de dictado: para elegir entre varias hipotesis de dictado en funcion de la coherencia local de la frase.

## Benchmarks y rendimiento

Los unicos resultados publicados comparan el rescoring con el modelo ASR `failed09/bashkir-gigaam-liteasr` (`tau99_int8.onnx`, Conformer-CTC) sobre 718 clips de bashkir (5.088 palabras de referencia), con parametros `alpha=0,4` y `beta=2,0` transferidos sin reajuste:

| Decodificacion | Errores | WER | Clips mejorados / empeorados vs beam |
|---|---:|---:|---:|
| CTC greedy | 842 | 16,55% | — |
| Beam acustico (anchura 16) | 853 | 16,76% | — |
| Beam + Bashkir LM 4M (ONNX INT8) | 753 | 14,80% | +106 / -15 |

El oraculo del beam (mejor candidato dentro de los 16) fue del 12,58% de WER. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de este tipo y tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU; el modelo INT8 ocupa 4,06 MB y puede ejecutarse en CPU.
- GPU recomendadas: innecesaria. Cualquier CPU moderna es suficiente; el modelo tambien corre en dispositivos moviles via LiteRT.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo embebido, dado su tamano inferior a 5 MB en INT8.
- Opciones de despliegue: ONNX Runtime (`onnx/model_int8.onnx` o `onnx/model_fp16.onnx`), LiteRT/TFLite (`litert/model.tflite`). El paquete incluye `runtime.py`, `requirements.txt`, `config.json`, `META.json` y `SHA256SUMS`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo se posiciona como un language model de rescoring para una lengua de bajos recursos (bashkir) con contexto de 48 tokens, una categoria sin alternativas publicadas conocidas en esta informacion.

## Limitaciones y advertencias

- Contexto muy limitado (48 tokens incluido BOS): no es apto para generacion de documentos largos ni para tareas que requieran memoria extendida. Cuando el contexto se llena, se reinicia la ventana con BOS y los ultimos 47 tokens.
- Entrenado solo en bashkir: no soporta otros idiomas.
- No dispone de capacidades de generacion conversacional, razonamiento, codigo, vision ni tool calling; su uso previsto es exclusivamente el ranking y la puntuacion de candidatos.
- Riesgo de alucinacion: al ser un modelo de lenguaje, puede asignar puntuaciones altas a secuencias plausibles pero incorrectas; su uso en produccion debe combinarse con senales acusticas u otras fuentes de evidencia.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con noticias y texto dialogico, puede reflejar los sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni garantias de idoneidad para produccion.
- El checkpoint de entrenamiento y la referencia FP32 (15,52 MB) estan excluidos del repositorio; solo se distribuyen los grafos de inferencia.
- El ejemplo en Python de LiteRT usa solo `prefill`; los decoders nativos deben reutilizar manualmente los tensores key/value devueltos.
- El reconocedor de voz propio del autor esta en desarrollo y no se ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-lm-4m
- Licencia: https://huggingface.co/failed09/bashkir-lm-4m/blob/main/LICENSE
- Modelo ASR relacionado: https://huggingface.co/failed09/bashkir-gigaam-liteasr
