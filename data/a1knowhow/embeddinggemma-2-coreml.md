# a1knowhow/embeddinggemma-2-coreml

## Resumen

EmbeddingGemma 2 para Core ML es una conversión no oficial del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, empaquetada como modelos multifunción de Core ML capaces de ejecutarse sobre la Apple Neural Engine. El modelo original proyecta texto e imagen en un único espacio compartido de 768 dimensiones, y esta conversión preserva esa capacidad multimodal (texto e imagen, no audio ni vídeo) reimplementando los pesos en PyTorch y convirtiéndolos a Core ML en FP16 con compresión int8 e int4.

El objetivo es claro: llevar la búsqueda semántica multimodal a dispositivos Apple sin conexión. El paquete completo ocupa 353 MB y, según el autor, procesa una foto en 64 ms en un iPhone 13 Pro Max, lo que lo hace viable para búsqueda local de fotos, indexado en el dispositivo y recuperación semántica sin enviar datos a la nube.

Se distribuye en dos variantes según el presupuesto de tokens de imagen (`b70` y `b280`), cada una con funciones de texto de longitud fija (16, 32, 64 y 128 tokens) y cinco funciones de imagen (tall, portrait, square, landscape, wide). Requiere iOS 18+ o macOS 15+ y está pensado para ejecutarse en `.cpuAndNeuralEngine`. Es relevante ahora porque demuestra que los embeddings multimodales de calidad pueden ejecutarse en hardware de consumo Apple con latencias de decenas de milisegundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings multimodales (texto + imagen) convertido a Core ML, con funciones de formas fijas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | texto: 16, 32, 64 o 128 tokens (funciones fijas); imagen: 60-70 tokens (b70) o 256-280 tokens (b280) |
| Tipos de cuantización | int8 per-channel en pesos convolucionales, int4 per-block (32) en tabla de embeddings; tablas y normas en FP16 |
| Idiomas soportados | no disponible (heredado del modelo base, no especificado en la información) |
| Licencia | Apache 2.0 (pesos modificados de google/embeddinggemma-2); sujeto además a la Gemma Prohibited Use Policy |
| Formato de pesos | Core ML `.mlpackage` empaquetado en archivos `.aar` (Apple Archive LZFSE) con tokenizer incluido |
| Dimensión de salida | 768, L2-normalizada, float32 `[1, 768]` |
| Modalidades | texto e imagen (audio y vídeo no convertidos) |
| Plataformas | iOS 18+, macOS 15+ |
| Tamaño del paquete | 343,2 MB (b70) / 352,9 MB (b280) comprimido; 435,0 / 454,9 MB descomprimido |

## Arquitectura y entrenamiento

El modelo base es `google/embeddinggemma-2`, desarrollado por Google DeepMind, que proyecta texto e imagen en un espacio compartido de 768 dimensiones. El entrenamiento original es obra de Google DeepMind; esta conversión no aporta entrenamiento nuevo, sino que reimplementa los pesos en PyTorch, los convierte a Core ML, los castea a FP16 y los comprime. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta conversión reside en la compilación para la Apple Neural Engine mediante modelos multifunción de formas fijas. Cada `.mlpackage` contiene nueve funciones: cuatro de texto (idénticas en ambas variantes) y cinco de imagen específicas del presupuesto. Las funciones de texto aceptan `input_ids` y `attention_mask` en int32 con longitud fija, y las de imagen aceptan píxeles RGB normalizados en 0-1. El autor indica que cada etapa de la conversión fue verificada contra el modelo PyTorch original, y que el 96 % de los diez primeros resultados coinciden con el modelo de tamaño completo sobre 200 textos y 200 imágenes.

## Capacidades

- Generación de embeddings de texto con dimensión 768 y normalización L2, en longitudes fijas de 16, 32, 64 y 128 tokens.
- Generación de embeddings de imagen en cinco relaciones de aspecto (tall, portrait, square, landscape, wide).
- Espacio de embeddings compartido entre texto e imagen, lo que permite búsqueda texto-a-imagen y imagen-a-texto.
- Similitud semántica de frases (sentence-similarity) y extracción de características (feature-extraction).
- Soporte de Matryoshka (según los tags del repositorio), lo que permite truncar la dimensión del embedding.
- Ejecución en el dispositivo sobre la Neural Engine, sin conexión a la nube.
- No soporta tool calling, agentes, audio ni vídeo según la información disponible.

