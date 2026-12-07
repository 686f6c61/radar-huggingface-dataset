# j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Onyx-12B-CyberAgent-MLX-OptiQ-6bit es una cuantizacion mixta de precision (OptiQ) del modelo denso Onyx-12B-CyberAgent, un modelo de 12B parametros construido sobre la arquitectura `gemma4_unified` y especializado en tareas de ciberseguridad ofensiva y defensiva (red-team, blue-team, pentesting y auditoria de seguridad). El autor de la cuantizacion es j4n4, y el resultado esta empaquetado especificamente para Apple Silicon mediante la libreria MLX, con el objetivo declarado de ser el build portatil mas rapido para Macs con 16-24 GB de memoria unificada.

La relevancia de esta ficha reside en su estrategia de cuantizacion: en lugar de aplicar un unico ancho de bits a todas las capas, OptiQ asigna 16 bits (BF16) a 11 capas sensibles, 8 bits a 101 capas y 6 bits (con `group_size=64`) a 216 capas, sin usar ningun peso a 4 bits. El resultado ocupa 10,93 GiB en disco y, segun el autor, mantiene cero perdida de calidad frente al BF16 sin perdida en dos pruebas concretas (auditoria de seguridad y tool calling nativo).

El modelo soporta un contexto de 262K tokens, capacidades de tool calling y un modo de razonamiento desactivable mediante etiquetas think, y se distribuye bajo licencia Apache-2.0. Esta pensado exclusivamente para ingles y para ejecucion local en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `gemma4_unified` |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | OptiQ mixta: 16-bit BF16 (11 capas), 8-bit (101 capas), 6-bit con group_size=64 (216 capas); 6,55 bpw de asignacion, 7,794 bpw efectivos; sin pesos a 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards) + `optiq_vision.safetensors` BF16 sidecar (105 MB); libreria MLX |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 11,9B parametros basado en la arquitectura `gemma4_unified`, con una ventana de contexto de 262K tokens. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base; unicamente lista los datasets asociados: `Vyber07/cyber-security`, `cx-cmu/agent_trajectories` y `NousResearch/hermes-function-calling-v1`. Estos apuntan a un entrenamiento orientado a contenido de seguridad, trayectorias de agentes y function calling, respectivamente. No se especifica si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica de este repositorio concreto no esta en el entrenamiento sino en la cuantizacion. OptiQ (herramienta `mlx-optiq`) realiza una asignacion estatica de bits por capa (`--method static --target-bits 6.5 --candidate-bits 6,8,16 --group-size 64`), preservando a 16 bits las capas identificadas como sensibles y comprimiendo el resto. El resultado es compatible al 100% con `mlx-lm >= 0.32.2` sin parches. Ademas, el modelo conserva un sidecar de vision en BF16, lo que sugiere capacidades multimodales heredadas del modelo base.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad: analisis de vulnerabilidades, redaccion de PoCs, auditoria de codigo y respuestas de incidentes.
- Tool calling / function calling nativo, con una precision declarada de 8/8 en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el dataset de trayectorias de agentes.
- Modo de razonamiento configurable mediante etiquetas think (desactivable con `enable_thinking=False`).
- Capacidad de vision heredada (sidecar `optiq_vision.safetensors`), aunque la model card no detalla su alcance.
- Modelo sin censura (`uncensored`) en el dominio de seguridad, orientado a auditoria autorizada.
- Multilingue: solo ingles.

## Casos de uso

