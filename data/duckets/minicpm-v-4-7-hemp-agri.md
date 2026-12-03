# Duckets/minicpm-v-4.7-hemp-agri

## Resumen

MiniCPM-V-4.7-1B hemp-agri v3 es un ajuste fino mediante LoRA del modelo multimodal openbmb/MiniCPM-V-4.7-1B, publicado por el usuario Duckets en Hugging Face. El ajuste se ha realizado en Unsloth sobre un dataset especifico de dominio llamado hemp-agri (version principal v13, con 17.243 filas) y anade una capa de repeticion ponderada de agricultura general. El objetivo es especializar un modelo vision-lenguaje pequeno en conocimiento sobre cultivo de canamo y cannabis, asi como agricultura general.

El modelo conserva la torre de vision congelada del modelo base y solo se ajusta la parte textual, lo que abarata el entrenamiento y mantiene las capacidades visuales originales. Se distribuye unicamente en formato GGUF (Q8_0) junto con el proyector multimodal oficial de MiniCPM-V-4.7, lo que permite ejecutarlo en llama.cpp y LM Studio como un par estandar de modelo y mmproj.

La relevancia de esta ficha es doble: por un lado documenta un caso de especializacion de dominio sobre un VLM de 1.000 millones de parametros; por otro, el propio autor publica una evaluacion manual honesta que muestra que la version v3 mejora en agricultura general y produccion de canamo pero retrocede en conocimiento y diagnostico respecto a v2, ambas versiones coexistiendo en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en openbmb/MiniCPM-V-4.7-1B, con torre de vision congelada y ajuste LoRA en la parte textual |
| Parametros totales | 1.006.209.856 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico formato publicado en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`minicpmv47-v3-q8_0.gguf`, `minicpmv47-v2-q8_0.gguf`) mas proyector de vision `mmproj-MiniCPM-V-4.7.gguf` |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-V-4.7-1B, un VLM de aproximadamente 1.000 millones de parametros. Sobre esa base se aplica un ajuste LoRA en Unsloth manteniendo congelada la torre de vision, de modo que el entrenamiento se concentra en la adaptacion textual al dominio agricola y de canamo. El dataset principal es hemp-agri v13, con 17.243 filas, e incorpora una ponderacion de repeticion de agricultura general en el render de entrenamiento para evitar el olvido catastrofico del dominio general.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de LoRA con torre de vision congelada y la publicacion conjunta con el proyector multimodal oficial del modelo base.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno (tag `conversational`).
- Comprension de imagenes gracias a la torre de vision y al proyector multimodal oficial de MiniCPM-V-4.7.
- Conocimiento especializado en cultivo de canamo y cannabis: produccion, diagnostico y conocimiento agronomico segun el benchmark del autor.
- Conocimiento de agricultura general, reforzado mediante repeticion ponderada en el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no documenta idiomas soportados.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente agronomico para cultivo de canamo: el modelo puede responder consultas sobre produccion, manejo del cultivo y buenas practicas, apoyandose en el ajuste de dominio sobre 17.243 filas de datos especificos.
- Diagnostico visual de plantas: con el proyector de vision oficial puede analizar fotografias de cultivos y sugerir posibles causas, aunque el propio autor reporta un rendimiento bajo en lectura de fotos nuevas (1,5 sobre 5), por lo que debe usarse como apoyo y no como diagnostico definitivo.
- Consultas de agricultura general: el refuerzo de repeticion ponderada permite responder preguntas fuera del dominio estricto del canamo, con un 64,3 % en la categoria de agricultura general del benchmark del autor.
- Despliegue en local para tecnicos de campo: al ser un GGUF Q8_0 de aproximadamente 1 GB de parametros, puede ejecutarse en llama.cpp o LM Studio en equipos modestos sin conexion, util en explotaciones agricolas con conectividad limitada.
- Base para nuevos ajustes de dominio: al estar bajo licencia Apache 2.0 y en formato GGUF, sirve como punto de partida para especializaciones adicionales en otros cultivos o tareas agronomicas.
- Filtrado y clasificacion de imagenes agricolas: integrado en pipelines de vision para etiquetar o clasificar fotografias de plantas y cultivos, aprovechando la torre de vision congelada del modelo base.
- Prototipado rapido de asistentes conversacionales con vision: su tamano reducido y su compatibilidad con endpoints permite montar demos y pruebas de concepto con coste de infraestructura bajo.

