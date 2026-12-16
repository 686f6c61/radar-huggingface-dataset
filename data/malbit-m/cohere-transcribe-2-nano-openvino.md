# Malbit-M/Cohere-Transcribe-2-Nano-OpenVINO

## Resumen

Cohere Transcribe 2 Nano (OpenVINO) es la conversión a formato OpenVINO IR del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, un encoder-decoder de 450 millones de parámetros desarrollado y entrenado por Cohere y Cohere Labs. La conversión, realizada por el usuario Malbit-M, no es una publicación oficial de Cohere: se limita a transformar y comprimir los pesos publicados en dos variantes (INT8 y FP16) para su despliegue optimizado en hardware Intel mediante OpenVINO 2026.4.1 y NNCF 3.4.0.

El modelo resuelve transcripción de voz a texto en 14 idiomas con marcas de tiempo a nivel de palabra, e incluye una cabeza de alineación forzada (forced alignment) independiente que permite tanto anotar transcripciones ya generadas como alinear texto y audio por separado. Su relevancia práctica radica en que ofrece una alternativa compacta (450M parámetros) y con licencia Apache-2.0 para transcripción offline de alta precisión, desplegable en CPU con OpenVINO sin necesidad de GPU dedicada.

La arquitectura es encoder-decoder con atención cruzada sobre características log-mel de 128 bins a 16 kHz, con un vocabulario de salida de 16.384 tokens y una ventana máxima de 35 segundos por entrada. El paquete incluye tres grafos separados (encoder, decoder con estado y alignment head) que el llamante debe orquestar manualmente, ya que `openvino_genai.ASRPipeline` no reconoce esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención cruzada y cabeza de alineación CTC auxiliar |
| Parametros totales | 450M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 35 segundos de audio por entrada (ventana de features `[B,T,128]`) |
| Tipos de cuantizacion | INT8 (matrices del encoder, asimétrica por canal) y FP16 (encoder y decoder); normas, convoluciones y sesgos en FP32; alignment head en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_encoder_model`, `openvino_decoder_model`, `openvino_alignment_model`) en carpetas `int8/` y `fp16/` |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder de 450M parámetros entrenado por Cohere y Cohere Labs. El encoder procesa características log-mel de 128 bins con hop de 10 ms a 16 kHz y produce representaciones que alimentan un decoder autorregresivo con caché KV (stateful) y atención cruzada sobre las claves y valores del encoder. El decoder genera logits sobre un vocabulario de 16.384 tokens y soporta dos modos de transcripción (`verbatim` y `clean`), búsqueda greedy o beam search con reordenación de caché KV mediante `beam_idx`, y prompting de idioma explícito o automático mediante el token `<|unklang|>`.

La conversión añade una cabeza de alineación en FP32 que consume `timestamp_hidden`, `boundary_hidden`, las características de entrada y la máscara de atención, y produce dos salidas: `word_timestamp_logits` (CTC con resolución de 80 ms sobre `alignment_tokenizer/`) y `word_boundary_logits` (refinamiento de inicio y fin con resolución de 10 ms). Esta cabeza permite marcas de tiempo a nivel de palabra tanto sobre transcripciones generadas como en modo de alineación forzada independiente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Marcas de tiempo a nivel de palabra con resolución de 80 ms y refinamiento de fronteras a 10 ms.
- Alineación forzada independiente entre audio y texto proporcionado.
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpieza).
- Decodificación greedy y beam search con reordenación de caché KV.
- Selección de idioma explícita o automática mediante el token `<|unklang|>`.
- Inferencia offline (no streaming) sobre audio mono a 16 kHz.
- No soporta diarización de hablantes.
- No soporta tool calling ni capacidades de agente (modelo específico de ASR).

## Casos de uso

- Subtitulado y transcripción de vídeo: el modelo genera transcripciones con marcas de tiempo por palabra (80 ms, refinadas a 10 ms), lo que permite construir ficheros SRT o VTT precisos para plataformas de vídeo sin postprocesado adicional.
- Actas y notas de reuniones: con ventanas de hasta 35 segundos por entrada, se puede segmentar audio largo en bloques y transcribir en 14 idiomas, incluyendo español, para generar actas automáticas en entornos corporativos.
- Búsqueda sobre archivos de audio: las marcas de tiempo a nivel de palabra permiten indexar y localizar fragmentos concretos dentro de grabaciones largas (podcasts, llamadas, entrevistas) mediante búsqueda por texto.
- Alineación forzada para datasets de voz: la cabeza de alineación independiente permite anotar corpus de audio con transcripciones existentes, útil para construir datasets de entrenamiento o evaluación de ASR.
- Despliegue en CPU Intel sin GPU: la conversión a OpenVINO IR con cuantización INT8 permite ejecutar el modelo en servidores o equipos con CPU Intel, reduciendo costes de infraestructura frente a despliegues con GPU.
- Transcripción multilingüe en atención al cliente: el soporte de 14 idiomas y la selección automática de idioma permiten procesar grabaciones de llamadas de usuarios en distintos idiomas con un único modelo.
- Procesado por lotes en pipelines de datos: los grafos separados (encoder, decoder, alignment) permiten ejecutar el encoder una vez y reutilizar sus salidas para decodificación con beam search o para la cabeza de alineación, optimizando el coste computacional en lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,5 GB en disco e incluye ambas variantes (`int8/` y `fp16/`). La variante INT8 reduce el peso de las matrices del encoder a 1 byte por parámetro; la variante FP16 usa 2 bytes. Un despliegue en CPU con la variante INT8 requiere del orden de 1 GB de RAM para los pesos, más el espacio de activaciones y caché KV.
- GPU recomendadas: no disponible. La conversión está orientada a OpenVINO, que optimiza la inferencia en CPU Intel, iGPU y NPU Intel; no se especifican GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible (el formato OpenVINO IR no está pensado para GPUs consumer NVIDIA; para esas plataformas habría que usar el modelo base en formato original).
- Opciones de despliegue: OpenVINO Runtime con los tres grafos (`openvino_encoder_model`, `openvino_decoder_model`, `openvino_alignment_model`); `openvino_genai.ASRPipeline` no reconoce esta arquitectura, por lo que la orquestación (cálculo de log-mel, ejecución del encoder y del decoder/alignment) debe implementarla el llamante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (OpenVINO, este) | 450M | 35 s de audio | 14 | Apache-2.0 | OpenVINO IR (INT8/FP16) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450M | 35 s de audio | 14 | Apache-2.0 | Pesos originales (no especificado) |
| Whisper large-v3 (referencia de la categoría) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a los datos del modelo base y de esta conversión.

## Limitaciones y advertencias

- El modelo upstream no devuelve etiqueta de idioma detectado en modo automático (`<|unklang|>`), por lo que no se puede saber qué idioma identificó el sistema.
- Es un modelo offline (no streaming): no apto para transcripción en tiempo real sin segmentación previa.
- No incluye diarización de hablantes, por lo que no distingue quién habla en grabaciones con múltiples interlocutores.
- Ventana máxima de 35 segundos por entrada: audios más largos deben segmentarse manualmente, con el riesgo de cortar palabras en las fronteras.
- La conversión no es oficial de Cohere; Malbit-M no está afiliado ni respaldado por Cohere. Para producción conviene validar la fidelidad de la cuantización INT8 frente al modelo base.
- `openvino_genai.ASRPipeline` no soporta esta arquitectura, lo que obliga a implementar el pipeline de inferencia (log-mel, encoder, decoder, alignment) manualmente.
- Riesgo de alucinación inherente a modelos encoder-decoder de ASR en audio con ruido, silencios largos o voces superpuestas.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Malbit-M/Cohere-Transcribe-2-Nano-OpenVINO
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de OpenVINO: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
