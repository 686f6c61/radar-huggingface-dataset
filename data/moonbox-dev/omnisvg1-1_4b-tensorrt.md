# moonbox-dev/OmniSVG1.1_4B-TensorRT

## Resumen

OmniSVG 1.1 (4B) TensorRT es una compilación optimizada del modelo OmniSVG 1.1 de 4.000 millones de parámetros, desarrollado por Moonbox, que convierte descripciones textuales o imágenes de referencia en gráficos vectoriales SVG. El modelo original parte de una base Qwen2.5-VL y está especializado en la generación de código SVG estructurado, una tarea que combina razonamiento visual, comprensión del lenguaje y generación de secuencias simbólicas con sintaxis estricta.

Esta variante concreta no es un modelo nuevo, sino un conjunto de motores TensorRT precompilados para GPUs NVIDIA RTX de las series 30, 40 y 50 (arquitectura Ampere y posteriores). El objetivo es eliminar la dependencia de PyTorch en inferencia y acelerar el pipeline mediante el runtime ligero de TensorRT 10.x, manteniendo una compatibilidad de hardware y versión que evita recompilaciones por GPU.

La relevancia práctica está en el despliegue: los motores están divididos en fragmentos (decoder_0 a decoder_11, vision_0 y vision_1) más un grafo de embeddings en ONNX, con un runner basado en numpy y Polygraphy. La licencia combina Apache 2.0 con la Qwen Research License, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2.5-VL (visión-lenguaje) con decodificador para generación de SVG |
| Parámetros totales | 4.000 millones (modelo base OmniSVG1.1_4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (única precisión publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-qwen-research (uso no comercial) |
| Formato de pesos | Motores TensorRT (.engine), ONNX (.onnx.data), tokenizer.json; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base OmniSVG 1.1 emplea un backbone Qwen2.5-VL de 4.000 millones de parámetros, adaptado para la generación de gráficos vectoriales. La tarea text-to-SVG y image-to-SVG requiere que el modelo produzca secuencias de comandos SVG válidos, lo que implica un decodificador autorregresivo sobre un vocabulario de tokens que representan elementos geométricos y atributos de estilo. El repositorio TensorRT descompone este pipeline en varios motores: un par de motores de visión (vision_0 y vision_1) para el codificador visual, doce fragmentos de decodificador (decoder_0 a decoder_11) y un grafo de embeddings en ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta variante es la compilación TensorRT con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.13 o superior mediante el runtime lean), lo que permite ejecutar sin PyTorch y sin recompilar por GPU, a costa de una ligera pérdida de velocidad frente a un motor específico.

## Capacidades

- Generación de SVG a partir de texto (text-to-SVG): produce código vectorial estructurado con formas, trazados y atributos.
- Generación de SVG a partir de imagen (image-to-SVG): vectoriza una imagen de referencia en un gráfico SVG editable.
- Comprensión visual: el codificador de visión basado en Qwen2.5-VL permite interpretar imágenes de entrada.
- Generación de secuencias simbólicas: el decodificador autorregresivo emite tokens que representan comandos SVG.
- Inferencia sin PyTorch: el runner `trt_runner.py` usa numpy y Polygraphy sobre TensorRT.
- Compatibilidad multi-GPU: los motores están fragmentados para repartir la carga entre dispositivos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización automatizada de logotipos: a partir de una imagen raster de un logotipo, el modelo genera un SVG editable que un diseñador puede retocar en Illustrator o Inkscape, evitando el trazado manual.
- Generación de iconos para interfaces: un pipeline de CI/CD puede recibir descripciones textuales de iconos y producir SVG ligeros y escalables para su integración en sistemas de diseño.
- Creación de ilustraciones vectoriales para documentación técnica: el modelo convierte diagramas o bocetos en SVG que se incrustan en manuales y sitios web sin pérdida de resolución.
- Prototipado rápido de assets gráficos: equipos de diseño pueden generar variantes de formas y composiciones a partir de prompts y seleccionar las válidas, reduciendo el tiempo de exploración.
- Automatización de mapas y planos: a partir de imágenes de referencia, el modelo puede vectorizar contornos y rutas para aplicaciones de cartografía o señalización.
- Generación de gráficos para publicaciones: conversión de figuras raster en SVG para revistas y webs que requieren formatos vectoriales accesibles y escalables.
- Despliegue en estaciones de trabajo con RTX: investigadores que necesitan ejecutar el modelo en GPUs de consumo (RTX 30/40/50) sin montar un entorno PyTorch completo pueden usar los motores TensorRT directamente.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto al modelo original, no benchmarks estándar de la tarea:

| Métrica | Resultado |
|---|---|
| Pasos con el mismo dibujo que el original (teacher-forced) | 99,4 % (ONNX fp16: 99,5 %; diferencia por caso dentro de 0,1 puntos) |
| Secuencias idénticas | 26 de 64 |
| Candidatos válidos | 32 de 32 |
| Tiempo para 8 casos | 789 s (ONNX fp16: 803 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,5 GB; los motores fp16 suman aproximadamente 8,5 GB entre decodificadores, visión y embeddings, por lo que se recomienda al menos 10-12 GB de VRAM para cargar el pipeline completo.
- GPU recomendadas: NVIDIA RTX 30, 40 y 50 series (Ampere y posteriores); también A100 y H100 por compatibilidad de arquitectura, aunque los motores están pensados para RTX.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores; en GPUs con menos de 10 GB habría que repartir motores entre dispositivos.
- Opciones de despliegue: TensorRT 10.13 o superior con `tensorrt-cu12` y `tensorrt-lean-cu12`, Polygraphy y numpy; no se soportan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 789 s para 8 casos en el benchmark del autor (aproximadamente 98 s por caso, incluyendo el pipeline completo); no se proporcionan métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSVG 1.1 (4B) TensorRT (este) | 4.000 M | no disponible | TensorRT, ONNX | Apache 2.0 + Qwen Research (no comercial) | Hugging Face |
| OmniSVG 1.1 (4B) original | 4.000 M | no disponible | safetensors (presumible) | no disponible | Hugging Face |
| Qwen2.5-VL 4B | 4.000 M | no disponible | safetensors | Qwen Research | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la combinación Apache 2.0 y Qwen Research License restringe el uso comercial; es imprescindible revisar los términos antes de desplegar en producción.
- Dependencia de hardware: los motores solo funcionan en GPUs Ampere o posteriores (RTX 30/40/50) y con TensorRT 10.13 o superior; no hay soporte para GPUs más antiguas ni para otros runtimes.
- Sin PyTorch: el pipeline requiere numpy y Polygraphy, lo que limita la integración con ecosistemas habituales de Hugging Face Transformers.
- Riesgo de alucinación: como modelo generativo, puede producir SVG sintácticamente inválidos o con geometrías incorrectas; el benchmark reporta 32 de 32 candidatos válidos, pero no garantiza validez en todos los casos.
- Idiomas: no se especifican los idiomas soportados; se desconoce el comportamiento en castellano.
- Contexto: no se ha publicado la longitud máxima de contexto, lo que dificulta planificar entradas largas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Fidelidad parcial: solo el 26 de 64 secuencias son idénticas al modelo original, aunque la similitud por paso es del 99,4 %; pequeñas diferencias pueden acumularse en dibujos complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/OmniSVG1.1_4B-TensorRT
- Modelo base: https://huggingface.co/OmniSVG/OmniSVG1.1_4B
- Paper (arXiv:2504.06263): https://arxiv.org/abs/2504.06263
