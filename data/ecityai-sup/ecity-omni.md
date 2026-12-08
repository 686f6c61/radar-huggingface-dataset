# eCityAI-Sup/eCity-Omni

## Resumen

eCity-Omni-8B es un modelo de lenguaje omni-modal (vídeo, audio y texto) desarrollado por eCityAI-Sup, orientado a la comprensión de vídeo con conciencia temporal explícita. El modelo resuelve dos tareas principales: el anclaje temporal de vídeo (temporal grounding, es decir, localizar el segmento exacto de un vídeo que responde a una pregunta) y la respuesta abierta multimodal sobre contenido audiovisual. Su relevancia radica en que incorpora audio como modalidad de primera clase junto al vídeo y al texto, algo poco habitual en modelos de este tamaño.

La arquitectura combina una torre de visión (Oryx ViT, inicializada desde CLIP ViT-L/14), un codificador de audio Whisper large-v3, un codificador de eventos sonoros BEATs y un backbone de lenguaje de aproximadamente 8.000 millones de parámetros. La versión recomendada para producción es una variante podada por MLP hasta 7,98B parámetros y recuperada mediante SFT y GRPO, distribuida como parche sobre los pesos base.

El modelo se publica bajo licencia Apache 2.0, con soporte de inglés y chino, y se distribuye en formato PyTorch nativo (no safetensors ni GGUF), lo que condiciona su despliegue a infraestructura con GPU y a la pila de transformers con atención FlashAttention 2. El repositorio ocupa 53,2 GB e incluye los pesos base más los dos checkpoints podados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión Oryx ViT + codificador de audio Whisper large-v3 + codificador de eventos BEATs + backbone de lenguaje) |
| Parámetros totales | 8B en base; 7,98B en la variante podada recomendada |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos PyTorch en fp16/bf16; no hay GGUF ni AWQ) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.bin` para el modelo base HF, `.pt` para los parches podados); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que procesa vídeo, audio y texto de forma conjunta. La entrada de vídeo se muestrea de forma uniforme (64 fotogramas por defecto) y se codifica con una torre de visión Oryx ViT derivada de CLIP ViT-L/14. El audio se extrae del vídeo con ffmpeg y se procesa con dos codificadores: Whisper large-v3 para contenido lingüístico y BEATs para eventos sonoros no verbales. Las representaciones resultantes se proyectan al espacio del backbone de lenguaje, que genera la respuesta textual.

El entrenamiento se articula en tres fases según la documentación: un modelo base omni-modal completo, una poda estructurada de las capas MLP que reduce el backbone a 7,98B parámetros, y una recuperación posterior mediante SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization, un método de aprendizaje por refuerzo). Se publican dos checkpoints podados: uno solo con SFT y otro con SFT más GRPO, este último recomendado para anclaje temporal. La innovación central declarada es la mejora de la "conciencia temporal", es decir, la capacidad de mapear respuestas a intervalos de tiempo concretos dentro del vídeo, con un formato de salida entrenado explícitamente (`From second{X} to second{Y}.`). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Comprensión de vídeo con muestreo de fotogramas y marcas de tiempo asociadas.
- Anclaje temporal de vídeo: localización de segmentos que responden a una pregunta, con salida en formato `[inicio, fin]` con un decimal.
- Respuesta abierta multimodal sobre vídeo, audio y texto (video QA).
- Comprensión de audio integrada: reconocimiento de habla (vía Whisper) y de eventos sonoros (vía BEATs).
- Generación de texto condicionada a entrada audiovisual.
- Decodificación greedy determinista (temperatura 0 por defecto) para evaluación reproducible.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes.
- No se documenta modo de razonamiento explícito (thinking mode).

## Casos de uso

- Anclaje temporal en archivos audiovisuales: dado un vídeo largo y una pregunta ("¿en qué segmento aparece el cartel de salida?"), el modelo devuelve el intervalo exacto en segundos. Es adecuado porque el formato de salida está entrenado explícitamente y el script de inferencia parsea el resultado a `[inicio, fin]`.
- Indexación y búsqueda semántica de vídeo: generar marcas temporales para fragmentos relevantes que alimenten un índice de búsqueda, aprovechando la capacidad de grounding para segmentar contenido sin transcripción manual.
- Moderación y auditoría de contenido audiovisual: localizar en un vídeo los tramos que contienen determinados eventos visuales o sonoros, combinando la torre de visión y el codificador BEATs.
- Análisis de reuniones y clases grabadas: responder preguntas abiertas sobre el contenido de una grabación con audio, usando Whisper para el habla y el backbone para sintetizar la respuesta.
- Descripción automática de material de archivo: generar descripciones de segmentos de vídeo para catálogos de medios, con la ventaja de que el modelo procesa audio y vídeo conjuntamente.
- Investigación en conciencia temporal multimodal: servir como línea base reproducible (decodificación greedy, 64 fotogramas) para experimentos de grounding temporal y evaluación comparativa.
- Asistencia a personas con discapacidad auditiva: resumir y localizar eventos sonoros relevantes en un vídeo mediante la combinación de Whisper y BEATs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,98B parámetros en fp16 el backbone solo requiere aproximadamente 16 GB, pero hay que sumar la torre de visión, Whisper large-v3 y BEATs, por lo que se recomienda un mínimo de 24-32 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue cómodo; RTX 4090 (24 GB) posiblemente al límite, sin confirmación del autor.
- Cabe en GPU de consumo: no confirmado; probablemente solo en GPUs de 24 GB o más con margen ajustado.
- Opciones de despliegue: script propio `multimodel.py` sobre PyTorch 2.3.0 + CUDA 11.8 con FlashAttention 2.6.0; requiere ffmpeg en el sistema. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo por defecto es de 64 fotogramas y `max_new_tokens` de 1024.
- Nota de despliegue: en servidores sin internet hay que predescargar el `preprocessor_config.json` de `openai/clip-vit-large-patch14` y los pesos de Whisper en `~/.cache/whisper`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| eCity-Omni-8B | 7,98B (podado) | no disponible | vídeo, audio, texto | Apache 2.0 | PyTorch |
| Qwen2.5-Omni | no disponible en la información | no disponible | audio, vídeo, texto | no disponible en la información | no disponible |
| Video-LLaVA | no disponible en la información | no disponible | vídeo, texto | no disponible en la información | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas abiertas sobre vídeos ambiguos o de baja calidad.
- El anclaje temporal depende de que se añada la instrucción de formato exacta, incluido el error tipográfico intencional `fromat`; alterarla puede degradar la salida.
- La salida de grounding se parsea con un formato rígido; si el parseo falla, el script imprime la salida cruda, lo que exige manejo de errores en producción.
- No se publican datos de sesgos, composición del dataset ni evaluaciones de seguridad.
- El despliegue requiere dependencias frágiles (PyTorch 2.3.0 + CUDA 11.8 + FlashAttention 2.6.0) y descargas en tiempo de ejecución (CLIP, Whisper) que complican entornos aislados.
- No hay pesos en safetensors ni GGUF, lo que impide usar herramientas estándar de cuantización y servido (llama.cpp, Ollama, vLLM).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- El modelo tiene muy poca tracción (39 descargas, 0 likes) y no se han publicado benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eCityAI-Sup/eCity-Omni
- Repositorio de pesos citado en la model card: https://huggingface.co/eCityAI-Sup/eCity-Omni-8B
- Paper referenciado (arXiv:2512.09841): https://arxiv.org/abs/2512.09841
- FlashAttention (releases): https://github.com/Dao-AILab/flash-attention/releases
- CLIP ViT-L/14 (procesador de imagen): https://huggingface.co/openai/clip-vit-large-patch14
