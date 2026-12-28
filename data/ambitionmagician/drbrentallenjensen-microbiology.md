# ambitionmagician/drbrentallenjensen-microbiology

## Resumen

drbrentallenjensen-microbiology es un modelo de generacion de texto especializado en microbiologia, publicado por el autor ambitionmagician (Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador de especialista fusionado y cuantizado en formato GGUF Q4_K_M, lo que reduce el peso a aproximadamente 1,9 GB.

El modelo resuelve el problema de disponer de un asistente de estudio y referencia sobre taxonomia microbiana, mecanismos patogenicos y roles ambientales de microorganismos que funcione de forma completamente offline, sin servicios en la nube ni cuentas de usuario. Su relevancia actual radica en que demuestra el patron de especializacion de un modelo pequeno (3B parametros) mediante adaptadores fusionados y cuantizacion, ejecutable en hardware cotidiano.

El autor lo presenta explicitamente como una demo gratuita de un kit Pro de pago que incluye una biblioteca de referencia offline buscable y ejemplos resueltos. La model card incluye un "recibo" de evaluacion interna: una mejora de +0,6940 de F1 medio por conjunto de tokens sobre el modelo base en un examen de microbiologia propio con ejercicios plantillados en distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de aproximadamente 3.075 millones de parametros. Sobre ese modelo base se ha fusionado un adaptador de especialista en microbiologia y el resultado se ha cuantizado a GGUF Q4_K_M. No se dispone de informacion sobre la arquitectura detallada del base (atencion, capas, dimensiones), el numero de tokens de entrenamiento del adaptador, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica cifra de entrenamiento publicada es el delta de evaluacion: +0,6940 de F1 medio por conjunto de tokens sobre el modelo base en un examen de microbiologia de retencion propio, con ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en ejercicios plantillados no constituye una garantia de rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre taxonomia microbiana, mecanismos patogenicos y roles ambientales de microorganismos.
- Explicacion de conceptos, comparacion de opciones, resolucion de ejemplos paso a paso y generacion de preguntas de repaso.
- Funcionamiento completamente offline, sin servicios en la nube ni cuentas de usuario.
- Compatibilidad con runners de llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (etiquetas think), vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Estudio academico y preparacion de examenes: el modelo actua como interlocutor para explicar conceptos de microbiologia, comparar dos mecanismos o generar preguntas de repaso antes de un examen, ejecutandose en un portatil sin conexion.
- Comprension de resultados de laboratorio: el usuario puede plantear preguntas sobre el significado de un resultado microbiologico y recibir una explicacion orientativa, siempre verificando contra fuentes primarias dado el riesgo de error del modelo.
- Uso en campo sin conectividad: al funcionar offline en GGUF Q4_K_M (1,9 GB), puede desplegarse en un portatil o dispositivo local en entornos sin internet, como trabajo de campo o vuelos.
- Apoyo a la docencia: un profesor puede usarlo para generar borradores de preguntas o ejemplos de microbiologia que luego revisa y edita.
- Referencia rapida para divulgacion: redaccion de explicaciones sencillas sobre como las bacterias intercambian genes o los virus infectan celulas, como punto de partida para material divulgativo.
- Prototipado de asistentes especializados: sirve como ejemplo tecnico de especializacion de un modelo de 3B mediante adaptador fusionado y cuantizacion GGUF, replicable para otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es interno y del propio autor:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen de microbiologia de retencion (ejercicios plantillados) | Delta F1 medio por conjunto de tokens frente al modelo base | +0,6940 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB de pesos en Q4_K_M mas la memoria de contexto y overhead del runner; cabe holgadamente en GPUs consumer de 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-microbiology`), llama.cpp y cualquier runner compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-microbiology | 3,075 B | No disponible | Microbiologia (adaptador fusionado) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075 B | No disponible | Generalista | Apache-2.0 | HF |
| Modelos GGUF de 3B para estudio general | No disponible | No disponible | Generalista | Variable | HF |

La comparativa directa mas relevante es con su propio modelo base SmolLM3-3B: el especialista reporta una mejora interna de +0,6940 de F1 en el examen de microbiologia del autor, a costa de un enfoque mas restringido al dominio. No se dispone de datos para comparar con otros especialistas de microbiologia de tamano similar.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno y que "puede ser fluido y estar equivocado": el riesgo de alucinacion es relevante y cualquier dato critico debe verificarse contra fuentes primarias.
- No es sustituto del juicio de un profesional licenciado, de normativa vigente ni de procedimientos de laboratorio.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La evaluacion publicada se basa en ejercicios plantillados en distribucion del propio autor, no en benchmarks independientes ni en datos de campo.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como demo gratuita de un kit Pro de pago; conviene revisar las condiciones del kit Pro si se pretende usar en produccion.
- No se documentan mecanismos de seguridad, filtrado de contenido ni mitigaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-microbiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-microbiology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com/l/gnpmbn
