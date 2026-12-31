# ggufvault/Qwen3-8B-GGUF

## Resumen

Qwen3-8B-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo Qwen3-8B, publicada por el usuario ggufvault. El modelo base es Qwen/Qwen3-8B, desarrollado por el equipo Qwen (Alibaba), un modelo de lenguaje causal de 8.190.735.360 parámetros con una ventana de contexto máxima de 40.960 tokens. La versión cuantizada está pensada para despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estáticas de tipo K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp. La relevancia de esta ficha radica en que permite ejecutar un modelo de 8.190 millones de parámetros en hardware de consumo, manteniendo la plantilla de chat ChatML original de Qwen con soporte para razonamiento y llamadas a herramientas.

La licencia Apache 2.0 del modelo base facilita el uso comercial y la integración en productos propietarios, siempre que se respeten las condiciones de atribución. El repositorio tiene un tamaño de 18,8 GB, que incluye todas las variantes de cuantización disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado ggufvault/Qwen3-8B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, el modelo causal estándar de la familia Qwen3, con 8.190.735.360 parámetros y una ventana de contexto de 40.960 tokens. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron fases de RLHF o DPO. La cuantización se realizó con llama.cpp mediante el método Static K-Quant, con variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El proceso de calibración empleó el corpus denominado bartowski_v6, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT). La composición declarada incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada combina chat multi-turno, llamadas a funciones, razonamiento matemático de cadena de pensamiento y fragmentos de código. La plantilla de chat ChatML (Qwen / Thinking-Ready) se copió del modelo base Qwen/Qwen3-8B y está embebida en la clave tokenizer.chat_template del GGUF, lista para su uso con --jinja. Los valores de muestreo por defecto en generation_config.json son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento de cadena de pensamiento (modo thinking) compatible con las etiquetas think en la plantilla de chat.
- Llamada a herramientas y funciones mediante el formato `<tool_call>` con nombre y argumentos en JSON, incluyendo soporte multi-paso según la plantilla Jinja2 documentada.
- Generación de código y matemáticas, respaldada por la calibración con gsm8k y python_code_instructions_18k_alpaca.
- Capacidades multilingües: no disponible (el repositorio no declara idiomas concretos).
- Integración con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints de la infraestructura de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite conservar el historial completo de una sesión y documentación de referencia sin truncar.
- Generación de código en local: con cuantización Q4_K_M o Q5_K_M puede ejecutarse en una GPU de consumo para autocompletado y revisión de código, y su plantilla soporta tool calling para integrarse en asistentes de IDE.
- Asistente de razonamiento matemático: la calibración con gsm8k y el modo thinking lo hacen adecuado para resolver problemas de varios pasos en entornos sin conexión.
- Despliegue de agentes con herramientas: la plantilla Jinja2 gestiona llamadas sucesivas a funciones con `<tool_call>` y respuestas `<tool_response>`, lo que habilita agentes multi-paso en aplicaciones locales.
- Prototipado de investigación sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar inferencia en portátiles con GPU de 8-12 GB o incluso en CPU con llama.cpp.
- Aplicaciones de escritorio ofimáticas: integrado vía Ollama o LM Studio, puede resumir documentos, redactar correos y reescribir textos manteniendo el contexto de la conversación.
- Evaluación y benchmarking de cuantizaciones: el repo incluye la etiqueta eval-results y permite comparar calidad entre Q6_K, Q5_K_M y Q4_K_M frente al modelo base en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q6_K aproximadamente 6,5-7 GB; Q5_K_M aproximadamente 5,5-6 GB; Q4_K_M aproximadamente 4,5-5 GB. Las cifras son estimaciones basadas en el tamaño de los pesos cuantizados y no aparecen publicadas en el repositorio.
- GPU recomendadas: A100, H100 o RTX 4090 para mayor throughput; RTX 3090 o 4080 para uso cómodo con Q5_K_M o Q6_K.
- GPU de consumo: cabe en tarjetas de 8 GB con Q4_K_M y Q5_K_M; en tarjetas de 12 GB pueden usarse Q6_K y Q8_0 con margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, todos mencionados en la model card. La compatibilidad con vLLM o TGI no está confirmada en la documentación del repositorio.
- Latencia y throughput: no disponibles (no se publican mediciones en el repositorio).
- Nota de memoria: el tamaño total del repositorio es de 18,8 GB porque contiene varias variantes de cuantización; al desplegar solo se descarga la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-8B-GGUF | 8,19B | 40.960 | GGUF (Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Safetensors | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3-8B-i1-GGUF | 8,19B | 40.960 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información proporcionada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión frente al modelo base en safetensors; Q4_K_M es la variante más agresiva del repositorio y puede degradar tareas de razonamiento complejo.
- Riesgo de alucinación inherente a los modelos de 8.190 millones de parámetros, agravado por la cuantización en tareas de código y matemáticas.
- Los idiomas soportados no están documentados en el repositorio, por lo que no se puede garantizar calidad multilingüe fuera del inglés y el chino habituales en la familia Qwen.
- El repositorio no declara detalles de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de atribución del modelo base Qwen/Qwen3-8B.
- Para producción se recomienda validar la variante Q6_K frente al modelo base en las tareas críticas antes de adoptar Q4_K_M.
- Llamadas a herramientas y agentes multi-paso dependen de que el runtime respete correctamente la plantilla Jinja2 embebida (--jinja en llama.cpp); un parseo incorrecto de `<tool_call>` y `<tool_response>` puede romper el flujo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-8B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibración: https://huggingface.co/openai/gsm8k
- Dataset de calibración: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
