# ggufvault/granite-switch-4.1-8b-GGUF

## Resumen

Granite-switch-4.1-8b es un modelo de lenguaje conversacional desarrollado por IBM (familia Granite 4.1) y redistribuido en formato GGUF cuantizado por el usuario ggufvault. El modelo combina una arquitectura específica (`GraniteSwitchForCausalLM`, tipo `granite_switch`) con capacidades de decisión y enrutado de herramientas, lo que lo hace adecuado como "decision model" dentro de sistemas más amplios que necesitan elegir entre acciones, adaptadores o herramientas.

El repositorio analizado contiene las conversiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base tiene 8B parámetros nominales (9.77B en los metadatos GGUF, 9.96B en los metadatos del Hub) y una ventana de contexto de 131.072 tokens, lo que lo posiciona como una opción de tamaño medio con contexto muy largo para uso en local.

Su relevancia actual radica en que integra adaptadores LoRA/ALoRA especializados (guardian-core, answerability, citations, hallucination_detection, query_clarification, query_rewrite, decision) activables mediante tokens especiales en el chat template Jinja2, algo poco habitual en modelos de 8B cuantizados. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteSwitchForCausalLM (`granite_switch`) |
| Parametros totales | 9.77B (metadatos GGUF) / 9.963.933.696 (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Token EOS | `<|end_of_text|>` |
| Chat template | Jinja2 embebido (compatible `--jinja`) |
| Repo size | 40.0 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `GraniteSwitchForCausalLM`, una arquitectura de tipo causal LM específica de la familia Granite Switch, no un transformer estándar sin más. La model card del cuantizador no detalla la procedencia del entrenamiento del modelo base (número de tokens, composición del dataset o si hubo RLHF/DPO), por lo que estos datos no están disponibles en la información proporcionada.

Lo más destacable documentado es la integración de adaptadores activables por tokens y el chat template Jinja2 embebido que define un `adapter_map` con adaptadores ALoRA (guardian-core, answerability, query_clarification, query_rewrite, decision) y LoRA (citations, hallucination_detection). Esto sugiere que el modelo base fue entrenado o adaptado para tareas de decisión, detección de alucinaciones, citación y clarificación de consultas, no solo generación libre. La calibración del cuantizador usa un corpus híbrido `bartowski_v6` que mezcla chat multi-turno, tool calling, GSM8K y Python code instructions.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo decisión (`decision`) orientado a elegir acciones o adaptadores.
- Detección de alucinaciones mediante adaptador `hallucination_detection`.
- Generación con citas mediante adaptador `citations`.
- Clarificación de consultas y reescritura de queries.
- Guardian/seguridad de contenido mediante `guardian-core`.
- Soporte de tool/function calling con formato XML `<tools>` / `<tool_call>` documentado en el chat template.
- Soporte de agentes y razonamiento multi-paso a través de tool calling y contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- **Enrutador de decisiones en agentes**: usando el adaptador `decision`, el modelo puede recibir una consulta y seleccionar qué herramienta, cadena o adaptador activar, integrándose como capa de control en un pipeline de agentes con tool calling.
- **Atención al cliente automatizada**: aprovecha los 128K tokens de contexto para mantener conversaciones multi-turno con historial extenso y, con `query_clarification`, pedir aclaraciones antes de responder.
- **Generación de código asistida**: el soporte de tool calling y el formato XML permiten integrarlo en asistentes de IDE que necesitan llamar a funciones de ejecución, búsqueda o linters.
- **Verificación de respuestas en sistemas RAG**: los adaptadores `hallucination_detection` y `citations` permiten auditar si las respuestas del sistema están soportadas por las fuentes recuperadas y añadir citas.
- **Reescritura y normalización de consultas**: `query_rewrite` sirve para reescribir preguntas antes de enviarlas a un buscador vectorial o a otro LLM, útil en frontales de buscadores corporativos.
- **Moderación previa con `guardian-core`**: puede actuar como filtro de seguridad antes de que las peticiones lleguen al modelo principal, usando el token `<|guardian-core|>` para activar el comportamiento de salvaguarda.
- **Despliegue local en estaciones de trabajo**: los GGUF Q4_K_M y Q5_K_M permiten ejecutar en equipos con 8–16 GB de VRAM o incluso con CPU, útil para prototipado sin GPU de centro de datos.
- **Asistentes de documentación offline**: combinando el contexto largo y la detección de alucinaciones, puede resumir y responder sobre manuales extensos sin salir del entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador solo documenta el corpus de calibración (`bartowski_v6`: chat multi-turno, tool calling, GSM8K y Python code instructions), pero no incluye métricas comparativas.

## Requisitos de hardware

- **VRAM estimada para inferencia** (8B, aproximada según cuantización, no confirmada por el autor):
  - Q8_0: ~10–11 GB.
  - Q6_K: ~8–9 GB.
  - Q5_K_M: ~6–7 GB.
  - Q4_K_M: ~5–6 GB.
- **GPU recomendadas**: A100/H100 para producción con contexto de 128K completo (necesitan VRAM adicional por KV cache); RTX 4090 (24 GB) permite los cuatro niveles de cuantización sin problemas pero el contexto completo en 128K puede requerir atención optimizada.
- **Consumer GPU**: sí es viable en GPUs de 8 GB con Q4_K_M y Q5_K_M con contexto reducido; en 12–16 GB pueden cargarse Q6_K y Q8_0.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el template requiere `--jinja` en llama.cpp. El repositorio está marcado como `endpoints_compatible`, por lo que también puede servirse vía TGI o endpoints compatibles si se convierte a safetensors.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| granite-switch-4.1-8b (este repo) | 9.77B | 131.072 | Apache 2.0 | Sí (Q8_0–Q4_K_M) | Adaptadores LoRA/ALoRA y chat template con tool calling |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | Sí | Referencia generalista; sin adaptadores internos |
| Qwen 2.5 7B | 7B | 128K | Apache 2.0 (mayoría de variantes) | Sí | Fuerte en código y multilingüe; sin adaptadores de decisión |
| Granite 3.1 8B (IBM) | 8B | 128K | Apache 2.0 | Sí | Predecesor directo; sin la arquitectura Switch |

Comparativa basada en características públicas conocidas; los benchmarks del modelo analizado no están disponibles, por lo que no se puede afirmar superioridad empírica.

## Limitaciones y advertencias

- El modelo base es de tipo "decision model" con adaptadores LoRA/ALoRA internos; su comportamiento depende en gran medida de usar el chat template Jinja2 correcto (`--jinja`), por lo que integraciones que no lo respeten pueden degradar la calidad.
- Los adaptadores se invocan mediante tokens especiales (`<|guardian-core|>`, `<|decision|>`, etc.); no activarlos produce comportamiento de modelo general y pierde las capacidades especializadas.
- Los autores no han publicado datos de idiomas soportados; es previsible buen rendimiento en inglés y no confirmado en castellano.
- No hay benchmarks que respalden las capacidades declaradas; en producción conviene evaluar con datos propios.
- Riesgo de alucinación estándar en LLMs de 8B; la mitigación mediante adaptador `hallucination_detection` no está verificada empíricamente en la información disponible.
- La cuantización GGUF la ha realizado un tercero (ggufvault), no IBM; la fidelidad frente al modelo base en safetensors no está cuantificada.
- La ventana de 128K en local exige ajustar el `n_ctx` y la cuantización del KV cache; por defecto llama.cpp suele cargar valores reducidos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de entrenamiento en el repositorio de IBM.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Repositorio de cuantizaciones dinámicas i1: https://huggingface.co/ggufvault/granite-switch-4.1-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Asset de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
