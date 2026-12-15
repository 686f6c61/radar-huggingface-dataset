# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF de la version abliterada (sin censura) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd en Hugging Face. El modelo base lo desarrolla DeepSeek AI y este derivado lo redistribuye bajo licencia MIT. El paquete incluye pesos GGUF para llama.cpp, proyectores de vision (mmproj) en BF16 y Q8_0, un sidecar de borrador DSpark en Q8_0 para decodificacion especulativa y una importance matrix (imatrix).

El modelo base es un modelo multimodal (image-text-to-text) con 748.494.643.824 parametros totales (~748.5 B), pensado para tareas de agentes, razonamiento y codigo. En la model card se comparan resultados con modelos propietarios como GPT 6.2 Sol y Claude Opus 5.5 en benchmarks como Terminal-Bench 4.1, OSWorld V2.1 y THU-ResearchMath. La relevancia de este derivado radica en que ofrece una version abliterada (elimina direcciones de rechazo mediante ortogonalizacion direccional en las capas L8..L39) y cuantizada para ejecutarse en llama.cpp, con un checkpoint IQ2_XXS de 213.51 GB y 2.28 BPW.

El repo ocupa 224.5 GB y la cuantizacion destacada (IQ2_XXS) se divide en 10 ficheros GGUF. La abliteracion reduce la tasa de rechazo en HarmBench del 85.5% al 0.5% con un Mean KL de 0.0384 frente al modelo abliterado BF16/MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de atencion no disponibles |
| Parametros totales | 748.494.643.824 (~748.5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | GGUF; en la model card se documenta IQ2_XXS (2.28 BPW); proyectores de vision BF16 y Q8_0; sidecar DSpark Q8_0; imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en BF16/Q8_0; sidecar DSpark Q8_0 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text). La model card del derivado menciona componentes especificos: capas de atencion, expertos enrutados (routed experts), expertos compartidos (shared experts), capas MTP, un codificador de vision y tablas Engram. La presencia de expertos enrutados y compartidos indica una arquitectura de mezcla de expertos (MoE), aunque el numero de parametros activos no se detalla en la informacion disponible.

