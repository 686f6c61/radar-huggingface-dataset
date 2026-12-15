# cipherxsnier/ocean-blue-blue2

## Resumen

Ocean Blue: Blue-2 es un ajuste fino (LoRA fusionado) de Qwen2.5-3B-Instruct desarrollado por el usuario cipherxsnier dentro del denominado "Ocean Blue loop". El modelo se entrena mediante muestreo por rechazo (rejection sampling) contra puzles evaluados por codigo: un profesor abierto, Qwen2.5-14B-Instruct, genera respuestas y solo se conservan las que un grader automatico verifica como correctas (1.464 soluciones verificadas, 3 epocas). No se emplean salidas de modelos cerrados como Claude.

El objetivo declarado no es ser un chatbot generalista, sino un especialista en familias de razonamiento estructurado: comprobacion de libros contables (ledger checking), afirmaciones basadas en logs, deteccion de notas obsoletas frente a frescas, ordenacion de lineas y lectura de codigo. El autor reporta una mejora global del 28% al 62,3% en un conjunto de 300 tareas reservadas y evaluadas por codigo, superando al profesor de 14B (57%) en ese test concreto.

La relevancia actual reside en su enfoque metodologico: destilacion verificable con un profesor abierto y evaluacion automatizada por codigo, ademas de un sistema de firma criptografica (AgentProof) para anclar la integridad de la model card. Su uso es exclusivamente no comercial por la licencia heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA fusionado sobre Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (Qwen Research License Agreement); solo uso no comercial (investigacion o evaluacion) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2, y se le aplica un ajuste fino con LoRA que posteriormente se fusiona en los pesos base. El proceso de entrenamiento se describe como un bucle de destilacion: el profesor Qwen2.5-14B-Instruct genera candidatos sobre puzles evaluados por codigo, un grader automatico filtra y solo se retienen las respuestas verificadas. El dataset final consta de 1.464 soluciones verificadas, entrenadas durante 3 epocas.

La innovacion tecnica destacada es doble. Por un lado, el uso de verificacion programatica (code-graded) como criterio de calidad en lugar de preferencias humanas o RLHF, lo que reduce el ruido en las etiquetas de entrenamiento. Por otro, la model card incorpora una seccion AgentProof con un hash SHA-256 firmado en un registro publico append-only, de modo que cualquiera puede recomprobar la integridad del documento sin confiar en el autor. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto y razonamiento estructurado orientado a tareas verificables.
- Comprobacion de libros contables y consistencia de registros (ledger checking).
- Validacion de afirmaciones basadas en logs.
- Deteccion de notas obsoletas frente a notas actualizadas.
- Ordenacion de lineas y reconstruccion de secuencias.
- Lectura e interpretacion de codigo.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidad generalista limitada: el autor indica explicitamente que es un especialista, no un modelo de chat general.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Auditoria de registros contables automatizada: el modelo puede revisar asientos y detectar inconsistencias en libros, tarea en la que el autor reporta un 95% de acierto tras el ajuste frente al 37% inicial.
- Analisis de logs en pipelines de observabilidad: validar afirmaciones extraidas de logs (100% reportado en la familia log-based claims) para generar alertas o resumenes verificables.
- Gestion de documentacion tecnica con control de versiones: detectar notas obsoletas frente a notas frescas (70% reportado) en wikis o repositorios, marcando contenido desactualizado.
- Revision de codigo asistida: lectura de fragmentos de codigo (22% reportado) como apoyo en tareas de analisis estatico o generacion de explicaciones, con expectativas moderadas dado el bajo porcentaje.
- Ordenacion y reconstruccion de secuencias en tareas de procesamiento de datos: reordenar lineas o eventos (25% reportado), util en normalizacion de ficheros o logs desordenados.
- Evaluacion comparativa de tecnicas de destilacion: como caso de estudio reproducible para investigadores que quieran replicar el bucle de rejection sampling con profesor abierto y grader por codigo.
- Integracion en el agente de terminal Ocean Code: el autor indica que el modelo impulsa esa herramienta, por lo que puede usarse como backend en flujos de asistencia de codigo en terminal (con las limitaciones de licencia no comercial).

## Benchmarks y rendimiento

Resultados reportados por el autor en un conjunto de test reservado de 300 tareas evaluadas por codigo:

| Familia | Blue-2 antes | Blue-2 despues | Profesor (14B) |
|---|---|---|---|
| Ledger checking | 37% | 95% | 82% |
| Log-based claims | 60% | 100% | 92% |
| Stale vs fresh notes | 28% | 70% | 62% |
| Line ordering | 13% | 25% | 33% |
| Code reading | 3% | 22% | 17% |
| Overall | 28% | 62,3% | 57% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y no debe inferirse del tamano del repositorio (6,2 GB). Al derivar de Qwen2.5-3B-Instruct, el orden de magnitud esperado es el de un modelo de ~3B, pero no se confirma en la fuente.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por herencia del modelo base de 3B seria plausible en GPUs de consumo con cuantizacion, pero no hay datos en la model card.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y device_map="auto"); el tag text-generation-inference sugiere compatibilidad con TGI; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-2 | No confirmado (base Qwen2.5-3B) | No disponible | 62,3% overall en test propio de 300 tareas | qwen-research (no comercial) | Hugging Face, 102 descargas |
| Qwen2.5-3B-Instruct (base) | ~3B | No disponible en la fuente | Punto de partida del ajuste (28% overall en el test del autor antes del entrenamiento) | qwen-research | Hugging Face |
| Qwen2.5-14B-Instruct (profesor) | ~14B | No disponible en la fuente | 57% overall en el mismo test | qwen-research | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria fuera de los citados en la model card.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial (investigacion o evaluacion); no apto para produccion comercial sin autorizacion.
- Modelo especialista: el propio autor advierte que no es un chatbot generalista; su rendimiento fuera de las familias de tareas entrenadas no esta documentado.
- Rendimiento bajo en varias familias: line ordering (25%) y code reading (22%) siguen siendo debiles incluso tras el ajuste.
- Riesgo de alucinacion: no evaluado de forma independiente; los benchmarks son autoinformados por el autor en un test propio de 300 tareas.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue.
- Longitud de contexto no confirmada en la model card; no debe asumirse la del modelo base sin verificacion.
- Recuento de parametros no verificado en el repositorio; no inferir tamano ni VRAM a partir del tamano del repo.
- La model card incluye enlaces promocionales y de pago (piloto de AgentProof, suscripcion Pro de Ocean Code); deben tratarse como contenido comercial del autor, no como especificaciones tecnicas.
- La verificacion AgentProof acredita integridad del documento, no calidad ni seguridad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Ocean Code (agente de terminal que usa el modelo): https://huggingface.co/cipherxsnier/ocean-code
- AgentProof (verificacion de la model card): https://aioceanblue.com/agentproof/
- Entrada firmada de este modelo: https://aioceanblue.com/agentproof/log/nca6zmse6khr6
- Pagina de prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
