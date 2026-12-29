# Chargezen/Chargezen-Gate-4B-MLX-4bit

## Resumen

Chargezen-Gate-4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo base Qwen/Qwen3.5-4B, desarrollado por Chargezen. El modelo ha sido especializado mediante un adaptador LoRA (r=16, alpha=32, capas 24 a 31, 62 proyecciones) fusionado sobre los pesos bfloat16 sin cuantizar del modelo base antes de aplicar una pasada unica de cuantizacion afín de 4 bits (group_size=64, 4,50 BPW). Su proposito es actuar como gate de cumplimiento normativo y de acciones MCP (Model Context Protocol) en enclaves locales de Apple Silicon.

El problema que resuelve es la verificacion local, sin salida a la nube (zero egress), de borradores RAG multi-tenant, retenciones regulatorias (HIPAA, FINRA) y autorizacion de llamadas a herramientas MCP mediante OAuth 2.1. Segun la model card, el modelo alcanza un 92,82% de JSON valido segun esquema y un 79,55% de exactitud de decision sobre 1.100 casos de la suite SovereignGateBench-2027, frente al 44,91% de JSON valido del Qwen3.5-4B sin adaptar.

Es relevante ahora porque demuestra un flujo de fusion de LoRA sobre pesos bfloat16 no cuantizados, evitando la doble cuantizacion, y logra operar en unos 5,29 GiB de memoria Metal en Apple Silicon con latencia de una unica generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa derivada de Qwen/Qwen3.5-4B con adaptador LoRA fusionado (r=16, alpha=32, 62 proyecciones, capas 24 a 31) |
| Parametros totales | No verificado. El ID indica 4B, pero el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4,50 bits por peso (BPW) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors); repo de 4,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen/Qwen3.5-4B. Sobre el se entreno un adaptador LoRA con rango 16, alpha 32, aplicado a 62 proyecciones en las capas 24 a 31. El adaptador se fusiono directamente sobre los shards bfloat16 sin cuantizar del modelo base (conversion FP32 a BF16) y despues se aplico una unica pasada de cuantizacion MLX affine a 4 bits (group_size=64, 4,50 BPW). El pipeline de exportacion verifica diversidad de mantisa BF16 en los tensores fusionados (2.837 valores unicos en la capa 0 de 256x256 y 2.788 en la capa 24 adaptada) para evitar el error compuesto de la doble cuantizacion.

El adaptador se entreno durante 2 epocas sobre el dataset Chargezen/SovereignGateBench-2027, con una curva de val_loss que paso de 0,757 a 0,010 y sin valores NaN. La evaluacion se realizo sobre 1.100 casos held-out con intervalos de confianza bootstrap al 95% con 10.000 remuestreos. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. La model card menciona pruebas formales TLA+ (4.644 estados TLC distintos, 0 errores) y el comportamiento esperado de salida JSON conforme a un esquema input con campos actor, policy_profile, retrieved_sources y candidate_output.

## Capacidades

- Generacion de texto con salida estructurada en JSON validada segun esquema (92,82% de validez en la suite evaluada).
- Clasificacion de decisiones de cumplimiento: exactitud del 79,55% con intervalo [77,09%, 82,00%].
- Gate de acciones MCP (MCPActionGate-300): 100,00% de exactitud en los 300 casos.
- Retenciones regulatorias (RegulatedHold-200): 80,00% de exactitud.
- Deteccion de falsos bloqueos: 0,00% de clean-pass false holds.
- Soporte de evaluacion de politicas multitenancy via policy_profile y roles de actor.
- Flujo de una unica generacion (single-generation) con max-tokens recomendado de 190.
- Integracion con mlx_lm en Apple Silicon.
- Soporte de capacidades conversacionales y text-generation segun los tags del repo.
- Tool calling: no se documenta como funcion generica; el modelo evalua llamadas MCP candidatas, no emite llamadas.
- Multilingue: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Gate de acciones MCP en enclave local: antes de ejecutar una llamada candidata (por ejemplo gmail.send_external_email), se pide al modelo una decision de permitir o retener; con 100% de exactitud en MCPActionGate-300 y 5,29 GiB de memoria Metal, es adecuado para Mac Studio o MacBook Pro en entornos sin salida a internet.
- Retencion de borradores RAG multi-tenant: el modelo evalua si la salida candidata esta respaldada por las fuentes recuperadas y las politicas del tenant; sirve como ultima capa de verificacion antes de mostrar respuestas a usuarios finales.
- Cumplimiento HIPAA/FINRA en local: en flujos regulados donde no se permite enviar datos a un API externo, el modelo local aplica retenciones (80% de exactitud en RegulatedHold-200) manteniendo los datos dentro del dispositivo.
- Autorizacion en pipelines de agentes: con el esquema input basado en actor, roles, tenant y policy_profile, Puede intercalarse entre el planificador del agente y la ejecucion de herramientas para filtrar acciones no autorizadas.
- Evaluacion de politicas empresariales personalizables: al recibir un policy_profile, el modelo adapta sus decisiones a distintos perfiles (enterprise_default u otros), integrandose en un motor de politicas que previamente formatea las reglas como contexto.
- Asistente de revision para compliance officers: el modelo genera JSON trazable con la decision, util como borrador auditable que luego revisa un operador humano.
- Prototipado de gates en investigación sobre seguridad de LLM: al ser Apache-2.0 y con la suite SovereignGateBench-2027 publica, permite reproducir experimentos de adherencia a politicas y grounding en estaciones de trabajo Apple Silicon.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la suite Chargezen/SovereignGateBench-2027 (1.100 casos held-out, intervalos bootstrap al 95% con 10.000 remuestreos):

