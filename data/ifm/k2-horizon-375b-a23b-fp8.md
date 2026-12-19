# IFM/K2-Horizon-375B-A23B-FP8

## Resumen

K2-Horizon-375B-A23B-FP8 es la version cuantizada en FP8 de K2-Horizon-375B-A23B, el modelo insignia de la familia K2-Horizon desarrollada por IFM. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) disperso que almacena 375B parametros (376,1B sin embeddings ni LM head; 379,2B con ellos) y activa 23B por token, con una ventana de contexto nativa de 512K tokens (524.288).

El modelo esta disenado para cargas de trabajo agenticas de largo horizonte: uso de herramientas, terminal y flujos de trabajo multi-paso. Segun la model card, iguala o supera a modelos MoE abiertos de hasta 2,6 veces su tamano en benchmarks agenticos y es competitivo con modelos frontera cerrados. La version FP8 cuantiza unicamente las capas lineales de los expertos enrutados, manteniendo el resto en BF16, lo que reduce la huella de memoria y acelera la inferencia en hardware compatible con FP8.

Su relevancia actual radica en que combina pesos abiertos bajo licencia Apache 2.0, datos de entrenamiento y codigo de entrenamiento publicos, y una ventana de contexto de 512K, lo que lo convierte en una opcion atractiva para despliegues agenticos de produccion que requieren contexto muy largo sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer con capas densas iniciales (primeras 3 capas densas), expertos compartidos y enrutadores |
| Parametros totales | 379,2B con embeddings y LM head; 376,1B sin ellos (el "375B" del nombre es aproximado) |
| Parametros activos | 23B por token |
| Longitud de contexto | 524.288 tokens (512K) nativos; extendido a 512K en midtraining |
| Tipos de cuantizacion | FP8 (pesos estaticos con una escala por bloque 128x128; activaciones dinamicas con una escala por grupo 1x128 en la dimension de canal de entrada); resto de capas en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers, custom_code |

## Arquitectura y entrenamiento