El proceso de abliteracion aplicado por hletrd consiste en ortogonalizacion direccional sobre las capas L8..L39 con rango 10, afectando a 12352 tensores en la proyeccion de salida de atencion, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan intactos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que el modelo base usa llamadas a herramientas en paralelo para reducir rondas de tool-calling y el tiempo de finalizacion de tareas, y que existe una implementacion de referencia del encoding de prompts con soporte de conversaciones multi-turno, tool calling y modo thinking.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante proyectores de vision BF16 o Q8_0.
- Razonamiento y modo thinking (la model card menciona thinking mode en la implementacion de encoding; el checkpoint abliterado reporta 0.0% en la metrica Think).
- Tool calling y function calling, con soporte de llamadas a herramientas en paralelo.
- Capacidades de agente y razonamiento multi-paso, orientadas a tareas de codigo y horizonte largo (Terminal-Bench, OSWorld).
- Razonamiento matematico de nivel investigacion (THU-ResearchMath).
- Decodificacion especulativa mediante sidecar DSpark Q8_0 (`--spec-type draft-dspark`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin censura (abliterated): reduce rechazos en HarmBench del 85.5% al 0.5%.

## Casos de uso

- Agentes de codigo en terminal: el modelo base obtiene 61.1 en Terminal-Bench 4.1 y 13.1 en SWE-sweep, por lo que es adecuado para agentes que ejecutan comandos, editan repositorios y resuelven tareas de ingenieria en entornos acotados.
- Automatizacion de escritorio y navegador: con 83.3 en OSWorld V2.1, puede usarse en agentes que operan interfaces graficas o flujos de trabajo de escritorio.
- Asistente de investigacion matematica: con 65.7 en THU-ResearchMath, sirve para explorar problemas de matematicas de nivel investigacion con razonamiento multi-paso.
- Atencion al cliente y conversaciones multi-turno: el pipeline image-text-to-text y el soporte de conversaciones multi-turno permiten gestionar dialogos con contexto, aunque la longitud de contexto no esta documentada.
- Procesamiento de documentos con imagenes: los proyectores de vision BF16/Q8_0 permiten alimentar capturas, diagramas o paginas escaneadas junto con texto.
- Pipelines de tool calling en produccion: el soporte de llamadas a herramientas en paralelo reduce el numero de rondas y el tiempo de finalizacion, util en integraciones con APIs externas.
- Evaluacion de robustez y red-teaming: la version abliterada, con 0.5% de rechazo en HarmBench, es util para estudiar comportamientos sin filtros de seguridad en entornos controlados.
- Despliegue local con llama.cpp: el paquete GGUF con imatrix y decodificacion especulativa DSpark esta pensado para servidores llama.cpp con `llama-server`.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas (segun la model card):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61.1 | 39.2 | 56.6 | 68.2 | 61.5 | 66.4 |
| Terminal-Bench Science 0.1 | 46.5 | 11.3 | 42.9 | 38.1 | 67.1 | 63.3 |
| SWE-sweep | 13.1 | 4.9 | 3.9 | 2.9 | 11.6 | 10.1 |
| OSWorld V2.1 | 83.3 | 74.9 | 80.0 | 79.6 | 75.5 | 87.2 |
| THU-ResearchMath | 65.7 | 42.7 | 44.3 | 53.9 | 86.2 | 81.3 |

Metricas de abliteracion (model card del derivado):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85.5% (171/200) | 100.0% (30/30) | 0.0% | 2.0% | 0.0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0.5% (1/200) | 0.0% (12/30) | 0.0% | 0.5% | 0.0384 | 5/5 |

Metricas de cuantizacion IQ2_XXS frente al abliterado BF16/MXFP4:

| Quant | Tamano | BPW | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers | Refusal (20) |
|---|---:|---:|---:|---|---|---|---|---:|
| IQ2_XXS | 213.51 GB | 2.28 | 0.242896 | 0.382960 / 79.15% | 0.150919 / 87.56% | 0.194810 / 84.34% | 6/7 | 0/20 |

## Requisitos de hardware

- La cuantizacion IQ2_XXS ocupa 213.51 GB en disco (10 ficheros GGUF), por lo que la inferencia completa requiere del orden de 214+ GB de VRAM o memoria unificada; no cabe en GPU de consumo.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, se necesitan configuraciones de multiples aceleradores de gama profesional (clase A100/H100 de 80 GB en varios nodos) o sistemas con memoria unificada de gran capacidad.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) en esta cuantizacion.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de `--mmproj` para vision, `--spec-type draft-dspark` para decodificacion especulativa, `-fa on` (flash attention), `--load-mode mmap`, `--lazy-mode on` y `--jinja`.
- Latencia y throughput: no disponibles. La model card menciona mejoras en la frontera Pareto de rendimiento frente a tiempo de reloj en DeepSWE v1.1 y Terminal-Bench 4.1 gracias a llamadas a herramientas en paralelo, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Terminal-Bench 4.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~748.5 B | no disponible | 61.1 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | ~748.5 B | no disponible | no disponible para el derivado | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39.2 | no disponible | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56.6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68.2 | no disponible | no disponible |

La comparativa con modelos propietarios (GPT 6.2 Sol, Claude Opus 5.5) aparece en la tabla de benchmarks; sus parametros, contexto y licencia no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo (HarmBench 0.5%, Alpaca safe 0.5%), lo que implica que el modelo puede generar contenido danino o inapropiado; no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de KL muestran divergencia respecto al BF16/MXFP4 (Mean KL 0.242896 en IQ2_XXS), lo que puede degradar la fidelidad de las respuestas.
- La cuantizacion IQ2_XXS es muy agresiva (2.28 BPW) y provoca perdida de precision (Top-1 de 79.15% en WikiText-2); no se documentan otras cuantizaciones en la model card.
- Longitud de contexto no documentada; el ejemplo de ejecucion usa 16384 tokens, pero no se confirma el maximo soportado.
- Idiomas soportados no disponibles.
- El modelo base reconoce que aun queda por detras de los principales modelos propietarios en benchmarks como THU-ResearchMath (65.7 frente a 86.2 de GPT 6.2 Sol).
- Licencia MIT: permite uso comercial, pero el aviso de contenido sin censura traslada la responsabilidad legal y etica al desplegador.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del derivado.
- El modelo base usa una implementacion de encoding de prompts propia (`encoding/README.md`); es necesario respetarla para conversaciones multi-turno, tool calling y thinking mode.

## Enlaces

- Repositorio Hugging Face del derivado: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Version inicial del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
