# j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion de precision mixta en formato MLX del modelo j4n4/Vex-35B-A3B-CyberAgent, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 34.660.608.768 parametros totales (aproximadamente 35,1B) y unos 3B parametros activos por token. Lo desarrolla el usuario j4n4 y esta especializado en tareas de ciberseguridad: pentesting, red team, blue team, auditoria de seguridad y agentes autonomos con tool calling. La variante aqui descrita esta optimizada para Apple Silicon y emplea la tecnica OptiQ de cuantizacion mixta 8/16 bits.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en equipos Mac con memoria unificada de 64 GB o mas, manteniendo alta fidelidad numerica en las capas sensibles (embeddings, routers de MoE, atencion lineal GatedDeltaNet, atencion completa) a 16 bits BF16 y comprimiendo a 8 bits solo las capas de expertos enrutados. El resultado ocupa 37,51 GB en disco y alcanza velocidades de generacion de 47,65 a 49,40 tokens por segundo en un Apple M1 Max de 64 GB.

Es relevante ahora porque demuestra que un modelo especializado en seguridad, sin censura (uncensored) y con soporte nativo de tool calling puede desplegarse localmente en hardware de consumo de gama alta (Mac Studio o MacBook Pro con chip Max), algo impensable hace poco para un MoE de 35B. La licencia Apache-2.0 facilita su uso comercial y en investigacion, aunque con las advertencias legales propias de las herramientas ofensivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GatedDeltaNet y atencion completa (familia qwen3_5_moe) |
| Parametros totales | 34.660.608.768 (aproximadamente 35,1B) |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OptiQ mixed-precision 8/16 bits (329 capas a BF16 lossless + 182 capas de expertos a 8 bits, group_size=64); precision efectiva 9,078 bits/peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards de safetensors + optiq_vision.safetensors (sidecar BF16 de 852 MB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia qwen3_5_moe que combina capas de atencion lineal GatedDeltaNet con capas de atencion completa, e intercala routers de expertos y expertos compartidos. La cuantizacion OptiQ se genero con mlx-optiq usando el metodo static, target-bits 8.5, candidate-bits 8,16 y group-size 64. La asignacion de precision preserva a BF16 las capas mas sensibles al ruido numerico (embeddings, routers MoE, expertos compartidos, atencion lineal GatedDeltaNet, atencion completa y bloques de frontera) y aplica 8 bits solo a las 182 capas de expertos enrutados, lo que da una huella en disco de 37,51 GB y una compatibilidad total con mlx-lm >= 0.32.2.

Los datos de entrenamiento del modelo base, segun los tags y la model card, incluyen los datasets Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, orientados a conocimiento de seguridad, trayectorias de agentes y function calling. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona capacidades multimodales (sidecar de vision en BF16), aunque no detalla el esquema de entrenamiento multimodal.

## Capacidades

- Generacion de texto conversacional y razonamiento tecnico en el dominio de ciberseguridad.
- Soporte nativo de tool calling y function calling, con precision medida de 7/8 (87,5%) en el benchmark interno de la model card.
- Capacidad de agente autonomo y razonamiento multi-paso, orientada a flujos MCP, OpenCode y Cline.
- Auditoria de seguridad sin rechazos (zero-refusal): 6/6 (100%) en el test interno de la model card.
- Capacidades de red team y blue team: identificacion de vulnerabilidades, generacion de PoC y propuesta de parches endurecidos.
- Soporte multimodal de vision mediante el sidecar optiq_vision.safetensors (BF16), segun los tags y la estructura del repo.
- Modelo sin censura (uncensored), pensado para investigacion de seguridad y entornos autorizados.
- Idiomas: solo ingles.
- Compatible con mlx-lm >= 0.32.2 y con servidor OpenAI-compatible via mlx_lm.server.

## Casos de uso

- Auditoria de codigo en produccion: el modelo analiza endpoints (por ejemplo, un Flask con subprocess.check_output y shell=True) y devuelve tanto una prueba de concepto como una correccion endurecida, gracias a su entrenamiento en seguridad y a su capacidad de razonamiento multi-paso.
- Pentesting asistido: generacion de payloads, enumeracion de superficies de ataque y redaccion de informes de hallazgos en un flujo de agente local, sin enviar datos sensibles a la nube.
- Red team interno: simulacion de tecnicas de ataque y elaboracion de escenarios de adversario para validar defensas, aprovechando la ausencia de rechazos en consultas de seguridad.
- Blue team y respuesta a incidentes: analisis de trazas y logs, correlacion de indicadores y propuesta de contramedidas, con soporte de tool calling para consultar APIs de SIEM.
- Agentes autonomos con MCP o Cline: integracion como backend local OpenAI-compatible en mlx_lm.server para que un agente orqueste herramientas de escaneo y explotacion en un laboratorio autorizado.
- Formacion y CTF: entorno local para practicar tecnicas de explotacion y defensa con explicaciones paso a paso, sin dependencia de servicios externos.
- Investigacion de vulnerabilidades: analisis de fragmentos de codigo y generacion de hipotesis de fallos, con contexto suficiente para razonar sobre flujos de datos complejos.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M1 Max de 64 GB con mlx-lm 0.32.2, enable_thinking=False y temp=0.0:

| Metrica | Vex-35B-A3B-OptiQ-8bit (este repo) | Vex-35B-A3B-OptiQ-6bit | Nyx-27B-OptiQ-8bit (Dense) |
|---|---|---|---|
| Tamano en disco | 37,51 GB | 29,60 GB | 31,58 GB |
| Tiempo de carga | 8,77 s | 5,55 s | 6,78 s |
| Velocidad de prefill | 271,94 tok/s | 248,66 tok/s | 70,44 tok/s |
| Velocidad de generacion | 47,65 – 49,40 tok/s | 52,41 – 53,19 tok/s | 9,92 – 10,31 tok/s |
| Memoria unificada pico | 39,49 GB | 31,20 GB | 33,44 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision nativa de tool_call | 7/8 (87,5%) | 7/8 (87,5%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 39,49 GB de pico en inferencia segun la medicion del autor; se recomienda un equipo con al menos 64 GB de memoria unificada para dejar margen al sistema.
- GPU recomendadas: Apple Silicon de gama alta (M1 Max, M2 Max, M3 Max, M4 Max, Ultra) con 64 GB o mas. No es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Mac con chip Max o Ultra de 64 GB o mas; no en Mac de 32 GB ni en GPUs de consumo con menos de 40 GB de VRAM.
- Opciones de despliegue: mlx-lm >= 0.32.2 (CLI mlx_lm.generate y servidor mlx_lm.server con API OpenAI-compatible). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan MLX.
- Latencia y throughput: prefill de 271,94 tok/s y generacion de 47,65 a 49,40 tok/s en M1 Max de 64 GB; el tiempo de carga es de 8,77 s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit | 34,66B | ~3B | No disponible | Apache-2.0 | MLX safetensors | Hugging Face |
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit | 34,66B | ~3B | No disponible | Apache-2.0 | MLX safetensors | Hugging Face |
| Vex-35B-A3B-CyberAgent (base) | 35,1B | ~3B | No disponible | Apache-2.0 | safetensors | Hugging Face |
| Nyx-27B-MLX-OptiQ-8bit (Dense) | 27B | 27B | No disponible | No disponible | MLX safetensors | Hugging Face |

Frente a la variante de 6 bits, este modelo gana en fidelidad y prefill (271,94 frente a 248,66 tok/s) pero pierde velocidad de generacion (47,65-49,40 frente a 52,41-53,19 tok/s) y ocupa 7,9 GB mas en disco. Frente al modelo denso Nyx-27B, la ventaja del MoE es clara: la generacion es aproximadamente 4,7 veces mas rapida con una huella de memoria similar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Modelo sin censura (uncensored): puede generar contenido ofensivo o peligroso si se usa fuera de un marco autorizado. El usuario es el unico responsable del cumplimiento legal y del alcance de la autorizacion.
- Riesgo de alucinacion en detalles tecnicos (versiones, CVEs, rutas de explotacion) inherente a los modelos de lenguaje; conviene verificar toda salida antes de usarla en produccion.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del modelo base sin verificacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso ofensivo de las capacidades de seguridad puede infringir leyes locales; la licencia no exime de responsabilidad legal.
- Compatibilidad limitada a Apple Silicon y mlx-lm >= 0.32.2; no funciona en CUDA, ROCm ni en servidores x86 convencionales.
- El rendimiento medido corresponde a un unico equipo (M1 Max 64 GB); en chips Max o Ultra mas recientes puede variar y no se han publicado mediciones.
- La cuantizacion OptiQ es una tecnica no estandar; aunque la model card declara compatibilidad total con mlx-lm, cambios de version podrian romper la carga de los shards.
- El repositorio tiene muy poca traccion (34 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de los benchmarks del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Variante de 6 bits: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
