# Gary865/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, preparada por AtomicChat y redistribuida en el repositorio de Gary865. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration, con el objetivo de eliminar o reducir los mecanismos de rechazo del modelo original para permitir respuestas sin filtros de contenido. El modelo conserva la arquitectura del Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo hace especialmente adecuado para inferencia local en hardware de consumo con cuantizaciones agresivas.

La relevancia de esta ficha radica en que ofrece una alternativa desbloqueada para desarrolladores que necesitan un modelo local sin restricciones de contenido, manteniendo las capacidades multimodales (image-text-to-text) y el soporte de llama.cpp. El repositorio incluye dos versiones de cuantización (v1.8 y v6) con formatos que van desde IQ2_XS hasta IQ4_XS, además de un LoRA de reparación para la versión v6. El tamaño total del repositorio es de 517,5 GB, lo que refleja la inclusión de múltiples shards y versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, según modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (indicado por "A3B" en la nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (versiones v6 y v1.8); además BF16, FP8 y NVFP4 en safetensors (v1.8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. La variante aquí presentada ha sido sometida a un proceso de abliteration, una técnica que identifica y neutraliza las direcciones del espacio de activaciones responsables de los comportamientos de rechazo, eliminando así las restricciones de contenido del modelo original sin reentrenar los pesos desde cero.

La cuantización se ha realizado con el método imatrix de llama.cpp, que utiliza una matriz de importancia para preservar la precisión en las capas más sensibles. La versión v6 incorpora un LoRA de reparación (Repair LoRA) que, según el autor, reduce el número de tokens de salida en un 19,1% y el tiempo de ejecución en un 17,1% en comparación con la versión 1.8, medido sobre 2.400 ejecuciones emparejadas. No se dispone de información detallada sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), según el pipeline declarado.
- Procesamiento de imágenes junto con texto, lo que permite tareas de descripción, análisis y respuesta a preguntas sobre imágenes.
- Capacidades de razonamiento y generación de código heredadas del modelo base Qwen4-35B-A3B.
- Modo de pensamiento (etiquetas think) presumiblemente disponible, aunque no se detalla en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Comportamiento "uncensored": eliminación de los mecanismos de rechazo mediante abliteration, permitiendo respuestas sin filtros de contenido.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas con la versión original para analizar sesgos y riesgos.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que requiera explorar temas sensibles sin las limitaciones habituales de los modelos alineados.
- Análisis de imágenes en entornos controlados: gracias a su pipeline image-text-to-text, puede utilizarse para describir o interpretar imágenes en flujos de trabajo internos donde no se requiera moderación automática.
- Inferencia local en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en GPUs con 8-16 GB de VRAM mediante llama.cpp, facilitando el despliegue en estaciones de trabajo personales.
- Desarrollo de aplicaciones de chat sin filtros: integración en interfaces conversacionales donde el usuario necesita respuestas directas sin rechazos, como asistentes técnicos especializados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples formatos (IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS) y dos versiones (v1.8 y v6), lo que permite medir el impacto de la cuantización en calidad y velocidad.
- Despliegue en pipelines de CI/CD para pruebas de robustez: el modelo puede servir como caso de prueba para evaluar la resistencia de sistemas de moderación frente a modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la comparación entre versiones: la v6 con Repair LoRA utiliza un 19,1% menos de tokens de salida y un 17,1% menos de tiempo que la v1.8 en 2.400 ejecuciones emparejadas. No se incluyen métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del modelo (35B parámetros totales, 3B activos), las cuantizaciones IQ2_XS e IQ2_XXS ocuparían aproximadamente 9-11 GB, IQ3_S alrededor de 14-16 GB e IQ4_XS en torno a 18-20 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de las cuantizaciones, GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 podrían ejecutar las versiones IQ2 e IQ3; las versiones BF16, FP8 y NVFP4 requerirían GPUs profesionales como A100 o H100.
- Compatibilidad con GPU consumer: probable para cuantizaciones IQ2 e IQ3 en GPUs con 12-16 GB de VRAM, aunque no confirmado explícitamente.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Atomic Chat (aplicación del autor), y presumiblemente Ollama y otros frontends compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible. Solo se indica la mejora relativa de la v6 frente a la v1.8 (17,1% menos tiempo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated, multimodal |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | safetensors | Modelo original con alineación estándar |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX | Variante para Apple Silicon, 4 bits |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con abliteration) en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede provocar la generación de contenido dañino, ilegal o éticamente cuestionable sin advertencia. No debe desplegarse en entornos públicos sin supervisión.
- Riesgo elevado de alucinación y de respuestas incorrectas en temas sensibles, ya que el modelo no aplica filtros de seguridad.
- Sesgos conocidos: no disponible en la información proporcionada, pero hereda los del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: no disponible. No se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es un modelo recién publicado y sin validación comunitaria.
- El tamaño del repositorio (517,5 GB) incluye múltiples versiones y shards; es necesario seleccionar cuidadosamente la cuantización y versión adecuadas.
- La versión v6 requiere el LoRA de reparación para obtener el rendimiento declarado; sin él, el comportamiento puede diferir.
- No se han publicado benchmarks que permitan evaluar la degradación de calidad tras la abliteration y la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gary865/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API de Qwen4 Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparación (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
