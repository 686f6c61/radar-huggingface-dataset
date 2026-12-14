# AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es una cuantización NVFP4 del modelo base Qwen/Qwen4-35B-A3B, publicada por AtomicChat para su ejecución en el runtime Basalt sobre GPU NVIDIA Blackwell. El modelo original es un transformer MoE (Mixture of Experts) multimodal de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, según la nomenclatura A3B. Esta versión concreta elimina las capas de rechazo del modelo base ("uncensored") y se distribuye como un único archivo autocontenido de 35,13 GB que incluye tokenizador, tabla PLE, capa borrador MTP y codificador de visión.

La relevancia de esta ficha radica en que demuestra el patrón de despliegue local de modelos MoE grandes en hardware de consumo de gama alta: con cuantización NVFP4 y descarga parcial de pesos desde SSD, el modelo cabe en una RTX 5090 de 32 GB con 19,2 GiB de pesos en GPU para un contexto de 4.096 tokens. Se ofrecen dos builds (1.8 y v6 + Repair) con métricas comparadas sobre un conjunto de 300 preguntas emparejadas, lo que permite evaluar el compromiso entre precisión y coste de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capa borrador MTP |
| Parámetros totales | ~35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 4.096 tokens en la configuración probada; el servidor admite `--max-context 8192` |
| Tipos de cuantización | NVFP4 (formato `.basalt`); existen builds GGUF, GSQ/RCO GGUF y MLX 4-bit en otros repos del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo único autocontenido de 35,13 GB); GGUF y MLX en repos alternativos |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La versión publicada por AtomicChat es una cuantización a NVFP4 (formato de 4 bits nativo de NVIDIA Blackwell) que conserva en un único archivo el tokenizador, la tabla PLE (probablemente "Parallel Layer Embedding" o similar, no detallado en la model card), una capa borrador MTP (Multi-Token Prediction) para decodificación especulativa y el codificador de visión del modelo multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card tampoco detalla el proceso de "uncensoring" aplicado (abliteración, fine-tuning con datos sin filtro o eliminación de capas de rechazo). La innovación técnica destacable de esta distribución es el uso de NVFP4 con descarga parcial de pesos desde SSD, lo que permite cargar un MoE de 35B en una GPU de 32 GB, junto con la decodificación especulativa mediante la capa MTP incluida.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es `image-text-to-text` y el archivo incluye codificador de visión.
- Modo de razonamiento configurable: el parámetro `reasoning_effort` acepta valores como `"none"`, lo que sugiere soporte de modo "thinking" con etiquetas think.
- Decodificación especulativa mediante capa MTP incluida en el archivo.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento sugiere capacidad de cadena de pensamiento.
- Variante "uncensored": el modelo no aplica las capas de rechazo del modelo base.
- Visión dinámica: el servidor Basalt admite `--vision dynamic`.

## Casos de uso

- Asistente multimodal local en estación de trabajo: el modelo procesa imágenes y texto en un único archivo de 35 GB, adecuado para análisis de capturas, documentos escaneados o diagramas en entornos con una RTX 5090 y sin conexión a la nube.
- Razonamiento con control de esfuerzo: el parámetro `reasoning_effort` permite desactivar el modo de razonamiento (`"none"`) para consultas simples y activarlo para problemas complejos, reduciendo el coste de tokens en tareas triviales.
- Generación de respuestas sin filtros de contenido: la variante "uncensored" es adecuada para investigación en seguridad, red teaming y evaluación de sesgos, donde se necesita observar el comportamiento del modelo sin capas de rechazo.
- Despliegue con decodificación especulativa: la capa MTP incluida acelera la generación en el runtime Basalt, útil en aplicaciones interactivas con latencia sensible como chat en tiempo real.
- Procesamiento por lotes en SSD: el diseño de descarga parcial de pesos desde SSD permite ejecutar el modelo en GPUs con menos de 35 GB de VRAM, útil para servidores con almacenamiento NVMe rápido y GPU Blackwell de 32 GB.
- Evaluación comparativa de builds: los dos archivos (1.8 y v6 + Repair) permiten comparar precisión frente a coste de generación en el mismo conjunto de 300 preguntas, útil para seleccionar la variante según el presupuesto de latencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son una comparación emparejada sobre 300 preguntas, ejecutada en una RTX 5090 con Basalt 0.7.3:

| Build | Respuestas correctas | Tokens de salida | Tiempo total |
|---|---|---|---|
| 1.8 NVFP4 | 272/300 | referencia | referencia |
| v6 + Repair NVFP4 | 266/300 | 20,1% menos | 20,4% menos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,2 GiB de pesos en GPU para el build 1.8 con contexto de 4.096 tokens; hay que añadir KV cache, buffers del runtime e imágenes. El archivo completo ocupa 35,13 GB en disco.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (sm_120) es la única plataforma probada; Basalt 0.7.3 también soporta sm_121 integrado en Arm64.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con descarga parcial de pesos desde SSD; no se ha probado en GPUs de menor VRAM.
- Opciones de despliegue: Basalt 0.7.3 (runtime requerido para los archivos `.basalt`); para otros runtimes existen builds GGUF (CPU y GPU), GSQ/RCO GGUF para llama.cpp, Strata para NVIDIA y MLX 4-bit para Apple silicon.
- Latencia y throughput: el build v6 + Repair usa un 20,4% menos de tiempo total que 1.8 sobre el mismo conjunto de 300 preguntas; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | ~35B totales / ~3B activos | 4.096–8.192 | Apache 2.0 | Hugging Face, runtime Basalt |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |

Las alternativas listadas son variantes del mismo modelo base en otros formatos de cuantización o runtimes; no se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina las capas de rechazo del modelo base; puede generar contenido sensible, dañino o inexacto sin advertencia, lo que exige filtros propios en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá del inglés.
- Restricción de plataforma: los archivos `.basalt` requieren el runtime Basalt 0.7.3 y GPU NVIDIA Blackwell (sm_120 o sm_121); no funcionan en GPUs anteriores ni en CPU.
- Solo se ha probado en RTX 5090 con Linux x86-64, Ubuntu 24.04, driver 580.196.07, CUDA 13.0 y Python 3.12; otros entornos no están validados.
- El contexto probado es de 4.096 tokens; aunque el servidor admite 8.192, no hay datos de rendimiento a esa longitud.
- El build v6 + Repair obtiene 266/300 frente a 272/300 del build 1.8: menor precisión a cambio de menor coste de generación.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El modelo base y el proceso de "uncensoring" no documentan el dataset de entrenamiento ni el método de ablación, lo que dificulta auditar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Runtime Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.7.3/docs/platforms.md
- Build GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Build GSQ/RCO GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Build Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Build MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección de builds Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
