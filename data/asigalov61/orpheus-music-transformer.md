# asigalov61/Orpheus-Music-Transformer

## Resumen

Orpheus Music Transformer es un modelo transformer autorregresivo de 748 millones de parámetros especializado en la generación de música multi-instrumental de formato largo a partir de representaciones MIDI. Lo desarrolla Project Los Angeles (el investigador asigalov61) y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de la composición algorítmica simbólica: genera, continúa e inpinta pistas MIDI completas respetando estructura musical, instrumentación y dinámica, algo que los modelos de audio puro no permiten manipular a nivel de nota.

La arquitectura incorpora Rotary Positional Embeddings (RoPE) y Flash Attention, con una ventana de contexto de hasta 8.000 tokens, suficiente para capturar estructuras musicales extensas. Emplea una tokenización compacta de 3 tokens por nota y 7 tokens por acorde de tres notas, junto con un orden de codificación novedoso de duración y velocidad al final, que mejora la expresividad. Se entrenó durante tres épocas sobre 2,31 millones de pistas MIDI de alta calidad del dataset Godzilla.

El repositorio incluye doce variantes: modelos base (748M y 479M), un modelo auxiliar de puente (bridge) para relleno e infilling, y versiones afinadas para karaoke, segmentación, loops, canciones infantiles y melodías monofónicas, además de un clasificador que distingue música humana de música generada. Es relevante ahora porque ofrece una alternativa abierta y ligera para producción musical asistida por IA, con checkpoints ONNX para inferencia local y en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con RoPE y Flash Attention |
| Parametros totales | 748M (modelo Large); 479M (modelo Medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.000 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en .pth; ONNX disponible en repos externos) |
| Idiomas soportados | No aplica (modelo musical, no linguistico); etiquetado como "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch); ONNX en repos derivados |

## Arquitectura y entrenamiento

El núcleo es un transformer autorregresivo de 748M parámetros (variante Large) o 479M (variante Medium) que opera sobre secuencias de tokens MIDI. Usa Rotary Positional Embeddings para codificar la posición y Flash Attention para eficiencia computacional, lo que permite secuencias de hasta 8.000 tokens. La tokenización es compacta: 3 tokens por nota y 7 por acorde de tres notas, con un orden de duración y velocidad al final para preservar expresividad. La inferencia emplea precisión bfloat16 y productos sparse-dense eficientes en memoria sobre CUDA.

El entrenamiento se realizó durante tres épocas sobre 2,31 millones de pistas MIDI de alta calidad del dataset Godzilla (projectlosangeles/Godzilla-MIDI-Dataset). El modelo Large alcanzó una pérdida de 0,6682 y una precisión de 0,8054 tras 43.860 pasos; el Medium, 0,82 de pérdida y 0,748 de precisión tras 96.332 pasos. Las variantes afinadas se entrenaron sobre datasets específicos (Mono-Segments, MIDI-Loops, Discover-MIDI-Dataset) con pocos pasos, lo que sugiere ajuste fino supervisado más que RLHF. No se documenta uso de DPO ni de decodificación especulativa.

## Capacidades

- Generación de música multi-instrumental desde cero a partir de una semilla o prompt MIDI.
- Continuación de composiciones existentes respetando estilo e instrumentación.
- Inpainting de notas y batería: relleno de huecos en pistas MIDI.
- Bridge inpainting/infilling mediante modelo auxiliar para transiciones seamless entre secciones.
- Segmentación musical y generación de segmentos (variante LRNO).
- Generación de loops multi-instrumentales (variante Loops).
- Generación de plantillas de letras de karaoke para cualquier MIDI (variante Karaoke).
- Composición de canciones infantiles y melodías monofónicas (variantes específicas).
- Clasificación de música humana frente a generada por Orpheus (modelo clasificador).
- Control de muestreo mediante temperatura y top-p; salida en lotes paralelos de diez con previsualización de audio y piano-roll.
- No soporta tool calling, function calling ni capacidades lingüísticas; es un modelo puramente simbólico-musical.

## Casos de uso

- Producción musical asistida: un compositor sube un MIDI semilla y el modelo genera diez variaciones en paralelo con previsualización de audio y piano-roll, permitiendo iterar y seleccionar compases concretos.
- Relleno de huecos en arreglos: usar la capacidad de inpainting para completar secciones vacías de notas o batería en una pista existente, manteniendo coherencia con el resto del arreglo.
- Creación de transiciones y puentes: el modelo Bridge inserta pasajes seamless entre dos secciones de una composición, útil para remezclas y edición musical.
- Generación de loops para producción de beats: la variante Loops produce bucles multi-instrumentales listos para integrar en DAWs o librerías de samples.
- Karaoke y sincronización de letras: la variante Karaoke genera plantillas de letras alineadas con cualquier MIDI, útil para herramientas de subtitulado musical.
- Segmentación y catalogación musical: la variante LRNO divide composiciones en segmentos coherentes, aplicable a indexación y análisis de catálogos MIDI.
- Detección de música generada: el clasificador permite distinguir pistas humanas de sintéticas, útil para plataformas que verifican autenticidad.
- Composición educativa: la variante de canciones infantiles y la de melodías monofónicas sirven para generar material didáctico sencillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento internas:

