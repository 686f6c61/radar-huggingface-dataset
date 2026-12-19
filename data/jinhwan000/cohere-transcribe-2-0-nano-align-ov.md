# jinhwan000/cohere-transcribe-2.0-nano-align-ov

## Resumen

`cohere-transcribe-2.0-nano-align-ov` es una conversión a OpenVINO IR del modelo `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs, publicada por el usuario jinhwan000. No es un modelo de reconocimiento de voz: es una variante "alignment-only" que, dado un audio y una transcripción ya existente, calcula las marcas temporales de cada palabra (word timestamps) mediante alineamiento forzado con una cabeza CTC y una cabeza de fronteras de palabra.

El paquete se compone de dos grafos: `encoder.xml` (submuestreador más bloques 1–19 del encoder, pesos en f16, 542 MB) y `align.xml` (cabezas CTC y de fronteras, pesos en f32, 51 MB). Se han eliminado el decoder, los bloques 20–24, la normalización final y el proyector porque las cabezas de alineamiento no los necesitan. El modelo base es un encoder de audio tipo transformer con ventana de 35 segundos por chunk y soporte para 14 idiomas.

Su relevancia práctica es acotada pero concreta: permite obtener timestamps por palabra en CPU con OpenVINO sin depender del stack completo de transformers, con una verificación de paridad frente al modelo original en coreano (0 diferencias en 754 pares sobre CPU en f32). Es una utilidad de post-procesado para pipelines ASR, no un ASR completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (subconjunto: submuestreador + bloques 1–19) con cabezas CTC y de fronteras de palabra |
| Parametros totales | No disponible (el repo ocupa 0,6 GB en disco; 542 MB encoder f16 + 51 MB cabezas f32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 35 segundos de audio por chunk; T ≤ 3520 frames de 10 ms en la entrada del encoder |
| Tipos de cuantizacion | f16 para el encoder, f32 para las cabezas de alineamiento |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`) |

## Arquitectura y entrenamiento

El modelo base `cohere-transcribe-2.0-nano` es un encoder de audio tipo transformer para reconocimiento de voz, con entrada de log-mel normalizado de 128 bandas y frames de 10 ms, y salida en frames de 80 ms tras el submuestreo. Esta conversión conserva únicamente el submuestreador y los bloques 1 a 19 del encoder, más dos cabezas: una cabeza CTC de vocabulario 14965 (blank = 14964) que produce logits por frame de 80 ms, y una cabeza de fronteras de palabra que produce logits de inicio y fin por frame de 10 ms. Se exportan dos salidas intermedias del encoder (`hidden_9` y `hidden_19`, ambas de dimensión 768) que alimentan las cabezas.

La conversión se realizó con `openvino.convert_model` directamente desde los pesos originales (revisión `bb5db01`), sin paso intermedio por ONNX. Los bloques 20–24, la normalización final, el proyector y el decoder se descartaron porque las cabezas de alineamiento no los leen y las salidas de los bloques restantes son idénticas a las del encoder completo. Todo lo que no son redes —extracción de log-mel con dither determinista, troceado en chunks de 35 s, normalización de texto, alineamiento forzado CTC y colocación de fronteras— se ejecuta en el host, replicando el comportamiento de `CohereAsrV2Processor.align_word_timestamps` de transformers. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Alineamiento forzado de transcripciones existentes: asigna marcas temporales de inicio y fin a cada palabra de un texto dado y un audio dado.
- Salida de logits CTC por frame de 80 ms y logits de frontera de palabra por frame de 10 ms.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución en CPU y GPU mediante OpenVINO, con grafos estáticos por bucket de longitud o dinámicos.
- No realiza reconocimiento de voz: el decoder no está incluido y el modelo no puede transcribir audio por sí solo.
- No soporta tool calling, agentes ni razonamiento multi-paso; es una utilidad de post-procesado.

## Casos de uso

- Subtitulado con timestamps por palabra: dado un audio y una transcripción generada por un ASR separado (por ejemplo, `cohere-transcribe-2.0-nano-ov`), este modelo produce los tiempos de cada palabra para generar subtítulos karaoke o SRT con granularidad de palabra.
- Sincronización de transcripciones en editores de vídeo: alinear un guion o una transcripción revisada manualmente con el audio original para localizar cada palabra en la línea de tiempo, útil en herramientas de edición y control de calidad de subtítulos.
- Búsqueda y resaltado en archivos de audio: obtener timestamps por palabra permite indexar grabaciones (reuniones, entrevistas, clases) y saltar directamente al instante en que se pronuncia un término.
- Evaluación de sistemas ASR: comparar la transcripción de un ASR con la referencia y usar los timestamps por palabra para medir errores de temporización, detección de palabras omitidas o desplazamientos.
- Análisis de datos de habla en investigación: extraer duraciones de palabra, tasas de habla o pausas entre palabras a partir de transcripciones existentes, en corpus multilingües de los 14 idiomas soportados.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con OpenVINO en f32, encaja en servidores modestos para procesar lotes de alineamiento sin depender de PyTorch ni de transformers en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU u otros) en la información disponible. La model card incluye una verificación de paridad frente al modelo original en transformers (fp32) sobre 754 pares audio/transcripción en coreano (5.422 palabras), con OpenVINO 2026.5.1:

