# j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Onyx-12B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion mixta de precision (8/16 bits) del modelo denso j4n4/Onyx-12B-CyberAgent, un modelo de 12B parametros de la familia gemma4_unified especializado en ciberseguridad (red team, blue team, pentesting y auditoria de seguridad). Lo desarrolla el usuario j4n4 y esta empaquetado especificamente para Apple Silicon mediante la libreria mlx y la herramienta mlx-optiq.

El modelo resuelve el problema de ejecutar un modelo de 12B con contexto de 262K tokens en equipos Mac de gama alta (24-32 GB o mas) manteniendo una fidelidad casi identica al BF16 original: asigna 104 capas sensibles a 16 bits sin perdida y 224 capas a 8 bits con group_size=64, resultando en 8,97 bits por peso. Segun el autor, alcanza un 100% de paridad en auditoria de seguridad y en tool calling nativo respecto al modelo BF16.

Es relevante ahora porque permite desplegar localmente un asistente de seguridad ofensiva/defensiva con capacidades de agente y function calling en hardware de consumo Apple, sin depender de servicios en la nube, con una huella en disco de 13,94 GiB y un pico de memoria unificada de 15,07 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified) |
| Parametros totales | 11.907.350.272 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Mixta OptiQ 8/16 bits (8,97 bpw; capas a 8-bit con group_size=64 y capas sensibles a BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards + sidecar optiq_vision.safetensors de 105 MB en BF16), libreria mlx |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia gemma4_unified con aproximadamente 12B parametros y una ventana de contexto de 262K tokens. El modelo base Onyx-12B-CyberAgent fue afinado sobre los datasets Vyber07/cyber-security (contenido de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agente) y NousResearch/hermes-function-calling-v1 (function calling). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta version es la cuantizacion OptiQ generada con mlx-optiq (metodo static, target-bits 8.5, candidate-bits 8 y 16, group-size 64). El algoritmo asigna de forma selectiva 16 bits a 104 capas consideradas sensibles y 8 bits a las 224 restantes, logrando un equilibrio entre tamano y fidelidad. Incluye un sidecar de vision en BF16 (optiq_vision.safetensors) y es compatible con mlx-lm >= 0.32.2 sin modificaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo de hasta 262K tokens.
- Razonamiento orientado a ciberseguridad: auditoria de codigo, analisis de vulnerabilidades, red team y blue team.
- Tool calling y function calling nativo (verificado 8/8 en las pruebas del autor).
- Comportamiento de agente con razonamiento multi-paso (entrenado sobre trayectorias de agente).
- Generacion de payloads de prueba de concepto (PoC) y propuestas de parches de endurecimiento.
- Capacidades de vision mediante el sidecar optiq_vision.safetensors.
- Modo de razonamiento configurable mediante etiquetas think (desactivable con enable_thinking=false).
- Modelo sin censura (uncensored) segun los tags del autor.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Auditoria de seguridad de codigo en local: el modelo puede analizar rutas y funciones vulnerables (por ejemplo, uso de subprocess con shell=True) y devolver un payload PoC junto con una correccion endurecida, ejecutandose integramente en el Mac del analista.
- Pentesting asistido: generacion de cargas de prueba y tecnicas de explotacion en entornos autorizados, aprovechando el entrenamiento especifico en red team.
- Respuesta a incidentes (blue team): analisis de trazas y artefactos con contexto largo de 262K tokens para correlacionar eventos de multiples fuentes en una sola ventana.
- Agente autonomo de seguridad con tool calling: integracion en flujos donde el modelo invoca herramientas (escaneos, consultas a APIs, ejecucion de scripts) mediante function calling nativo con paridad del 100% respecto a BF16.
- Entrenamiento y retos CTF: generacion de escenarios, pistas y soluciones para formacion en captura de la bandera, sin dependencia de la nube.
- Servidor local compatible con OpenAI: despliegue con mlx_lm.server para exponer el modelo en 127.0.0.1:8080 e integrarlo en herramientas existentes que usen la API de OpenAI.
- Analisis de documentos e imagenes de seguridad: uso del sidecar de vision para interpretar capturas, diagramas de red o paneles de alertas.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=false, temp=0.0):

| Metrica | OptiQ-8bit (este repo) | OptiQ-6bit | BF16 |
|---|---|---|---|
| Tamano en disco | 13,94 GiB | 10,93 GiB | 22,21 GiB |
| Tiempo de carga | 3,55 s | 3,10 s | 4,86 s |
| Velocidad de prefill | 154,01 tok/s | 157,46 tok/s | 136,94 tok/s |
| Velocidad de generacion | 20,30 tok/s | 24,77 tok/s | 12,85 tok/s |
| Memoria unificada pico | 15,07 GB | 11,86 GB | 24,03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: aproximadamente 15,07 GB de pico en la configuracion verificada; se recomienda un Mac con 24-32 GB o mas para margen operativo.
- Espacio en disco: 13,94 GiB para los pesos.
- GPU recomendadas: Apple Silicon (M1 Max 64 GB verificado por el autor); previsiblemente compatible con M2/M3/M4 Pro, Max y Ultra con memoria suficiente.
- No esta pensado para GPU NVIDIA ni consumer GPU de PC: el formato es MLX y requiere Apple Silicon.
- Despliegue: mlx-lm >= 0.32.2 (CLI mlx_lm.generate) y servidor compatible con OpenAI mediante mlx_lm.server.
- Latencia y throughput medidos: 154,01 tok/s de prefill y 20,30 tok/s de generacion en M1 Max 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | 12B | 262K | MLX safetensors (8/16-bit mixto) | Apache-2.0 | 20,30 tok/s, 15,07 GB RAM, 100% tool calling |
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit | 12B | 262K | MLX safetensors (6-bit) | Apache-2.0 | 24,77 tok/s, 11,86 GB RAM, menor fidelidad |
| Onyx-12B-CyberAgent-MLX-bf16 | 12B | 262K | MLX safetensors (BF16) | Apache-2.0 | 12,85 tok/s, 24,03 GB RAM, referencia sin perdida |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria (ciberseguridad, 12B, Apple Silicon) dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha verificado calidad en castellano ni en otros idiomas.
- Modelo sin censura (uncensored): puede generar contenido ofensivo o peligroso; su uso debe limitarse a auditoria autorizada, pentesting con permiso, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de PoCs o parches que pueden ser incorrectos o inseguros si se aplican sin revision.
- Los benchmarks de paridad (6/6 y 8/8) son pruebas internas del autor, no evaluaciones academicas independientes.
- Restriccion de plataforma: el formato MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA ni en CPU convencional sin conversion.
- La cuantizacion mixta puede degradar sutilmente capacidades no cubiertas por las pruebas del autor (vision, razonamiento largo, contextos proximos a 262K).
- Aunque la licencia es Apache-2.0, el uso de contenido de ciberseguridad ofensiva puede estar sujeto a legislacion local; verificar el marco legal antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante 6-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Variante BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
