# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es una coleccion de archivos GGUF cuantizados del modelo lukey03/Qwen3.5-9B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Qwen3.5-9B de Alibaba. La cuantizacion la realiza ggufvault mediante llama.cpp con el metodo iMatrix (variantes IQ4_NL e IQ4_XS), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.953.803.264 parametros (8,95B) y una ventana de contexto maxima de 262.144 tokens, con arquitectura Qwen3_5ForCausalLM (qwen3_5_text) y plantilla de chat ChatML con soporte de modo thinking. La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 9B con contexto de 256K en hardware de consumo, algo impracticable con pesos en precision completa.

La cuantizacion emplea un corpus de calibracion hibrido (bartowski_v6) que combina chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo, con proteccion de tensores de salida y embedding en Q8_0. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal de tipo texto (qwen3_5_text) con 8,95B de parametros. La model card indica que la plantilla de chat es ChatML con soporte de modo thinking y que el contexto maximo alcanza los 262.144 tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de esta ficha es la cuantizacion: ggufvault aplica cuantizacion no lineal IQ* con proteccion de tensores de salida y embedding en Q8_0, bajo un perfil "sota_protect" con corpus de calibracion bartowski_v6 (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), con parametros de calibracion de 40 chunks de 512 tokens (~20.480 tokens). El modelo base es una variante "abliterated" de lukey03, que elimina los mecanismos de rechazo del Qwen3.5-9B original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (razonamiento extendido) segun la plantilla de chat "Thinking-Ready".
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Razonamiento matematico con cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus incluye python_code_instructions_18k_alpaca).
- Contexto largo de hasta 262.144 tokens.
- Capacidad de vision y video en la plantilla Jinja (tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el modelo es de texto y no se confirma soporte multimodal efectivo.
- Comportamiento "uncensored" por la tecnica abliterated, con menor tasa de rechazos.

## Casos de uso

- Asistente local de codigo: con 262K tokens de contexto y soporte de tool calling, puede integrarse en editores y pipelines de CI/CD para revision de codigo y generacion de parches sin salir del entorno local.
- Atencion al cliente automatizada: la ventana de 256K permite mantener conversaciones multi-turno con historial extenso y documentos de referencia largos en una sola sesion.
- Razonamiento matematico y analisis de datos: el corpus de calibracion incluye GSM8K, lo que favorece la resolucion de problemas paso a paso con cadena de pensamiento.
- Agentes locales con function calling: el formato `<tool_call>` permite orquestar herramientas externas en flujos multi-paso ejecutados en Ollama o llama.cpp.
- Generacion de contenido sin filtros editoriales: la variante abliterated reduce rechazos en tareas creativas o de investigacion donde los modelos alineados son restrictivos.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso a unos pocos GB, permitiendo inferencia en CPU con llama.cpp.
- Prototipado rapido con LM Studio o Jan: los GGUF i1 son directamente importables en estas interfaces, sin necesidad de configuracion de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_NL o IQ4_XS, el peso de los 8,95B parametros ronda los 5-6 GB, mas overhead de contexto KV; con contexto completo de 262K el consumo de KV crece de forma significativa y puede requerir decenas de GB.
- GPU recomendadas: para cuantizacion 4-bit y contexto moderado, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para contexto muy largo o mayor precision, A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y tarjetas de 12 GB con contexto reducido; en 8 GB solo con cuantizaciones agresivas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-abliterated-i1-GGUF (este) | 8,95B | 262.144 | apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B | 9B (aprox.) | 262.144 | apache-2.0 | safetensors en HF |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 | apache-2.0 | safetensors en HF |
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95B | 262.144 | apache-2.0 | GGUF K-quants en HF |

Los tres modelos comparten arquitectura y contexto; la diferencia esta en el formato (GGUF cuantizado frente a safetensors) y en el metodo de cuantizacion (iMatrix IQ* frente a K-quants estaticos). No hay datos de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, por lo que puede generar contenido inapropiado o danino sin filtros; no es adecuada para productos orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 9B; la cuantizacion a 4 bits puede incrementar la degradacion en tareas de precision.
- Idioma soportado declarado: solo ingles; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion abliterated puede tener implicaciones legales o eticas segun la jurisdiccion y el caso de uso.
- El contexto de 262K es teorico; en la practica, la calidad decae con contextos muy largos y el consumo de memoria KV crece de forma notable.
- La cuantizacion IQ4_NL e IQ4_XS es agresiva; para tareas sensibles a precision se recomienda Q8_0 o Q6_K del repositorio separado.
- La plantilla Jinja incluye tokens de vision y video, pero el modelo es de texto; no debe asumirse soporte multimodal efectivo.
- No se dispone de datos de benchmarks que validen el rendimiento tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
