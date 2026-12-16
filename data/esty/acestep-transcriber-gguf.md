# Esty/acestep-transcriber-GGUF

## Resumen

ACE-Step Transcriber es un modelo multimodal de audio a texto derivado de Qwen2.5-Omni-7B y ajustado por el equipo ACE-Step para transcribir canciones: escucha un audio y devuelve el idioma detectado y la letra con las secciones marcadas (estrofas, estribillos, interludios instrumentales). Esta ficha cubre la conversión no oficial a GGUF publicada por Esty, pensada para ejecutarse con llama.cpp en lugar de Transformers.

La conversión reduce el peso de unos 22 GB del modelo original a 6,2 GB repartidos en dos ficheros: el modelo de lenguaje cuantizado a Q4_K_M (4,68 GB) y el codificador de audio y proyector en Q8_0 (1,55 GB). Según las mediciones del autor, ocupa unos 8 GB de VRAM en una RTX 4090 y transcribe una canción de entre dos minutos y medio y cuatro minutos en 4-6 segundos.

Su relevancia práctica es acotada pero concreta: permite generar letras para datasets musicales que carecen de ellas sin depender de un entorno Python con Transformers, usando el servidor de llama.cpp con soporte `mtmd`. No es una release oficial de ACE-Step y la precisión de la transcripción no está medida contra referencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-Omni (modelo de lenguaje tipo transformer con codificador de audio y proyector multimodal) |
| Parametros totales | 7.615.616.512 (7,6 mil millones, metadatos del Hub); el "talker" de salida de voz de Qwen2.5-Omni no se convierte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y Q8_0 (mmproj: codificador de audio y proyector) |
| Idiomas soportados | no disponible como lista; el modelo detecta el idioma del audio y lo declara en la salida |
| Licencia | MIT (la conversión y el modelo base ACE-Step; Qwen2.5-Omni-7B es Apache 2.0) |
| Formato de pesos | GGUF (dos ficheros: `acestep-transcriber-Q4_K_M.gguf` y `acestep-transcriber-mmproj-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es `ACE-Music/acestep-transcriber` (antes `ACE-Step/acestep-transcriber`), un ajuste fino de Qwen2.5-Omni-7B realizado por el equipo ACE-Step. Qwen2.5-Omni combina un modelo de lenguaje transformer con un codificador de audio y un proyector que traduce las representaciones de audio al espacio del modelo de lenguaje. La conversión a GGUF se hizo desde la revisión `53062cf7d0e09d463d7fc4c218ce2ecb71400f29` con las herramientas de llama.cpp `b10796`, mediante un envoltorio sobre `convert_hf_to_gguf.py` que mapea la arquitectura `Qwen2_5OmniForConditionalGeneration` al nombre `Qwen2_5OmniModel` que reconoce el conversor y fuerza el vocabulario BPE en lugar de SentencePiece. No se entrenó ni modificó ningún peso.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el transcriber es el modelo con el que el equipo de ACE-Step escribió las letras de las canciones de entrenamiento de ACE-Step 1.5, lo que da una idea de su origen pero no de su procedimiento de entrenamiento. La parte de salida de voz de Qwen2.5-Omni (el "talker") no se convierte: el modelo solo genera texto.

## Capacidades

- Transcripción de audio a texto con salida estructurada: cabecera `# Languages` con el código de idioma y `# Lyrics` con la letra.
- Marcado de secciones en la letra: `[Verse 1]`, `[Chorus]` y marcas propias para partes instrumentales como `[Guitar Solo]` o `[Instrumental Break]`.
- Detección del idioma de la canción.
- Procesamiento de audio en formato WAV mono a 16 kHz, pasado como parte `input_audio` en una petición de chat completions.
- Prompt de entrenamiento documentado: `*Task* Transcribe this audio in detail`.
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline `audio-text-to-text`.
- No soporta salida de voz ni otras modalidades distintas de audio de entrada y texto de salida.

## Casos de uso

- Generación de letras para datasets musicales sin anotar: el caso para el que se creó la conversión, dentro del proyecto Lucere AFV1 Trainer, que necesita letras para canciones que no las tienen. El modelo procesa cada canción en 4-6 segundos y devuelve la letra con secciones, lista para revisión humana.
- Etiquetado de idioma en corpus de audio: la salida `# Languages` permite clasificar automáticamente canciones por idioma antes de otras etapas de procesamiento.
- Indexación y búsqueda de letras: transcribir un catálogo de canciones para construir un índice de texto consultable, asumiendo revisión posterior por la ausencia de métricas de precisión.
- Segmentación estructural de canciones: las marcas de sección (`[Verse]`, `[Chorus]`, `[Instrumental Break]`) sirven para alinear letra y estructura musical en herramientas de análisis o edición.
- Pipelines de preparación de datos para modelos de generación musical: alimentar con letras y estructura a sistemas de entrenamiento o evaluación de modelos de música, como hace el propio ACE-Step 1.5.
- Despliegue ligero en servidor local: con llama-server y unos 8 GB de VRAM, se puede ofrecer la transcripción como servicio HTTP en una máquina con una RTX 4090, sin entorno Python ni Transformers.
- Prototipado de aplicaciones de karaoke o subtitulado musical: la salida con secciones y el bajo coste de inferencia permiten generar borradores de letra sincronizables, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge mediciones de un ensayo pequeño en un equipo con RTX 4090, que no constituyen un benchmark:

| Medicion | Resultado |
|---|---|
| Tiempo de carga | unos 7 segundos |
| Tiempo por cancion (2,5 a 4 minutos) | 4 a 6 segundos |
| Memoria de graficos | unos 8 GB |
| Precisión de transcripcion | no medida (sin letras de referencia) |
| Similitud entre Q4_K_M y f16 | 0,91 y 0,94 de similitud por palabras en dos canciones sin bucles |
| Bucles de repeticion | 1 caso en 6 ejecuciones, con la conversión f16 |
| Idioma en 3 canciones japonesas | 3 de 3 detectados; 2 escritas en alfabeto latino y 1 en escritura japonesa |

## Requisitos de hardware

- VRAM estimada: unos 8 GB de memoria de gráficos según las pruebas del autor con los ficheros Q4_K_M + mmproj Q8_0.
- GPU recomendadas: RTX 4090 (la única probada). No se ha probado en tarjetas con menos memoria.
- Cabe en GPU de consumo: sí, al menos en una RTX 4090; el umbral inferior no está determinado.
- Opciones de despliegue: llama.cpp `b10796` con `llama-server`, usando `-m acestep-transcriber-Q4_K_M.gguf --mmproj acestep-transcriber-mmproj-Q8_0.gguf -ngl 99 -c 16384 -np 1`. Requiere la librería de audio `mtmd` con los tres parches de `koda-dernet/acestep-captioner`; sin ellos, según esos autores, esta familia de modelos genera silencios que no están en la canción. El autor no probó la librería sin parchear con este modelo.
- Parámetros de muestreo recomendados: `temperature` 0, `top_k` 1, `repeat_penalty` 1.05.
- Latencia y throughput: 4-6 segundos por canción de 2,5 a 4 minutos en RTX 4090; carga inicial de unos 7 segundos.
- Sistemas probados: solo Windows con CUDA. No se ha probado en Linux ni en macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esty/acestep-transcriber-GGUF (esta ficha) | 7,6 mil millones | no disponible (ejemplo con 16384) | GGUF (Q4_K_M + mmproj Q8_0) | MIT | Hugging Face, 6,2 GB |
| ACE-Music/acestep-transcriber (original) | 7,6 mil millones | no disponible | Transformers (unos 22 GB) | MIT | Hugging Face |
| Qwen/Qwen2.5-Omni-7B (modelo base) | 7 mil millones | no disponible en esta ficha | Transformers | Apache 2.0 | Hugging Face |

No hay datos de rendimiento comparativos entre estas opciones en la información disponible. La diferencia práctica entre la conversión GGUF y el original es el peso (6,2 GB frente a unos 22 GB) y el motor de ejecución (llama.cpp frente a Transformers); la model card no compara la calidad de salida de ambas.

## Limitaciones y advertencias

- Precisión no medida: no hay letras de referencia para evaluar la transcripción; el autor recomienda tratar la salida como borrador y revisarla.
- Bucles de repetición: el modelo puede quedarse repitiendo un pasaje hasta el límite de tokens (observado una vez en seis ejecuciones con la conversión f16). Un programa que lo use debería detectar transcripciones que terminen en repetición y reintentar con mayor temperatura y penalización de repetición.
- Escritura de idiomas: en tres canciones japonesas detectó el idioma correctamente, pero escribió dos en alfabeto latino y una en escritura japonesa; el problema también aparece en la conversión sin cuantizar, por lo que no es efecto del 4-bit.
- Requiere la librería `mtmd` parcheada: sin los parches de `koda-dernet/acestep-captioner`, esta familia de modelos puede generar silencios inexistentes en la canción.
- Solo probado en Windows con CUDA y RTX 4090; sin datos en Linux, macOS ni GPU con menos memoria.
- Conversión no oficial: no es una release de ACE-Step y no se ha comparado con el modelo original ejecutado en Transformers.
- Licencia MIT, pero la transcripción de una canción no otorga derechos sobre su letra: debe usarse solo con música sobre la que se tenga derecho a trabajar.
- Sin lista de idiomas soportados publicada; el comportamiento multilingüe no está caracterizado más allá de las tres canciones japonesas citadas.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/Esty/acestep-transcriber-GGUF
- Modelo base: https://huggingface.co/ACE-Music/acestep-transcriber
- Modelo base de Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Proyecto Lucere AFV1 Trainer: https://github.com/Estylon/Lucere-AFV1-Trainer
- Release de la librería `mtmd` parcheada: https://github.com/Estylon/Lucere-AFV1-Trainer/releases/tag/captioner-engine-b10796-1
- Parches de la librería de audio: https://github.com/koda-dernet/acestep-captioner