- Auditoria de codigo de seguridad: el modelo puede recibir fragmentos de codigo (por ejemplo, una ruta Flask con `subprocess.check_output` y `shell=True`) y devolver el analisis de la vulnerabilidad, un payload de prueba de concepto y una correccion endurecida, tal como muestra el ejemplo de la model card.
- Pentesting asistido en local: al ejecutarse en un Mac con MLX, permite trabajar con material sensible sin enviar datos a servicios en la nube, lo que encaja con requisitos de confidencialidad en pruebas de intrusion.
- Respuesta a incidentes: con 262K tokens de contexto, puede procesar logs extensos, trazas y volcados de configuracion en una sola pasada para correlacionar indicadores de compromiso.
- Agentes de seguridad automatizados: su tool calling nativo permite orquestar llamadas a escaneres, APIs de SIEM o scripts de enumeracion dentro de flujos multi-paso.
- Formacion y CTF: entorno local sin censura para generar retos, explicar tecnicas y practicar escenarios ofensivos/defensivos en maquinas de laboratorio.
- Servidor compatible con OpenAI en local: mediante `mlx_lm.server` se puede exponer el modelo en `127.0.0.1:8080` e integrarlo en herramientas existentes que consuman la API de OpenAI.
- Analisis de configuraciones y politicas: revisar ficheros de infraestructura (Terraform, Kubernetes, IAM) en busca de malas practicas de seguridad aprovechando el contexto largo.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con `mlx-lm 0.32.2` (`enable_thinking=False`, `temp=0.0`):

| Metrica | OptiQ-6bit (este repo) | OptiQ-8bit | BF16 |
|---|---|---|---|
| Tamano en disco | 10,93 GiB | 13,94 GiB | 22,21 GiB |
| Tiempo de carga | 3,10 s | 3,55 s | 4,86 s |
| Velocidad de prefill | 157,46 tok/s | 154,01 tok/s | 136,94 tok/s |
| Velocidad de generacion | 24,77 tok/s | 20,30 tok/s | 12,85 tok/s |
| Memoria unificada pico | 11,86 GB | 15,07 GB | 24,03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada para inferencia: aproximadamente 11,86 GB en pico segun el autor, con un peso en disco de 10,93 GiB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El modelo no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs con 16 GB de memoria unificada segun el autor (build disenado para el rango 16-24 GB), aunque con 16 GB el margen es ajustado; 24 GB o mas es lo recomendable.
- Despliegue: `mlx-lm >= 0.32.2` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Rendimiento de referencia en M1 Max 64 GB: 24,77 tok/s de generacion y 157,46 tok/s de prefill. En chips inferiores (M1/M2 base) se espera un throughput menor, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit (este) | 11,9B | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | 11,9B | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| Onyx-12B-CyberAgent-MLX-bf16 | 11,9B | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| Onyx-12B-CyberAgent (base) | 11,9B | 262K | safetensors | Apache-2.0 | Hugging Face |

Las tres variantes comparten arquitectura, contexto y licencia; difieren en tamano, velocidad y consumo de memoria, con la OptiQ-6bit como la mas ligera y rapida de las tres segun los datos del autor. No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria de ciberseguridad y hardware Apple.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Modelo sin censura (`uncensored`) en dominio de seguridad: su uso esta restringido a auditoria autorizada, pentesting, respuesta a incidentes, CTF y research. El uso ofensivo no autorizado queda fuera del proposito declarado y puede tener implicaciones legales.
- Riesgo de alucinacion inherente a modelos de 12B: las PoCs, payloads y correcciones generadas deben validarse manualmente antes de aplicarse en produccion.
- Los benchmarks de calidad (6/6 en auditoria y 8/8 en tool calling) son pruebas internas del autor con un conjunto muy reducido de casos; no constituyen una evaluacion exhaustiva.
- Exclusivo para Apple Silicon y MLX: no se puede desplegar en infraestructura NVIDIA/CUDA ni en servidores x86 convencionales.
- Con 16 GB de memoria unificada el margen es escaso; otras aplicaciones en el mismo Mac pueden provocar presion de memoria.
- La licencia Apache-2.0 permite uso comercial, pero el caracter sin censura del modelo traslada al usuario la responsabilidad sobre el uso y el cumplimiento normativo.
- No se detallan sesgos conocidos ni la composicion exacta del dataset de entrenamiento, lo que limita la evaluacion de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante OptiQ-8bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
