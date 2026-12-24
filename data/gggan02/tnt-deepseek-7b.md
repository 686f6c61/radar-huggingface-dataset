# gggan02/TNT-DeepSeek-7B

## Resumen

TNT-DeepSeek-7B es un ajuste fino de DeepSeek-R1-Distill-Qwen-7B orientado a la resolución de problemas matemáticos mediante razonamiento híbrido. Lo publica el usuario gggan02 en Hugging Face y aplica el método de aprendizaje por refuerzo descrito en el artículo «Thinking-Based Non-Thinking (TNT)» (arXiv:2601.04805), que permite al modelo elegir entre emitir una traza de razonamiento extensa o responder directamente.

El modelo parte de la arquitectura Qwen2 de 7,6 mil millones de parámetros y se distribuye en formato Safetensors con pesos completos en FP32. Su relevancia radica en que ofrece un modo dual de razonamiento (con o sin traza) sobre una base ya destilada de un modelo de razonamiento, lo que reduce el coste de inferencia en consultas que no requieren cadena de pensamiento.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles del conjunto de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal, según la etiqueta `qwen2`) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en FP32, por lo que puede cuantizarse a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | MIT (con material derivado de Qwen2.5 bajo Apache 2.0) |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2 de tipo transformer causal, con 7.615.616.512 parámetros. Se ha obtenido por ajuste fino de DeepSeek-R1-Distill-Qwen-7B, un modelo ya destilado a partir de DeepSeek-R1, mediante el método de aprendizaje por refuerzo «Thinking-Based Non-Thinking (TNT)» descrito en el artículo arXiv:2601.04805.

La innovación principal es el modo dual: el modelo puede generar una traza de razonamiento o proceder directamente a la respuesta, controlado por la plantilla de chat incluida, que añade un prompt TNT que termina con la etiqueta think de apertura. No se han publicado en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, tarea principal para la que fue entrenado.
- Razonamiento híbrido: puede emitir una traza de razonamiento extensa o responder de forma directa sin traza.
- Soporte de conversaciones multi-turno mediante `apply_chat_template`.
- Generación auto-regresiva compatible con `AutoModelForCausalLM` y `AutoTokenizer`.
- Compatible con Text Generation Inference (etiqueta `text-generation-inference`) y endpoints compatibles.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes, visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos: el modelo está entrenado específicamente para este dominio y puede emitir una traza de razonamiento cuando la complejidad lo requiere o responder directamente en problemas sencillos, reduciendo latencia.
- Tutores y asistentes educativos: mediante el modo con traza de razonamiento se obtiene la explicación paso a paso, útil para mostrar el procedimiento al estudiante.
- Evaluación automática de ejercicios: el modo sin traza permite clasificar o responder consultas rápidas en pipelines de corrección.
- Integración en pipelines de generación de texto: al ser compatible con `transformers` y TGI, puede desplegarse como servicio de inferencia para aplicaciones internas.
- Prototipado de investigación en RL sobre razonamiento: el modelo sirve como punto de partida para experimentos con el método TNT o variantes.
- Procesamiento por lotes de problemas matemáticos: el formato Safetensors FP32 permite ejecutarse con `AutoModelForCausalLM` en entornos con GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el modelo fue evaluado principalmente en tareas de razonamiento matemático, sin ofrecer cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 completa los pesos ocupan aproximadamente 30,5 GB (tamaño del repo); en BF16/FP16 se reduce a unos 15,2 GB; con cuantización de 8 bits, alrededor de 7,6 GB; con 4 bits, cerca de 3,8-4,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP32/BF16 con margen; RTX 4090 24 GB para BF16 con KV cache moderada; GPUs de 16-24 GB con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs de 16 GB con cuantización de 8 bits; en 8-12 GB requiere cuantización de 4 bits.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, Text Generation Inference (TGI) por la etiqueta del Hub, y cuantización externa para llama.cpp/Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| TNT-DeepSeek-7B | 7.615.616.512 | no disponible | MIT | Razonamiento matemático híbrido (con/sin traza) |
| DeepSeek-R1-Distill-Qwen-7B (base) | ~7,6 B | no disponible | MIT (derivado de Qwen2.5, Apache 2.0) | Razonamiento destilado de DeepSeek-R1 |
| Qwen2.5-7B | ~7,6 B | no disponible en esta ficha | Apache 2.0 | Modelo generalista de propósito general |

No se dispone de datos de rendimiento para comparar numéricamente; la diferencia principal de TNT-DeepSeek-7B frente a su base es la capacidad de responder con o sin traza de razonamiento mediante el prompt TNT.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card recomienda verificar las respuestas de forma independiente, especialmente en tareas no familiares.
- Evaluado principalmente en razonamiento matemático; su rendimiento en otras tareas no está documentado.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Longitud de contexto no publicada; conviene verificarla antes de usarlo en conversaciones largas.
- Los pesos se publican en FP32 (repo de 30,5 GB), lo que exige cuantización o hardware de gama alta para producción.
- Licencia MIT en los pesos del ajuste, pero el material derivado de Qwen2.5 está sujeto a Apache 2.0; es necesario conservar las atribuciones del archivo `LICENSE-APACHE-2.0`.
- El modelo procede de un ajuste sobre un destilado de DeepSeek-R1; pueden heredar sesgos del modelo base.
- Publicado por un autor independiente con 0 descargas y 0 me gusta en el momento de la consulta; no hay validación comunitaria ni benchmarks de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gggan02/TNT-DeepSeek-7B
- Artículo TNT (Thinking-Based Non-Thinking): https://arxiv.org/abs/2601.04805
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B#7-license
