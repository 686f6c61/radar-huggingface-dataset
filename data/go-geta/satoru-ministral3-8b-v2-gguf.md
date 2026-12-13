# go-geta/satoru-ministral3-8b-v2-GGUF

## Resumen

Satoru-ministral3-8b-v2-GGUF es un modelo de 8.489.553.920 parametros publicado por el usuario go-geta, obtenido mediante post-entrenamiento con LoRA SFT del modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Su proposito no es la generacion de texto general, sino actuar como "escritor de memoria" dentro del sistema de agentes satoru v2: tras una sesion de programacion, lee la sesion y emite operaciones JSON (entity, set, retract, event, link, merge, expire, none) sobre un almacen SQLite append-only, de modo que una sesion futura pueda recuperar el contexto relevante.

El modelo se entreno en el marco de la White Circle Halo Competition, y el adaptador LoRA original (go-geta/satoru-ministral3-8b-v2-lora, checkpoint 194) fue la submission oficial; este repositorio GGUF se publico despues de la fecha limite. El archivo disponible es model-Q4_K_M.gguf (4.84 GiB), convertido con llama.cpp y acompanado del tokenizer.json y chat_template.jinja del release base.

Su relevancia practica reside en el salto de calidad medido: la exactitud de memoria end-to-end pasa de 0.361 en el modelo base a 0.945 con el adaptador, y los escritos que fallan al aplicarse caen del 71.9% al 2.2%. Es, por tanto, una pieza especializada de infraestructura de memoria para agentes, no un modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistralai Ministral-3-8B-Instruct-2512) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Q4_K_M.gguf, 4.84 GiB) mas tokenizer.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de aproximadamente 8.500 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA en el entorno Halo, alcanzando el checkpoint 194 del adaptador go-geta/satoru-ministral3-8b-v2-lora. Posteriormente el adaptador se fusiono en los pesos base y se convirtio a GGUF con llama.cpp, generando el archivo Q4_K_M que se distribuye en este repositorio.

El entrenamiento esta orientado a una tarea muy concreta: dada la transcripcion de una sesion de programacion, producir un conjunto de operaciones JSON sobre un store SQLite append-only. Los datos de entrenamiento se publican en el dataset go-geta/satoru-memory-data-v2. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El modelo espera el prompt de escritor propio de satoru; otros prompts no han sido probados.

## Capacidades

- Generacion de operaciones de memoria estructuradas en JSON: entity, set, retract, event, link, merge, expire y none.
- Lectura y resumen de sesiones de programacion para extraer hechos que una sesion futura necesitara.
- Escritura sobre un almacen SQLite append-only mediante operaciones que se aplican o se descartan.
- Integracion como servidor MCP en 127.0.0.1:7272 a traves de la herramienta satoru.
- Orientacion a agentes y flujos multi-paso dentro del sistema satoru v2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Memoria persistente entre sesiones de programacion: tras cada sesion, el modelo lee la transcripcion y emite operaciones sobre SQLite para que la siguiente sesion recupere decisiones, entidades y cambios de estado; su exactitud end-to-end de 0.945 lo hace fiable para esta tarea.
- Servidor MCP local para agentes de codigo: se despliega con `satoru start` y expone la escritura de memoria en 127.0.0.1:7272, integrándose en clientes compatibles con MCP.
- Registro de decisiones de arquitectura: el modelo puede emitir operaciones de tipo event y link para trazar que se decidio, cuando y en relacion con que entidades del proyecto.
- Depuracion de memoria de agentes: al generar operaciones tipadas y verificables, permite auditar que hechos se almacenan, cuales se retractan y cuales expiran, con una tasa de fallo de aplicacion del 3.4% en Q4_K_M.
- Prototipado de sistemas de memoria para agentes en local: al ser un GGUF Q4_K_M de 4.84 GiB, se puede ejecutar en hardware de consumo y probar el ciclo completo de memoria sin infraestructura cloud.
- Investigacion sobre extraccion de hechos en dominios tecnicos: sirve como referencia de un modelo pequeno especializado en convertir transcripciones en operaciones estructuradas, comparable contra el base (0.361 de exactitud).

## Benchmarks y rendimiento

| Metrica | Base | Adaptador (vLLM) | Q4_K_M (mistral.rs 0.9.5, seed 0) |
|---|---|---|---|
| Exactitud de memoria end-to-end (eval worlds, seeds 0-2) | 0.361 | 0.945 | 0.928 |
| Escritos que fallan al aplicarse | 71.9% | 2.2% | 3.4% |

Ademas, en StateMemBench (benchmark publico de conversaciones personales, ejecutado tras la competicion), el store generado por el modelo eleva la precision de un lector de 0.286 sin memoria a 0.407, frente a 0.894 usando la transcripcion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (archivo de 4.84 GiB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en profesional, A100 o H100 sobran para esta carga.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM; con 6 GB puede requerir offload parcial.
- Opciones de despliegue: mistral.rs 0.9.5 (verificado por el autor), llama.cpp, Ollama y cualquier runtime compatible con GGUF; el flujo oficial es `satoru start` con MCP en 127.0.0.1:7272.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria end-to-end | Licencia | Formato |
|---|---|---|---|---|---|
| satoru-ministral3-8b-v2 (este) | 8.489.553.920 | no disponible | 0.945 (adaptador) / 0.928 (Q4_K_M) | Apache 2.0 | GGUF Q4_K_M |
| Ministral-3-8B-Instruct-2512 (base) | ~8.500 millones | no disponible | 0.361 | Apache 2.0 | BF16 |
| Alternativas especializadas en memoria de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre hechos de proyectos de programacion: en StateMemBench rara vez almacena reglas o preferencias personales, con lo que su utilidad fuera del dominio tecnico es limitada.
- Depende del prompt de escritor propio de satoru; otros prompts no han sido probados y pueden degradar gravemente el resultado.
- Riesgo de alucinacion en la extraccion de hechos: aunque la tasa de escritos que fallan al aplicarse es baja (3.4% en Q4_K_M), las operaciones semanticamente incorrectas pero bien formadas no se detectan por validacion de esquema.
- Solo se publica la cuantizacion Q4_K_M; no hay versiones de mayor precision en este repositorio, y la fidelidad respecto al adaptador en BF16 muestra una diferencia de 0.017 puntos en exactitud end-to-end.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se documenta sobre sesiones de codigo, sin desglose linguistico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado.
- Publicado despues de la fecha limite de la competicion: la submission oficial fue el adaptador LoRA, no este GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/go-geta/satoru-ministral3-8b-v2-GGUF
- Adaptador LoRA: https://huggingface.co/go-geta/satoru-ministral3-8b-v2-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/go-geta/satoru-memory-data-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio satoru: https://github.com/mr-jones123/satoru
- Entorno Halo: https://github.com/whitecircle/halo
- Writeup del proyecto: https://satoru-pixel-quest.lovable.app/
