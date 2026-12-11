# binga/Qwen3-4B-Instruct-2507

## Resumen

Qwen3-4B-Instruct-2507 es un modelo de lenguaje causal de 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. Se trata de la version actualizada de la variante "no-thinking" de la familia Qwen3, publicada en julio de 2025, y sustituye al Qwen3-4B original en tareas de instruccion general. El modelo prescinde por completo del modo de razonamiento extendido: no genera bloques con etiquetas think en su salida, lo que simplifica su integracion en pipelines de produccion donde la latencia y la predictibilidad importan mas que el razonamiento deliberativo.

La arquitectura es un transformer decoder-only con 36 capas y atencion con query grouping (GQA) de 32 cabezas para Q y 8 para KV. El contexto nativo alcanza los 262.144 tokens, una cifra notable para un modelo de este tamano. El repositorio aqui descrito (`binga/Qwen3-4B-Instruct-2507`) es una copia server-side sin modificar del modelo oficial de Qwen, mantenida por el equipo MenInBlack para garantizar la reproducibilidad de sus ejecuciones en la competicion White Circle Halo.

Su relevancia actual radica en que ofrece un rendimiento en conocimiento, razonamiento y agente que supera ampliamente al Qwen3-4B anterior y se acerca a modelos mucho mas grandes, manteniendo un coste de inferencia bajo (4B parametros, 3.6B sin embeddings) y una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativo |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el ecosistema soporta GGUF/AWQ via herramientas externas) |
| Idiomas soportados | no disponible de forma explicita; la model card menciona mejoras en cobertura multilingue de cola larga |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atencion GQA (32 cabezas de query, 8 de key/value), 4.0B parametros totales y 3.6B sin contar embeddings. Emplea preentrenamiento seguido de post-entrenamiento (SFT y alineamiento), aunque la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. La innovacion principal respecto al Qwen3-4B original es la eliminacion del modo thinking: el modelo solo opera en modo no-thinking y no requiere el parametro `enable_thinking=False`, lo que reduce la sobrecarga de plantillas y simplifica el despliegue.

Las mejoras declaradas por el equipo Qwen incluyen un salto sustancial en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de una mejor alineacion con preferencias subjetivas en tareas abiertas y una comprension de contexto largo de 256K tokens. No se especifican en la informacion disponible detalles sobre el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y comprension lectora en modo no-thinking, sin bloques de razonamiento extendido.
- Razonamiento logico y matematico: resultados destacados en AIME25 (47.4), HMMT25 (31.0) y ZebraLogic (80.2).
- Generacion de codigo: LiveCodeBench v6 (35.1) y MultiPL-E (76.8).
- Conocimiento general y cientifico: MMLU-Pro (69.6), GPQA (62.0), SuperGPQA (42.8).
- Tool calling y function calling: BFCL-v3 (61.9), con soporte para agentes multi-paso.
- Razonamiento agentico en entornos simulados: TAU1-Retail (48.7), TAU1-Airline (32.0), TAU2-Retail (40.4), TAU2-Airline (24.0).
- Capacidades multilingues: MultiIF (69.0), MMLU-ProX (61.6), INCLUDE (60.1), PolyMATH (31.1).
- Contexto largo: comprension nativa de hasta 262.144 tokens.
- Alineacion conversacional: IFEval (83.4), Arena-Hard v2 (43.4), Creative Writing v3 (83.5), WritingBench (83.4).
- No soporta vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historiales extensos gracias a su ventana de 262.144 tokens, permitiendo incluir manuales de producto o transcripciones completas sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y buenos resultados en LiveCodeBench y MultiPL-E, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests unitarios.
- Agentes autonomos de tareas administrativas: sus resultados en TAU1/TAU2 (retail y airline) lo hacen adecuado para flujos de reserva, gestion de pedidos y consultas transaccionales con llamadas a APIs.
- Analisis de documentos largos: resumen y extraccion de informacion en contratos, informes o expedientes de hasta 256K tokens, sin necesidad de chunking agresivo.
- Asistente de escritura y contenido creativo: Creative Writing v3 (83.5) y WritingBench (83.4) respaldan su uso en redaccion de marketing, guiones y textos abiertos.
- Tutoria y resolucion de problemas matematicos: AIME25 (47.4) y PolyMATH (31.1) lo hacen util para asistentes educativos que explican paso a paso sin modo thinking.
- Traduccion y atencion multilingue: con MultiIF (69.0) y MMLU-ProX (61.6), puede desplegarse en soporte al cliente en varios idiomas.
- Despliegue en entornos con recursos limitados: sus 4B parametros permiten servir el modelo en una sola GPU consumer o incluso en CPU con cuantizacion, manteniendo contexto largo.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, salvo indicacion):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B non-thinking | Qwen3-4B non-thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | 83.4 |
| BFCL-v3 | 53.0 | 58.6 | 57.6 | 61.9 |
| TAU1-Retail | 23.5 | 38.3 | 24.3 | 48.7 |
| TAU1-Airline | 14.0 | 18.0 | 16.0 | 32.0 |
| TAU2-Retail | - | 31.6 | 28.1 | 40.4 |
| TAU2-Airline | - | 18.0 | 12.0 | 24.0 |
| TAU2-Telecom | - | 18.4 | 17.5 | 13.2 |
| MultiIF | 60.7 | 70.8 | 61.3 | 69.0 |
| MMLU-ProX | 56.2 | 65.1 | 49.6 | 61.6 |
| INCLUDE | 58.6 | 67.8 | 53.8 | 60.1 |
| PolyMATH | 15.6 | 23.3 | 16.6 | 31.1 |

