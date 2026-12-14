# ITLL/GLM-4.7-Flash

## Resumen

GLM-4.7-Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo GLM (Z.ai / Zhipu AI), distribuido en el Hub por el usuario ITLL bajo licencia MIT. Con 31.221.488.576 parámetros totales según los metadatos del Hub, se presenta como un modelo de la clase 30B-A3B, es decir, aproximadamente 30 mil millones de parámetros totales con unos 3 mil millones activos por token. Su proposito es ofrecer un equilibrio entre rendimiento y eficiencia para despliegues ligeros, compitiendo directamente con alternativas de su misma categoria como Qwen3-30B-A3B-Thinking-2507 o GPT-OSS-20B.

El modelo esta orientado a tareas de razonamiento, codigo y uso agentico, con soporte declarado de modo thinking, tool calling y ventanas de contexto muy amplias (hasta 131.072 tokens de generacion segun los parametros de evaluacion de la model card). Su relevancia actual radica en que combina resultados competitivos en benchmarks de razonamiento matematico (AIME 25: 91,6), conocimiento (GPQA: 75,2) y tareas agenticas (SWE-bench Verified: 59,2; τ²-Bench: 79,5) con un coste de inferencia reducido gracias a su naturaleza MoE.

La ficha se basa en la informacion disponible en el Hub y en la model card publicada. No se dispone de detalles adicionales sobre la composicion exacta del dataset de entrenamiento ni sobre el proceso de alineacion, por lo que esos puntos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo glm4_moe_lite) |
| Parametros totales | 31.221.488.576 (31,2B) |
| Parametros activos | ~3B (clase 30B-A3B, segun model card) |
| Longitud de contexto | Hasta 131.072 tokens de generacion (segun parametros de evaluacion); longitud de contexto de entrada no especificada |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

GLM-4.7-Flash emplea una arquitectura Transformer con mezcla de expertos (MoE), identificada en el Hub con la clase `glm4_moe_lite`. La model card indica que se trata de un modelo 30B-A3B, lo que implica aproximadamente 30 mil millones de parametros totales con unos 3 mil millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamano equivalente. El repositorio ocupa 62,5 GB, coherente con pesos en bf16 para un modelo de ~31B parametros.

La model card menciona soporte para decodificacion especulativa mediante MTP (Multi-Token Prediction) en vLLM y EAGLE en SGLang, lo que sugiere que el modelo incorpora cabezas de prediccion multi-token para acelerar la generacion. Tambien se menciona un "Preserved Thinking mode" para tareas agenticas multi-turno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El informe tecnico citado (arXiv:2508.06471) corresponde a GLM-4.5, no especificamente a GLM-4.7-Flash.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico avanzado (AIME 25: 91,6).
- Razonamiento cientifico y de conocimiento general (GPQA: 75,2).
- Generacion y comprension de codigo (LCB v6: 64,0; SWE-bench Verified: 59,2).
- Soporte de tool calling / function calling, con parsers dedicados (`glm47`) en vLLM y SGLang.
- Soporte de agentes y razonamiento multi-paso (τ²-Bench: 79,5; BrowseComp: 42,8).
- Modo thinking con "Preserved Thinking mode" para tareas agenticas multi-turno.
- Capacidad de navegacion web agentica (segun resultados en BrowseComp).
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo obtiene 91,6 en AIME 25 y 75,2 en GPQA, por lo que es adecuado para tutoria, resolucion de problemas y verificacion de razonamientos en entornos educativos o de investigacion.
- Generacion de codigo en produccion: con 64,0 en LCB v6 y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches.
- Agentes de ingenieria de software: su 59,2 en SWE-bench Verified y el modo thinking preservado lo hacen apto para tareas de resolucion de issues en repositorios reales con multiples pasos.
- Atencion al cliente automatizada: la ventana de generacion de hasta 131.072 tokens permite gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos.
- Navegacion web agentica: su 42,8 en BrowseComp indica capacidad para tareas de busqueda y extraccion de informacion en entornos web, util en pipelines de investigacion o monitorizacion.
- Despliegue ligero en infraestructura propia: al ser un MoE 30B-A3B con licencia MIT, puede servirse en vLLM o SGLang con paralelismo tensorial (tp-size 4) y decodificacion especulativa, reduciendo costes frente a modelos densos de tamano similar.
- Evaluacion de agentes multi-turno: el soporte de τ²-Bench con modo thinking preservado lo hace util para construir y evaluar sistemas agenticos en dominios como retail, telecom o aerolineas.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Parametros de evaluacion indicados: temperatura 1,0, top-p 0,95 y max new tokens 131.072 para la mayoria de tareas; temperatura 0,7, top-p 1,0 y 16.384 tokens para Terminal Bench y SWE-bench Verified; temperatura 0 y 16.384 tokens para τ²-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,5 GB de pesos, mas overhead de KV cache; se recomienda al menos 80 GB en configuracion de un solo nodo con tensor parallelism.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con tensor-parallel-size 4 segun los comandos de ejemplo de la model card.
- En GPUs consumer: no cabe en una unica RTX 4090 (24 GB) en bf16; seria necesario cuantizar o usar multiples GPUs, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: vLLM (rama principal, con `--speculative-config.method mtp`), SGLang (con `--speculative-algorithm EAGLE`), y transformers (requiere instalar desde el repositorio git de Hugging Face).
- Para GPUs Blackwell en SGLang se indica usar `--attention-backend triton --speculative-draft-attention-backend triton`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 25 | GPQA | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| GLM-4.7-Flash | 31,2B totales / ~3B activos | Hasta 131.072 tokens de generacion | 91,6 | 75,2 | 59,2 | MIT | Hugging Face (ITLL/GLM-4.7-Flash) |
| Qwen3-30B-A3B-Thinking-2507 | ~30B totales / ~3B activos | No disponible | 85,0 | 73,4 | 22,0 | No disponible | No disponible |
| GPT-OSS-20B | ~20B | No disponible | 91,7 | 71,5 | 34,0 | No disponible | No disponible |

GLM-4.7-Flash destaca en tareas agenticas y de ingenieria de software (SWE-bench Verified, τ²-Bench, BrowseComp) frente a las alternativas comparadas, mientras que en codigo puro (LCB v6) queda ligeramente por detras de Qwen3-30B-A3B-Thinking-2507.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de conocimiento abierto (HLE: 14,4, relativamente bajo).
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo original `zai-org/GLM-4.7-Flash` y las condiciones de los servicios API de Z.ai.
- El repositorio es una redistribucion por parte del usuario ITLL (0 descargas, 1 like en el momento de la consulta); conviene verificar la integridad de los pesos frente al repositorio oficial.
- Requiere versiones muy recientes de transformers, vLLM o SGLang (ramas principales o builds nocturnos), lo que puede complicar despliegues en entornos con versiones fijadas.
- No se dispone de informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni sobre el comportamiento del modelo en GPUs consumer.
- La model card no detalla el proceso de alineacion ni las limitaciones de seguridad; se recomienda evaluacion propia antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/GLM-4.7-Flash
- Repositorio oficial (GLM-4.5): https://github.com/zai-org/GLM-4.5
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico (GLM-4.5): https://arxiv.org/abs/2508.06471
- Documentacion API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat GLM-4.7: https://chat.z.ai
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Discord de la comunidad: https://discord.gg/QR7SARHRxK