| Modelo | Pasos | Pérdida | Precisión |
|---|---|---|---|
| Large (748M) | 43.860 | 0,6682 | 0,8054 |
| Medium (479M) | 96.332 | 0,82 | 0,748 |
| Bridge | 19.571 | 0,9396 | 0,7365 |
| Karaoke (fine-tuned) | 2.068 | 0,9833 | 0,7328 |
| LRNO Segments (fine-tuned) | 1.986 | 0,5946 | 0,8384 |
| Loops (fine-tuned) | 3.441 | 0,7715 | 0,7992 |
| Children Songs (fine-tuned) | 60 | 0,5431 | 0,838 |
| Mono Melodies (fine-tuned) | 2.844 | 0,3231 | 0,9174 |
| Classifier | 23.670 | 0,1837 | 0,9207 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 748M parámetros en bfloat16 requiere aproximadamente 1,5 GB solo para pesos; con caché KV para 8.000 tokens y procesamiento por lotes de diez, se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para generación por lotes con baja latencia; GPU consumer de gama media (RTX 3060 12 GB) suficiente para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bfloat16; los checkpoints ONNX permiten inferencia en dispositivo.
- Opciones de despliegue: PyTorch nativo (checkpoints .pth), ONNX Runtime (repos happytunesai), interfaz Gradio incluida en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de Flash Attention y bfloat16 está orientado a acelerar la inferencia en CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orpheus Music Transformer | 748M / 479M | 8.000 tokens | MIDI simbólico multi-instrumental | Apache 2.0 | Hugging Face, ONNX |
| Music Transformer (Google) | ~variantes | ~2.048 tokens | MIDI simbólico | Código abierto | Repos académicos |
| MuseNet (OpenAI) | No disponible | No disponible | MIDI multi-instrumental | No abierta | API cerrada |
| Anticipatory Music Transformer | ~variantes | No disponible | MIDI con infilling | Código abierto | Repos académicos |

La comparativa con alternativas cerradas como MuseNet es limitada por falta de datos públicos de parámetros y contexto. Frente a Music Transformer y Anticipatory Music Transformer, Orpheus destaca por su contexto de 8.000 tokens, su familia de doce variantes especializadas y su licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Modelo puramente simbólico (MIDI): no genera audio directamente; requiere un pipeline SoundFont para renderizar a audio.
- Sesgos musicales: entrenado sobre el dataset Godzilla, puede reproducir estilos y patrones sobrerrepresentados en esa colección; no se documentan análisis de sesgo.
- Riesgo de alucinación musical: puede producir pasajes incoherentes o notas fuera de escala en contextos largos, especialmente con prompts atípicos.
- Limitación de contexto: 8.000 tokens acotan la duración máxima de composición; piezas muy extensas requieren segmentación manual.
- Idiomas: no aplica soporte multilingüe; la etiqueta "en" es administrativa y no implica capacidades lingüísticas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los datasets de entrenamiento (Godzilla, Discover, Mono-Segments, MIDI-Loops) para producción.
- Los checkpoints se distribuyen en .pth, formato que requiere cargar código Python; para producción se recomienda usar los ONNX derivados.
- No dispone de benchmarks públicos estándar, lo que dificulta la comparación objetiva con alternativas.
- El repositorio ocupa 106,6 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asigalov61/Orpheus-Music-Transformer
- Colección de demos en Spaces: https://huggingface.co/collections/asigalov61/orpheus-music-transformer-685c3c8e59ed1414c02bb8cd
- Orpheus Medium ONNX: https://huggingface.co/happytunesai/orpheus-medium-onnx
- Orpheus Large Fine-Tuned ONNX: https://huggingface.co/happytunesai/orpheus-large-ft-onnx
- Dataset Godzilla MIDI: https://huggingface.co/datasets/projectlosangeles/Godzilla-MIDI-Dataset
- Dataset Mono-Segments: https://huggingface.co/datasets/asigalov61/Mono-Segments
- Dataset Discover MIDI: https://huggingface.co/datasets/projectlosangeles/Discover-MIDI-Dataset
- Dataset MIDI-Loops: https://huggingface.co/datasets/asigalov61/MIDI-Loops
