# abdohelmy/Emo-TAG-Qwen2.5-Omni-3B

## Resumen

Emo-TAG-Qwen2.5-Omni-3B es un adaptador LoRA publicado por abdohelmy (Abdelrahman Mohamed) sobre el modelo base Qwen/Qwen2.5-Omni-3B, orientado a reconocimiento de emociones en audio con anclaje temporal (temporal grounding). El adaptador anota cada intervención de una grabación con una transcripción, tiempos de inicio y fin, una descripción del tono del hablante y una etiqueta de emoción final, siguiendo el formato de tokens de timestamp de Qwen2.5-Omni.

El problema que resuelve es la anotación afectiva a nivel de segmento: en lugar de asignar una única emoción a toda una grabación, el modelo localiza qué se dijo, cuándo se dijo y con qué tono y emoción. Se entrenó con el método Masked Temporal Affective Grounding (M-TAG), descrito en el artículo arXiv 2609.32804, y es el checkpoint final para la variante de 3B parámetros del modelo omni de Qwen.

Su relevancia es acotada: un adaptador pequeño (repo de 0,2 GB), entrenado solo para inglés y con cero descargas y cero likes en el momento de la consulta. Es útil como ejemplo reproducible de grounding temporal afectivo con un VLM/AQ (audio-language) de 3B, no como un componente listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Omni-3B, modelo multimodal audio-texto de tipo transformer causal con torre Thinker para audio y texto |
| Parametros totales | No disponible de forma explícita; el adaptador ocupa 0,2 GB en el repositorio y el modelo base Qwen2.5-Omni-3B tiene 3B parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Omni-3B); el uso recomendado en la model card limita el audio a 30 segundos |
| Tipos de cuantizacion | No disponible (el ejemplo usa bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) más ficheros del processor; requiere el modelo base Qwen/Qwen2.5-Omni-3B |

## Arquitectura y entrenamiento

Emo-TAG-Qwen2.5-Omni-3B no es un modelo independiente, sino un adaptador LoRA montado sobre Qwen/Qwen2.5-Omni-3B mediante la librería PEFT. La arquitectura subyacente es la del Qwen2.5-Omni: un transformer causal multimodal que procesa audio y texto, con un procesador que expone tokens especiales de timestamp (`<|0.00|>`, `<|0.25|>`, ..., hasta 30 s en incrementos de 0,25 s). El adaptador añade tokens especiales, por lo que es obligatorio redimensionar los embeddings del modelo base (`resize_token_embeddings`) antes de cargar el adaptador.

El entrenamiento emplea Masked Temporal Affective Grounding (M-TAG), según el artículo "Finding Emotions Where They Belong: Rethinking Audio Emotion Recognition through Masked Temporal Affective Grounding" (Mohamed, Hansen y Tan, 2026). La model card no detalla el volumen de datos, la composición del dataset ni si hubo refuerzo por retroalimentación humana o DPO. La salida sigue una plantilla estricta con los campos [speech], [tone] y [emotion], y se entrena con un prompt de sistema que instruye al modelo a inferir primero el habla y el tono antes de emitir la emoción. La decodificación de referencia es codiciosa (`do_sample=False`) con `max_new_tokens=256`.

## Capacidades

- Reconocimiento de emociones a nivel de segmento en audio, con etiqueta afectiva final.
- Anclaje temporal de cada intervención mediante tokens de timestamp en intervalos de 0,25 s entre 0 y 30 s.
- Transcripción del habla asociada a cada segmento (speech-to-text dentro del mismo formato de salida).
- Descripción del tono vocal del hablante (características audibles como tono, energía o ritmo).
- Salida estructurada y determinista con una plantilla explícita de tres campos.
- Procesamiento de audio de hasta 30 segundos por invocación (`librosa.load(..., duration=30)` en el ejemplo).
- No se documentan capacidades de tool calling, uso de agentes, visión ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.

## Casos de uso

- Anotación de corpus afectivos: el modelo genera automáticamente transcripción, marcas temporales, tono y emoción por segmento sobre grabaciones de hasta 30 segundos, lo que reduce el etiquetado manual en datasets de speech emotion recognition.
- Análisis de llamadas de atención al cliente: con grabaciones troceadas en ventanas de 30 s, se obtiene una línea base de emociones por intervención para localizar momentos críticos en la conversación.
- Investigación en interacción humana y agentes: sirve como componente para estudiar grounding temporal afectivo, dado que el método M-TAG está publicado y el adaptador es reproducible con dos decenas de líneas de Python.
- Evaluación de calidad de locuciones sintéticas (TTS): comprobar si un audio generado transmite la emoción pretendida comparando la etiqueta emitida con la emoción objetivo del texto.
- Segmentación previa de audio para pipelines posteriores: las marcas de inicio y fin por hablante permiten recortar y encaminar segmentos a otros modelos de transcripción, enfado o moderación de contenido.
- Docencia y demostración de PEFT sobre modelos multimodales: el adaptador pesa 0,2 GB y el código de carga es completo y explícito, lo que lo hace adecuado para prácticas de ajuste fino de bajo rango sobre Qwen2.5-Omni.
- Prototipado de análisis afectivo en archivística o periodismo: anotar entrevistas cortas con emoción por intervención antes de escalar a un corpus mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud, F1 ni comparaciones cuantitativas sobre conjuntos como IEMOCAP, MELD o similares, pese a referenciar un artículo; los datos numéricos de evaluación deberían consultarse directamente en el artículo arXiv 2609.32804.