Ademas, la model card del repositorio de binga reporta resultados de sus propias adaptaciones sobre esta base: en AuthorizationPairs (1.794 items, prompt de razonamiento) la base obtiene 79.4%, con SFT 80.0% y RL 80.4%; en UltraTerminal agent (50 tareas x 8) la base obtiene 1/400 y con RL 18/400.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 para los 4.0B parametros; en cuantizacion de 8 bits alrededor de 4-5 GB; en 4 bits alrededor de 2.5-3 GB (estimaciones teoricas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues de produccion con contexto largo; RTX 4090, RTX 3090 y A10G para inferencia en FP16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12-16 GB o mas en cuantizacion; en 4 bits puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1), TGI (la model card incluye el tag text-generation-inference), llama.cpp y Ollama mediante conversion a GGUF (no confirmado en la informacion).
- Contexto largo: para 262.144 tokens se requiere atencion con memoria KV considerable; en GQA con 8 cabezas KV, el coste de KV cache es moderado pero exige GPUs con 40-80 GB para contextos maximos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | AIME25 | BFCL-v3 | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 4.0B | 262.144 | 69.6 | 47.4 | 61.9 | Apache-2.0 |
| Qwen3-4B (non-thinking) | 4.0B | 262.144 | 58.0 | 19.1 | 57.6 | Apache-2.0 |
| Qwen3-30B-A3B (non-thinking) | 30B totales / 3B activos | 262.144 | 69.1 | 21.6 | 58.6 | Apache-2.0 |
| GPT-4.1-nano | no disponible | no disponible | 62.8 | 22.7 | 53.0 | propietaria |

El modelo supera a su predecesor Qwen3-4B en practicamente todos los benchmarks y se acerca al Qwen3-30B-A3B en conocimiento y agente, con la ventaja de ser un modelo denso de 4B mas sencillo de servir. Frente a GPT-4.1-nano, ofrece mejores resultados en la mayoria de las categorias evaluadas y una licencia abierta.

## Limitaciones y advertencias

- No dispone de modo thinking: no puede activar razonamiento extendido, lo que puede penalizar en tareas que requieren cadenas de razonamiento muy largas.
- Rendimiento inferior al Qwen3-30B-A3B en algunos benchmarks de agente (TAU2-Telecom: 13.2 frente a 18.4) y en Aider-Polyglot (12.9 frente a 24.4).
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en conocimiento de cola larga y datos posteriores al corte de entrenamiento.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Idiomas soportados no declarados explicitamente; el rendimiento multilingue es inferior al Qwen3-30B-A3B en MultiIF, MMLU-ProX e INCLUDE.
- Contexto nativo de 262.144 tokens: usar contextos maximos incrementa el coste de memoria KV y puede degradar la calidad en tareas de recuperacion precisa.
- Licencia Apache-2.0 permisiva para uso comercial, pero el repositorio de binga es una copia no oficial; para produccion conviene referenciar el repositorio oficial de Qwen.
- Requiere transformers >=4.51.0; versiones anteriores fallan con `KeyError: 'qwen3'`.
- No soporta vision ni audio.

## Enlaces

- Repositorio Hugging Face (copia de binga): https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv): https://arxiv.org/abs/2505.09388
- Adapter SFT de autorizacion: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Adapter RL de autorizacion: https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Adapter RL de UltraTerminal: https://huggingface.co/binga/qwen3-4b-ultraterminal-rl