| Dispositivo | Pares con alguna diferencia |
|---|---|
| CPU, f32 | 0 |
| Intel Arc B580, encoder f16 + cabezas en CPU | 2 (3 palabras, hasta 320 ms) |

Se verificó también en japonés sobre 94 clips cortos con el mismo método; el resto de idiomas no se comprobó tras la conversión. Esta métrica mide acuerdo con el modelo original, no precisión absoluta del alineamiento.

## Requisitos de hardware

- VRAM estimada: el encoder en GPU con formas estáticas por bucket consume unos 0,6 GB de VRAM por forma compilada; un único modelo dinámico usa unos 0,9 GB en total pero es más lento.
- Las cabezas de alineamiento (`align.xml`) deben ejecutarse en CPU en f32: los logits CTC superan 1.000, por lo que f16 pierde precisión, y además es más lento en GPU que en CPU.
- En CPU, el encoder debe compilarse con `INFERENCE_PRECISION_HINT=f32` y formas dinámicas, redondeando longitudes a unos pocos tamaños; un modelo estático por longitud requiere 6 GB o más de RAM.
- Cabe en GPU de consumo: el encoder en f16 ocupa menos de 1 GB, por lo que funciona en cualquier GPU Intel Arc, NVIDIA o integrada compatible con OpenVINO. La verificación se hizo en una Intel Arc B580.
- Opciones de despliegue: OpenVINO Runtime (Python o C++). No se distribuyen pesos GGUF ni safetensors, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-align-ov | Alineamiento forzado (encoder parcial + cabezas CTC/fronteras) | No disponible (0,6 GB en disco) | 35 s por chunk | Apache-2.0 | OpenVINO IR |
| CohereLabs/cohere-transcribe-2.0-nano | ASR completo con decoder | No disponible | 35 s por chunk | Apache-2.0 | Pesos originales (transformers) |
| cohere-transcribe-2.0-nano-ov | ASR completo convertido a OpenVINO | No disponible | 35 s por chunk | Apache-2.0 | OpenVINO IR |
| Whisper (alineamiento con `whisper-timestamped` o similar) | ASR + alineamiento por palabra | Varía (tiny a large) | 30 s por chunk | MIT | safetensors, GGUF, etc. |

La comparación directa más relevante es con el modelo base y su versión OpenVINO completa: esta variante es más ligera (sin decoder ni bloques 20–24) pero solo sirve para alinear transcripciones ya existentes. Frente a soluciones de alineamiento basadas en Whisper, no hay datos de precisión comparativos en la información disponible.

## Limitaciones y advertencias

- No transcribe: sin decoder incluido, no puede generar texto a partir de audio. Debe combinarse con un ASR separado.
- Ruso y cantonés no funcionan: el vocabulario de alineamiento no tiene cirílico y muchos caracteres cantonés caen a bytes. Los idiomas soportados son los 14 listados.
- Las probabilidades softmax de la cabeza CTC no son significativas tal cual: una fila del vocabulario (`διαίτε`) tiene una norma de pesos atípica y es la clase dominante en todos los frames. El alineamiento forzado no se ve afectado (solo suma una constante por frame), pero para puntuar la calidad de ajuste de una palabra hay que excluir esa clase y los ids sin token del máximo.
- Una transcripción que no coincide con el audio se alinea igualmente sin devolver error, lo que puede producir timestamps incorrectos sin aviso.
- Solo se verificó la paridad con el modelo original en coreano y japonés; el resto de idiomas no se comprobó tras la conversión.
- Es una conversión no oficial; la licencia Apache-2.0 se hereda del modelo original de Cohere y Cohere Labs.
- La cabeza de alineamiento debe ejecutarse en CPU en f32 para no perder precisión; ejecutarla en GPU en f16 produce resultados degradados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado; no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-nano-align-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Versión OpenVINO completa (con reconocimiento): https://huggingface.co/jinhwan000/cohere-transcribe-2.0-nano-ov
