# GetmanY1/wav2vec2-large-24l-fi-471k

## Resumen

wav2vec2-large-24l-fi-471k es un modelo de representación del habla (speech SSL) de tipo wav2vec 2.0 Large con encoder Transformer de 24 capas, preentrenado de forma auto-supervisada sobre 471.000 horas de audio en finés. Lo desarrolla el grupo de investigación Aalto Speech (Yaroslav Getman, Tamás Grósz, Tommi Lehtonen y Mikko Kurimo), y forma parte de la familia de modelos publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL".

El modelo no es un sistema de reconocimiento automático del habla (ASR) listo para usar: no incluye tokenizer ni cabeza CTC. Su función es servir como extractor de representaciones acústicas preentrenadas que después se afinan sobre transcripciones para tareas de ASR, o que se reutilizan para otras tareas de habla (clasificación, diarización, word spotting, etc.).

Es relevante por la escala del preentrenamiento (471K horas efectivas extraídas de 2,1 millones de horas de audio de radiodifusión) y por el análisis arquitectónico del paper, que compara Transformer, Conformer y E-Branchformer con el mismo número de parámetros. Con 317,4 millones de parámetros, encaja en el rango de modelos grandes pero manejables en una sola GPU de consumo para inferencia y ajuste fino moderado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Large con encoder Transformer de 24 capas |
| Parámetros totales | 317.390.592 (317,4 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin límite explícito documentado) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors estándar admite cuantización FP16/BF16/INT8 vía herramientas externas |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y `fairseq/checkpoint.pt` (checkpoint original fairseq) |

## Arquitectura y entrenamiento

El modelo es un wav2vec 2.0 Large con encoder Transformer de 24 capas, dimensión de modelo 1024 y dimensión feed-forward 4096, lo que da 317 M de parámetros. La entrada es audio mono a 16 kHz con `do_normalize=True`. El preentrenamiento es auto-supervisado (objetivo wav2vec 2.0 con enmascaramiento y contraste), sin necesidad de transcripciones.

Los datos de preentrenamiento son 471.000 horas de habla en finés procedentes del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Las 2,1 millones de horas de audio bruto de radiodifusión pasaron por detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10). El entrenamiento se realizó con 167.000 actualizaciones, tasa de aprendizaje 4e-4 y unos 2 minutos de audio por GPU en 512 GPUs.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas a partir de audio en finés.
- Base para ajuste fino en ASR (existe una versión afinada: `GetmanY1/wav2vec2-large-24l-fi-471k-finetuned`).
- Reutilizable como encoder para tareas de habla descendentes (clasificación de emociones, detección de palabras clave, diarización, etc.).
- No incluye tokenizer ni cabeza CTC: no genera transcripciones por sí mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingüe: no, solo finés.
- No tiene modo thinking, visión ni audio generativo.

## Casos de uso

- ASR en finés mediante ajuste fino: se añade una cabeza CTC o un decoder y se afina sobre transcripciones; el preentrenamiento con 471K horas reduce la necesidad de datos etiquetados.
- Reconocimiento de habla en dominios de radiodifusión: el filtrado por confianza de ASR y la inclusión de KUVI lo hacen adecuado para audio real de radio y televisión, donde el WER de referencia es 21,02 % en KAVI.
- Transcripción del Parlamento finlandés: los conjuntos del Parlamento están en el preentrenamiento, por lo que el ajuste fino para este dominio parte de una base alineada.
- Extracción de embeddings para búsqueda por voz o word spotting: usar las representaciones de las capas ocultas como features para tareas de recuperación.
- Investigación en speech SSL: replicar o comparar arquitecturas (Transformer vs Conformer vs E-Branchformer) con el mismo número de parámetros, tal como hace el paper.
- Punto de partida para modelos de habla de bajo recurso: ajuste fino con pocas horas etiquetadas aprovechando el preentrenamiento masivo en finés.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Large afinados (Tabla III del paper), con recuento de parámetros equivalente. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 24 capas (baseline previo, 158K h) | 317,4 M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer 24 capas (este modelo) | 317,4 M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer 24 capas | 317,2 M | 16,46 | 8,58 | 6,71 | 4,52 | 9,69 | 19,86 |
| Conformer 36 capas | 317,1 M | 16,36 | 8,16 | 6,81 | 4,28 | 9,43 | 21,02 |
| E-Branchformer 24 capas | 317,1 M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer 36 capas | 317,4 M | 16,11 | 8,15 | 6,88 | 5,24 | 9,30 | 20,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,3 GB en FP16 (317 M parámetros × 2 bytes) más memoria de activaciones; en la práctica, 2-4 GB según longitud de audio y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para ajuste fino, A100/H100 o RTX 4090/3090 según tamaño de batch y longitud de secuencia.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 y similares; también en GPUs integradas con cuantización.
- Opciones de despliegue: transformers (PyTorch), fairseq (checkpoint original), y exportación a ONNX o TorchScript para producción. No hay soporte documentado de llama.cpp/Ollama (no es un LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | Rendimiento (WER KAVI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Transformer 24 capas) | 317,4 M | audio 16 kHz | 21,02 | Apache 2.0 | Hugging Face |
| Conformer 24 capas (mismo paper) | 317,2 M | audio 16 kHz | 19,86 | Apache 2.0 | Hugging Face (familia del paper) |
| E-Branchformer 36 capas (mismo paper) | 317,4 M | audio 16 kHz | 20,09 | Apache 2.0 | Hugging Face (familia del paper) |
| wav2vec 2.0 Large multilingüe (Meta) | ~317 M | audio 16 kHz | no disponible para finés | MIT/Apache según variante | Hugging Face |

## Limitaciones y advertencias

- Solo finés: no está entrenado ni validado para otros idiomas.
- No es un modelo de ASR listo para usar: requiere ajuste fino con transcripciones y una cabeza de decodificación.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el ajuste fino puede producir transcripciones plausibles incorrectas en audio ruidoso o con acentos no representados.
- Sesgos: el corpus de radiodifusión y el Parlamento pueden sobrerrepresentar registros formales y voces concretas; el habla espontánea o dialectal puede tener peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI, VoxPopuli, Lahjoita puhetta) para usos derivados.
- Caveat de producción: el modelo base no incluye normalización de puntuación ni casing; hay que añadirlos en el pipeline.
- El checkpoint fairseq requiere fairseq para cargarse; la versión transformers usa safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-24l-fi-471k
- Versión afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-large-24l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamás Grósz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