## Benchmarks y rendimiento

El autor publica un paquete de evaluacion manual de 36 items (v3) y compara con la version v2 sobre el subconjunto original de 28 items. Los resultados son los siguientes:

| Metrica | v3 | v2 |
|---|---|---|
| Ponderado, 28 items originales | 16,5 | 17,5 |
| Ponderado, 36 items completos | 20,0 | no disponible |
| Agricultura general | 64,3 % | 42,9 % |
| Diagnostico | 61,1 % | 72,2 % |
| Conocimiento | 60,0 % | 80,0 % |
| Produccion de canamo (10 items) | 40,0 % | 30,0 % |
| AgXQA (30 items) | 26 estricto / 27 laxo | 27 / 27 |
| Lectura de fotos nuevas | 1,5 / 5 | 2,0 / 5 |
| Fallos graves | 1 (X01) | 1 (X01) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor identifica fallos persistentes en el item de diagnostico diferencial de magnesio (X01), en las cifras de densidad de siembra de canamo (H01) y en el calculo de poblaciones (H10).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 1.000 millones de parametros en Q8_0, la huella de pesos ronda 1 GB; con el proyector de vision y el contexto de trabajo, se puede estimar un uso de VRAM de entre 2 y 4 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder ejecutarlo; tambien es viable en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, asi como en equipos con memoria unificada.
- Opciones de despliegue: llama.cpp y LM Studio (soporte explicito en la model card), y por extension cualquier runtime compatible con GGUF y mmproj. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Duckets/minicpm-v-4.7-hemp-agri | ~1,0 B | no disponible | Apache 2.0 | GGUF Q8_0 | Ajuste de dominio agricola/canamo sobre MiniCPM-V-4.7-1B |
| openbmb/MiniCPM-V-4.7-1B | ~1,0 B | no disponible | no disponible en esta ficha | safetensors y otros | Modelo base, capacidades generales de vision-lenguaje |
| Alternativas de ~1 B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros VLM de tamano comparable en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada, mas alla de la comparacion interna entre v2 y v3 del propio autor.

## Limitaciones y advertencias

- Rendimiento modesto en el benchmark propio: el ponderado sobre 36 items es de 20,0 y el de 28 items baja a 16,5 frente a 17,5 de v2; la version v3 no es superior en todas las metricas.
- Regresion en conocimiento y diagnostico respecto a v2 (60,0 % frente a 80,0 % y 61,1 % frente a 72,2 %), por lo que conviene evaluar cual de las dos versiones encaja mejor en cada caso.
- Lectura de fotografias nuevas muy limitada (1,5 sobre 5), lo que desaconseja su uso como diagnostico visual autonomo.
- Fallos persistentes documentados: diagnostico diferencial de magnesio (X01), densidad de siembra de canamo (H01) y calculo de poblaciones (H10).
- Riesgo de alucinacion inherente a los modelos de ~1 B de parametros, especialmente en cifras agronomicas y calculos.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- Longitud de contexto no documentada, lo que limita la planificacion de conversaciones largas o documentos extensos.
- Sesgos de dominio: el ajuste esta centrado en canamo y agricultura, por lo que el rendimiento en temas generales puede degradarse respecto al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sobre cultivo de canamo puede estar sujeto a regulacion local; el usuario debe verificar el cumplimiento normativo.
- Solo se publica cuantizacion Q8_0; no hay versiones Q4 o Q5 para entornos con menos memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/minicpm-v-4.7-hemp-agri
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
