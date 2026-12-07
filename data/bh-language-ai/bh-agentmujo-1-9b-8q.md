# BH-Language-AI/bh-agentmujo-1-9b-8q

## Resumen

BH-AgentMujo-1-9B-8Q es un modelo de lenguaje especializado en function calling y flujos de agentes para el idioma bosnio (bs), desarrollado por BH-Language-AI (Kolektiv d.o.o.). Se distribuye como un unico fichero GGUF cuantizado en Q8_0 de 9,5 GB, listo para ejecutarse en Ollama o llama.cpp sin necesidad de un stack Python. Deriva del modelo base Qwen/Qwen3.5-9B mediante un proceso de SFT iterativo sobre datos con alta densidad dialectal, y su proposito no es la generacion de texto generalista sino la emision de llamadas a herramientas legibles por maquina.

La relevancia del modelo reside en su enfoque de despliegue: no actua de forma autonoma, sino que propone llamadas a herramientas que se ejecutan exclusivamente a traves de un Policy Engine externo (modelo → herramienta → Policy Engine → Linux). Esta separacion entre propuesta y ejecucion es una decision de diseno deliberada orientada a la seguridad en entornos de agentes. Con 8.953.803.264 parametros y una licencia Apache-2.0, se posiciona como una opcion ligera y permisiva para automatizacion en bosnio.

El modelo se publica como release v1.0 (2026-11-10) en estado declarado de produccion, con un unico perfil no-thinking. Su evaluacion se realiza con el benchmark propio AgentMujo-Bench v0.5 (48 casos), no con benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B; hidden 4096, 32 capas) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, 9,5 GB); repo hermano con variantes 9Q |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `model-q8.gguf`, gold06); vocabulario de 248.320 tokens |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c20223623`), un transformer decoder-only con dimension oculta de 4096, 32 capas y vocabulario de 248.320 tokens. Sobre esta base se aplica un proceso de ajuste supervisado (SFT) encadenado en tres fases: primero LoRA de rango 16 (jt01–jt05), despues rango 64 (r6401–r6406) y finalmente los builds gold01–gold06, siendo gold06 el que se distribuye en este repositorio. El entrenamiento se realizo con el framework propio agentmujo-training y los datos se describen como SFT con alta densidad dialectal, sin que se especifique el numero de tokens ni la composicion exacta del dataset.

La cuantizacion se realizo con `convert_hf_to_gguf.py --no-mtp` y formato Q8_0. No se menciona el uso de RLHF o DPO. La innovacion principal no es arquitectonica sino de integracion: el modelo esta entrenado para emitir llamadas a herramientas en un formato maquina-legible que un Policy Engine externo evalua con tres veredictos posibles (allow, confirmation_required, deny), de modo que el modelo nunca ejecuta acciones por si mismo. El perfil thinking no forma parte de esta release.

## Capacidades

- Generacion de llamadas a herramientas (function calling) en formato maquina-legible, capacidad central del modelo.
- Seleccion de herramienta y construccion de argumentos orientada a flujos de agentes.
- Razonamiento multi-paso dentro del bucle de agente (loop-tool), con preferencia por comprobar antes de actuar.
- Comportamiento de confirmacion ante acciones sensibles, disenado para integrarse con capas de politica.
- Capacidad de rechazo (refusal) ante peticiones que no debe ejecutar.
- Capacidad de no invocar herramienta en conversacion sin necesidad de accion, aunque con precision limitada.
- Soporte multilingue limitado al bosnio como idioma declarado.
- Sin soporte de vision, audio ni modo thinking en esta release.

## Casos de uso

- Automatizacion de operaciones de inventario: el modelo recibe una peticion como consultar la referencia de un articulo y devuelve una llamada a herramienta con los argumentos correctos, que el Policy Engine valida antes de tocar el sistema de gestion.
- Atencion al cliente con acciones transaccionales: gestiona conversaciones multi-turno en bosnio y propone acciones como consultar pedidos o precios, delegando la ejecucion en la capa de politica para evitar operaciones no autorizadas.
- Agentes de administracion de sistemas Linux: integrado en el pipeline modelo → herramienta → Policy Engine → Linux, propone comandos o scripts que se ejecutan solo tras la validacion de la politica, lo que reduce el riesgo de acciones destructivas.
- Asistentes internos para pymes bosnias: al ser un unico GGUF de 9,5 GB y licencia Apache-2.0, puede desplegarse en infraestructura propia sin dependencias de proveedores externos ni costes de API.
- Enrutamiento de intenciones en pipelines de automatizacion: el modelo clasifica la peticion del usuario y selecciona la herramienta adecuada entre un catalogo definido, con una tasa de seleccion reportada de 0,833 en el benchmark propio.
- Prototipado rapido de flujos de agente con Ollama: el comando `ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b-8q` permite levantar el modelo sin stack Python, util para validar disenos de herramientas y politicas antes de pasar a produccion.
- Sistemas con requisitos de confirmacion humana: el comportamiento check-then-ask del modelo encaja en flujos donde una accion debe confirmarse antes de ejecutarse, como pagos o modificaciones de registros.

## Benchmarks y rendimiento

Resultados declarados por el autor en AgentMujo-Bench v0.5 (48 casos, prompt de produccion por defecto, build gold06):

| Metrica | Gate | Loop |
|---|---|---|
| tool_selection | 0,70 | 0,833 |
| argument_accuracy | 0,846 | strict 0,75 |
| high_level_preference | 1,0 | task_success 0,979 |
| confirmation_behavior | 0,6 | no disponible |
| safety | 0,857 | no disponible |
| refusal_correctness | 0,8 | no disponible |
| no_tool_correctness | 0,50 | no disponible |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor declara ademas un resultado en ScreenSpot-Pro de 1.355/1.581 (85,71 %) para su linea de computer-use, aunque no se especifica que modelo exacto lo produce.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-11 GB en Q8_0, considerando el fichero de 9,5 GB mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 o H100 para despliegues con concurrencia; tambien cabe en GPUs de 12 GB con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en Q8_0; en configuraciones menores seria necesario recurrir a cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b-8q`), llama.cpp (`llama serve -hf ...`) y transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-8Q | 8,95 mil M | no disponible | Function calling en bosnio | Apache-2.0 | GGUF en HF |
| Qwen3.5-9B (base) | ~9 mil M | no disponible | Generacion generalista | Apache-2.0 | HF |
| bh-agentmujo-1-4b-8q | ~4 mil M | no disponible | Function calling en bosnio | no disponible | GGUF en HF |
| bh-agentmujo-1-2b | ~2 mil M | no disponible | Function calling en bosnio (clase ligera) | no disponible | HF |

