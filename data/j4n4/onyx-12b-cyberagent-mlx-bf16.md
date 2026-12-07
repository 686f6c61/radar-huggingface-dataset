# j4n4/Onyx-12B-CyberAgent-MLX-bf16

## Resumen

Onyx-12B-CyberAgent-MLX-bf16 es una conversión a formato MLX en bfloat16 sin pérdida del modelo j4n4/Onyx-12B-CyberAgent, un modelo denso de 12B parámetros especializado en ciberseguridad (red team, blue team, pentesting y auditoría de seguridad). La conversión la publica el propio autor del modelo base, j4n4, y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm (versión 0.32.2 o superior).

El modelo parte de una arquitectura gemma4_unified de 11.907.350.272 parámetros (aproximadamente 11,9B) con una ventana de contexto de 262K tokens. Está afinado para tareas ofensivas y defensivas de seguridad, con soporte nativo de tool calling y capacidad de agente multi-paso, y se distribuye sin censura (uncensored) para permitir respuestas técnicas completas en escenarios de auditoría autorizados.

Su relevancia actual reside en que ofrece una alternativa local y privada para flujos de trabajo de seguridad que no pueden enviar datos a APIs externas, con un rendimiento verificado en un Apple M1 Max de 64 GB (12,85 tok/s de generación en bf16, 24,03 GB de memoria unificada pico) y una tasa de acierto del 100% en las pruebas de auditoría de seguridad y tool calling reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer denso) |
| Parametros totales | 11.907.350.272 (~11,9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | bf16 (este repo); variantes OptiQ 6-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 22,21 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia gemma4_unified con 11,9B parámetros y 262K tokens de contexto. La conversión MLX configura explícitamente `global_head_dim=512` y `num_global_key_value_heads=1` para que funcione con mlx-lm estándar sin parches adicionales. El proceso de conversión es lossless: los pesos bf16 conservan la precisión del modelo original.

El modelo base se afinó sobre tres datasets: Vyber07/cyber-security (contenido de seguridad), cx-cmu/agent_trajectories (trayectorias de agente) y NousResearch/hermes-function-calling-v1 (function calling). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. La etiqueta uncensored indica que se redujo el filtrado de rechazo para permitir contenido técnico sensible en contextos de seguridad.

## Capacidades

- Generación de texto y razonamiento técnico especializado en ciberseguridad.
- Red team: explicación de técnicas de ataque, mapeo a MITRE ATT&CK (por ejemplo, Kerberoasting T1558.003) y procedimientos de explotación en entornos autorizados.
- Blue team: detección, análisis de eventos (por ejemplo, Windows Event ID 4769) y respuesta a incidentes.
- Pentesting y auditoría de seguridad: planificación de pruebas, análisis de configuraciones y revisión de superficies de exposición.
- Tool calling / function calling nativo, con precisión reportada del 100% (8/8) en la prueba del autor.
- Capacidad de agente y razonamiento multi-paso, respaldada por el dataset de trayectorias de agente.
- Modo de pensamiento configurable mediante etiquetas think (se desactiva con `enable_thinking=False` en la plantilla de chat).
- Multilingüe limitado: solo inglés declarado.
- Sin censura (uncensored) para respuestas técnicas completas.

## Casos de uso

- Auditoría de seguridad autorizada: el modelo analiza configuraciones, identifica vulnerabilidades y propone vectores de prueba con referencias a MITRE ATT&CK, aprovechando su contexto de 262K tokens para procesar documentación extensa de un objetivo.
- Detección y respuesta (blue team): interpreta eventos de Windows y logs de red, correlaciona indicadores y sugiere reglas de detección; su entrenamiento específico en seguridad reduce las respuestas genéricas.
- Asistente de pentesting en local: se ejecuta en un Mac con Apple Silicon mediante mlx-lm, de modo que los datos sensibles del cliente nunca salen del equipo, algo crítico en engagements con requisitos de confidencialidad.
- Automatización de triaje de incidentes: con tool calling nativo puede invocar funciones de consulta a SIEM o EDR y encadenar pasos de investigación dentro de un flujo de agente.
- Formación y CTF: genera explicaciones paso a paso de técnicas ofensivas y defensivas para entrenamiento de equipos, con la ventaja de no depender de APIs externas.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone una API local en el puerto 8080 que permite integrar el modelo en herramientas existentes sin cambiar el código cliente.
- Revisión de código con foco en seguridad: analiza fragmentos de código en busca de patrones inseguros y propone mitigaciones, apoyándose en su capacidad de razonamiento técnico.

## Benchmarks y rendimiento

Datos verificados por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, `enable_thinking=False` y `temp=0.0`:

| Metrica | bf16 (este repo) | OptiQ 8-bit | OptiQ 6-bit |
|---|---|---|---|
| Tamano en disco | 22,21 GiB (5 shards) | 13,94 GiB (3 shards) | 10,93 GiB (3 shards) |
| Tiempo de carga | 4,86 s | 3,55 s | 3,10 s |
| Velocidad de prefill | 136,94 tok/s | 154,01 tok/s | 157,46 tok/s |
| Velocidad de generacion | 12,85 tok/s | 20,30 tok/s | 24,77 tok/s |
| Memoria unificada pico | 24,03 GB | 15,07 GB | 11,86 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia en bf16: aproximadamente 24 GB pico (22,21 GiB en disco), medido en M1 Max.
- Alternativas de menor huella: OptiQ 8-bit requiere 15,07 GB pico y OptiQ 6-bit 11,86 GB pico, ambas con la misma precisión reportada en las pruebas del autor.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o más para bf16; Macs de 16 GB o 24 GB deben usar las variantes OptiQ 6-bit u 8-bit.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 12,85 tok/s de generación y 136,94 tok/s de prefill en M1 Max 64 GB con bf16; 20,30 y 24,77 tok/s de generación con las variantes de 8 y 6 bits respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-bf16 (este) | ~11,9B denso | 262K | MLX safetensors bf16 | Apache-2.0 | Especializado en ciberseguridad, uncensored, tool calling |
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | ~11,9B denso | 262K | MLX cuantizado 8-bit | Apache-2.0 | Misma calidad reportada, 13,94 GiB, 20,30 tok/s |
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit | ~11,9B denso | 262K | MLX cuantizado 6-bit | Apache-2.0 | Misma calidad reportada, 10,93 GiB, 24,77 tok/s |

No se dispone de información sobre otros modelos comparables de la misma categoría (especializados en ciberseguridad y formato MLX) en la documentación proporcionada; ese dato figura como no disponible.

## Limitaciones y advertencias

- Modelo uncensored: puede generar contenido ofensivo o peligroso; debe usarse exclusivamente en auditorías autorizadas, pentesting con permiso, respuesta a incidentes, CTF y investigación.
- Solo soporta inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en detalles técnicos (IDs de eventos, técnicas MITRE, comandos) que deben verificarse antes de usarlos en producción.
- Sesgos de los datasets de entrenamiento (Vyber07/cyber-security, cx-cmu/agent_trajectories, NousResearch/hermes-function-calling-v1) no documentados por el autor.
- Formato MLX exclusivo para Apple Silicon; no es desplegable en GPUs NVIDIA sin conversión adicional.
- El contexto de 262K tokens consume mucha memoria; en configuraciones de 16-24 GB conviene usar las variantes cuantizadas y limitar la longitud de entrada.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explícitamente el uso a fines autorizados de seguridad; el uso malicioso queda fuera del ámbito previsto.
- Los benchmarks de rendimiento provienen de un único equipo (M1 Max 64 GB) y no deben extrapolarse a otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante OptiQ 6-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Variante OptiQ 8-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
