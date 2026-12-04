# j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Lynx-E4B-CyberAgent-MLX-OptiQ-6bit es una cuantizacion de precision mixta en formato MLX del modelo j4n4/Lynx-E4B-CyberAgent, un modelo especializado en ciberseguridad construido sobre la arquitectura Gemma-4 E4B. Lo publica el usuario j4n4 y esta disenado especificamente para ejecutarse en Apple Silicon, con el objetivo de ofrecer un despliegue de borde rapido y ligero en equipos con 16 GB de memoria unificada. El modelo base combina 8.000 millones de parametros totales con 4.500 millones efectivos y una ventana de contexto de 128K tokens.

La relevancia de esta version radica en su estrategia de cuantizacion OptiQ, calibrada mediante divergencia KL por capa en BF16 exacto sobre las 343 capas lineales del transformer. El resultado asigna 16 bits a las 35 capas mas sensibles, 8 bits a 72 capas y 6 bits a las 236 restantes, alcanzando 6,59 bits por peso en las capas lineales y un peso en disco de 10,69 GiB. Segun el autor, mantiene un comportamiento practicamente sin perdidas respecto a BF16 en tareas de auditoria de seguridad y en el uso nativo de tool calling.

El modelo esta orientado a casos de red team, blue team, pentesting y auditoria de seguridad, e incluye un sidecar multimodal de vision y audio en BF16. Se distribuye bajo licencia Apache-2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4 E4B) con modulos de vision y audio |
| Parametros totales | 8.000 millones |
| Parametros activos | 4.500 millones efectivos |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Precision mixta OptiQ 6/8/16 bits (6,59 bpw en capas lineales); sin pesos de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); compatible con mlx-lm >= 0.32.2 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma-4 E4B, un transformer con 8.000 millones de parametros totales y 4.500 millones efectivos, lo que sugiere un diseno con parametros compartidos o activacion parcial. La ventana de contexto alcanza los 128K tokens. El modelo base Lynx-E4B-CyberAgent fue ajustado sobre los datasets Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que explica su orientacion a tareas de seguridad, trayectorias de agente y function calling. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

La innovacion tecnica principal de esta version es el proceso de cuantizacion OptiQ, realizado con la herramienta mlx-optiq mediante el comando `--target-bits 6.5 --candidate-bits 6,8,16 --group-size 64`. El autor aplico un perfilado de sensibilidad por capa basado en divergencia KL en BF16 exacto sobre las 343 capas lineales, preservando a 16 bits las 35 mas sensibles y manteniendo los Per-Layer Embeddings en BF16 completo. El resultado es un modelo de 10,69 GiB en disco, con un sidecar multimodal de vision y audio tambien en BF16, plenamente compatible con mlx-lm estandar.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat.
- Razonamiento orientado a ciberseguridad: auditoria de codigo, identificacion de vulnerabilidades y propuesta de mitigaciones.
- Tool calling nativo mediante la etiqueta `<|tool_call>`, con una precision reportada del 100% (8 de 8) en las pruebas del autor.
- Comportamiento de agente y razonamiento multi-paso, derivado del entrenamiento sobre trayectorias de agente.
- Capacidades multimodales de vision y audio a traves del sidecar BF16 incluido.
- Modo de pensamiento configurable mediante la opcion `enable_thinking` de la plantilla de chat.
- Modelo sin censura (uncensored) orientado a tareas de seguridad ofensiva y defensiva autorizadas.
- Soporte de function calling estructurado compatible con el esquema de Hermes.

## Casos de uso

