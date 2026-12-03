# j4n4/Vex-35B-A3B-CyberAgent-MLX-bf16

## Resumen

Vex-35B-A3B-CyberAgent-MLX-bf16 es una conversión a formato MLX en bfloat16 sin pérdida del modelo j4n4/Vex-35B-A3B-CyberAgent, un Mixture-of-Experts de 34.661 millones de parámetros totales con 3.000 millones activos por token, especializado en ciberseguridad y en uso agéntico con tool calling. Está construido sobre la arquitectura `qwen3_5_moe` (40 capas, 256 expertos enrutados, top-8 activos) y deriva de un ajuste fino del modelo base homónimo, que a su vez incorpora técnicas de "abliteration" y decensurado según las etiquetas del repositorio.

El modelo resuelve el despliegue local en Apple Silicon de un agente de seguridad capaz de razonar sobre tareas de red team y blue team, pentesting, auditoría y respuesta a incidentes, manteniendo una ventana de contexto de 262.144 tokens. Su relevancia actual radica en que ofrece pesos en precisión completa (733 tensores, 100% bfloat16, sin cuantización) como checkpoint maestro para cuantizaciones personalizadas con `mlx_lm.convert` u OptiQ, y en que el ecosistema MLX permite ejecutarlo íntegramente en estaciones de trabajo Mac con memoria unificada.

