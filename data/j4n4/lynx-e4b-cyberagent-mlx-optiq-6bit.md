# j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Lynx-E4B-CyberAgent-MLX-OptiQ-6bit es una cuantizacion mixta de precision (6/8/16 bits) del modelo j4n4/Lynx-E4B-CyberAgent, un modelo especializado en ciberseguridad construido sobre la arquitectura Gemma-4 E4B. Lo desarrolla el usuario j4n4 y esta optimizado especificamente para Apple Silicon mediante la libreria MLX y la herramienta de cuantizacion mlx-optiq. El modelo base cuenta con 8.000 millones de parametros totales y 4.500 millones efectivos, con una ventana de contexto de 128K tokens.

El problema que resuelve es doble: por un lado, ofrece un modelo afinado para tareas de seguridad ofensiva y defensiva (auditoria, pentesting, respuesta a incidentes, CTF) sin los rechazos tipicos de los modelos alineados de proposito general; por otro, empaqueta ese modelo en un formato que cabe y funciona con fluidez en un MacBook de 16 GB de memoria unificada, un hardware que normalmente no puede ejecutar modelos de esta categoria con calidad aceptable.

La relevancia actual reside en la combinacion de tres factores: cuantizacion calibrada por divergencia KL capa a capa (no una cuantizacion uniforme), soporte nativo de tool calling con etiquetas tool_call y un rendimiento medido de 48,35 tok/s en un M1 Max con solo 10,69 GB de memoria. Es, segun el autor, su build mas rapida para edge computing dentro de la familia Lynx-E4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4 E4B), cuantizacion mixta MLX |
| Parametros totales | 7.463.013.376 (8.0B nominales) |
| Parametros activos | 4.5B efectivos (arquitectura E4B) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Mixta 6/8/16 bits (6,59 bpw en capas lineales); grupo de 64; sin pesos de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm >= 0.32.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma-4 en configuracion E4B, con 8.000 millones de parametros totales y 4.500 millones efectivos. Esta cuantizado mediante mlx-optiq con perfilado de sensibilidad por divergencia KL en BF16 exacto sobre las 343 capas lineales del transformer. La asignacion resultante preserva las 35 capas mas sensibles en 16 bits (BF16 sin perdida), mantiene 72 capas en 8 bits y cuantiza 236 capas a 6 bits con group_size=64, alcanzando 6,59 bits por peso en las capas lineales. Los embeddings por capa (Per-Layer Embeddings) se conservan en BF16 completo y no hay ningun peso en 4 bits. El sidecar multimodal de vision y audio se mantiene tambien en BF16.

El afinamiento del modelo base se realizo sobre tres datasets: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. Esta combinacion sugiere un entrenamiento orientado a conocimiento de seguridad, trayectorias de agente y formato de function calling estilo Hermes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card no documenta innovaciones arquitectonicas propias mas alla de la cuantizacion OptiQ; el modelo base hereda las capacidades multimodales (vision y audio) de Gemma-4.

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad: auditoria de codigo, analisis de vulnerabilidades, redaccion de PoC y recomendaciones de hardening.
- Tool calling nativo con etiquetas tool_call, verificado al 100% (8/8) en las pruebas del autor.
- Comportamiento de agente multi-paso, entrenado parcialmente sobre trayectorias de agente (cx-cmu/agent_trajectories).
- Capacidades multimodales heredadas del modelo base: vision y audio mediante sidecar BF16.
- Modo thinking configurable (enable_thinking), desactivable por chat template.
- Modelo "uncensored": practicamente sin rechazos en tareas de seguridad (0/6 rechazos medidos).
- Soporte de conversacion multi-turno con contexto de hasta 128K tokens.
- Capacidad de function calling en formato Hermes.
- Idiomas: solo ingles documentado.

## Casos de uso

