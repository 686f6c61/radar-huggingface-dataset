# ifmain/ifCaption-9B

## Resumen

ifCaption-9B es un modelo de visión-lenguaje desarrollado por el usuario ifmain, derivado de Qwen3.5-9B, especializado en la generación de descripciones visuales de formato largo y alta densidad de detalle. Su propósito concreto es convertir una imagen en un prompt detallado en inglés, apto como base para flujos de generación de imágenes, en lugar de producir etiquetas o resúmenes de una línea.

El modelo se presenta como un ajuste fino parcial: solo 6 de los 32 bloques decodificadores del transformer base fueron entrenados, sobre un conjunto de aproximadamente 400 pares imagen-caption, de los cuales alrededor del 50 % son imágenes sintéticas. El resultado esperado son descripciones de varios párrafos que cubren sujetos, relaciones espaciales, composición, cámara, iluminación, color, textura y tipografía visible.

Con 8.953.803.264 parámetros (unos 8,95 mil millones), licencia Apache 2.0 y pesos disponibles en BF16 y cuantización GGUF Q8_0, el modelo es relevante para desarrolladores que necesitan un captioner de alta fidelidad ejecutable en hardware de consumo o en endpoints compatibles con la API de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (base Qwen3.5-9B), con 6 de 32 bloques decodificadores ajustados |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y GGUF Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only, y aplica un ajuste fino selectivo sobre 6 de sus 32 bloques decodificadores. Esta estrategia de entrenamiento parcial reduce el coste computacional del ajuste y conserva gran parte del conocimiento previo del modelo base, mientras adapta la cabeza de generación a la tarea de captioning extenso. El pipeline declarado es image-to-text y la librería de referencia es transformers, con soporte adicional de pesos GGUF para inferencia cuantizada.

El conjunto de entrenamiento consta de aproximadamente 400 pares imagen-caption, con cerca del 50 % de imágenes sintéticas. No se han publicado datos sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de descripciones visuales de formato largo, en varios párrafos conectados, no listas de etiquetas.
- Descripción de sujetos y objetos: formas, colores, materiales, texturas, escala, orientación y rasgos distintivos.
- Razonamiento espacial: posición en el encuadre, escala relativa, solapamiento, profundidad, primer plano y fondo.
- Análisis de composición y cámara: encuadre, jerarquía visual, punto de vista, ángulo y perspectiva.
- Descripción de iluminación, color y textura: dirección y calidad de la luz, sombras, reflejos, atmósfera y contexto ambiental.
- Reconocimiento de tipografía y texto visible: transcripción de palabras legibles, estilo, escala, color y ubicación.
- Capacidad conversacional según los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Generación de prompts para modelos de difusión: el modelo produce descripciones multi-párrafo que pueden alimentar directamente a un generador de imágenes para recrear o reinterpretar una escena con fidelidad compositiva.
- Reconstrucción de escenas para edición de imagen: al detallar posición, iluminación y relaciones espaciales, el caption sirve como especificación para editar una imagen existente mediante inpainting o edición guiada por texto.
- Catalogación de activos visuales: descripciones largas y estructuradas permiten indexar bancos de imágenes con metadatos semánticos ricos, mejorando la búsqueda por composición y no solo por objeto.
- Análisis de material editorial y publicitario: el modelo transcribe texto visible y describe tipografía, útil para auditar piezas gráficas, empaquetados o anuncios.
- Accesibilidad y descripción alternativa: generación de texto alternativo extenso para imágenes en documentación técnica o contenidos web, con nivel de detalle superior al de un caption corto.
- Documentación de productos: descripción de packaging, etiquetado y disposición visual para fichas de producto o control de calidad de materiales impresos.
- Investigación en visión-lenguaje: base ligera (8,95 mil millones de parámetros) para experimentos de captioning detallado y evaluación de fidelidad visual en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda un mínimo de 24 GB.
- VRAM estimada en GGUF Q8_0: alrededor de 10-11 GB para pesos, lo que permite ejecución en GPU de 16 GB con margen ajustado.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S o RTX 4090 de 24 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 y en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) usando Q8_0.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama para los pesos GGUF, y servidores compatibles con endpoints según el tag endpoints_compatible. No se confirma soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ifCaption-9B | 8,95 B | no disponible | Apache 2.0 | safetensors, GGUF | Ajuste parcial de 6/32 bloques de Qwen3.5-9B, orientado a caption detallado |
| Qwen2.5-VL-7B | 7 B (aprox.) | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de visión-lenguaje de tamaño comparable; no confirmado en la información disponible |
| LLaVA-1.6-7B | 7 B (aprox.) | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo de captioning y VQA de propósito general; no confirmado en la información disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y formatos declarados.

## Limitaciones y advertencias

- Entrenado con un conjunto muy reducido (unos 400 pares imagen-caption), lo que limita la generalización frente a dominios visuales no representados.
- Cerca del 50 % de las imágenes de entrenamiento son sintéticas, lo que puede introducir sesgos hacia estilos o artefactos propios de imágenes generadas.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en detalles finos: el modelo está instruido para evitar detalles no respaldados por la imagen, pero no hay garantía en producción.
- No se documenta la longitud de contexto, por lo que no se puede planificar el truncado de descripciones muy largas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones del modelo base Qwen3.5-9B.
- El ajuste parcial de 6 de 32 bloques puede degradar capacidades del modelo base no relacionadas con captioning.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ifmain/ifCaption-9B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
