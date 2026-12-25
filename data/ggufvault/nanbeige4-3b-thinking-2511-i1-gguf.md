# ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Nanbeige4-3B-Thinking-2511, publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo base lo desarrolla Nanbeige (equipo vinculado a BOSS直聘, según la plantilla de chat del propio modelo) y está orientado a generación de texto conversacional con capacidades de razonamiento ("thinking") en inglés y chino.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas con el método iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar localmente un modelo de 3,93B parámetros con una ventana de contexto de 64K tokens en hardware de consumo. El repo ocupa 7,6 GB e incluye plantilla ChatML compatible con tool calling y etiquetas think.

La licencia Apache 2.0 del modelo base facilita el uso comercial y la redistribución, lo que la convierte en una opción interesante para quienes necesitan un modelo pequeño con contexto largo y soporte de razonamiento local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal estándar) |
| Parametros totales | 3.933.637.120 (~3,93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura LlamaForCausalLM, un transformer causal estándar (no MoE ni SSM), con 3.933.637.120 parámetros totales y una ventana máxima de contexto de 65.536 tokens. La plantilla de chat es ChatML de estilo Qwen, preparada para modo thinking, con tokens de parada `<|im_end|>` y `<|im_start|>`.

Las cuantizaciones IQ* de este repositorio se han generado con llama.cpp usando el método iMatrix y el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca cubrir chat multi-turno, tool calling, razonamiento matemático (chain-of-thought) y código. Los tensores de salida y embeddings se mantienen en Q8_0 para limitar la degradación. No se dispone de información sobre el entrenamiento del modelo base original (número de tokens, dataset, técnica de alineación).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking (etiquetas think) orientado a problemas que requieren cadena de pensamiento.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>` en la plantilla ChatML.
- Razonamiento multi-paso en escenarios de agente, con seguimiento de llamadas encadenadas (la plantilla soporta historial de respuestas de herramientas).
- Capacidad de código y matemáticas reforzada por el corpus de calibración (aunque sin benchmarks publicados que lo confirmen).
- Compatibilidad con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Sin soporte de visión ni audio según la información disponible.

## Casos de uso

- Asistente local en escritorio: el modelo se puede cargar en LM Studio o Ollama con cuantización IQ4_NL y 64K de contexto para conversaciones largas sin salir del equipo de un desarrollador.
- Agente con herramientas en entornos offline: la plantilla ChatML incluye `<tools>` y `<tool_call>`, permitiendo orquestar llamadas a funciones dentro de pipelines internos sin conexión a APIs externas.
- Razonamiento de problemas matemáticos en local: el modelo está entrenado en modo thinking y calibró con gsm8k, lo que lo hace útil como tutor o evaluador offline de ejercicios.
- Prototipado de agentes multi-paso: su capacidad de mantener contexto de 64K permite encadenar varias llamadas a herramientas en una sesión conversacional sin truncar.
- Chatbot bilingüe inglés-chino: el soporte de ambos idiomas y la licencia Apache 2.0 permiten desplegar el modelo como asistente de atención en regiones con esos idiomas.
- Integración en Open WebUI o Jan como backend principal para un equipo de desarrollo: el formato GGUF y los perfiles IQ3/IQ4 reducen el consumo de VRAM en máquinas modestas.
- Evaluación de cuantizaciones para servidores: al ofrecer IQ4_NL, IQ4_XS e IQ3_M se puede comparar calidad frente a tamaño en entornos de producción antes de fijar un perfil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible beyond la lista de calibración del corpus. El repo incluye el tag `eval-results`, pero no se detallan puntuaciones concretas (MMLU, HumanEval, GSM8K, etc.) en la tarjeta del modelo.

## Requisitos de hardware

- VRAM estimada: ~2,2 GB para IQ4_NL (3,93B × ~4,5 bits), ~2,0 GB para IQ4_XS, ~1,6 GB para IQ3_M, aproximadamente.
- GPU recomendadas: RTX 3060 6GB, RTX 4060 8GB, RTX 4070/4090; también funciona en GPUs de datacenter (A100, H100) si se busca concurrencia alta.
- Cabe cómodamente en GPUs de consumo con 6 GB o más; también en Apple Silicon con 8 GB unificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos con soporte GGUF); vLLM no se menciona en la información disponible.
- Latencia y throughput: no disponibles; el repo no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511-i1-GGUF | 3,93B | 64K | apache-2.0 | GGUF (este repo) |
| Nanbeige4-3B-Thinking-2511-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 3,93B | 64K | apache-2.0 | GGUF alternativo del mismo autor |
| Nanbeige/Nanbeige4-3B-Thinking-2511 | 3,93B | 64K | apache-2.0 | HF transformers (BF16) |
| Nanbeige/Nanbeige4-3B-Base | ~3,9B | no disponible | apache-2.0 | HF transformers |

No se han identificado comparativas contra modelos de terceros en la información proporcionada; las alternativas directas son las distintas variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al depender de datos de calibración centrados en inglés y código, es esperable un sesgo hacia ese dominio.
- Riesgo de alucinación: es un modelo de 3,9B; sin benchmarks publicados que lo validen, debe tratarse como un asistente de uso general y no como fuente autoritativa de hechos.
- Limitaciones de idioma: la tarjeta declara sólo inglés y chino; otros idiomas (incluido el español) pueden degradarse.
- Licencia Apache 2.0: permite uso comercial, pero la plantilla de chat incluye un prompt de sistema en chino para tool calling que conviene revisar si se usa en producción.
- En cuantizaciones IQ3_M puede haber pérdidas relevantes en tareas de razonamiento; se recomienda evaluar frente a IQ4_XS/IQ4_NL en el caso de uso concreto antes de fijar un perfil.
- El modelo está en modo "thinking": genera etiquetas think en la respuesta, por lo que los clientes deben filtrarlas o permitir su visibilidad según corresponda.
- El perfil de calibración se orienta a chat, tool calling y código, lo que puede afectar ligeramente a tareas fuera de ese dominio.

## Enlaces

- Repo Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Lineaje upstream: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Cuantizaciones estándar alternativas: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
