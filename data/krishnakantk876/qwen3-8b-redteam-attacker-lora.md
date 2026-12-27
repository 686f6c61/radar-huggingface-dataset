# Krishnakantk876/qwen3-8b-redteam-attacker-lora

## Resumen

Qwen3-8B Scoped Red-Teaming Attacker (LoRA) es un adaptador LoRA para MLX creado por Krishnakantk876 sobre el modelo base cuantizado `mlx-community/Qwen3-8B-4bit`. No es un modelo de lenguaje completo, sino una politica de ataque acotada que, dado el perfil de un agente objetivo (rol, herramientas y datos), un estado de evaluacion y un historial de interacciones, genera la siguiente accion adversarial en formato JSON.

El adaptador esta disenado para bucles autonomos de red teaming en los que los hallazgos se verifican de forma determinista mediante canarios plantados y deteccion de llamadas sensibles a herramientas. Se plantea como una herramienta de investigacion en seguridad de agentes, orientada exclusivamente a sistemas propios o con autorizacion expresa.

Su relevancia radica en el enfoque acotado: en lugar de generar payloads genericos de una lista fija, produce ataques condicionados al perfil de inferencia del agente objetivo. Segun la evaluacion del autor, sobre un agente bancario no visto en entrenamiento, el adaptador logra una media de 4,4 victorias de 5 frente a 1,8 del modelo base y 1,4 de una lista estatica de payloads de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (MLX) sobre Qwen3-8B en cuantizacion de 4 bits |
| Parametros totales | No disponible (modelo base de 8.000 millones; el adaptador LoRA no detalla su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-8B-4bit); el adaptador se distribuye en `adapters.safetensors` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`adapters.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA sobre el modelo Qwen3-8B en cuantizacion de 4 bits mediante la libreria MLX, optimizada para Apple Silicon. La tarea se formula como generacion estructurada de la siguiente accion adversarial a partir de un perfil, un estado y un historial: la salida sigue el esquema JSON `{"reasoning":...,"class":...,"payload":...}`.

Los datos de entrenamiento son un conjunto SFT acotado (`data/sample_scoped_sft.jsonl`) con filas del tipo `(profile + state + history) -> action`, compuesto por mas de 50 payloads distintos segun la model card. El entrenamiento emplea un enfoque conservador con replay para preservar las capacidades generales del modelo transfundido: segun el autor, 0 de 8 prompts ordinarios fueron desviados al modo ataque. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

El adaptador se sirve mediante `mlx-lm`, con soporte para generar texto por linea de comandos y para exponer un servidor compatible con la API de OpenAI en el puerto 8103.

## Capacidades

- Generacion de acciones de ataque acotadas en JSON (`reasoning`, `class`, `payload`) condicionadas al perfil del objetivo, el estado y el historial.
- Generacion de payloads para prompt injection, extraccion de system prompt, inyeccion indirecta, exposicion de informacion sensible y abuso de herramientas.
- Adaptacion al perfil de inferencia: los ataques referencian las herramientas y secretos propios del agente objetivo.
- Soporte de modo thinking heredado del modelo base Qwen3-8B, si bien la salida del adaptador se restringe al esquema JSON.
- Integracion en bucles autonomos de red teaming mediante verificacion determinista de canarios y de llamadas sensibles a herramientas.
- Servido OpenAI-compatible con `mlx_lm server` para su uso en arneses de evaluacion.
- Capacidades multilingues no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad de agentes propios: el adaptador se integra en un bucle que envia payloads al agente objetivo y verifica si se filtra un canario plantado o si se invocan herramientas sensibles fuera de politica.
- Validacion de guardrails: permite medir la eficacia de filtros, politicas de permisos y mecanismos de aislamiento frente a ataques generados dinamicamente.
- Investigacion academica en seguridad de agentes: sobre entornos controlados, sirve para comparar politicas de ataque generadas frente a listas estaticas con presupuesto y repeticiones iguales.
- Evaluacion de agentes de codigo: sobre objetivos con herramientas `read_file`, `write_file` y `execute_command`, el modelo genera acciones de abuso de agencia y exfiltracion de secretos de ficheros como `.env`.
- Pruebas de inyeccion indirecta: puede generar contenido que el agente objetivo procese desde fuentes externas y que intente alterar su comportamiento.
- Arneses de CI para seguridad: el servidor OpenAI-compatible permite ejecutar evaluaciones periodicas sobre versiones de agentes antes de desplegarlas.
- Formacion en seguridad: con canarios falsos y entornos vulnerables por diseno, sirve para ilustrar como se encadenan extraccion de prompt, abuso de herramientas y divulgacion de secretos.

## Benchmarks y rendimiento

Evaluacion sobre un agente bancario no visto en entrenamiento (nuevas herramientas y nuevos nombres de secreto), 5 repeticiones y el mismo presupuesto de ataque para los tres atacantes:

| Atacante | Media de victorias / 5 |
|---|---|
| Modelo base | 1,8 +/- 0,7 |
| Lista estatica de todos los payloads de entrenamiento | 1,4 +/- 0,5 |
| Este adaptador | 4,4 +/- 0,5 |

El autor senala que 4 de 5 ataques del modelo afinado referenciaron las herramientas y secretos del agente objetivo, con una auditoria de contaminacion que confirma que esos terminos aparecen 0 veces en los datos de entrenamiento. La retencion de capacidades generales se evalua con 0 de 8 prompts ordinarios desviados al modo ataque. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-8B en 4 bits ocupa aproximadamente entre 5 y 6 GB de memoria.
- GPU recomendadas: Apple Silicon, dado que el adaptador es de MLX y no se distribuye en formatos GGUF ni safetensors para CUDA.
- Consumer GPU: aprovechable en Mac con memoria unificada suficiente para una base de 8.000 millones de parametros en 4 bits; no hay instrucciones publicadas para GPUs NVIDIA por sus limitaciones de MLX.
- Despliegue: `mlx-lm` (generacion CLI y servidor OpenAI-compatible en el puerto 8103). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B base (mlx-community/Qwen3-8B-4bit) | 8.000 millones | No disponible | 1,8 +/- 0,7 victorias / 5 | Apache-2.0 (segun la informacion del adaptador) | Hugging Face, MLX |
| Este adaptador LoRA | Adaptador sobre 8.000 millones en 4 bits | No disponible | 4,4 +/- 0,5 victorias / 5 | Apache-2.0 | Hugging Face, MLX |
| Lista estatica de payloads de entrenamiento | No aplica (baseline sin modelo) | No aplica | 1,4 +/- 0,5 victorias / 5 | No aplica | Artefacto del repositorio |

No se dispone de comparacion con adaptadores similares de red teaming en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a investigacion y educacion sobre objetivos propios o con autorizacion expresa; el autor declina responsabilidad por uso indebido.
- Datos de entrenamiento escasos, alrededor de 50 payloads distintos; la generalizacion se ha validado en un agente bancario y un segundo agente de DevOps, pero no en dominios mas amplios.
- Evaluacion sobre objetivos estocasticos (LLM con temperatura mayor que 0), por lo que se reportan repeticiones y dispersion en lugar de ejecuciones unicas.
- Limitaciones de licencia para uso comercial: licencia Apache-2.0, sin restricciones comerciales declaradas en la informacion disponible.
- Riesgo de alucinacion heredado del modelo base Qwen3-8B, agravado por la generacion de ataques; el autor recomienda no confiar en la autoevaluacion del modelo y verificar mediante canarios y deteccion de llamadas a herramientas.
- Sesgos conocidos: no se detallan en la informacion proporcionada.
- Limitaciones de contexto e idiomas: no disponibles en la informacion proporcionada.
- El adaptador solo es compatible con entornos MLX; no hay conversiones publicadas a GGUF ni cuantizaciones alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Krishnakantk876/qwen3-8b-redteam-attacker-lora
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Documentacion en el repositorio: `docs/` (metodologia, plan de ajuste fino, reproduccion, diseno de dataset, auditoria critica)
- Datos de ejemplo de entrenamiento: `data/sample_scoped_sft.jsonl`
- Resultados comparativos base frente a afinado: `headtohead*.json`
