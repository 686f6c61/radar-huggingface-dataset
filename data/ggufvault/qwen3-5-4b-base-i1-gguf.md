# ggufvault/Qwen3.5-4B-Base-i1-GGUF

## Resumen

Qwen3.5-4B-Base-i1-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. Se trata de una conversión orientada al despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, generada mediante cuantización no lineal IQ4_XS con protección de tensores de salida y embeddings en Q8_0 y calibración mediante matriz de importancia (imatrix).

El modelo subyacente pertenece a la familia Qwen3.5 y se distribuye con arquitectura Qwen3_5ForConditionalGeneration, 4,66 mil millones de parámetros (4.326.350.848 según los metadatos del Hub) y licencia Apache 2.0. La model card incluye plantilla de chat ChatML con soporte de modo thinking y de llamadas a herramientas, además de marcadores de visión en la plantilla Jinja2, lo que apunta a capacidades multimodales imagen-texto heredadas del modelo base.

Su relevancia práctica reside en que permite ejecutar un modelo de la familia Qwen3.5 de tamaño 4B en hardware de consumo con un repositorio de solo 2,8 GB, manteniendo la plantilla de conversación y el formato de tool calling del modelo original. Es una opción interesante para prototipado local, agentes ligeros y pipelines de inferencia en CPU o GPU modesta sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 4,66B (4.326.350.848 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); el autor ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio ggufvault/Qwen3.5-4B-Base-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 2,8 GB |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), embebida en tokenizer.chat_template |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento nuevo. El modelo base Qwen/Qwen3.5-4B-Base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer de la familia Qwen3.5 con 4,66B de parámetros. La plantilla Jinja2 embebida en el GGUF incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, lo que indica que el modelo base admite entradas de imagen y vídeo además de texto, aunque la model card de esta cuantización no detalla el codificador visual ni el pipeline multimodal.

La cuantización se ha realizado con llama.cpp usando cuantización no lineal IQ4_XS calibrada con imatrix (matriz de importancia) y con protección en Q8_0 para los tensores de salida y de embeddings. Este esquema busca preservar la calidad de los tensores más sensibles a la cuantización mientras reduce el peso total a 2,8 GB. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO.

## Capacidades

- Generación de texto en formato conversacional mediante plantilla ChatML.
- Modo thinking habilitado en la plantilla ("Thinking-Ready"), con etiquetas think en el formato de chat.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con formato XML `<function=...>` y `<parameter=...>`.
- Soporte de agentes y razonamiento multi-paso, según la plantilla de herramientas incluida.
- Capacidades multimodales de imagen y vídeo en la plantilla del modelo base (marcadores de visión presentes).
- Multilingüismo: no disponible (no se especifican idiomas en la información proporcionada).
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con la plantilla ChatML embebida, lo que permite desplegarlo en Ollama o LM Studio sin configuración adicional de prompt.
- Agentes con herramientas en local: la plantilla incluye formato de tool calling en XML, adecuado para construir agentes que invoquen APIs o funciones del sistema en entornos de escritorio.
- Prototipado de pipelines RAG: con 4,66B de parámetros y un GGUF de 2,8 GB, es viable ejecutarlo en portátiles para validar recuperación aumentada antes de escalar a modelos mayores.
- Generación de código asistida en IDE: el modelo puede integrarse en extensiones que consuman endpoints compatibles con llama.cpp u Ollama para autocompletado y explicación de código.
- Análisis de imágenes en local: los marcadores de visión de la plantilla sugieren soporte para descripción o extracción de información de imágenes, útil en flujos de clasificación documental sin salida a la nube.
- Evaluación comparativa de cuantizaciones: al existir una versión IQ4_XS y otra con K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M), el repositorio sirve para medir el impacto de la cuantización en calidad y velocidad.
- Despliegue en entornos con restricciones de privacidad: la licencia Apache 2.0 y el formato GGUF permiten uso comercial y ejecución offline en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,8 GB en disco para la cuantización IQ4_XS; la VRAM necesaria en inferencia ronda ese tamaño más la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPU de consumo con 6-8 GB de VRAM o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-i1-GGUF (este) | 4,66B | no disponible | Apache 2.0 | GGUF IQ4_XS | Cuantización iMatrix con Q8_0 en salida/embeddings |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base original sin cuantizar |
| ggufvault/Qwen3.5-4B-Base-GGUF | 4,66B | no disponible | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Mismo autor, cuantizaciones K-quants estándar |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización IQ4_XS: la pérdida de precisión respecto al modelo base puede afectar a tareas sensibles (matemáticas, código complejo), aunque el uso de imatrix y Q8_0 en tensores críticos mitiga el impacto.
- El modelo base es "Base", no una versión instruct: puede requerir ajuste de prompt o fine-tuning para tareas conversacionales estrictas, pese a que la plantilla ChatML esté embebida.
- No se especifican idiomas soportados ni longitud de contexto; conviene validar ambos antes de usarlo en producción.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones de fiabilidad.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no es posible auditar su composición.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- El autor indica que las cuantizaciones K-quants estándar están en otro repositorio; verificar que el archivo descargado corresponde a la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
