# j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Onyx-12B-CyberAgent-MLX-OptiQ-6bit es una cuantizacion mixta de precision (6/8/16 bits) en formato MLX del modelo j4n4/Onyx-12B-CyberAgent, un modelo denso de 12B parametros construido sobre la arquitectura gemma4_unified y especializado en ciberseguridad (red-team, blue-team, pentesting y auditoria de seguridad). Lo publica el usuario j4n4 en Hugging Face bajo licencia Apache-2.0 y esta disenado especificamente para Apple Silicon, con el objetivo de ofrecer la compilacion portable mas rapida para Macs de 16-24 GB de memoria unificada.

La relevancia de esta ficha radica en su estrategia de cuantizacion: en lugar de aplicar un bit-width uniforme, emplea la herramienta mlx-optiq para asignar precision de forma selectiva por capa, manteniendo 11 capas sensibles en BF16 (16 bits), 101 capas en 8 bits y 216 capas en 6 bits con group_size=64. El resultado es una huella en disco de 10.93 GiB y un pico de memoria unificada de 11.86 GB, con una velocidad de generacion de 24.77 tok/s en un M1 Max de 64 GB.

Segun la model card, esta cuantizacion no degrada la calidad respecto al BF16 sin perdida: mantiene un 100% de exito en auditoria de seguridad sin rechazos (6/6) y un 100% de precision en tool calling nativo (8/8). El modelo soporta una longitud de contexto de 262K tokens, lo que lo hace adecuado para tareas de auditoria sobre repositorios y trazas de agentes extensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified) |
| Parametros totales | 11.907.350.272 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | MLX OptiQ mixta: 6/8/16 bits (asignacion 6.55 bpw, efectiva 7.794 bpw con scales/biases) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX; 3 shards + sidecar de vision BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parametros sobre la arquitectura gemma4_unified, con 262K tokens de contexto. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base; unicamente lista los datasets asociados: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere un ajuste orientado a seguridad, trayectorias de agentes y function calling. No se especifica si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion OptiQ, realizada con mlx-optiq mediante el metodo static, target-bits 6.5, candidate-bits 6,8,16 y group-size 64. La asignacion resultante es: 11 capas en 16 bits (BF16 sin perdida), 101 capas en 8 bits y 216 capas en 6 bits, sin ningun peso en 4 bits. El paquete incluye un sidecar de vision en BF16 de 105 MB y es compatible al 100% con mlx-lm >= 0.32.2 sin modificaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ciberseguridad: auditoria de seguridad, pentesting, red-team y blue-team.
- Tool calling / function calling nativo con etiquetas tool_call (100% de precision segun la model card).
- Capacidades de agente y razonamiento multi-paso (entrenado con trayectorias de agentes).
- Modo thinking configurable mediante enable_thinking en la plantilla de chat.
- Capacidades de vision (sidecar optiq_vision.safetensors en BF16).
- Modelo "uncensored": responde a peticiones de auditoria de seguridad sin rechazos (6/6 en la prueba de la model card).

## Casos de uso

- Auditoria de seguridad de codigo: el modelo analiza rutas y funciones vulnerables (por ejemplo, subprocess.check_output con shell=True) y devuelve un PoC y una correccion endurecida, tal como muestra el ejemplo de la model card.
- Pentesting asistido: genera payloads de prueba y analiza superficies de ataque en entornos autorizados, aprovechando su ajuste especifico en red-team.
- Respuesta a incidentes (blue-team): resume y correlaciona trazas y logs extensos gracias a su contexto de 262K tokens.
- Agentes de seguridad automatizados: integrable en pipelines con tool calling nativo para orquestar escaneos y consultas a herramientas externas.
- Formacion y CTF: genera explicaciones y retos de seguridad para entrenamiento, sin rechazos en consultas tecnicas.
- Despliegue local en Mac: servidor compatible con OpenAI mediante mlx_lm.server para prototipado en un portatil Apple Silicon de 16-24 GB.
- Analisis de repositorios completos: la ventana de 262K tokens permite cargar grandes cantidades de codigo o documentacion en una sola pasada.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=False, temp=0.0):

| Metrica | OptiQ-6bit (este repo) | OptiQ-8bit | MLX-bf16 |
|---|---|---|---|
| Tamano en disco | 10.93 GiB | 13.94 GiB | 22.21 GiB |
| Tiempo de carga | 3.10 s | 3.55 s | 4.86 s |
| Velocidad de prefill | 157.46 tok/s | 154.01 tok/s | 136.94 tok/s |
| Velocidad de generacion | 24.77 tok/s | 20.30 tok/s | 12.85 tok/s |
| Memoria unificada pico | 11.86 GB | 15.07 GB | 24.03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool_call nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: ~11.86 GB en pico para esta cuantizacion de 6 bits.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4), con especial idoneidad para Macs de 16-24 GB.
- Cabe en GPU de consumo Apple Silicon de 16 GB o superior; no esta pensado para GPU NVIDIA (formato MLX).
- Despliegue: mlx-lm >= 0.32.2 (CLI mlx_lm.generate y servidor compatible con OpenAI via mlx_lm.server).
- Rendimiento medido: 24.77 tok/s de generacion y 157.46 tok/s de prefill en M1 Max 64 GB.
- Tiempo de carga: 3.10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Velocidad (M1 Max) | Licencia |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit | ~12B | 262K | 10.93 GiB | 24.77 tok/s | apache-2.0 |
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | ~12B | 262K | 13.94 GiB | 20.30 tok/s | apache-2.0 |
| Onyx-12B-CyberAgent-MLX-bf16 | ~12B | 262K | 22.21 GiB | 12.85 tok/s | apache-2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Modelo "uncensored": puede generar contenido ofensivo o peligroso si se usa fuera de contextos autorizados; la licencia lo restringe a auditoria de seguridad, pentesting, respuesta a incidentes, CTF e investigacion autorizados.
- Riesgo de alucinacion inherente a modelos de 12B, especialmente en PoCs o recomendaciones de seguridad; requiere validacion humana.
- Los benchmarks de rendimiento proceden de una unica maquina (M1 Max 64 GB) y no han sido verificados de forma independiente.
- No compatible con ecosistemas NVIDIA (vLLM, TGI, llama.cpp); esta atado a MLX y Apple Silicon.
- No se detallan sesgos conocidos ni la composicion exacta del dataset de entrenamiento del modelo base.
- La ventana de 262K tokens puede degradar la calidad en el extremo superior del contexto; no se aportan mediciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante 8 bits: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
