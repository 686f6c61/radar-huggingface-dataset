# j4n4/Onyx-12B-CyberAgent-MLX-bf16

## Resumen

Onyx-12B-CyberAgent-MLX-bf16 es una conversion sin perdida a BFloat16 en formato MLX del modelo j4n4/Onyx-12B-CyberAgent, un modelo denso de 12B parametros construido sobre la arquitectura gemma4_unified y especializado en ciberseguridad (red team, blue team, pentesting y auditoria de seguridad). Lo publica el usuario j4n4 en Hugging Face y su proposito es ofrecer una version lista para ejecutar en Apple Silicon mediante mlx-lm, sin necesidad de reconfigurar el modelo.

El modelo base parte de Gemma 4 y ha sido afinado con datasets de ciberseguridad (Vyber07/cyber-security), trayectorias de agentes (cx-cmu/agent_trajectories) y function calling (NousResearch/hermes-function-calling-v1). Incorpora soporte nativo de tool calling mediante la etiqueta tool_call, modo de razonamiento configurable (enable_thinking) y una orientacion "uncensored" que busca maximizar la tasa de respuesta en consultas de seguridad ofensiva.

Esta version MLX en bf16 mantiene los pesos completos (11.907.350.272 parametros reales segun safetensors), un contexto de 262K tokens y una licencia Apache-2.0. Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo de seguridad local, con capacidad de agente y sin dependencia de la nube, aunque el coste en memoria (24 GB de pico) lo limita a equipos con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso gemma4_unified |
| Parametros totales | 11.907.350.272 (aprox. 12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | bf16 en este repo; variantes OptiQ 8-bit y 6-bit en repos hermanos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, 22.21 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia gemma4_unified, con 12B parametros y una ventana de contexto de 262K tokens. La conversion MLX preserva los pesos en BFloat16 y ajusta dos parametros de atencion para que funcione con mlx-lm estandar: global_head_dim=512 y num_global_key_value_heads=1. El repo requiere mlx-lm >= 0.32.2.

El entrenamiento del modelo base combina tres fuentes: un dataset de ciberseguridad (Vyber07/cyber-security), trayectorias de agentes (cx-cmu/agent_trajectories) y datos de function calling (NousResearch/hermes-function-calling-v1). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. El autor declara un ajuste orientado a eliminar rechazos en consultas de seguridad (zero-refusal) y a mantener la precision en tool calling.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat.
- Razonamiento de seguridad: analisis de ataques (por ejemplo, Kerberoasting, MITRE ATT&CK T1558.003) y deteccion mediante eventos de Windows (Event ID 4769).
- Tool calling nativo mediante la etiqueta tool_call, con una precision declarada del 100% (8/8) en las pruebas del autor.
- Comportamiento de agente: entrenado con trayectorias de agentes, apto para razonamiento multi-paso y uso de herramientas.
- Modo de razonamiento configurable mediante enable_thinking (desactivado por defecto en los benchmarks).
- Orientacion uncensored: tasa de respuesta del 100% (6/6) en la auditoria de seguridad declarada por el autor.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Auditoria de seguridad autorizada: el modelo analiza configuraciones, identifica tecnicas de ataque y propone contramedidas, aprovechando su entrenamiento especifico en red team y blue team.
- Pentesting asistido: genera pasos de explotacion y comandos de reconocimiento en un entorno controlado, con contexto suficiente para mantener el hilo de una campana.
- Respuesta a incidentes: resume eventos y correlaciona indicadores (por ejemplo, Event ID de Windows) para acelerar el triaje, gracias a su ventana de 262K tokens.
- Agente local con tool calling: se integra como backend en flujos de automatizacion que invocan herramientas externas (escaneos, consultas a SIEM) mediante la etiqueta tool_call.
- Formacion y CTF: sirve como asistente de practicas en entornos aislados, con respuestas sin rechazos en escenarios ofensivos.
- Despliegue local en Mac: mediante mlx_lm.server se expone una API compatible con OpenAI en 127.0.0.1, util para prototipos sin enviar datos a la nube.
- Revision de codigo con foco en seguridad: puede detectar patrones vulnerables en fragmentos de codigo dentro de pipelines de revision.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=False, temp=0.0):

| Metrica | Onyx-12B-MLX-bf16 (este repo) | OptiQ-8bit | OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 22.21 GiB (5 shards) | 13.94 GiB (3 shards) | 10.93 GiB (3 shards) |
| Tiempo de carga | 4.86 s | 3.55 s | 3.10 s |
| Velocidad de prefill | 136.94 tok/s | 154.01 tok/s | 157.46 tok/s |
| Velocidad de generacion | 12.85 tok/s | 20.30 tok/s | 24.77 tok/s |
| Memoria unificada pico | 24.03 GB | 15.07 GB | 11.86 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 24.03 GB de pico en bf16; las variantes cuantizadas bajan a 15.07 GB (8-bit) y 11.86 GB (6-bit).
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 32 GB para bf16; M1 Max, M2 Max, M3 Max o superiores con 64 GB o mas son el objetivo declarado.
- Consumer GPU: no es un formato para GPU NVIDIA o AMD; esta pensado para Apple Silicon. En Mac de 16 GB o 24 GB el autor recomienda las variantes OptiQ de 6 u 8 bits.
- Opciones de despliegue: mlx-lm (CLI y servidor compatible con OpenAI), con mlx_lm.generate y mlx_lm.server.
- Latencia y throughput: 12.85 tok/s de generacion y 136.94 tok/s de prefill en M1 Max 64 GB con bf16; las variantes cuantizadas alcanzan 20.30 y 24.77 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-bf16 | 12B denso | 262K | MLX bf16 | Apache-2.0 | Este modelo; orientado a ciberseguridad y Apple Silicon |
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | 12B denso | 262K | MLX 8-bit | Apache-2.0 | Misma calidad declarada, menos memoria y mas velocidad |
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit | 12B denso | 262K | MLX 6-bit | Apache-2.0 | Version mas ligera, para Mac de 16 GB |
| j4n4/Onyx-12B-CyberAgent | 12B denso | 262K | safetensors (formato original) | Apache-2.0 | Modelo base del que deriva esta conversion |

No se dispone de comparaciones con otros modelos de ciberseguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano no esta validado por el autor.
- Modelo uncensored: puede generar contenido ofensivo o peligroso; el autor restringe el uso a auditoria autorizada, pentesting, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion en detalles tecnicos (IDs de eventos, rutas, comandos); conviene verificar las salidas antes de usarlas en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el usuario.
- Requiere mlx-lm >= 0.32.2 y Apple Silicon; no es portable a CUDA sin conversion adicional.
- El rendimiento en bf16 es bajo en generacion (12.85 tok/s) frente a las variantes cuantizadas; para uso interactivo se recomienda OptiQ.
- Los benchmarks del autor son mediciones locales en un unico equipo (M1 Max 64 GB) y no estan contrastados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante OptiQ 8-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
