# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF en formato i1 (iMatrix) de un modelo derivado de Qwen3.5 con 8.950 millones de parámetros (los metadatos de la ficha indican 9,41B), afinado por DavidAU con un perfil que el autor denomina Claude 4.6 HighIQ y sin censura. El modelo es una variante de texto con arquitectura `Qwen3_5ForConditionalGeneration`, pensada para generación creativa, escritura de ficción, desarrollo de tramas y continuación de escenas.

La relevancia práctica actual reside en el empaquetado: el repositorio ofrece quants de 4 bits orientados por importancia (IQ4_NL e IQ4_XS) que reducen el peso a aproximadamente 5-6 GB, lo que permite ejecutar un modelo de casi 9B en GPU de consumo mediante llama.cpp, Ollama, LM Studio o Jan. El repositorio tiene 2.881 descargas y está publicado en Apache 2.0, con idiomas declarados inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con causal LM (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card indica 9,41B |
| Parametros activos | no disponible (no es un MoE según la arquitectura declarada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con matriz de importancia); los quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors, transformers |
| Modelo base | DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED |
| Linaje aguas arriba | trohrbaugh/Qwen3.5-9B-heretic-v2 |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Tamaño del repositorio | 12,8 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura declarada `Qwen3_5ForConditionalGeneration`, un transformer de decodificación causal de aproximadamente 9B parámetros. El repositorio es una cuantización del modelo de DavidAU, que a su vez procede del modelo heretic-v2 de trohrbaugh, una rama modificada para eliminar mecanismos de rechazo heredados. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO. La plantilla está configurada como *thinking-ready* y acepta mensajes con etiquetas think.

La cuantización se ha realizado con llama.cpp mediante iMatrix (matriz de importancia), usando un corpus de calibración denominado `bartowski_v6` — GGUFVault v6 Hybrid — que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración indicados son `--chunks 40`, `--chunk 512` (unos 20.480 tokens). Se aplica protección en tensores de salida y embedding con Q8_0, y el perfil de cuantización se denomina *tensor-protected abliterated_uncensored*.

## Capacidades

- Generación de texto en inglés y chino.
- Escritura creativa y de ficción: generación de tramas y subtramas, continuación de escenas y narración.
- Razonamiento tipo *thinking* mediante etiquetas think, según la plantilla de chat.
- Soporte de *tool calling / function calling* con la sintaxis `<tool_call>` integrada en la plantilla.
- Conversación multi-turno con formato ChatML.
- Posible capacidad multimodal: la plantilla Jinja incluye bloques de visión y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque la información disponible no confirma que este modelo tenga módulos de visión funcionales.
- Capacidades de código y matemáticas que solo pueden deducirse del corpus de calibración (gsm8k y python_code_instructions), no declaradas oficialmente en la ficha.

## Casos de uso

- Escritura de ficción asistida: útil para desarrollar tramas y subtramas a partir de una premisa, gracias al ajuste creativo declarado y a la capacidad de continuar escenas coherentes con el estilo.
- Continuación de escenas narrativas: encaja en flujos de escritura interactiva en los que el autor introduce un fragmento y espera una propuesta de continuación sin filtros estilísticos.
- Generación de guiones y diálogos en un pipeline creativo: la plantilla ChatML permite mantener personajes y convenciones en el prompt de sistema.
- Prototipado local de asistentes conversacionales bilingües inglés-chino en equipos de desarrollo, usando Ollama o llama.cpp y cuantizaciones de 4 bits que caben en GPU de 8-12 GB.
- Integración como backend en LM Studio o Open WebUI para escritura y redacción técnica: requiere comprobar manualmente la calidad real de las salidas por la naturaleza no verificada de los benchmarks del autor.
- Compatibilidad con flujos que emplean *tool calling*: la plantilla expone las herramientas mediante `<tools>` y respuestas en `<tool_call>`, apta para pequeñas orquestaciones si se valida el comportamiento del modelo en área.
- No se recomienda asignarle usos que dependan de ventana de contexto larga mientras no se publique el dato oficial de longitud de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona el corpus de calibración con gsm8k y código Python, pero no ofrece métricas de evaluación.

## Requisitos de hardware

- VRAM orientativa: para un modelo de ~9B cuantizado en IQ4_NL o IQ4_XS, la estimación es de entre 5 y 6 GB solo de pesos, con KV caché adicional según la longitud de contexto utilizada.
- GPU recomendadas: RTX 4090 (24 GB) para alta velocidad; RTX 4080/4070 Ti (12-16 GB) con margen; RTX 3060 12 GB o RTX 4060 Ti 16 GB para uso doméstico. En GPU de centro de datos, A100/H100 operan sin restricciones de VRAM, pero para este tamaño no son necesariamente la opción más eficiente.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB si se ejecuta con contexto moderado y una sola cuantización a la vez; 8 GB es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cargas en formato transformers desde el modelo base; también vLLM si se dispone de safetensors del modelo base, aunque no está explicitado en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF | 8,95B (metadatos del Hub); la ficha indica 9,41B | no disponible | Apache 2.0 | GGUF IQ4_NL/IQ4_XS en HF | Este modelo |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF | no disponible | no disponible | Apache 2.0 | GGUF estáticos Q8_0/Q6_K/Q5_K_M/Q4_K_M | Mismo modelo base, cuantizaciones estáticas |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | ~9B | no disponible | Apache 2.0 | Safetensors en HF | Modelo base sin cuantizar |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B | no disponible | no disponible | HF | Linaje aguas arriba |
| Qwen3.5-9B (modelo oficial) | ~9B | no disponible | Apache 2.0 | Hugging Face | Referencia de familia; la información disponible no confirma detalles del oficial |

## Limitaciones y advertencias

- Modelo *uncensored* y *heretic*: el ajuste está pensado para eliminar mecanismos de rechazo; puede emitir contenido sensible, ofensivo o no seguro en producción, por lo que requiere filtros propios o un sistemas de moderación externo.
- Riesgo de alucinación: no se han publicado benchmarks; las fracciones de fiabilidad del razonamiento y de los datos no están cuantificadas.
- Ventana de contexto no documentada; no se recomienda asumir capacidades de contexto largo.
- Idiomas limitados a inglés y chino; el castellano no está declarado.
- La cuantización a 4 bits introduciría degradaciones adicionales en tareas complejas de código o razonamiento.
- Licencia Apache 2.0 en el repositorio; conviene verificar también la licencia del modelo base y del linaje aguas arriba antes de uso comercial.
- Nombre del modelo referencia "Claude 4.6" y "HighIQ": son descriptores del autor sin respaldo experimental publicado en la información proporcionada.
- El autor de la cuantización es tercero (ggufvault); la reproducibilidad depende de los parámetros de calibración publicados y no de un proceso auditado.
- La plantilla contiene referencias a visión y vídeo, pero no hay evidencia de que las capacidades multimodales estén activas; debe probarse antes de usarla con imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje aguas arriba: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Quants estáticos: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