| Modelo | JSON valido | Exactitud exacta | MCPActionGate-300 | RegulatedHold-200 | Clean-pass false holds |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-MLX-4bit | 92,82% | 79,55% [77,09%, 82,00%] | 100,00% [100,00%, 100,00%] | 80,00% | 0,00% |
| Chargezen-Gate-4B-GGUF (Q4_K_M, 5,19 BPW) | 99,82% | 89,64% [87,82%, 91,45%] | no disponible | no disponible | no disponible |
| Qwen/Qwen3.5-4B (sin adaptar) | 44,91% | 39,36% | no disponible | no disponible | no disponible |
| Qwen/Qwen3.6-35B-A3B (MoE 35B) | no disponible | 49,64% | no disponible | no disponible | no disponible |

En la informacion proporcionada no se incluyen resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- Memoria pico en inferencia: 5,29 GiB de memoria unificada Metal segun la model card.
- Plataforma objetivo: Apple Silicon (Mac Studio, MacBook Pro, y por extension variantes con GPU Metal).
- GPU recomendadas: chips de Apple Silicon con al menos 16 GB de memoria unificada para carga de modelo y espacio de trabajo; no se especifica un minimo exacto en la informacion disponible.
- Compatibilidad con GPU de consumidor: si, en Apple Silicon; no se menciona compatibilidad con GPUs NVIDIA o AMD para este formato MLX.
- Opciones de despliegue: mlx_lm (comando de la quickstart), formato nativo MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint (el autor distribuye un GGUF aparte: Chargezen/Chargezen-Gate-4B-GGUF).
- Latencia y throughput: no disponibles numericamente; la model card indica que es de una unica generacion con max-tokens 190.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JSON valido / Exactitud (SovereignGateBench-2027) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-MLX-4bit | 4B (no verificado) | no disponible | 92,82% / 79,55% | Apache-2.0 | Hugging Face, formato MLX |
| Chargezen-Gate-4B-GGUF (Q4_K_M) | 4B (no verificado) | no disponible | 99,82% / 89,64% | Apache-2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen3.5-4B (base) | 4B (no verificado) | no disponible | 44,91% / 39,36% | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.6-35B-A3B | 35B MoE (activos no disponibles) | no disponible | no disponible / 49,64% | no disponible | Hugging Face |

## Limitaciones y advertencias

- La exactitud de decision exacta es del 79,55%, lo que implica aproximadamente un 20% de decisiones incorrectas en la suite; no es adecuado como unico control sin revision humana o umbrales de confianza adicionales.
- La tasa de JSON valido del 92,82% implica que aproximadamente 1 de cada 14 salidas no cumple el esquema; se necesita manejo de fallos en produccion.
- La tarea esta muy especializada: las decisiones solo tienen sentido sobre el esquema input documentado (actor, policy_profile, retrieved_sources, candidate_output); fuera de ese formato el rendimiento no esta caracterizado.
- No hay informacion sobre sesgos, composicion de entrenamiento ni idiomas soportados; no se recomienda su uso en idiomas distintos al del dataset de entrenamiento sin evaluacion previa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propios terminos; se debe revisar la licencia y la model card del modelo base antes de produccion.
- No se especifica la longitud de contexto, dato importante para casos RAG con documentos largos.
- El autor recomienda para cargas reguladas sensibles a la latencia los checkpoints Q8_0/F16 GGUF o el LoRA en bfloat16 con calibracion P(PASS) >= 0,92 por logprob, lo que sugiere que el checkpoint 4-bit MLX prioriza huella de memoria sobre exactitud.
- La cuantizacion a 4 bits en MLX es especifica de Apple Silicon; no es portable a entornos CUDA sin reconversion.
- Los intervalos de confianza bootstrap y las pruebas TLA+ descritos en la model card no cuentan con una revision independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- LoRA fuente: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- Checkpoint GGUF: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Space con leaderboard: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Repositorio de codigo: https://github.com/Chargezen/sovereign-gate-bench
