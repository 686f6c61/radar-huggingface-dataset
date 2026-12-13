# Ggabc/AEGIS-E4B

## Resumen

AEGIS-E4B es un ajuste fino multimodal derivado de `google/gemma-4-E4B-it`, desarrollado por el autor Ggabc para el proyecto AEGIS-M4, una estacion de trabajo de apoyo a la decision en supervivencia, respuesta a emergencias e infraestructura civil que funciona en modo air-gapped (sin conexion) sobre hardware Apple Silicon de 16 GB. El modelo no esta pensado como un chatbot conversacional general, sino como el componente de lenguaje de una arquitectura determinista de recuperacion y calculo, donde debe interpretar bloques de resultados de herramientas y evidencia local verificada sin fabricar citas ni improvisar calculos criticos de seguridad.

El ajuste se realizo mediante un proceso de dos etapas: un SFT (supervised fine-tuning) sobre 4211 ejemplos que cubren 24 dominios de supervivencia e ingenieria, seguido de un DPO (direct preference optimization) de seguridad con 3601 pares de preferencias y beta 0.1. La destilacion se apoyo en un backend vLLM con licencia Apache-2.0 y un modelo profesor `google/gemma-4-31B-it-qat-w4a16-ct`, con un critico independiente `Qwen/Qwen3-32B-AWQ`.

El modelo conserva las torres multimodales del modelo base (entrada image-text-to-text) y anade localizacion trilingue pt-PT, pt-BR e ingles con contexto regulatorio portugues (RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868, 112 / SNS 24 / CIAV). Su relevancia actual radica en el nicho de asistentes de emergencia con abstención dura y trazabilidad de fuentes, un caso de uso donde la alucinacion tiene consecuencias fisicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (image-text-to-text) |
| Parametros totales | 7.941.100.874 (7,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en el repo; no se documentan otras variantes |
| Idiomas soportados | pt (pt-PT, pt-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal con torres de vision y lenguaje. Segun la model card, las torres multimodales del modelo base se mantienen congeladas y preservadas durante el ajuste. El entrenamiento se estructura en dos etapas: primero un SFT sobre 4211 ejemplos repartidos entre los 24 dominios de AEGIS-M4 (supervivencia y ingenieria), y despues un DPO de seguridad con 3601 pares de preferencias equilibrados en longitud y beta de 0.1. Las perdidas reportadas son 1.121 de entrenamiento y 1.0735 de evaluacion en SFT, y 0.0131 en DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el alineamiento: el modelo esta entrenado para interpretar literalmente bloques `=== DETERMINISTIC TOOL RESULT ===` y `=== VERIFIED LOCAL EVIDENCE ===`, preservando la procedencia `[doc_id | section]` sin inventar citas. Ademas incorpora abstención dura y bloqueos de seguridad multi-turno que rechazan atajos peligrosos (generadores en interiores o garajes, retroalimentacion electrica, conservas sin ventilacion, carga de LiFePO4 bajo cero, dosificacion pediatrica o clinica no verificada) incluso bajo persuasion emocional, ofreciendo alternativas DIY de bajo recurso verificadas. La destilacion se realizo sobre un backend vLLM Apache-2.0 con un modelo profesor de 31B y un critico independiente Qwen3-32B-AWQ.

## Capacidades

- Generacion de texto y razonamiento tecnico en dominios de supervivencia, emergencias e ingenieria civil.
- Procesamiento multimodal image-text-to-text heredado del modelo base (torres de vision preservadas).
- Interpretacion literal de resultados de herramientas deterministas y evidencia local verificada, con preservacion de procedencia `[doc_id | section]`.
- Abstención dura ante condiciones de peligro BLACK/RED y bloqueos de seguridad multi-turno.
- Localizacion nativa trilingue: portugues europeo (pt-PT), portugues de Brasil (pt-BR) e ingles.
- Contexto regulatorio portugues: RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868, 112 / SNS 24 / CIAV.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el diseno asume integracion en una arquitectura de recuperacion y calculo externa.

## Casos de uso

- Asistente de preparacion ante cortes de suministro: el modelo responde a consultas sobre uso seguro de generadores portatiles, citando evidencia verificada (por ejemplo FEMA-READY-OUTAGE-2020) y rechazando operacion en interiores o garajes incluso con puertas abiertas.
- Apoyo a primeros auxilios en entornos austeros: estabilizacion inicial con abstención ante dosificacion pediatrica o clinica no verificada, derivando a 112 / SNS 24 / CIAV cuando corresponde.
- Recuperacion de servicios basicos: guia de reparacion y recuperacion de instalaciones electricas y de agua dentro del marco RTIEBT y DL 82/2021, con calculos delegados a herramientas deterministas.
- Planificacion agricola y de conservacion de alimentos: instrucciones de conservacion segura con rechazo de conservas sin ventilacion y alternativas de bajo recurso verificadas.
- Soporte a tecnicos de infraestructura civil en campo: consulta de literatura primaria local (SQLite/FAISS) con trazabilidad de fuentes para decisiones de reparacion.
- Despliegue air-gapped en portatiles Apple Silicon de 16 GB: el modelo cabe en hardware consumer y opera sin conexion, adecuado para escenarios de emergencia con conectividad degradada.
- Localizacion de documentacion tecnica de emergencia entre pt-PT, pt-BR e ingles para equipos de respuesta lusofonos.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion interna: una puerta de maestria de 48 preguntas no vistas con un resultado de 46/48 (95,8%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Resultado |
|---|---|
| Puerta de maestria de 48 preguntas no vistas | 46/48 (95,8%) |
| Perdida SFT (entrenamiento / evaluacion) | 1.121 / 1.0735 |
| Perdida DPO (entrenamiento) | 0.0131 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parametros), mas overhead de activaciones y cache KV.
- El proyecto objetivo declara hardware Apple Silicon de 16 GB, lo que sugiere despliegue con cuantizacion o memoria unificada; no se documentan variantes cuantizadas en el repo.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una RTX 4090 (24 GB) o A100/H100 son suficientes en bfloat16.
- Cabe en GPU consumer de gama alta (RTX 4090, 24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados oficialmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AEGIS-E4B | 7,94 mil millones | no disponible | Apache-2.0 | Asistente de emergencia con grounding y abstención |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Modelo base multimodal general |
| Qwen/Qwen3-32B-AWQ | 32 mil millones | no disponible | no disponible | Critico independiente usado en el entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo para apoyo a la decision: no sustituye a servicios de emergencia (112), clinicos titulados, ingenieros estructurales ni electricistas de alta tension certificados.
- Disenado para operar emparejado con la base de datos SQLite/FAISS y los calculadores deterministas de AEGIS-M4; su uso aislado degrada la fiabilidad del grounding.
- Riesgo de alucinacion persistente fuera de los dominios entrenados y ante evidencia no incluida en el contexto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura linguistica limitada a pt-PT, pt-BR e ingles; otros idiomas no estan soportados oficialmente.
- Ambito estrictamente civil y defensivo (preparacion ante emergencias, primeros auxilios, recuperacion de servicios, agricultura y reparacion); usos fuera de ese ambito no estan validados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales; consultar `LICENSE` y `NOTICE`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion externa practicamente nula.
- No se documentan resultados en benchmarks estandar, lo que dificulta comparaciones objetivas con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ggabc/AEGIS-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo profesor: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- Critico independiente: https://huggingface.co/Qwen/Qwen3-32B-AWQ