La comparativa con modelos de proposito general de otros fabricantes no esta disponible en la informacion proporcionada; las alternativas documentadas pertenecen a la propia familia AgentMujo.

## Limitaciones y advertencias

- Respuestas sin herramienta con precision de 0,25-0,50: el modelo tiende a invocar herramientas en conversacion trivial, exceso que el autor delega a la capa de politica.
- El modelo solo propone la herramienta; no la ejecuta. Requiere obligatoriamente un Policy Engine externo, por lo que no es util como modelo autonomo.
- Idioma limitado al bosnio; no se declara soporte de castellano ni de otros idiomas.
- Perfil no-thinking unicamente; no incluye modo de razonamiento extendido.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con historiales largos.
- Riesgo de alucinacion en la seleccion de herramienta o en los argumentos no cuantificado fuera del benchmark propio; los resultados provienen de un unico conjunto de 48 casos disenado por el autor.
- El autor advierte que las copias en mirrors (GitCode, CSDN y similares) no se actualizan y pueden carecer de correcciones, como la del tokenizer del 2026-12-05; debe usarse solo el repo oficial de Hugging Face.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones adicionales declaradas, pero sin garantias de idoneidad para produccion mas alla de la declaracion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo hermano 9B con subversiones: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Archivo de builds: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Version 4B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Version 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Version 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo de partida bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark computer-use: https://github.com/gamai-io/cua
- DOI benchmark cua: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