## Casos de uso

- Búsqueda de fotos por descripción textual en el iPhone: el usuario escribe una frase y el modelo genera un embedding de texto que se compara contra los embeddings de imagen precalculados en el dispositivo, con 64 ms por foto en un iPhone 13 Pro Max.
- Indexado local de la fototeca: la app procesa las imágenes una vez con las funciones de imagen y almacena los vectores en un índice en disco (el paquete Swift incluye uno), permitiendo búsquedas posteriores sin coste de inferencia de imagen.
- Clasificación y agrupación de imágenes sin conexión: agrupar fotos similares por similitud de coseno en el espacio de 768 dimensiones, útil en apps de gestión de recuerdos o galerías.
- Búsqueda semántica de notas y documentos cortos: las funciones de texto de 16 a 128 tokens permiten indexar títulos, etiquetas o fragmentos breves y recuperarlos por significado en lugar de por coincidencia exacta.
- Deduplicación de contenido multimedia: comparar embeddings de imagen para detectar fotos duplicadas o casi idénticas en una biblioteca local.
- Filtrado y moderación en el dispositivo: usar la similitud entre texto e imagen para marcar contenido que no coincide con una descripción esperada, manteniendo los datos en el dispositivo por privacidad.
- Recomendación local de contenido visual: ordenar una galería o un feed por proximidad semántica a los intereses del usuario sin enviar imágenes a servidores.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Latencia de imagen | 64 ms | Tiempo medio de 1.000 fotos reales en un iPhone 13 Pro Max |
| Coincidencia top-10 | 96 % | Frente al modelo de tamaño completo, sobre 200 textos y 200 imágenes |
| Tamaño de descarga | 343,2 MB (b70) / 352,9 MB (b280) | Paquete comprimido `.aar` |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Ejecución sobre Apple Neural Engine con `.cpuAndNeuralEngine`; requiere iOS 18+ o macOS 15+.
- VRAM/unificada estimada: no disponible de forma explícita; el paquete descomprimido ocupa 435,0 MB (b70) y 454,9 MB (b280), lo que da una idea del peso en memoria.
- Dispositivos recomendados: iPhone con Neural Engine (el autor cita iPhone 13 Pro Max) y Mac con Apple Silicon.
- No está pensado para GPU NVIDIA (A100, H100, RTX 4090); es una conversión específica para Core ML.
- Despliegue mediante el paquete Swift `EmbeddingGemma` (descarga, verificación, tokenizer, preprocesado de imagen e índice vectorial en disco).
- Throughput y latencia de texto: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-2-coreml (este) | no disponible | texto 16-128 tokens; imagen 60-280 tokens | texto e imagen | Apache 2.0 + Gemma Prohibited Use Policy | Hugging Face, Core ML |
| google/embeddinggemma-2 | no disponible | no disponible | texto e imagen | Apache 2.0 + Gemma Prohibited Use Policy | Hugging Face (PyTorch) |
| Otros embeddings multimodales para dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una conversión no oficial: no está hecha ni respaldada por Google, y los vectores no son idénticos a los del modelo original.
- Solo cubre texto e imagen; audio y vídeo no están convertidos.
- Las funciones tienen formas fijas: el texto se limita a 16, 32, 64 o 128 tokens, sin contexto largo variable.
- Requiere iOS 18+ o macOS 15+, lo que excluye dispositivos y versiones anteriores.
- Sujeta a la Gemma Prohibited Use Policy además de la licencia Apache 2.0; el desarrollador es responsable de las salvaguardas a nivel de aplicación (filtrado de recuperación, pruebas de equidad).
- Riesgo de sesgos y alucinaciones heredado del modelo base; la información disponible no detalla sesgos conocidos.
- Idiomas soportados no especificados en la información disponible.
- El rendimiento de 64 ms y la coincidencia del 96 % son cifras del autor, no verificadas de forma independiente en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/a1knowhow/embeddinggemma-2-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio GitHub del paquete Swift: https://github.com/Delavalom/embeddinggemma-coreml
- Fuente de cifras del autor: https://github.com/Delavalom/embeddinggemma-coreml/blob/main/brand/NUMBERS.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
