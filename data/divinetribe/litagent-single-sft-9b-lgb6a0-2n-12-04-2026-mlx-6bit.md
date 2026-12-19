# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversión cuantizada a 6 bits del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicada por el usuario `divinetribe`. El modelo original lo desarrolla AllenAI (Ai2) y está diseñado para tareas de razonamiento agéntico y comprensión de imagen y texto, con arquitectura `Qwen3_5ForConditionalGeneration` (familia Qwen 3.5) y 9,7 mil millones de parámetros. Esta variante está empaquetada en formato MLX para su ejecución nativa en Apple Silicon mediante `mlx-vlm` o LM Studio con motor MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de casi 10B parámetros en un Mac con 16 GB o más de memoria unificada, manteniendo intacta la torre de visión y aplicando cuantización de 6 bits con tamaño de grupo 64. El repositorio ocupa 8,2 GB en 2 shards y contiene 1.260 tensores. La cuantización de 6 bits busca conservar una calidad cercana a 8 bits reduciendo el tamaño en aproximadamente un cuarto. No se dispone de información sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal imagen-texto |
| Parámetros totales | 9,7B (según model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits, group size 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors (MLX), 1.260 tensores en 2 shards, 8,2 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un modelo de lenguaje de la familia Qwen 3.5 con un codificador visual (torre de visión). En esta conversión MLX, la torre de visión se mantiene intacta y solo se cuantiza el cuerpo del modelo a 6 bits con group size 64. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación en el modelo original de AllenAI.

La conversión se realizó con las versiones `mlx 0.32.5`, `mlx-vlm 0.8.4`, `mlx-lm 0.32.3.dev26+g3c5fda5c2`, `transformers 5.24.1` y `huggingface_hub 1.33.0`. El sufijo del nombre (`Single-SFT-9B-lgb6a0-2n-12-04-2026`) sugiere un ajuste fino supervisado (SFT) en una sola etapa sobre el modelo base, aunque no se detallan los hiperparámetros ni el dataset empleado.

## Capacidades

- Generación de texto y razonamiento: el modelo responde a preguntas de cálculo y razonamiento básico (verificado con "17 × 23 = 391" en decodificación greedy).
- Comprensión de imagen (visión multimodal): describe formas, colores y texto presente en imágenes; pipeline `image-text-to-text`.
- Procesamiento conjunto imagen-texto en una sola pasada mediante `mlx-vlm`.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image`.
- Conversacional: etiqueta `conversational` en los metadatos, con plantilla de chat aplicable mediante `apply_chat_template`.
- Soporte de agentes: el nombre "LitAgent" y la categoría "Single-SFT" apuntan a un modelo orientado a tareas agénticas, aunque no se documentan capacidades específicas de tool calling ni de razonamiento multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente visual local en Mac: el modelo permite hacer preguntas sobre imágenes (capturas, fotos, diagramas) sin salir del equipo, aprovechando la torre de visión intacta y los 6 bits de cuantización para caber en 16 GB de memoria unificada.
- Automatización de descripciones de imágenes en flujos de trabajo personales: generación de alt-text o resúmenes de capturas para documentación o accesibilidad, ejecutándose en local con `mlx-vlm`.
- Prototipado de agentes multimodales en Apple Silicon: al estar orientado a tareas agénticas (LitAgent) y soportar conversación, sirve para experimentar con pipelines de razonamiento que combinan texto e imagen antes de llevar el modelo a producción.
- Asistencia de cálculo y razonamiento en texto: tareas de aritmética y preguntas cerradas verificadas en la model card (multiplicación, respuestas numéricas), útil como asistente offline de baja latencia.
- Evaluación comparativa de cuantizaciones: este repo sirve para medir la pérdida de calidad de 6 bits frente a 8 bits o al modelo original en tareas de visión y texto, dado que el autor indica que 6 bits se acerca a la calidad de 8 bits.
- Integración en LM Studio para uso interactivo: al soportar el motor MLX de LM Studio, se puede desplegar como chat multimodal de escritorio sin escribir código.
- Sustituto local del modelo base en entornos sin GPU NVIDIA: para usuarios en macOS que necesitan un modelo de ~9,7B multimodal y no pueden usar CUDA, esta conversión MLX es la vía directa (el autor ofrece además una build GGUF para Windows, Linux, Nvidia y AMD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por el autor son pruebas cualitativas y de velocidad en un MacBook Pro M5 de 128 GB con `mlx-vlm` y decodificación greedy:

| Prueba | Resultado |
|---|---|
| Texto: "What is 17 times 23?" | 391 (correcto) |
| Visión: descripción de imagen con círculo rojo, cuadrado azul y texto "MLX 42" | Descripción correcta de formas y colores; el texto se transcribió como "MX42" (error menor) |
| Velocidad en texto | 75,2 tokens/s |
| Velocidad con imagen | 75,1 tokens/s |
| Memoria pico | 9,1 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica un mínimo de 16 GB de memoria unificada en Apple Silicon; en la prueba con 128 GB el pico fue de 9,1 GB.
- GPU recomendadas: Apple Silicon M1 o superior (Mac con memoria unificada). Para Windows, Linux, Nvidia o AMD, el autor remite a la build GGUF del mismo modelo.
- Cabe en GPU de consumo: sí, en Macs con 16 GB o más de memoria unificada; no aplica a GPU discretas en esta build (usar GGUF).
- Opciones de despliegue: `mlx-vlm` (Python) y LM Studio con motor MLX en Mac; build GGUF para llama.cpp/Ollama y entornos no Apple.
- Latencia y throughput estimados: 75,2 tokens/s en texto y 75,1 tokens/s con imagen en un M5 de 128 GB (decodificación greedy); no se dispone de datos en otros chips.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría (modelos multimodales de ~9-10B en formato MLX). La información proporcionada solo menciona el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit (este) | 9,7B | no disponible | MLX 6 bits, safetensors | other | HF (divinetribe), 181 descargas |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9,7B (según model card) | no disponible | safetensors (original) | other | HF (allenai) |
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF (misma familia) | 9,7B | no disponible | GGUF | other | HF (divinetribe) |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es imprescindible revisar la licencia del modelo base de AllenAI antes de cualquier uso comercial.
- Riesgo de alucinación: en la prueba de visión el modelo transcribió "MLX 42" como "MX42", lo que indica posibles errores en OCR y lectura de texto en imágenes.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del inglés sin evaluación previa.
- Longitud de contexto no disponible: no se conoce la ventana máxima, lo que limita planificar casos de uso con documentos o conversaciones largas.
- Cuantización de 6 bits: aunque el autor afirma calidad cercana a 8 bits, existe pérdida frente al modelo original; conviene validar en la tarea concreta.
- Exclusiva de Apple Silicon en esta build: no funciona en Windows, Linux, Nvidia ni AMD; para esos entornos hay que usar la build GGUF.
- Orientado a agentes pero sin documentación de tool calling: no se especifican capacidades de function calling ni de razonamiento multi-paso verificadas.
- Repositorio con pocas descargas (181) y sin likes: ecosistema de validación limitado; el autor recomienda probar antes de confiar en producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño exacto de pesos ni la VRAM.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF para Windows/Linux/Nvidia/AMD: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