La licencia es Apache-2.0 y el idioma declarado es únicamente inglés. El repositorio ocupa 69,3 GB (64,56 GiB en 14 shards) y requiere 96 GB o más de memoria unificada en Apple Silicon para inferencia en esta precisión; el autor publica variantes OptiQ de 8 y 6 bits para equipos de 48-64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe` (Mixture-of-Experts, transformer con 40 capas y 256 expertos enrutados) |
| Parametros totales | 34.660.610.688 (34,661B, solo torre de texto) |
| Parametros activos | 3B por token (top-8 de 256 expertos) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Este repo: bfloat16 sin cuantizar (733/733 tensores). Variantes oficiales: OptiQ mixta 8/16 bits (9,08 bpw) y OptiQ mixta 6/8/16 bits (7,16 bpw); conversión libre con `mlx_lm.convert` y `mlx-optiq` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX nativo (`switch_mlp` con tensores de 256 expertos apilados, `conv1d` saneado, RMSNorm alineado), 14 shards |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 40 capas, 256 expertos enrutados y activación top-8, lo que da 3.000 millones de parámetros activos sobre un total de 34.661 millones. La conversión a MLX preserva el layout nativo `qwen3_5_moe`: los tensores de expertos se apilan en `switch_mlp`, se sanea el layout de `conv1d` y se alinea RMSNorm, verificándose con escaneo de cabeceras zero-copy y comprobaciones de paridad bit a bit contra el checkpoint BF16 fusionado de Transformers. La torre de visión se omite porque el formato MLX de `mlx-lm` es solo texto.

El ajuste fino parte de j4n4/Vex-35B-A3B-CyberAgent y emplea los datasets Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que orienta el entrenamiento hacia conocimiento de seguridad, trayectorias agénticas y function calling en formato Hermes. Las etiquetas del repositorio indican técnicas de abliteration y decensurado, y el modelo soporta modo de razonamiento configurable mediante `enable_thinking` en la plantilla de chat. No se dispone de datos sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad: análisis de técnicas MITRE ATT&CK, procedimientos de pentesting, auditoría y respuesta a incidentes.
- Conocimiento de red team y blue team: escenarios ofensivos y defensivos, detección mediante eventos de Windows, análisis de vulnerabilidades.
- Tool calling y function calling nativo en formato XML, con servidor local compatible con la API de OpenAI (`mlx_lm.server`).
- Uso agéntico y razonamiento multi-paso, entrenado con trayectorias de agentes (cx-cmu/agent_trajectories) y datos de function calling de Hermes.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la configuración de la plantilla de chat.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de contexto largo de hasta 262.144 tokens para análisis de trazas, logs o documentación extensa.

## Casos de uso

- Pentesting autorizado: el modelo puede generar procedimientos paso a paso para técnicas como Kerberoasting (T1558.003), incluyendo comandos y vectores de ataque, dentro de un alcance de autorización escrito.
- Detección y respuesta (blue team): análisis de eventos de seguridad, correlación de logs y propuesta de reglas de detección a partir de identificadores de eventos y telemetría, aprovechando el contexto de 262K tokens para ingerir trazas completas.
- Agente autónomo de auditoría de seguridad: integrado mediante tool calling en un pipeline que invoca escáneres, consulta bases de vulnerabilidades y sintetiza hallazgos en informes multi-paso.
- Asistente en respuesta a incidentes: resumen y triaje de alertas, generación de hipótesis de compromiso y recomendaciones de contención, con razonamiento multi-paso sobre el historial de la conversación.
- Formación y CTF: generación de retos, explicaciones de técnicas y resolución guiada de escenarios de captura de la bandera en entornos controlados.
- Desarrollo de herramientas de seguridad: generación y revisión de scripts de automatización, parsers de logs y utilidades de explotación en un entorno de laboratorio, con soporte de function calling para integrarse en CI/CD.
- Investigación de vulnerabilidades: análisis estático asistido de fragmentos de código y razonamiento sobre clases de fallos, usando el contexto largo para abarcar módulos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de inferencia para las variantes cuantizadas en un M1 Max de 64 GB:

| Variante | Tamano en disco | Bits por peso | Throughput (M1 Max 64 GB) | RAM pico |
|---|---|---|---|---|
| MLX-bf16 (este repo) | 64,56 GiB (69,32 GB) | 16 | No medida (excede el límite Metal de 53,1 GB) | No disponible |
| MLX-OptiQ-8bit | 37,5 GB | 9,08 bpw | 47,7-49,4 tok/s | 39,5 GB |
| MLX-OptiQ-6bit | 29,6 GB | 7,16 bpw | 52,4-53,2 tok/s | 31,2 GB |

## Requisitos de hardware

- VRAM/memoria unificada: 96 GB o más en Apple Silicon para el checkpoint bf16; con caché KV en contexto largo se recomiendan 72-80 GB adicionales de margen.
- GPU recomendadas: estaciones Apple Silicon M2/M3/M4 Max y Ultra de 96, 128 o 192 GB o más. El checkpoint Transformers equivalente está pensado para GPU de 80-96 GB (A100, H100, RTX PRO 6000).
- GPU de consumo: no cabe en tarjetas consumer convencionales en bf16; en Mac de 48-64 GB debe usarse la variante OptiQ-6bit (29,6 GB, 31,2 GB de RAM pico) o OptiQ-8bit (37,5 GB, 39,5 GB de RAM pico).
- Despliegue: `mlx-lm >= 0.32.2` para generación y servidor local compatible con OpenAI; el checkpoint Transformers admite vLLM y SGLang. Conversión y cuantización con `mlx_lm.convert` y `mlx-optiq`.
- Latencia y throughput: no medidos para esta variante bf16; las variantes OptiQ alcanzan 47,7-53,2 tok/s en un M1 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent-MLX-bf16 | 34,661B / 3B | 262K | Apache-2.0 | MLX bf16 y variantes OptiQ 8/6 bits; checkpoint Transformers |
| Vex-35B-A3B-CyberAgent (Transformers BF16) | 34,661B / 3B | 262K | Apache-2.0 | vLLM, SGLang, GPU 80-96 GB |
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit | 34,661B / 3B | 262K | Apache-2.0 | MLX, Mac de 64 GB o más |
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit | 34,661B / 3B | 262K | Apache-2.0 | MLX, Mac de 48-64 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras familias de modelos; las alternativas listadas son variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y decensurado, por lo que puede generar contenido ofensivo o peligroso sin las salvaguardas habituales; su uso debe limitarse a entornos autorizados.
- Riesgo de alucinación en detalles técnicos: comandos, identificadores de eventos, CVE o procedimientos pueden ser incorrectos y deben validarse antes de usarse en producción.
- Idioma limitado al inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La variante bf16 no cabe en Mac de 64 GB (64,56 GiB frente al límite Metal de 53,1 GB); requiere 96 GB o más o el uso de las variantes cuantizadas.
- Licencia Apache-2.0 permite uso comercial, pero el usuario es el único responsable del cumplimiento legal y de contar con autorización escrita para pruebas de penetración.
- No se han publicado evaluaciones de seguridad, sesgos ni benchmarks estándar; la ausencia de métricas dificulta estimar su calidad frente a alternativas.
- El checkpoint MLX omite la torre de visión, por lo que no admite entradas de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Variante OptiQ 8 bits: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6 bits: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