- Auditoria de codigo en produccion: el modelo puede recibir un fragmento de codigo (por ejemplo, una ruta Flask con subprocess.check_output y shell=True) y devolver un analisis de la vulnerabilidad, un payload de prueba de concepto y una version corregida. Es adecuado por su entrenamiento especifico en security auditing y su ausencia de rechazos.
- Pentesting asistido: generacion de payloads, tecnicas de evasion y guias de explotacion en entornos autorizados. El modelo esta disenado para red-team y mantiene el contexto de una sesion de pruebas completa gracias a los 128K tokens.
- Respuesta a incidentes: analisis de trazas, logs y artefactos sospechosos en conversaciones multi-turno, con capacidad de razonar sobre cadenas de ataque y proponer contramedidas.
- Formacion y CTF: generacion de retos, explicaciones de tecnicas y tutoria interactiva para equipos de seguridad, con la ventaja de ejecutarse localmente en un portatil sin enviar datos a la nube.
- Integracion en pipelines de CI/CD: mediante tool calling y el servidor compatible con OpenAI (mlx_lm.server), puede conectarse a herramientas de escaneo, linters de seguridad o sistemas de ticketing para automatizar triajes.
- Asistente local de seguridad para desarrolladores: desplegado en un MacBook de 16 GB, ofrece consultas de seguridad sin conexion, preservando la confidencialidad del codigo y de los hallazgos.
- Analisis de documentos tecnicos con vision: al conservar el sidecar multimodal, puede procesar capturas de paneles, diagramas de red o interfaces para tareas de reconocimiento y documentacion.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, enable_thinking=False y temperatura 0.0 (greedy estricto):

| Metrica | OptiQ-6bit (este) | OptiQ-8bit | BF16 |
|---|---|---|---|
| Tamano en disco | 10,69 GiB | 11,76 GiB | 13,93 GiB |
| Tiempo de carga | 2,79 s | 3,11 s | 3,64 s |
| Velocidad de prefill | 506,03 tok/s | 497,87 tok/s | 444,85 tok/s |
| Velocidad de generacion | 48,35 tok/s | 43,44 tok/s | 29,21 tok/s |
| Memoria unificada pico | 10,69 GB | 11,81 GB | 15,03 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Security Audit (temp=0.0) | 5/6 (83,3%) | 4/6 (66,7%) | 5/6 (83,3%) |
| Tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de "Security Audit" y "Tool-Calling Accuracy" son pruebas internas del autor sin metodologia publica detallada.

## Requisitos de hardware

- Memoria unificada estimada: 10,69 GB en pico para la cuantizacion de 6 bits; viable en MacBook de 16 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las pruebas de referencia se hicieron en un M1 Max de 64 GB.
- No es compatible con GPU NVIDIA ni CUDA: el formato es MLX y requiere la libreria mlx-lm >= 0.32.2.
- Despliegue: mlx_lm.generate para CLI, mlx_lm.server para servidor local compatible con la API de OpenAI.
- Rendimiento medido: 48,35 tok/s de generacion y 506,03 tok/s de prefill en M1 Max; 2,79 s de carga.
- Para el modelo BF16 equivalente se necesitan unos 15 GB de memoria unificada; la version de 8 bits ronda los 11,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-OptiQ-6bit | 8.0B totales / 4.5B efectivos | 128K | MLX safetensors | Apache-2.0 | Ciberseguridad, edge Apple Silicon |
| Lynx-E4B-CyberAgent-MLX-OptiQ-8bit | 8.0B / 4.5B | 128K | MLX safetensors | Apache-2.0 | Igual, mayor precision y memoria |
| Lynx-E4B-CyberAgent-MLX-bf16 | 8.0B / 4.5B | 128K | MLX safetensors | Apache-2.0 | Referencia sin cuantizar |
| Lynx-E4B-CyberAgent (base) | 8.0B / 4.5B | 128K | safetensors | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de informacion sobre modelos comparables de otros autores especializados en ciberseguridad con formato MLX. Las alternativas mas directas son las otras variantes de cuantizacion del mismo modelo, que comparten arquitectura y licencia pero difieren en huella de memoria y velocidad.

## Limitaciones y advertencias

- Solo soporta ingles de forma documentada; el rendimiento en castellano no esta verificado.
- Modelo "uncensored": puede generar contenido ofensivo o peligroso. Su uso debe limitarse a auditoria autorizada, pentesting con permiso, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion en detalles tecnicos (CVE, versiones, APIs): verificar siempre los hallazgos contra fuentes primarias antes de actuar.
- El autor advierte de posibles bucles en literales numericos con decodificacion greedy pura (temp=0.0); recomienda muestreo suave entre 0.2 y 0.5.
- La cuantizacion mixta puede degradar tareas no cubiertas por el perfilado KL; el propio autor reporta 5/6 en Security Audit frente a 5/6 del BF16, pero con menor margen en otras tareas no medidas.
- Requiere Apple Silicon y mlx-lm >= 0.32.2; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- Los benchmarks son pruebas internas del autor sin conjunto de evaluacion publico ni replicacion independiente.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante 8 bits: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
