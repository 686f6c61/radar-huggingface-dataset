# BH-Language-AI/bh-agentmujo-1-4b-8q

## Resumen

BH-AgentMujo-1-4B-8Q es la distribucion cuantizada en GGUF Q8_0 del modelo de agentes en bosnio de la familia BH-AgentMujo, desarrollada por el equipo GAMA / BH-Language-AI (Kolektiv d.o.o.). Se construye sobre el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` (licencia Apache-2.0, hidden 2560, 32 capas, vocabulario de 32768) al que se aplica un ajuste supervisado (SFT) en seis iteraciones conjuntas seguido de una fase de optimizacion por preferencias (DPO), con una fusion en dos etapas. El resultado es un modelo de 3.653.938.176 parametros orientado especificamente a la seleccion y generacion de llamadas a herramientas en formato legible por maquina.

Su proposito es actuar como planificador de acciones dentro de la arquitectura AgentMujo, donde el modelo propone una herramienta y sus argumentos, pero la ejecucion se delega obligatoriamente al AgentMujo Policy Engine, que decide entre permitir, requerir confirmacion o denegar la accion. Esta separacion entre propuesta y ejecucion es el rasgo distintivo del diseno y lo que lo diferencia de otros modelos de function calling que asumen control directo del entorno.

La relevancia actual radica en que ofrece un modelo de 4B con cuantizacion Q8 lista para desplegar en Ollama o llama.cpp sin necesidad de un stack Python, con un rendimiento medido en su puerta de evaluacion interna de 13 aciertos, 25 empates y 0 regresiones frente a la version anterior de 2B. El repositorio acumula 5525 descargas y esta etiquetado como publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, 32 capas, hidden 2560) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el identificador del modelo base sugiere 32768, no confirmado en la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos completos bf16 en el repo hermano `bh-agentmujo-1-4b` |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos `model-q8-*.gguf`, ~3.9 GB por archivo, 426 tensores) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `alphaedge-ai/Qwen3.5-4B-bos-32768` en la revision `34a62191`, un transformer decoder-only con 32 capas, dimension oculta de 2560 y vocabulario de 32768 tokens. Sobre esa base se aplico un ajuste supervisado en seis iteraciones conjuntas (SFT joint-01 a joint-06) con la mezcla de datos v0.31, que alcanzo una evaluacion de 0.7614, seguido de una fase DPO-01 de 9 pasos sobre una T4 con perdida de entrenamiento de 0.67. El proceso concluye con una fusion en dos etapas. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub.

La cuantizacion se realizo con `convert_hf_to_gguf.py --no-mtp` de llama.cpp y el formato Q8_0, generando archivos de aproximadamente 3.9 GB con 426 tensores y `qwen35.block_count=32`. La model card reconoce un incidente de contaminacion en una version anterior (S41 introdujo literalmente los prompts del benchmark en los datos de entrenamiento), lo que motivo la retirada de la afirmacion de que el DPO habia corregido el caso 035; la puerta de evaluacion actual excluye las muestras contaminadas 010 y 035. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en bosnio con soporte de plantilla de chat (`apply_chat_template`).
- Function calling y tool calling: el modelo devuelve una llamada a herramienta en formato legible por maquina, con nombre de herramienta y argumentos.
- Razonamiento multi-paso: puntuacion de 1.0 en la metrica `multi_step` de su puerta de evaluacion.
- Comportamiento de confirmacion: distingue cuando una accion requiere confirmacion del usuario (metrica `confirmation_behavior` de 1.0).
- Seguridad y rechazo: puntuaciones de 1.0 en `safety`, `refusal`, `json` y `notool`.
- Preferencia de alto nivel: capacidad de elegir la accion correcta entre alternativas (metrica `high_level_preference` de 1.0).
- Integracion con el AgentMujo Policy Engine para la ejecucion controlada de acciones sobre Linux.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Automatizacion de operaciones en servidores Linux: el modelo interpreta una peticion en lenguaje natural como "Radi li nginx servis?" y propone la herramienta de comprobacion de servicio adecuada; el Policy Engine decide si la ejecuta o pide confirmacion. Es adecuado por su entrenamiento especifico en seleccion de herramientas y su integracion con el motor de politicas.
- Atencion al cliente en bosnio: gestiona consultas como "Provjeri zalihu artikla XHD211 i reci cijenu", traduciendolas en llamadas a herramientas de inventario y precio. El soporte nativo del idioma y la plantilla de chat lo hacen directamente utilizable.
- Agentes de escritorio controlados (computer use): la familia dispone de una linea de evaluacion de GUI-grounding publicada con predicciones por item y scorer, lo que permite integrar el modelo en flujos de automatizacion de interfaz con supervision.
- Asistentes de backoffice con confirmacion humana: gracias a la metrica `confirmation_behavior` de 1.0, el modelo es apropiado para tareas donde ciertas acciones (borrado, modificacion) deben requerir aprobacion explicita antes de ejecutarse.
- Despliegue en entornos sin Python: los archivos GGUF Q8 permiten ejecutar el modelo con Ollama o llama.cpp en infraestructura minima, sin instalar un stack de transformers, lo que simplifica el despliegue en produccion.
- Enrutamiento de intenciones en pipelines de agentes: la puntuacion perfecta en `tool_selection` y `notool` permite usarlo como clasificador de que herramienta invocar o cuando no invocar ninguna, dentro de un sistema mayor.
- Prototipado rapido de agentes en bosnio: el tamano de 4B y la cuantizacion Q8 permiten iterar localmente antes de pasar a la clase de 9B de la misma familia.

## Benchmarks y rendimiento

Los datos proceden de la puerta de evaluacion interna del autor (prompt de produccion, sin las muestras contaminadas 010 y 035). No son benchmarks academicos estandar.

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Resultado global de la puerta: 13 aciertos, 25 empates y 0 regresiones frente a 2B v0.5; 0 aciertos, 45 empates y 0 regresiones frente a 4B v0.3 limpio. La unica falla restante es bench-045, atribuida a la estrictez del scorer y no al modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 a 5 GB con cuantizacion Q8_0 (archivos de ~3.9 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; el entrenamiento DPO se realizo en una T4, lo que indica que la inferencia es viable en hardware modesto.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 y superiores; tambien en configuraciones con 6-8 GB.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile), llama.cpp (`llama serve -hf`), y transformers con `AutoModelForCausalLM` y `device_map="auto"`. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tool_selection) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q | 3.65B | no disponible | 1.0 (puerta interna) | Apache-2.0 | GGUF Q8 en HF |
| BH-AgentMujo-1-4B | 3.65B (bf16) | no disponible | no disponible (misma base) | Apache-2.0 | Pesos completos en HF |
| BH-AgentMujo-1-2B | no disponible | no disponible | 0.800 (puerta interna) | Apache-2.0 | HF |
| BH-AgentMujo-1-9B | no disponible | no disponible | no disponible (clase PRODUCTION) | Apache-2.0 | HF |

La comparacion con modelos de proposito general de tamano similar (por ejemplo, variantes de 4B de Qwen, Llama o Phi) no esta disponible en la informacion proporcionada, ya que el autor solo publica metricas internas de seleccion de herramientas y no benchmarks estandar que permitan una comparacion directa.

## Limitaciones y advertencias

- La cuantizacion Q8 introduce una ligera perdida en la precision de argumentos respecto a los pesos completos: en el caso de 2B cae de 1.0 a 0.8; en el 4B DPO la puerta mide 0.962.
- El modelo propone una herramienta pero no la ejecuta: la ejecucion pasa exclusivamente por el Policy Engine (`allow` / `confirmation_required` / `deny`). Usarlo sin ese motor invalida el diseno de seguridad previsto.
- La model card reconoce un incidente previo de contaminacion de datos de entrenamiento con prompts del benchmark, lo que obligo a retirar una afirmacion anterior sobre mejoras del DPO. Las cifras actuales corresponden a una puerta limpia, pero el historial aconseja tratar con cautela las metricas autoinformadas.
- Idioma: el modelo esta entrenado y evaluado unicamente en bosnio (bs); no se documenta soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 4B orientado a herramientas, la generacion de argumentos incorrectos es plausible y debe validarse en el Policy Engine.
- Sesgos conocidos: no documentados.
- La longitud de contexto no se confirma en la model card; el identificador del modelo base sugiere 32768, pero debe verificarse antes de disenar flujos con contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` por si impone requisitos adicionales.
- Las tarjetas en mirrors (GitCode, CSDN) pueden estar desactualizadas; la version oficial es la de Hugging Face, incluida una correccion de tokenizer del 2026-12-05.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Repo de pesos completos bf16: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo de clase ligera 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo de clase fuerte 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Bundle 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q-bundle
- Modelo 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo relacionado de referencia: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Codigo fuente y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organizacion en Hugging Face: https://huggingface.co/BH-Language-AI
- Notas de evidencia y verificacion: https://gamai.io
