# Mose-Satoru/botpsy-0.8b-onnx

## Resumen

BotPsy-0.8B ONNX es la conversion a formato ONNX del modelo BotPsy-0.8B, desarrollado por TetherAIResearch y distribuido en este repositorio por el usuario Mose-Satoru. El modelo base parte de la arquitectura Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parametros, y esta pensado para inferencia en navegador mediante onnxruntime-web. La conversion cuantiza el decoder a 4 bits (q4f16) y mantiene las embeddings en fp16, con una variante int8 opcional como respaldo.

El objetivo principal de esta publicacion es ofrecer una version ejecutable en el cliente (WASM) sin depender de infraestructura de servidor, lo que resulta relevante para aplicaciones web que necesitan privacidad o funcionamiento offline. La limitacion clave es que cada pasada forward procesa como maximo 64 tokens, por lo que las aplicaciones deben implementar prefill por trozos (chunks) de 32 tokens transportando el estado KV, convolucional y recurrente entre fragmentos.

El modelo es exclusivamente de texto: el encoder de vision del modelo base no esta incluido. La licencia es Apache 2.0 y el repositorio ocupa 1,3 GB. Con 63 descargas y sin likes en el momento de la consulta, se trata de una publicacion reciente y de nicho, orientada a desarrolladores que quieran integrar un modelo pequeno en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (con componentes convolucionales y recurrentes segun el estado que se transporta entre chunks) |
| Parametros totales | ~0,8 mil millones (heredados del modelo base BotPsy-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana nominal; restriccion practica de 64 tokens por pasada forward, con prefill por chunks de 32 tokens |
| Tipos de cuantizacion | Decoder q4f16 (4 bits), embeddings fp16 e int8 (escalas simetricas por fila de token) |
| Idiomas soportados | no disponible de forma oficial; las pruebas de verificacion incluyen prompts en ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (decoder_model_merged_q4f16.onnx, embed_tokens_fp16.onnx, embed_tokens_int8.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer de ~0,8B parametros. La model card menciona explicitamente que el estado que debe transportarse entre chunks incluye estado KV, convolucional y recurrente, lo que sugiere una arquitectura hibrida con capas de atencion y componentes de tipo convolucional/recurrente. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas ni numero de cabezas de atencion.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base BotPsy-0.8B. La conversion a ONNX fue realizada y verificada contra la referencia en PyTorch (coincidencia de argmax en ORT CPU y en onnxruntime-web WASM) el 2026-11-15. La innovacion tecnica destacable es la propia cuantizacion q4f16 del decoder combinada con embeddings fp16 e int8, disenada para reducir el peso descargable y permitir inferencia en navegador.

## Capacidades

- Generacion de texto autoregresiva, en modo greedy verificado.
- Inferencia en navegador mediante onnxruntime-web (WASM), sin servidor.
- Ejecucion con prefill por chunks de 32 tokens (verificado) transportando estado KV, convolucional y recurrente.
- Embeddings int8 como reemplazo directo de fp16 (misma interfaz: input_ids a inputs_embeds en fp16), con similitud coseno media de 0,999958 frente a fp16 en el vocabulario completo.
- Soporte de recuperacion parcial de filas de embedding via HTTP Range requests en el fichero fp16.
- Procesamiento exclusivamente de texto (sin vision).
- Tool calling, function calling, modo thinking, agentes multi-paso, audio y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en navegador: el modelo puede ejecutarse en el cliente via WASM, manteniendo las conversaciones en el dispositivo y evitando enviar datos a un servidor, lo que encaja en escenarios de privacidad.
- Aplicaciones web offline o con conectividad intermitente: al descargarse los ficheros ONNX una vez, la inferencia no requiere red, adecuado para PWAs o entornos con red limitada.
- Procesamiento de texto local en dispositivos de gama baja: con el decoder q4f16 y embeddings int8 (255 MB, aproximadamente la mitad del fichero fp16), el coste de almacenamiento y memoria es reducido frente a alternativas de mayor tamano.
- Clasificacion y etiquetado de texto en el cliente: tareas de generacion corta que caben en pasadas de hasta 64 tokens, como resumenes breves o extraccion de entidades, sin infraestructura backend.
- Demos y prototipos educativos: util para mostrar inferencia LLM en el navegador con un pipeline reproducible (chunked prefill de 32 tokens) y verificacion contra PyTorch.
- Filtrado o moderacion previa en el cliente: generar respuestas o clasificaciones rapidas antes de escalar a un modelo mayor en servidor, reduciendo coste y latencia de red.
- Entornos con restricciones de despliegue de servidores: cuando no se permite alojar modelos en infraestructura propia, la ejecucion en el navegador evita el aprovisionamiento de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de correccion: coincidencia de argmax contra la referencia PyTorch en ORT CPU y onnxruntime-web WASM, generacion greedy identica entre embeddings fp16 e int8 en prompts de prueba en ingles y japones, y similitud coseno media de 0,999958 de las embeddings int8 frente a fp16.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa, ya que el destino es inferencia en navegador (WASM) o CPU via ONNX Runtime; el repositorio completo ocupa 1,3 GB y el fichero de embeddings int8 pesa 255 MB.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en cliente, no para despliegue en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el foco es WASM/CPU, no CUDA.
- Opciones de despliegue: onnxruntime-web (WASM) y ONNX Runtime en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la restriccion conocida es de 64 tokens por pasada forward con prefill por chunks de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BotPsy-0.8B ONNX (este) | ~0,8B | 64 tokens por pasada, prefill por chunks de 32 | ONNX (q4f16, fp16, int8) | Apache 2.0 | Hugging Face, 63 descargas |
| BotPsy-0.8B (base, PyTorch) | ~0,8B | no disponible | PyTorch | no disponible en la informacion | Hugging Face (TetherAIResearch) |
| Qwen3.5-0.8B (arquitectura de referencia) | ~0,8B | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana practica muy reducida: cada pasada forward procesa como maximo 64 tokens, lo que obliga a implementar chunked prefill de 32 tokens y complica tareas de contexto largo.
- Solo texto: el encoder de vision del modelo base no esta incluido, por lo que no admite entradas multimodales.
- Idiomas no declarados oficialmente; las unicas pruebas documentadas son en ingles y japones.
- Modelo de ~0,8B parametros: capacidad de razonamiento y conocimiento limitada frente a modelos mayores; riesgo elevado de alucinacion en tareas abiertas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base BotPsy-0.8B y de Qwen3.5-0.8B antes de produccion.
- Publicacion con muy poca traccion (63 descargas, 0 likes) y sin pipeline declarado; conviene validar la calidad de la conversion en el caso de uso concreto.
- La interfaz de embeddings int8 devuelve fp16, por lo que el consumo de memoria posterior no se reduce, solo el tamano del fichero descargado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mose-Satoru/botpsy-0.8b-onnx
- Modelo base: https://huggingface.co/TetherAIResearch/BotPsy-0.8B
- onnxruntime-web: no disponible en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
