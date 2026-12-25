# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" (sin rechazo) del Qwen3-8B de Alibaba. Lo publica el usuario ggufvault, que genera las cuantizaciones con llama.cpp usando iMatrix (perfil `sota_protect` sobre el corpus `bartowski_v6`) para producir ficheros IQ4_NL e IQ4_XS optimizados para ejecucion local. El modelo base suma 8.190.735.360 parametros (~8,19B) con arquitectura `Qwen3ForCausalLM` y una ventana de contexto maxima de 40.960 tokens.

El uso principal es despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con un template ChatML "thinking-ready" y soporte de tool calling por XML. Es relevante ahora porque permite ejecutar un Qwen3 de 8B con reduccion de rechazos en hardware de consumo, a 4 bits, conservando tensores criticos en Q8_0. La licencia es Apache 2.0. El repo ocupa 10,4 GB y acumula 1.746 descargas desde el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil i1 / iMatrix, con proteccion Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer causal denso de ~8,19B de parametros con `Qwen3ForCausalLM` y una ventana de hasta 40.960 tokens. Sobre ese base, huihui-ai aplica la tecnica "abliteration", que modifica pesos para reducir la tendencia del modelo a rechazar peticiones en los datos de entrenamiento. La variante v2 es una segunda iteracion de ese proceso; el autor no detalla la metodologia ni los datos usados para la abliteracion en la informacion disponible.

La capa de cuantizacion es responsabilidad de ggufvault. Se usan cuantizaciones no lineales IQ* con iMatrix, protegiendo los tensores de entrada/salida con Q8_0. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + codigo + CoT), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). No se detalla el esquema de entrenamiento original del Qwen3-8B (tokens, fases de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML (`<|im_start|>`, `<|im_end|>`).
- Razonamiento con modo "think" (template thinking-ready), con campos `reasoning_content` en el chat template; la model card menciona etiquetas think para delimitar el razonamiento.
- Soporte de tool calling / function calling mediante tool markers XML (`<tools>`, `<tool_call>`), con prompts estructurados.
- Soporte de multi-step tool calling (el template gestiona `<tool_response>` en varias iteraciones).
- Generacion de codigo y razonamiento matematico (el corpus de calibracion incluye GSM8K y codigo Python).
- Comportamiento "abliterated/uncensored": menor frecuencia de rechazos en contenido sensible.
- Ventana de contexto de 40.960 tokens para conversaciones y documentos largos.

## Casos de uso

- Asistente local en escritorio: ejecutado en Ollama o LM Studio, el modelo puede sostener conversaciones multi-turno con hasta 40K tokens de contexto sobre documentos del usuario sin salir del equipo.
- Generacion de codigo en pipelines de desarrollo: el tool calling XML permite integrarlo en agentes locales que invocan herramientas (ejecutar tests, leer ficheros) y aprovechar el corpus de calibracion orientado a codigo Python.
- Analisis de documentos largos: contratos o informes de hasta ~40K tokens caben en una unica ventana, lo que permite resumen y extraccion de datos sin troceado complejo.
- Prototipado de agentes multi-paso: el template soporta intercambios repetidos `<tool_call>`/`<tool_response>`, adecuado para orquestacion tipo ReAct dentro de aplicaciones offline.
- Investigacion sobre seguridad y sesgos: al ser una variante abliterated, sirve para estudios sobre reduccion de rechazos, alineacion y comportamiento ante solicitudes sensibles.
- Entorno air-gapped: al ser un GGUF que corre en llama.cpp sin red, encaja en despliegues de sector publico o industrial sin conexion.
- Chatbot de rol o escritura creativa en local: el comportamiento sin censura del abliterated lo hace apto para aplicaciones de storytelling que requieran tonos mas libres, con las advertencias pertinentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el proceso de calibracion (corpus, chunks) y los parametros de muestreo (`temperature=0.6`, `top_p=0.95`, `top_k=20`), sin tablas de MMLU, HumanEval, GSM8K ni comparaciones.

## Requisitos de hardware

- VRAM estimada: entre ~4,5 y ~6 GB para los ficheros IQ4 (repositorio total de 10,4 GB con multiples cuantizaciones). El IQ4_XS suele quedar cerca de 4,5-5 GB; el IQ4_NL ligeramente por encima.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, con holgura para el contexto de 40K segun la KV cache.
- Para contexto completo de 40.960 tokens se recomienda al menos 12-16 GB de VRAM si se usa KV cache en fp16; con cuantizacion de KV cache (q8_0) la huella baja.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (indicados en la model card). Posible via vLLM solo usando el modelo base en safetensors, no los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El perfil IQ4 con proteccion Q8_0 en tensores criticos mantiene calidad cercana a K-quants a costa de algo mas de computo de dequantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF | 8,19B | 40.960 | GGUF IQ4_NL / IQ4_XS (iMatrix) | Apache 2.0 | Hugging Face (repo actual) |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face (repo hermano) |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | fp16/bf16 (original) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3-8B | 8,19B | 40.960 | fp16/bf16, GGUF en terceros | Apache 2.0 | Hugging Face |

La diferencia clave frente al Qwen3-8B original es la abliteracion (menos rechazos) y la cuantizacion IQ iMatrix; frente al repo hermano K-quants, este usa cuantizaciones no lineales con proteccion Q8_0 en tensores criticos, que suelen preservar mejor la perplejidad a 4 bits. Rendimiento comparado: no disponible.

## Limitaciones y advertencias

- La abliteration reduce la alineacion de seguridad; el modelo puede producir contenido sensible, inapropiado o danino con mas facilidad que Qwen3-8B original. Es un riesgo serio en produccion orientada al publico.
- Riesgo de alucinacion tipico de un modelo de 8B; no se han publicado benchmarks que confirmen el impacto de la cuantizacion iMatrix vs fp16.
- La model card no detalla los idiomas soportados; aunque el base Qwen3 es multilingue, no hay confirmacion especifica en esta ficha.
- La cuantizacion IQ4 introduce perdida de precision; para tareas criticas se recomienda comparar con Q8_0 o con el modelo en bf16.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento abliterated recae en el desplegador.
- El uso de los ficheros GGUF requiere compatibilidad con llama.cpp reciente para soportar iMatrix e IQ4; versiones antiguas pueden no cargar bien.
- El template chat es ChatML con modo thinking; si el runtime no aplica `--jinja`, el comportamiento de tool calling y razonamiento puede degradarse.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Repo hermano (K-quants): https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca (logo): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
