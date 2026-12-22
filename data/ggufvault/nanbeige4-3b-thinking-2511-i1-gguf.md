# ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-i1-GGUF es una cuantización GGUF en formato IQ4_NL e IQ4_XS del modelo Nanbeige4-3B-Thinking-2511, un modelo de lenguaje de 3,93 mil millones de parámetros con arquitectura LlamaForCausalLM y una ventana de contexto de 65.536 tokens. El modelo original lo desarrolla Nanbeige (equipo asociado a BOSS直聘, según la plantilla de chat embebida) y esta versión cuantizada la publica el usuario ggufvault con cuantizaciones no lineales iMatrix protegidas con tensores Q8_0 para embeddings y salida.

La relevancia de esta ficha radica en que ofrece un modelo de razonamiento ("Thinking") de tamaño compacto (3,93B) cuantizado a 4 bits con perfil de calibración multi-dominio (chat, tool calling, código y chain-of-thought), lo que lo hace desplegable en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.933.637.120 (3,93B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con protección Q8_0 en embeddings y output); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repo hermano ggufvault/Nanbeige4-3B-Thinking-2511-GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors/transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), con soporte `--jinja` |
| Tokens de parada (EOS) | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 5,3 GB |
| Metodo de cuantizacion | IQ* no lineal compacto con perfil `sota_protect` (corpus de referencia `bartowski_v6`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only estándar con 3,93 mil millones de parámetros. El modelo base (Nanbeige/Nanbeige4-3B-Thinking-2511) deriva de Nanbeige/Nanbeige4-3B-Base, e incorpora un modo de razonamiento ("Thinking") orientado a cadenas de pensamiento, matemáticas y código. La ventana de contexto alcanza los 65.536 tokens.

Esta versión concreta es una cuantización realizada con llama.cpp sobre el modelo Thinking-2511. La calibración utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático chain-of-thought y fragmentos de código. La cuantización emplea cuantizadores no lineales IQ4_NL e IQ4_XS con protección de tensores Q8_0 en embeddings y capa de salida (`sota_protect`). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento ("Thinking") orientado a cadenas de pensamiento, matemáticas y código.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con plantilla Jinja2 embebida.
- Soporte de agentes y razonamiento multi-paso (la plantilla de chat incluye una variable `multi_step_tool` para gestionar historiales de llamadas a herramientas).
- Capacidades multilingües limitadas a inglés y chino.
- Plantilla de chat ChatML compatible con el ecosistema Qwen y con `--jinja` de llama.cpp.
- No se documentan capacidades de visión, audio ni decodificación especulativa en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés o chino: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64K tokens, desplegado con Ollama o llama.cpp en un equipo de sobremesa.
- Agente con tool calling en flujos automatizados: la plantilla ChatML con etiquetas `<tools>` y `<tool_call>` permite integrar el modelo en pipelines que invocan funciones externas (APIs, bases de datos) sin necesidad de infraestructura en la nube.
- Generación y asistencia de código en local: el perfil de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), lo que lo hace adecuado para autocompletado y explicación de código en editores con integración llama.cpp.
- Razonamiento matemático paso a paso: el modo Thinking y la calibración con `gsm8k` lo orientan a problemas aritméticos y de razonamiento de varios pasos, útil en herramientas educativas o de análisis.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del perímetro (sanidad, legal, banca interna).
- Prototipado rápido de agentes multi-paso: la gestión de `multi_step_tool` en la plantilla permite construir agentes que encadenan varias llamadas a herramientas antes de responder, con contexto largo para mantener el historial.
- Evaluación comparativa de cuantizaciones: al existir un repo hermano con K-quants estándar, este repo IQ permite medir el impacto de la cuantización no lineal iMatrix frente a Q4_K_M en tareas de código y matemáticas.

## Benchmarks y rendimiento

La model card de esta cuantización incluye únicamente figuras del modelo base (`nbg.png` y `nbg_performance.png`) copiadas de Nanbeige/Nanbeige4-3B-Thinking-2511, sin tablas numéricas de benchmarks en el texto disponible. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB para IQ4_XS/IQ4_NL con contexto moderado; el repo completo ocupa 5,3 GB, por lo que el archivo individual de pesos ronda los 2-2,5 GB según la variante.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores permiten contexto largo (hasta 64K) con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB o más (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB) para contexto corto o medio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base en transformers también es ejecutable.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511 (i1-GGUF, este repo) | 3,93B | 64K | Apache 2.0 | GGUF IQ4_NL/IQ4_XS | Cuantización iMatrix con protección Q8_0 |
| Nanbeige4-3B-Thinking-2511 (GGUF estándar, repo hermano) | 3,93B | 64K | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | K-quants estándar, mayor tamaño |
| Nanbeige4-3B-Thinking-2511 (base, transformers) | 3,93B | 64K | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos de 3-4B con modo Thinking | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- La plantilla de chat incluye un system prompt por defecto en chino ("你是南北阁..."), lo que puede sesgar respuestas si no se sobrescribe explícitamente.
- Riesgo de alucinación propio de modelos de 3,93B en tareas de razonamiento complejo; el modo Thinking puede producir cadenas de pensamiento largas y, en ocasiones, incorrectas.
- Las cuantizaciones IQ4_NL/IQ4_XS a 4 bits introducen pérdida de precisión frente al modelo base, especialmente en matemáticas y código; se recomienda validar en la tarea concreta.
- No se documentan sesgos específicos, pero al estar entrenado principalmente en inglés y chino puede reflejar sesgos de esos corpus.
- Licencia Apache 2.0: uso comercial permitido; no se identifican restricciones adicionales en la información disponible.
- La model card menciona etiquetas think en el formato de chat; verificar el comportamiento exacto del modo Thinking en la versión cuantizada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Modelo base de la línea: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
