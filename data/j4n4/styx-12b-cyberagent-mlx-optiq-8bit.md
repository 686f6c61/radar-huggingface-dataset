# j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Styx-12B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion mixta de precision (8/16 bits) del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12.000 millones de parametros construido sobre la arquitectura gemma4_unified y especializado en tareas de ciberseguridad (red team, blue team, pentesting y auditoria de seguridad). La version que nos ocupa esta empaquetada en formato MLX para Apple Silicon, lo que la hace ejecutable de forma nativa en Macs con memoria unificada, sin necesidad de GPU dedicada.

El modelo resuelve el problema de desplegar un asistente agentico de seguridad en hardware de consumo Apple: el build en BF16 ocupa 22,21 GiB y rinde 12,66 tok/s, mientras que esta cuantizacion OptiQ reduce el peso en disco a 13,94 GiB y eleva la generacion a 19,76 tok/s con un pico de 15,07 GB de memoria unificada. Segun el autor, mantiene el 100% de paridad en auditoria de seguridad (6/6) y en tool calling nativo (8/8) respecto al modelo sin perdida.

La relevancia actual radica en que combina tres elementos poco frecuentes en un mismo artefacto: contexto largo (262K tokens), capacidades agenticas con tool calling y una orientacion explicita a ciberseguridad ofensiva y defensiva, todo bajo licencia Apache-2.0 y con compatibilidad con mlx-lm >= 0.32.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso gemma4_unified (segun tags del autor) |
| Parametros totales | 12B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | OptiQ mixta 8/16 bits: 104 capas en 16 bits sin perdida + 224 capas en 8 bits (group_size=64); 8,97 bpw de asignacion, 9,967 bpw efectivos con escalas y sesgos; sin pesos por debajo de 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards) + optiq_vision.safetensors (sidecar BF16 de 105 MB); libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12.000 millones de parametros sobre la arquitectura gemma4_unified, con una ventana de contexto de 262K tokens. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si lista las fuentes de datos empleadas: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. Esta combinacion sugiere un entrenamiento orientado a tres ejes: conocimiento de seguridad, trayectorias agenticas multi-paso y formato de function calling.

La innovacion tecnica destacable de este repositorio concreto es el proceso de cuantizacion OptiQ, realizado con mlx-optiq mediante el metodo static, target-bits 8.5, candidate-bits 8,16 y group-size 64. El algoritmo asigna 16 bits sin perdida a 104 capas consideradas sensibles y 8 bits a las 224 restantes, logrando un equilibrio entre fidelidad y tamano. No se mencionan en la informacion disponible detalles sobre RLHF, DPO ni sobre tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ciberseguridad: auditoria de codigo, identificacion de vulnerabilidades, generacion de pruebas de concepto (PoC) y propuestas de parches endurecidos.
- Soporte nativo de tool calling mediante la etiqueta tool_call, con paridad del 100% (8/8) frente al modelo BF16 segun el autor.
- Capacidades agenticas: el modelo base fue entrenado con trayectorias de agente (cx-cmu/agent_trajectories), lo que habilita razonamiento multi-paso y uso de herramientas.
- Modo de pensamiento configurable mediante la opcion enable_thinking del chat template (las etiquetas think pueden activarse o desactivarse).
- Capacidad de vision: el repositorio incluye un sidecar optiq_vision.safetensors en BF16, lo que indica soporte multimodal heredado del modelo base.
- Orientacion uncensored: el autor reporta 6/6 en auditoria de seguridad sin rechazos, es decir, el modelo responde a peticiones de seguridad ofensiva dentro de contextos autorizados.
- Multilingue: limitado a ingles segun el campo language de la model card.

## Casos de uso

