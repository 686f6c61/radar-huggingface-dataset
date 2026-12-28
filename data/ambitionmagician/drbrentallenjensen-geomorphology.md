# ambitionmagician/drbrentallenjensen-geomorphology

## Resumen

`drbrentallenjensen-geomorphology` es un modelo especializado en geomorfología desarrollado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino (fine-tuning con adapter fusionado) del modelo base SmolLM3-3B de Hugging Face, distribuido en formato GGUF cuantizado Q4_K_M y orientado a ejecución local en equipos de consumo.

El modelo resuelve un nicho concreto: asistencia educativa y de referencia sobre procesos geomorfológicos como erosión, deposición, levantamiento tectónico y meteorización. Su relevancia radica en que demuestra el patrón de especialización de modelos pequeños (3B parámetros) mediante adapters, con un incremento reportado de +0,6722 de F1 medio sobre el modelo base en un examen propio de geomorfología.

Al ser un modelo de 3.075.098.624 parámetros cuantizado a Q4_K_M (aproximadamente 1,9 GB), está diseñado para funcionar sin conexión en portátiles y equipos modestos, con despliegue directo mediante Ollama o cualquier runner compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B), no disponible el detalle exacto de capas y atencion |
| Parametros totales | 3.075.098.624 (~3,08 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de 3.075 millones de parametros de Hugging Face, al que se le ha fusionado un adapter especializado en geomorfologia. El resultado se ha cuantizado a GGUF Q4_K_M para su distribucion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del adapter, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el proceso de especializacion por adapter fusionado sobre un modelo base pequeno, que permite obtener un asistente de dominio con un coste de almacenamiento de 1,9 GB. El autor reporta una mejora de +0,6722 en F1 medio de conjuntos de tokens (token-set F1) sobre el modelo base en un examen propio de geomorfologia con ejercicios plantillados en distribucion; el propio autor advierte que esta metrica no garantiza rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de geomorfologia.
- Explicacion de conceptos: valles, dunas, terrazas, erosion, deposicion, levantamiento tectonico y meteorizacion.
- Comparacion de opciones y resolucion de ejemplos paso a paso (worked examples).
- Generacion de preguntas tipo examen y modo de repaso (quiz) para estudiantes.
- Redaccion de preguntas para consultar a un experto humano.
- Ejecucion totalmente offline, sin servidores remotos ni registro.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio universitario de geomorfologia: el modelo actua como companero de estudio que explica conceptos (por ejemplo, formacion de terrazas fluviales) y resuelve ejercicios paso a paso, adecuado por su especializacion y su ejecucion local sin coste de API.
- Preparacion de examenes: genera preguntas tipo test y sesiones de repaso sobre procesos erosivos y deposicionales, aprovechando el entrenamiento con ejercicios plantillados descrito por el autor.
- Trabajo de campo sin conectividad: al ejecutarse en un portatil con Ollama, permite consultar terminologia y procesos geologicos en zonas sin cobertura, aunque el autor advierte que no sustituye fuentes primarias.
- Apoyo a la docencia: profesores pueden usar el modelo para borradores de preguntas o explicaciones introductorias, revisando siempre el contenido antes de publicarlo.
- Evaluacion preliminar de riesgo de erosion: como primera aproximacion cualitativa a procesos de erosion en un terreno descrito en texto, siempre con validacion por un profesional licenciado.
- Redaccion de consultas para especialistas: ayuda a formular preguntas tecnicas bien estructuradas que un estudiante o tecnico enviara a un geologo o geomorfologo.
- Demostracion de fine-tuning de modelos pequenos: util para desarrolladores que quieran replicar el flujo adapter + GGUF sobre SmolLM3-3B para otros dominios.

## Benchmarks y rendimiento

El autor reporta una unica metrica propia, no estandar:

| Metrica | Resultado | Notas |
|---|---|---|
| Delta token-set F1 medio vs. SmolLM3-3B | +0,6722 | Examen propio de geomorfologia, ejercicios plantillados en distribucion; no es una garantia de campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantizacion Q4_K_M (tamano del archivo 1,9 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media-baja; tambien en Apple Silicon via Metal.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geomorphology`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-geomorphology | ~3,08 B | no disponible | Geomorfologia (adapter fusionado) | Apache-2.0 | GGUF Q4_K_M |
| SmolLM3-3B (modelo base) | ~3,08 B | no disponible | Generalista | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens (segun documentacion publica del modelo) | Generalista | Apache-2.0 | safetensors, GGUF |

La ventaja diferencial frente al modelo base y a generalistas del mismo tamano es la especializacion en geomorfologia medida con la metrica propia del autor; la desventaja es el soporte limitado a ingles y la ausencia de benchmarks estandar que permitan comparar de forma objetiva con alternativas.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de demostracion pequeno que "puede ser fluido y estar equivocado": riesgo de alucinacion relevante en contenido tecnico.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La metrica de mejora (+0,6722 F1) procede de un examen propio con ejercicios plantillados en distribucion y no garantiza rendimiento en aplicaciones reales.
- No es sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de sitio, segun el autor.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo se distribuye como demo gratuita y el autor comercializa un "Pro kit" aparte.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines de automatizacion complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geomorphology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geomorphology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/zcrrju
