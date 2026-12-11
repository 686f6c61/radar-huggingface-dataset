# naiss-se/hemma-gemma-4-12b-v0.7

## Resumen

`hemma-gemma-4-12b-v0.7` es la version 0.7 del modelo sueco de NAISS, construida a partir de Gemma-4-12B y postentrenada mediante aprendizaje por refuerzo con recompensas verificables (RLVR) sobre entornos programaticos en sueco. El modelo parte directamente del checkpoint `naiss-se/hemma-gemma-4-12b-v0.6` y aplica 600 pasos de Direct GRPO con un KL ultrabajo (0,00062) y una tasa de aprendizaje de 1,0e-6.

Con 11.959.730.224 parametros totales (unos 12B) y pesos en safetensors, el modelo esta disenado para tareas de generacion de texto, razonamiento y respuesta basada en datos oficiales suecos. Su propuesta de valor es el ajuste fino sobre datos publicos suecos verificables (estadisticas de Kolada y SCB, entornos de agencias publicas y RAG sobre documentos reales), con un enfasis explicito en evitar la contaminacion con conjuntos de evaluacion como EuroEval.

La relevancia actual radica en que es un ejemplo de postentrenamiento RLVR de bajo coste (10 horas en un nodo H200) sobre un modelo base abierto con licencia Gemma, con mejoras medibles en tareas de conocimiento sueco (`valeu-sv` +4,61 puntos) y un rendimiento estable en la media de 27 tareas de EuroEval SV (57,46). Esta pensado para desarrolladores que necesiten un modelo especializado en sueco con capacidades de razonamiento y uso de herramientas sobre datos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4, tag `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 24,0 GB |
| Modalidad | image-text-to-text (segun tags), pipeline `text-generation` |
| Modelo base | `naiss-se/hemma-gemma-4-12b-v0.6` |
| Descargas / likes | 214 / 0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la familia Gemma-4 (tag `gemma4_unified`) y la libreria transformers. El modelo se presenta como un transformer de aproximadamente 12B parametros, sin indicacion de que sea un modelo de mezcla de expertos. La modalidad declarada en los tags es image-text-to-text, aunque el pipeline principal es text-generation.

El entrenamiento se articula en varias etapas encadenadas. La version 0.6 aplico un Delta SFT con 30% de replay (sin regresion) seguido de 300 pasos de GRPO sobre la 0.5. La version 0.7 continua con 600 pasos de Direct GRPO (`r=16`, `lr=1.0e-6`, 10 h 00 min en Berzelius H200, `KL = 0.00062`) sobre una mezcla de 7.573 tareas suecas verificables distribuidas en mas de 250 entornos (`naiss-se/svenska-rl`), entornos de agencias y oficinas publicas suecas, RAG anclado a documentos reales y estadisticas oficiales de Kolada API v3 y SCB PxWebAPI 2.0. Se excluyen explicitamente EuroEval, `COURTS` y `JO` para evitar contaminacion. Los datos de postentrenamiento son de licencia abierta o dominio publico sueco (CC0 / PSI); se excluyen libros con copyright, sentencias judiciales suecas y decisiones del JO.

## Capacidades

- Generacion de texto y conversacion multi-turno en sueco e ingles.
- Razonamiento sobre conocimiento especifico de Suecia: gobierno, sector publico, derecho, sanidad y estadisticas oficiales.
- Respuesta anclada a datos (grounded RAG) sobre documentos publicos suecos y estadisticas de Kolada v3 y SCB PxWebAPI 2.0.
- Resolucion de tareas verificables: gramatica sueca, NLI/lectura, puzles de logica tipo zebra, hechos suecos.
- Seguimiento de instrucciones multi-idioma (`multi-ifeval-sv`).
- Capacidad declarada de image-text-to-text segun los tags del repositorio (sin detalle de uso en la model card).
- El modo de razonamiento (etiquetas think) existe en la familia, pero la model card indica servir sin `--reasoning-parser gemma4`; los resultados reportados corresponden al modo no razonador.
- Soporte de tool calling y agentes: no se documenta explicitamente en la model card; no disponible.

## Casos de uso

- Consulta de estadisticas oficiales suecas: el modelo esta entrenado sobre Kolada v3 y SCB PxWebAPI 2.0 con respuestas verificadas en Python, por lo que puede responder preguntas sobre datos municipales y nacionales de Suecia con anclaje a la fuente.
- Atencion al ciudadano en el sector publico: gracias a su entrenamiento en entornos de agencias y oficinas publicas suecas y su rendimiento del 100% en las pruebas de Public Sector & Law y Grounded Table-RAG, es adecuado para asistentes que respondan sobre tramites y normativa.
- RAG documental sobre textos publicos suecos: el modelo se entrena con contextos reales de `swedish-dynaword` (dominio publico) y muestra un 0,60% de alucinacion en `ragtruth-sv`, lo que lo hace util para responder citando pasajes.
- Asistencia clinica y medica en sueco: obtuvo 100% en las pruebas de Clinical & Medical de `sv-eval quick`, por lo que puede emplearse en tareas de extraccion y resumen de informacion sanitaria en sueco.
- Procesamiento de lenguaje natural sueco en pipelines de evaluacion: sirve como modelo de referencia para tareas de NLI, lectura y gramatica sueca, con mejoras medibles en `valeu-sv` (+4,61) y `winogrande-sv` (+1,64).
- Generacion de contenido y resumen en sueco para medios o administraciones: su ventana de contexto de al menos 16.384 tokens (segun el ejemplo de vLLM) permite procesar documentos largos y mantener coherencia en conversaciones multi-turno.
- Evaluacion de seguridad y moderacion en sueco: el modelo alcanza el 100% en el pilar de Swedish Safety de `sv-eval quick`, lo que lo hace util como componente en sistemas de filtrado o clasificacion de contenido en sueco.

## Benchmarks y rendimiento

Resultados publicados en la model card (EuroEval Swedish, 27 tareas):

| Metrica / Tarea | v0.5 | v0.6 | v0.7 | Delta (v0.7 vs v0.6) |
|---|---:|---:|---:|---:|
| Media EuroEval SV (27 tareas) | 57,21 | 57,43 | 57,46 | +0,03 (+0,25 vs v0.5) |
| `valeu-sv` (0-shot) | — | 28,98 | 33,59 | +4,61 |
| `winogrande-sv` (0-shot) | — | 38,62 | 40,26 | +1,64 |
| `zebra-puzzles-easy-sv` (0-shot) | — | 77,38 | 78,48 | +1,10 |
| `swedish-facts` (0-shot) | 25,82 | 26,67 | 27,01 | +0,34 |
| `multi-ifeval-sv` (0-shot) | 85,60 | 87,87 | 87,23 | -0,64 |
| `ragtruth-sv` alucinacion (menor es mejor) | 0,64% | 0,44% | 0,60% | +0,16% |

Evaluaciones adicionales:

| Evaluacion | Resultado |
|---|---|
| `sv-eval quick` (30 pruebas deterministicas, 10 pilares suecos) | 24/30 (80,0%); 100% en Grammar, Reading/NLI, Clinical & Medical, Public Sector & Law, Grounded Table-RAG y Swedish Safety |
| `sv-open-data-rl` v2 `test.jsonl` (60 tareas sin fuga, Kolada v3 + SCB PxWebAPI 2.0) | 51/60 (85,0%) en 102,3 s |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para pesos (12B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 48 GB para servir con contexto de 16.384 tokens.
- GPU recomendadas: H200 (usada en el entrenamiento, 10 h para 600 pasos de GRPO), A100 80 GB, H100 80 GB. Para inferencia en bf16 con contexto largo, A100/H100 de 80 GB o varias GPU de 24-48 GB.
- Cabe en GPU de consumo: no en bf16 con contexto completo en una sola GPU de 24 GB; seria necesario cuantizar (no se publican pesos GGUF) o usar contexto reducido. Con cuantizacion a 8 bits cabria en 24 GB, pero no hay artefactos oficiales.
- Opciones de despliegue: vLLM (ejemplo oficial con `--dtype bfloat16 --max-model-len 16384`), transformers. No se documentan integraciones con llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de evaluacion (102,3 s para 60 tareas en `sv-open-data-rl` v2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hemma-gemma-4-12b-v0.7` | ~12B | no disponible (ejemplo 16.384) | EuroEval SV 57,46; `sv-eval quick` 80% | gemma | Hugging Face (214 descargas) |
| `hemma-gemma-4-12b-v0.6` (version anterior) | ~12B | no disponible | EuroEval SV 57,43 | gemma | Hugging Face |
| `hemma-gemma-4-12b-v0.5` (version anterior) | ~12B | no disponible | EuroEval SV 57,21 | gemma | Hugging Face |
| Otros modelos suecos de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no compara con modelos de otros autores; la unica comparativa disponible es entre versiones del propio modelo.