- Auditoria de codigo en produccion: el modelo puede analizar rutas y funciones (por ejemplo, una ruta Flask con subprocess.check_output y shell=True) y devolver un payload de PoC junto con una version corregida, gracias a su entrenamiento en seguridad y su contexto de 262K tokens para revisar modulos completos.
- Pentesting asistido: generacion de vectores de ataque, comandos y scripts de explotacion en entornos de prueba autorizados, con la ventaja de ejecutarse localmente en un Mac sin enviar datos sensibles a la nube.
- Respuesta a incidentes (blue team): analisis de trazas, logs y artefactos para identificar indicadores de compromiso, aprovechando la ventana de contexto larga para procesar grandes volumenes de evidencia en una sola pasada.
- Agente de seguridad con tool calling: integracion en pipelines donde el modelo invoca herramientas (escaneos, consultas a bases de datos de vulnerabilidades, ejecucion de comandos controlados) mediante el formato tool_call nativo, con paridad total respecto al modelo sin cuantizar.
- Formacion y CTF: generacion de retos, pistas y explicaciones tecnicas para entrenamiento en ciberseguridad, ejecutable en hardware de consumo Apple.
- Asistente de desarrollo seguro en local: revision de pull requests y sugerencias de hardening en el flujo de trabajo del desarrollador, desplegable con mlx_lm.server como endpoint compatible con la API de OpenAI en 127.0.0.1:8080.
- Investigacion en seguridad: experimentacion con modelos uncensored para estudiar comportamientos ofensivos y defensivos en entornos controlados, con la ventaja de que todo el procesamiento ocurre en la maquina local.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones locales del autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=False, temp=0.0):

| Metrica | OptiQ-8bit (este repo) | OptiQ-6bit | BF16 |
|---|---|---|---|
| Tamano en disco | 13,94 GiB | 10,93 GiB | 22,21 GiB |
| Tiempo de carga | 3,15 s | 3,12 s | 5,19 s |
| Velocidad de prefill | 192,58 tok/s | 190,19 tok/s | 134,42 tok/s |
| Velocidad de generacion | 19,76 tok/s | 24,96 tok/s | 12,66 tok/s |
| Memoria unificada pico | 15,07 GB | 11,86 GB | 24,03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision en tool_call nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 15,07 GB en pico para esta cuantizacion de 8 bits; el autor la describe como build para Macs de 24-32 GB o mas.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las mediciones se realizaron en un M1 Max de 64 GB.
- No es compatible con GPU NVIDIA ni con CUDA: el formato MLX esta disenado exclusivamente para Apple Silicon.
- Despliegue: mlx-lm >= 0.32.2 (requisito explicito del autor), con comandos mlx_lm.generate para inferencia puntual y mlx_lm.server para un endpoint compatible con la API de OpenAI.
- Rendimiento medido: 19,76 tok/s de generacion y 192,58 tok/s de prefill en M1 Max; el rendimiento variara segun el chip concreto.
- Alternativa de menor huella: el build OptiQ-6bit ocupa 10,93 GiB y 11,86 GB de pico, con 24,96 tok/s, a costa de menor fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-OptiQ-8bit (este) | 12B denso | 262K | MLX safetensors 8/16 bits | Apache-2.0 | 15,07 GB pico, 19,76 tok/s en M1 Max |
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | 12B denso | 262K | MLX safetensors 6/16 bits | Apache-2.0 | 11,86 GB pico, 24,96 tok/s en M1 Max |
| Styx-12B-CyberAgent-MLX-bf16 | 12B denso | 262K | MLX safetensors BF16 | Apache-2.0 | 24,03 GB pico, 12,66 tok/s en M1 Max |
| Styx-12B-CyberAgent (base) | 12B denso | 262K | safetensors | Apache-2.0 | Modelo original sin cuantizar; formato no MLX |

La informacion disponible no incluye comparaciones con modelos de otros autores de la misma categoria (por ejemplo, otros asistentes de ciberseguridad de 12B). Los unicos comparables documentados son las variantes del mismo autor.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Orientacion uncensored: el modelo responde a peticiones de seguridad ofensiva sin rechazos, lo que exige controles de acceso y uso estrictamente autorizado. El autor lo restringe a auditoria autorizada, pentesting, respuesta a incidentes, CTF e investigacion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar PoCs, comandos o parches plausibles pero incorrectos; toda salida debe validarse en un entorno de pruebas aislado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el entrenamiento con datasets de seguridad puede reforzar sesgos propios del dominio.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon con mlx-lm >= 0.32.2; no es desplegable en CUDA, ROCm ni en servidores x86 convencionales.
- Fecha de creacion del repositorio (2026-12-04) y cero descargas: no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados por el autor.
- La cuantizacion mixta puede degradar capacidades no evaluadas en la model card (por ejemplo, vision o razonamiento matematico), ya que solo se verificaron auditoria de seguridad y tool calling.
- El contexto de 262K tokens consume memoria adicional durante la inferencia; el pico de 15,07 GB medido no refleja necesariamente escenarios con prompts muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Variante 6 bits: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Variante BF16: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
