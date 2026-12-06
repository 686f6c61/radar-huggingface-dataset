# cx-cmu/AgentRoboCritic-Muse-Glimmer-30B

## Resumen

AgentRoboCritic-Muse-Glimmer-30B es un modelo multimodal especializado en la evaluacion de acciones de robots manipuladores. Desarrollado por el grupo cx-cmu (Carnegie Mellon University), funciona como un "critico" que determina si una accion ejecutada por un agente robotico logro su intencion local declarada. El modelo recibe como entrada la descripcion de la tarea, la intencion y el comando del agente, junto con observaciones visuales ordenadas de multiples camaras, y devuelve un juicio estructurado en JSON con la categoria de fallo y una explicacion fundamentada en la evidencia visual.

El modelo se construye mediante fine-tuning LoRA (rango 32) sobre el modelo base Muse-Glimmer-30B de Meta, con 29.776 millones de parametros y una ventana de contexto no especificada en la informacion disponible. El entrenamiento se realizo sobre 12.844 acciones provenientes de 12 benchmarks de manipulacion, etiquetadas por GPT-6 Astra, y el resultado se fusiono en los pesos base.

Su relevancia reside en que aborda un problema practico de los sistemas robotico-agenticos: la verificacion automatica del exito de acciones fisicas. Frente al modelo base en zero-shot (34,75% de precision global), el critico afinado alcanza un 67,75%, acercandose al rendimiento del propio GPT-6 Astra (71,25%) y superandolo en precision de modo de fallo (74,24% frente a 80,68% de GPT-6 Astra en esa metrica, aunque con menor margen en precision de resultado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Muse-Glimmer-30B |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Muse Glimmer Usage Policy |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text con aproximadamente 29,8 mil millones de parametros. Sobre esta base se aplico un fine-tuning supervisado con LoRA de rango 32, que posteriormente se fusiono en los pesos del modelo base. El entrenamiento utilizo 12.844 acciones extraidas de 12 benchmarks de manipulacion robotica, con etiquetas generadas por GPT-6 Astra. Se realizaron 2 epocas con un tamano de lote de 32 y una tasa de aprendizaje de 5x10^-5 con programacion coseno.

La innovacion principal no esta en la arquitectura, sino en la formulacion de la tarea: el modelo actua como evaluador (critic) de acciones fisicas, recibiendo observaciones visuales ordenadas con sus vistas de camara y marcas temporales, y produciendo una salida estructurada con cuatro campos JSON (intent_success, failure_mechanism, m1_subcategory, failure_reason). La evaluacion se realizo con temperatura 0 y un maximo de 1.024 tokens de salida. No se dispone de informacion sobre la composicion detallada del dataset ni sobre si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Evaluacion de exito de acciones roboticas: determina si una accion ejecutada logro su intencion local declarada, devolviendo "achieved" o el estado correspondiente.
- Clasificacion de modos de fallo: cuando la accion falla, identifica la categoria del mecanismo de fallo (failure_mechanism) y, en el caso de fallos de agarre (M1), una subcategoria especifica (m1_subcategory).
- Explicacion fundamentada en evidencia visual: genera una razon corta del fallo (failure_reason) basada en las observaciones de las camaras.
- Razonamiento multimodal: procesa imagenes de multiples vistas de camara junto con texto de tarea, intencion y comando.
- Salida estructurada en JSON: cuatro campos definidos, adecuada para integracion en pipelines automatizados.
- Manejo de evidencia inconclusa: el system prompt define las categorias y los juicios disponibles cuando la evidencia no es concluyente.
- Soporte de conversacion multi-turno (tag "conversational").
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible como capacidad general; el modelo esta disenado como evaluador, no como agente ejecutor.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional, audio: no disponible (solo se documenta vision para observaciones de camara).

## Casos de uso

- Verificacion automatica de exito en pipelines de aprendizaje por refuerzo robotico: el critico puede evaluar cada accion ejecutada durante el entrenamiento o la evaluacion de politicas, proporcionando recompensas o senales de filtrado sin intervencion humana. Es adecuado porque devuelve un juicio estructurado y categorizado que se integra directamente en el bucle de RL.
- Etiquetado y curacion de datos de manipulacion: dado un conjunto de episodios grabados, el modelo puede anotar automaticamente si cada accion tuvo exito y, en caso contrario, el tipo de fallo, reduciendo el coste de etiquetado manual. Su entrenamiento sobre 12 benchmarks de manipulacion lo hace robusto a distintas tareas y morfologias.
- Deteccion de fallos de agarre en produccion: con la subcategoria M1 especifica para fallos de agarre, el modelo puede monitorizar operaciones de pick-and-place en entornos industriales y activar alertas o reintentos cuando se detecta un agarre fallido.
- Analisis de causa raiz en post-mortem de episodios: al generar una failure_reason basada en las observaciones, el modelo ayuda a diagnosticar por que fallo una accion concreta, facilitando la depuracion de politicas y la mejora del diseno de tareas.
- Evaluacion comparativa de agentes roboticos: el modelo puede usarse como juez automatico para comparar el rendimiento de distintos agentes o politicas sobre las mismas tareas, dado que su formulacion de critico es agnostica al agente que ejecuto la accion.
- Filtrado de datos para entrenamiento de politicas: las acciones etiquetadas como exitosas y con alta confianza pueden seleccionarse para reentrenar politicas, mientras que los fallos categorizados pueden usarse como ejemplos negativos o para aumentar la diversidad del dataset.
- Supervision en tiempo de ejecucion de agentes LLM con control robotico: el modelo puede actuar como modulo de verificacion en un bucle agente-entorno, comprobando si el comando emitido por un agente de alto nivel produjo el efecto fisico esperado antes de continuar con el siguiente paso.

## Benchmarks y rendimiento

Evaluacion sobre 400 acciones de test etiquetadas por humanos (264 fallidas), provenientes de episodios excluidos del entrenamiento:

| Critico | Precision de resultado (%) | Precision de modo de fallo (%) | Precision global (%) |
|---|---:|---:|---:|
| GPT-6 Astra | 79,25 | 80,68 | 71,25 |
| Muse-Glimmer-30B (zero-shot) | 52,50 | 32,58 | 34,75 |
| AgentRoboCritic-Muse-Glimmer-30B | 76,25 | 74,24 | 67,75 |

El modelo afinado supera ampliamente al base en zero-shot (67,75% frente a 34,75% global) y se acerca a GPT-6 Astra, con una diferencia de 3,5 puntos en precision global. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (aproximadamente 59,6 GB de repo), se necesitan alrededor de 60 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, aproximadamente 30 GB; en 4 bits, aproximadamente 15-16 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para bfloat16 sin cuantizar. Para cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque con margen ajustado.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (4 bits) sobre GPUs de 24 GB, siempre que el soporte de cuantizacion del modelo multimodal lo permita.
- Opciones de despliegue: transformers (documentado en la model card con AutoModelForImageTextToText y device_map="auto"). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion utilizo temperatura 0 y un maximo de 1.024 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global (test 400 acciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentRoboCritic-Muse-Glimmer-30B | ~29,8 B | no disponible | 67,75% | Apache 2.0 (sujeta a Usage Policy) | Hugging Face |
| Muse-Glimmer-30B (zero-shot) | ~29,8 B | no disponible | 34,75% | Apache 2.0 (sujeta a Usage Policy) | Hugging Face |
| GPT-6 Astra | no disponible | no disponible | 71,25% | propietaria | API propietaria |

La comparativa se limita a los modelos evaluados en el paper. No se dispone de datos sobre otros criticos roboticos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en evaluacion de acciones roboticas; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Precision global del 67,75%: aproximadamente un tercio de las evaluaciones son incorrectas en el conjunto de test, lo que limita su uso como unico juez en produccion sin supervision o verificacion adicional.
- Menor precision en modo de fallo (74,24%) que GPT-6 Astra (80,68%): la categorizacion de fallos es el punto mas debil relativo al estado del arte.
- Entrenado con etiquetas generadas por GPT-6 Astra: puede heredar sesgos o errores sistematicos del etiquetador, especialmente en categorias poco representadas.
- Riesgo de alucinacion en las explicaciones (failure_reason): las razones generadas pueden no reflejar fielmente la evidencia visual, aunque el diseno busca fundamentarlas en las observaciones.
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados; el modelo se documento en ingles.
- Restricciones de licencia: Apache 2.0 sujeta a la Muse Glimmer Usage Policy del modelo base; es necesario revisar dicha politica antes de un uso comercial.
- Requisitos de hardware elevados: aproximadamente 60 GB en bfloat16, lo que exige GPUs de datacenter o cuantizacion para GPUs de consumo.
- Dependencia de la calidad de las observaciones visuales: el juicio se basa en las vistas de camara y marcas temporales proporcionadas; observaciones incompletas o mal sincronizadas degradaran el rendimiento.
- Modelo con muy pocas descargas (109) y sin likes: ecosistema de validacion limitado por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cx-cmu/AgentRoboCritic-Muse-Glimmer-30B
- Paper (arXiv): https://arxiv.org/abs/2611.26613
- Pagina del proyecto: https://adu2021.github.io/blog/AgentRoboCritic/
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Muse Glimmer Usage Policy: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/USAGE_POLICY.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