K2-Horizon-375B-A23B es un modelo MoE disperso con 375B parametros totales y 23B activos por token. La arquitectura incluye tres capas densas iniciales, expertos compartidos, enrutadores y capas de atencion, todas ellas mantenidas en BF16 en esta version cuantizada. Solo las capas lineales de los expertos enrutados se cuantizan a FP8. El modelo fue entrenado sobre los datasets IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, y la model card indica que los datos, la receta de entrenamiento y el codigo de entrenamiento son publicos (repositorios xllm, Eval360 y DATA_NAVIGATOR). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la extension de contexto a 512K tokens durante la fase de midtraining, con todos los checkpoints posteriores al final de esa fase soportando la ventana completa. Ademas, IFM planea publicar checkpoints intermedios para estudiar la evolucion de capacidades a lo largo del entrenamiento. En la version FP8, el tamano intermedio de los expertos enrutados (1792) no es divisible en bloques de cuantizacion de 128 a los tamanos habituales de tensor parallelism (TP=4, TP=8), por lo que es necesario usar expert parallelism para el despliegue.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de largo horizonte y flujos de trabajo multi-paso.
- Uso de herramientas (tool calling / function calling) y operacion en terminal, con rendimiento agentico de primer nivel segun la model card.
- Razonamiento sobre codigo y matematicas (datasets especificos de Code-Reasoning y Math-Reasoning).
- Contexto muy largo de 512K tokens, adecuado para tareas que requieren mantener informacion extensa en memoria.
- Capacidades agenticas para tareas de automatizacion complejas.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de terminal y DevOps: el modelo puede ejecutar y supervisar comandos en entornos de terminal con razonamiento multi-paso, aprovechando su rendimiento en benchmarks agenticos y su contexto de 512K para mantener el estado de tareas largas.
- Asistentes de programacion en produccion: con soporte de tool calling y entrenamiento especifico en Code-Reasoning, puede integrarse en pipelines de CI/CD para revisar codigo, generar parches y ejecutar pruebas mediante llamadas a herramientas.
- Analisis de repositorios y documentacion extensa: la ventana de 512K permite cargar repositorios completos o documentacion tecnica extensa y responder preguntas sobre ellos sin fragmentacion agresiva.
- Atencion al cliente automatizada multi-turno: el contexto largo permite gestionar conversaciones con historial extenso y datos de cuenta, manteniendo coherencia en interacciones prolongadas.
- Investigacion matematica asistida: el entrenamiento en Math-Reasoning y la capacidad de razonamiento multi-paso lo hacen adecuado para resolver problemas matematicos complejos y verificar cadenas de razonamiento.
- Orquestacion de agentes en flujos empresariales: como modelo central de un sistema multi-agente que coordina subtareas, delega en herramientas y mantiene el estado global gracias a su ventana de contexto.
- Despliegue en produccion con requisitos de soberania de datos: al ser pesos abiertos con licencia Apache 2.0, puede ejecutarse en infraestructura propia sin depender de APIs cerradas, algo relevante para sectores regulados.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos abiertos (Nemotron 3 Ultra, Inkling xhigh, MiniMax-M3) y cerrados (GLM 5.2 max, GPT 5.6 Luna max, GPT 5.6 Terra high, Claude Sonnet5 max), pero los valores numericos concretos de esa tabla no estan disponibles en la informacion proporcionada. La model card afirma que el modelo iguala o supera a modelos MoE abiertos de hasta 2,6 veces su tamano en benchmarks agenticos, de uso de herramientas, terminal y flujos de largo horizonte, y que es competitivo con modelos frontera cerrados. No se han publicado en la informacion disponible resultados numericos detallados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 390,6 GB en FP8. Con 379,2B parametros totales, la inferencia en FP8 requiere aproximadamente 380 GB de memoria para los pesos, mas overhead de activaciones y KV cache; el modelo no cabe en GPUs consumer.
- GPU recomendadas: hardware con soporte FP8, como H100 o GPUs de la misma generacion; se requiere configuracion multi-GPU con expert parallelism.
- No cabe en GPUs consumer (RTX 4090, etc.) debido al tamano de 375B parametros.
- Opciones de despliegue: transformers con custom_code; la model card menciona expert parallelism como requisito para los expertos enrutados. No se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que la version FP8 permite inferencia mas rapida en hardware compatible con FP8, pero no proporciona cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-375B-A23B-FP8 | 375B totales / 23B activos | 512K | Apache 2.0 | Pesos abiertos |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | Pesos abiertos (segun tabla de la model card) |
| Inkling (xhigh) | no disponible | no disponible | no disponible | Pesos abiertos (segun tabla de la model card) |
| MiniMax-M3 | no disponible | no disponible | no disponible | Pesos abiertos (segun tabla de la model card) |
| GLM 5.2 (max) | no disponible | no disponible | no disponible | Cerrado |
| GPT 5.6 Luna (max) | no disponible | no disponible | no disponible | Cerrado |
| GPT 5.6 Terra (high) | no disponible | no disponible | no disponible | Cerrado |
| Claude Sonnet5 (max) | no disponible | no disponible | no disponible | Cerrado |

La model card situa a K2-Horizon-375B-A23B como competitivo con modelos MoE abiertos de hasta 2,6 veces su tamano y con modelos frontera cerrados en benchmarks agenticos. Los datos numericos de la comparativa no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales propios de ese idioma.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; como todo modelo de lenguaje, existe riesgo en tareas de generacion abierta.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles de forma declarada; no se garantiza rendimiento en otros idiomas. La ventana de 512K es amplia pero no infinita, y el rendimiento puede degradarse en tareas que requieran recuperar informacion muy enterrada en el contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar los terminos completos de la licencia y de los datasets de entrenamiento.
- Caveats para produccion: la version FP8 requiere expert parallelism para el despliegue porque el tamano intermedio de los expertos (1792) no es divisible en bloques de 128 a TP=4 o TP=8; el modelo no cabe en hardware consumer y exige infraestructura multi-GPU con soporte FP8. La cuantizacion FP8 solo afecta a los expertos enrutados; el resto de capas permanece en BF16, por lo que el ahorro de memoria es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IFM/K2-Horizon-375B-A23B-FP8
- Modelo base (BF16): https://huggingface.co/IFM/K2-Horizon-375B-A23B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Coleccion de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Paper (arXiv): arxiv:2611.21003
