# j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16

## Resumen

Flux-35B-A3B-CyberAgent-MLX-bf16 es la distribucion en formato MLX BF16 sin perdida del modelo Flux-35B-A3B-CyberAgent, un ajuste fino de Qwen4-35B-A3B orientado a ciberseguridad y a la orquestacion autonoma de herramientas (tool calling). El modelo combina una arquitectura MoE (mixture of experts) con 35,04B de parametros en el backbone de lenguaje y 3B activos por token, a la que se anaden una tabla N-gram Engram de 20,48B parametros, un codificador de vision de 0,45B y una cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa. En total suma 56,82B de parametros logicos.

El modelo esta publicado por el usuario j4n4 y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime oMLX. Su rasgo mas distintivo es la posibilidad de descargar la tabla N-gram a SSD mediante memory-mapping, lo que reduce la RAM residente de 105,87 GiB a unos 67,72 GiB, y el uso de la cabeza MTP como borrador para decodificacion especulativa.

La relevancia de esta variante radica en que ofrece precision BF16 completa (16,000 bpw, sin perdida por cuantizacion) sobre un modelo multimodal con capacidades de agente, manteniendo un pipeline image-text-to-text y licencia Apache 2.0. Esta orientado a entornos de desarrollo y pruebas en hardware Apple, no a despliegues en GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con tabla N-gram Engram, torre de vision y cabeza MTP |
| Parametros totales | 56,82B (35,04B backbone + 20,48B N-gram + 0,45B vision + 0,86B MTP) |
| Parametros activos | 3B en el backbone MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin perdida (esta variante); la familia incluye oQ8e, oQ6e, oQ5e y oQ4e |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 22 shards y 1508 tensores |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo 3B parametros se activan por token sobre un backbone de 35,04B. Sobre esa base, el ajuste fino incorpora una tabla N-gram PLE/Engram de 20,48B parametros logicos que actua como memoria de n-gramas y que puede descargarse a SSD. Ademas incluye una torre de vision de 0,45B (lo que habilita el pipeline image-text-to-text) y una cabeza Lightning MTP de 0,86B que sirve como modelo borrador para decodificacion especulativa multi-token.

La variante MLX-bf16 es una conversion sin perdida: la model card indica "qwen4_exp sanitized, zero quantization loss" y una precision efectiva de 16,000 bpw tanto global como en el backbone de lenguaje. El checkpoint ocupa 113,68 GB en disco (105,87 GiB) distribuidos en 22 shards. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre un backbone MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision de 0,45B.
- Tool calling y function calling, orientado a flujos de agente autonomo segun los tags del modelo.
- Razonamiento multi-paso y orquestacion de agentes (tag "agent").
- Especializacion en ciberseguridad (tag "cybersecurity").
- Decodificacion especulativa mediante la cabeza Lightning MTP.
- Memoria de n-gramas (Engram) con posibilidad de offload a SSD.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de seguridad asistido: el modelo puede procesar capturas o diagramas de red junto con texto para apoyar tareas de triaje en entornos de ciberseguridad, aprovechando su ajuste especifico y la entrada multimodal.
- Agente autonomo de herramientas: al soportar tool calling, puede encadenar llamadas a APIs y ejecutar flujos multi-paso en pipelines de automatizacion.
- Desarrollo y pruebas en Apple Silicon: con oMLX y offload de la tabla N-gram a SSD, permite ejecutar un modelo de 56,82B en equipos con unos 68 GiB de RAM residente, util para prototipado local.
- Asistente de documentacion tecnica con imagenes: la torre de vision permite describir diagramas, capturas de pantalla o esquemas junto a texto explicativo.
- Generacion de codigo en contextos de seguridad: util para redactar scripts de analisis o revision de configuraciones, integrable en flujos de trabajo de desarrollo.
- Evaluacion de modelos multimodales en local: sirve como banco de pruebas para comparar precision BF16 frente a las variantes cuantizadas oQ8e/oQ6e/oQ5e/oQ4e de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM residente: aproximadamente 67,72 GiB con offload de la tabla N-gram a SSD en oMLX; 105,87 GiB sin offload.
- Almacenamiento: checkpoint de 113,68 GB en disco (22 shards).
- Hardware objetivo: Apple Silicon (tag "apple-silicon"); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en configuraciones de Apple Silicon de gama alta con memoria unificada suficiente (por encima de 64 GiB para el modo con offload).
- Despliegue: runtime oMLX (`omlx serve ... --port 8000`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se recomienda activar Lightning MTP para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-MLX-bf16 | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX (oMLX) |
| Flux-35B-A3B-CyberAgent (base) | 56,82B totales / 3B activos | no disponible | Apache 2.0 | Transformers BF16 + MTP |
| Flux-35B-A3B-CyberAgent-MLX-oQ8e | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX cuantizado (oQ8e) + MTP |
| Flux-35B-A3B-CyberAgent-MLX-oQ4e | 56,82B totales / 3B activos | no disponible | Apache 2.0 | MLX cuantizado (oQ4e) + MTP |

Las alternativas de la misma categoria (mismo tamano o tarea) fuera de esta familia no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita la planificacion de despliegues con requisitos de ventana larga o multilingues.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- El offload de la tabla N-gram a SSD depende de oMLX y del rendimiento del almacenamiento NVMe; el rendimiento puede degradarse si el SSD es lento.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4 y de los datos de ajuste antes de un uso comercial en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- Modelo base Transformers BF16 + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Variante MLX oQ8e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- Variante MLX oQ6e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- Variante MLX oQ5e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- Variante MLX oQ4e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
