# ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF

## Resumen

`ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF` es una versión cuantizada en formato GGUF del modelo `p-e-w/gpt-oss-20b-heretic-ara-v3`, un derivado "abliterated" (decensored) del `openai/gpt-oss-20b`. Lo publica el usuario `ggufvault`, que actúa únicamente como cuantizador: convierte los pesos originales a cuantizaciones estáticas K-Quant mediante `llama.cpp` para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia GPT-OSS de OpenAI, con arquitectura `GptOssForCausalLM` (identificador `gpt_oss`), ventana de contexto de 131.072 tokens y una plantilla de chat embebida en formato Harmony (OpenAI / GPT-OSS). El proceso "heretic/abliterated" modifica el comportamiento de rechazo del modelo original: según las cifras copiadas de la model card, pasa de 98/100 rechazos en `openai/gpt-oss-20b` a 3/100 en esta variante, con una divergencia KL de 0,0554 respecto al original.

Es relevante para desarrolladores que necesitan un modelo conversacional de contexto largo, sin filtros de rechazo, ejecutable en hardware local con cuantización de 4 bits, y con soporte de tool calling y modo de razonamiento mediante la plantilla Harmony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`gpt_oss`), transformer causal |
| Parametros totales | 20.914.757.184 (~20,9B) según metadatos del Hub; la model card del cuantizador indica 1,80B (dato inconsistente) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas vía llama.cpp); el modelo base usa pesos de 8 bits en formato MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 16,0 GB); plantilla de chat Harmony embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GptOssForCausalLM` de la familia GPT-OSS de OpenAI, un transformer causal con ventana de contexto de 131.072 tokens. La model card del cuantizador menciona pesos de 8 bits en formato MXFP4 en el modelo base, lo que sugiere que el checkpoint original se distribuye con cuantización nativa de bajo bit. La plantilla de chat embebida es la plantilla Harmony de OpenAI/GPT-OSS (16.714 caracteres), que define roles `system`, `user` y `assistant`, canales como `final` y parámetros adicionales como `reasoning_effort` y `builtin_tools` (browser, python).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante "heretic" es un proceso de abliteration aplicado sobre `openai/gpt-oss-20b` que reduce drásticamente los rechazos (de 98/100 a 3/100) con una divergencia KL de 0,0554 respecto al modelo original. No se detalla la metodología exacta de abliteration ni los datos usados para calibrarla.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` de la plantilla Harmony (valor por defecto "medium").
- Soporte de tool calling / function calling mediante la plantilla Harmony, que renderiza definiciones de herramientas en TypeScript y acepta herramientas integradas (`browser`, `python`).
- Capacidad de agentes y razonamiento multi-paso, con canales separados para razonamiento y respuesta final.
- Comportamiento "decensored": rechaza muy pocas peticiones (3/100 según la model card del autor), lo que permite usos creativos y de rol sin filtros.
- Compatibilidad con endpoints de la API de OpenAI (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener conversaciones multi-turno con contexto de 128K tokens, útil para escritura creativa, roleplay o generación de contenido que modelos alineados rechazarían.
- Agente con tool calling en pipelines propios: la plantilla Harmony permite definir funciones en TypeScript y que el modelo invoque herramientas (por ejemplo, búsqueda web o ejecución de código Python) en flujos de automatización.
- Análisis de documentos largos: con 131.072 tokens de contexto, puede procesar contratos, informes o bases de código extensas en una sola pasada sin técnicas de chunking.
- Despliegue en estación de trabajo con Ollama o LM Studio: al estar en GGUF Q4_K_M, se puede ejecutar en un equipo con GPU de consumo para prototipado y pruebas internas.
- Generación de código y scripting asistido: el soporte de razonamiento y tool calling lo hace adecuado para asistentes de programación locales en entornos sin acceso a APIs en la nube.
- Investigación sobre alineación y abliteration: sirve como caso de estudio para comparar el comportamiento de rechazo frente al modelo original `openai/gpt-oss-20b` (98/100 vs 3/100 rechazos).
- Chatbot de atención interna sin restricciones de contenido: para entornos corporativos donde se necesita un asistente que no bloquee consultas legítimas por falsos positivos de seguridad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor del modelo base (pre-cuantización):

| Metrica | Este modelo | Modelo original (openai/gpt-oss-20b) |
|---|---|---|
| Divergencia KL | 0,0554 | 0 (por definición) |
| Rechazos | 3/100 | 98/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB para Q4_K_M (tamaño típico de un modelo de ~20B en 4 bits), 15-17 GB para Q5_K_M, 17-19 GB para Q6_K y 21-23 GB para Q8_0. El repo completo ocupa 16,0 GB.
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB o RTX 4090 24GB para cuantizaciones altas (Q6_K, Q8_0); RTX 3090/4080 16GB o RTX 4070 Ti 12GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en Q4_K_M en tarjetas de 12-16 GB; en Q8_0 requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (tag `vllm` presente). El repo incluye plantilla de chat embebida para uso directo en estos runtimes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF | ~20,9B (metadatos Hub) | 131.072 | 3/100 | apache-2.0 | GGUF |
| openai/gpt-oss-20b | ~20B (familia GPT-OSS) | 131.072 | 98/100 | apache-2.0 | safetensors (MXFP4) |
| p-e-w/gpt-oss-20b-heretic-ara-v3 | no disponible | 131.072 | 3/100 | apache-2.0 | safetensors |

La comparativa se limita a las variantes de la misma familia GPT-OSS-20B, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration reduce los rechazos de forma drástica (3/100), lo que implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin las salvaguardas del modelo original; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- La divergencia KL de 0,0554 respecto al original indica una degradación medible de la distribución de salida; puede afectar a la calidad en tareas de razonamiento o conocimiento factual.
- Inconsistencia en el número de parámetros: los metadatos del Hub indican ~20,9B mientras que la model card del cuantizador indica 1,80B; conviene verificar el tamaño real antes de planificar el despliegue.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta variante.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento en castellano sin pruebas previas.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento decensored puede incumplir políticas de contenido de plataformas o normativas sectoriales; revisar antes de producción.
- El modelo es una cuantización de terceros (`ggufvault`), no del autor original; la calidad de la cuantización no está verificada por OpenAI ni por el autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF
- Modelo base (autor de la variante heretic): https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v3
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