## Limitaciones y advertencias

- Especializado en sueco e ingles: no se garantiza un rendimiento adecuado en otros idiomas.
- Los benchmarks reportados son unicamente en sueco (EuroEval SV y `sv-eval`); no hay evaluaciones en ingles ni en tareas generales como MMLU o HumanEval.
- La mejora en la media de EuroEval SV respecto a v0.6 es marginal (+0,03), y `multi-ifeval-sv` empeora (-0,64); el ajuste RL no es uniformemente positivo.
- La alucinacion en `ragtruth-sv` sube de 0,44% a 0,60% respecto a v0.6, aunque sigue por debajo de v0.5.
- La model card advierte de servir sin `--reasoning-parser gemma4`; los resultados reportados corresponden al modo no razonador, y no se documenta el rendimiento en modo razonamiento.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para la familia Gemma; conviene revisarlos antes de desplegar en produccion.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El modelo hereda los sesgos de su modelo base y de los datos de postentrenamiento (fuentes publicas suecas), no evaluados en la model card.
- El contexto maximo no se declara formalmente; el valor de 16.384 aparece solo como ejemplo de configuracion de vLLM.
- No se documentan capacidades de tool calling ni de agentes multi-paso, pese a la orientacion a tareas verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Modelo base (v0.6): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Organizacion NAISS en Hugging Face: https://huggingface.co/naiss-se
- Dataset de RL sueco: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de datos abiertos suecos para RL: https://huggingface.co/datasets/naiss-se/sv-open-data-rl
- Dataset `swedish-dynaword`: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Panel de ejecuciones de entrenamiento: https://learn.renaissancelabs.eu/runs/
- Kolada API v3: https://api.kolada.se/v3
- SCB PxWebAPI 2.0: https://www.scb.se/api