- Auditoria de codigo de seguridad: el modelo analiza rutas y funciones (por ejemplo, una ruta Flask con `subprocess.check_output` y `shell=True`) y devuelve una prueba de concepto de explotacion junto con una correccion endurecida, aprovechando su entrenamiento especifico en seguridad.
- Pentesting asistido: genera payloads y tecnicas de explotacion en entornos de prueba autorizados, con contexto de 128K tokens para manejar bases de codigo extensas.
- Respuesta a incidentes: resume trazas y artefactos de un incidente y propone pasos de contencion, apoyandose en el modo de agente multi-paso.
- Formacion CTF: sirve como asistente interactivo para resolver retos de captura de la bandera, con capacidad de razonar sobre binarios y scripts.
- Integracion en pipelines de CI/CD: mediante tool calling nativo, puede invocarse como paso de revision de seguridad que consulta herramientas externas y devuelve resultados estructurados.
- Asistente local en portatiles Mac: al ejecutarse en 10,69 GB de memoria unificada, permite desplegar un asistente de seguridad sin conexion en un MacBook de 16 GB, util para trabajo de campo o entornos aislados.
- Servidor local compatible con OpenAI: con `mlx_lm.server` se expone una API local que puede integrarse en herramientas existentes que consuman el formato OpenAI.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, `enable_thinking=False` y decodificacion greedy estricta (`temp=0.0`):

| Metrica | OptiQ-6bit (este repo) | OptiQ-8bit | BF16 |
|---|---|---|---|
| Tamano en disco | 10,69 GiB | 11,76 GiB | 13,93 GiB |
| Tiempo de carga | 2,79 s | 3,11 s | 3,64 s |
| Velocidad de prefill | 506,03 tok/s | 497,87 tok/s | 444,85 tok/s |
| Velocidad de generacion | 48,35 tok/s | 43,44 tok/s | 29,21 tok/s |
| Memoria unificada pico | 10,69 GB | 11,81 GB | 15,03 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Auditoria de seguridad (`temp=0.0`) | 5/6 (83,3%) | 4/6 (66,7%) | 5/6 (83,3%) |
| Precision nativa `<|tool_call>` | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 10,69 GB en pico para la version de 6 bits, segun medicion del autor en M1 Max.
- Cabe en un MacBook con 16 GB de memoria unificada, que es el objetivo declarado del autor.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra). No es compatible con CUDA ni con GPU NVIDIA, ya que el formato es MLX.
- Despliegue mediante `mlx-lm >= 0.32.2`, tanto en CLI (`mlx_lm.generate`) como en servidor compatible con OpenAI (`mlx_lm.server`).
- Rendimiento de referencia en M1 Max 64 GB: 48,35 tok/s de generacion y 506,03 tok/s de prefill.
- No se dispone de datos de latencia o throughput en otros chips Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-OptiQ-6bit | 8,0B totales / 4,5B efectivos | 128K | 10,69 GiB | Apache-2.0 | MLX, Apple Silicon |
| Lynx-E4B-CyberAgent-MLX-OptiQ-8bit | 8,0B totales / 4,5B efectivos | 128K | 11,76 GiB | Apache-2.0 | MLX, Apple Silicon |
| Lynx-E4B-CyberAgent-MLX-bf16 | 8,0B totales / 4,5B efectivos | 128K | 13,93 GiB | Apache-2.0 | MLX, Apple Silicon |

Las tres variantes comparten arquitectura, contexto y licencia; difieren en cuantizacion, tamano y velocidad. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo sin censura (uncensored): puede generar contenido ofensivo o peligroso. Debe usarse exclusivamente en contextos de seguridad autorizados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en detalles tecnicos de explotacion o en referencias a vulnerabilidades concretas.
- El autor advierte de posibles bucles en literales numericos con decodificacion greedy pura (`temp=0.0`) en la arquitectura de 4,5B efectivos; recomienda muestreo entre 0,2 y 0,5.
- Los benchmarks de auditoria de seguridad se basan en conjuntos muy pequenos (6 y 8 casos), por lo que su valor estadistico es limitado.
- Compatibilidad restringida a Apple Silicon y a mlx-lm >= 0.32.2; no funciona en CUDA, ROCm ni en llama.cpp/Ollama con el formato MLX.
- Aunque la licencia es Apache-2.0, el uso ofensivo sin autorizacion expresa del objetivo puede ser ilegal; el autor limita el uso responsable a auditoria autorizada, pentesting, respuesta a incidentes, CTF y research.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante 8 bits: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