## Requisitos de hardware

- El ejemplo oficial indica que se necesita una GPU con soporte de bfloat16 y PyTorch con CUDA habilitado.
- VRAM estimada: no disponible de forma explícita; con el modelo base de 3B parámetros en bfloat16 (2 bytes por peso) el orden de magnitud es de unos 7-8 GB solo para pesos, más activaciones y caché KV.
- GPU recomendadas: no disponible en la documentación. Por tamaño del modelo base, un adaptador de 3B en bf16 encaja cómodamente en A100, H100, L40S o RTX 4090; en GPUs de 8-12 GB conviene cuantizar el modelo base, extremo que la model card no cubre.
- Cabe en GPU de consumo: es probable en GPUs con 12 GB o más en bf16 si se limita el contexto de audio a 30 s, aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card solo documenta `transformers==4.57.1` + `peft==0.18.1` + `accelerate` + `librosa` + `soundfile` + `pillow` + `torchvision`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el adaptador LoRA requiere fusión o carga PEFT, lo que descarta rutas basadas solo en GGUF salvo conversión posterior no documentada.
- Latencia y throughput: no disponible. El script de ejemplo usa decodificación codiciosa con 256 tokens nuevos, lo que implica baja varianza pero no se ofrecen tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emo-TAG-Qwen2.5-Omni-3B | Adaptador LoRA sobre base de 3B | No disponible; 30 s de audio por ejemplo | Transcript, timestamps, tono, emoción | No disponible | Hugging Face, repo de 0,2 GB, 0 descargas |
| Qwen/Qwen2.5-Omni-3B (base) | 3B | Definido por el modelo base | Texto y audio multimodales | No disponible en la ficha | Hugging Face, ampliamente disponible |
| Sistemas de SER clásicos (wav2vec2/HuBERT fine-tuned) | Del orden de 90M-300M | Segmento fijo, sin timestamps | Etiqueta de emoción por segmento | Variable según checkpoint | Hugging Face |
| Pipeline ASR + clasificador de emoción | Variable | Variable según ASR | Texto y emoción separados | Variable | Diversas |

No se dispone de cifras comparativas de rendimiento entre estas alternativas en la información proporcionada. Frente a un clasificador SER clásico, Emo-TAG añade transcripción y anclaje temporal en una sola pasada, a costa de un modelo base multimodal de 3B y de la limitación a 30 segundos y al inglés.

## Limitaciones y advertencias

- La model card advierte de que el modelo emplea timestamps de 0 a 30 segundos en incrementos de 0,25 s, por lo que audios más largos requieren troceado manual previo.
- Puede omitir intervenciones cortas, confundir hablantes solapados o asignar una etiqueta incorrecta; el propio autor lo señala.
- La etiqueta de emoción describe cómo puede sonar el habla para un oyente, no el estado interno real de la persona; no debe usarse para inferencias psicológicas ni decisiones sensibles.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación en transcripciones y descripciones de tono: no hay evaluación publicada que lo acote.
- Solo inglés; el rendimiento en castellano o en audio con acento no está documentado.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador, y el uso queda también condicionado por la licencia del modelo base Qwen/Qwen2.5-Omni-3B.
- Procedimiento de carga frágil: es obligatorio redimensionar los embeddings del base antes de aplicar el adapter, usar `skip_special_tokens=False` al decodificar y fijar versiones concretas de `transformers` (4.57.1) y `peft` (0.18.1).
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta; sin pipeline declarado, lo que sugiere que no existe integración gestionada por la librería estándar de inferencia.
- Entrenamiento reproducible, pero la model card no aporta datos sobre tamaño, composición o validación del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdohelmy/Emo-TAG-Qwen2.5-Omni-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Articulo (arXiv 2609.32804): https://arxiv.org/abs/2609.32804
- Web del proyecto: https://abdohelmy.github.io/projects/emo-tag/
- Prompts: https://abdohelmy.github.io/projects/emo-tag/prompts.html#full-context
- Codigo: https://github.com/abdohelmy/Emo-TAG
- Documentacion de PEFT: https://huggingface.co/docs/peft/index
