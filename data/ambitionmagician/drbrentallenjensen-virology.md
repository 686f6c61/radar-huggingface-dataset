# ambitionmagician/drbrentallenjensen-virology

## Resumen

`ambitionmagician/drbrentallenjensen-virology` es un modelo de generacion de texto especializado en virologia, publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de autor `ambitionmagician`. Se trata de un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parametros) al que se ha fusionado un adaptador de dominio virologico y que se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (1,9 GB de tamano de repositorio).

El modelo esta pensado como una herramienta de estudio y consulta offline: estructura de virus, ciclos de replicacion, respuesta inmunitaria del huesped y consideraciones de bioseguridad. Su propuesta practica es ejecutarse en hardware convencional sin dependencia de la nube ni de cuentas de usuario, lo que lo hace adecuado para entornos sin conectividad o con requisitos de privacidad.

Es relevante ahora por el auge de los modelos especializados pequenos derivados de bases de 3B parametros: permiten desplegar asistentes de dominio en portatiles y equipos de campo con huella de memoria reducida, a costa de asumir una calidad inferior a la de modelos frontera. El autor declara una mejora de +0,7065 de F1 medio sobre conjuntos de tokens frente al modelo base en su examen interno de virologia, medido con ejercicios plantillados dentro de la distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles de capas y atencion no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Libreria | gguf (compatible con llama.cpp y Ollama) |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Etiqueta conversacional | Si (conversational) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3.075.098.624 parametros. La ficha del autor indica que se ha fusionado un adaptador especializado en virologia sobre el modelo base y que el resultado se ha cuantizado a GGUF Q4_K_M. No se detalla el metodo de ajuste (LoRA, QLoRA u otro), el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica metrica de entrenamiento publicada es un "recibo de examen sellado": un delta de +0,7065 de F1 medio sobre conjuntos de tokens respecto al modelo base en un examen de virologia fuera de muestra, compuesto por ejercicios plantillados dentro de la distribucion. El propio autor advierte que una puntuacion en ejercicios plantillados no constituye una garantia de comportamiento en campo.

## Capacidades

- Generacion de texto en ingles orientada a contenido de virologia: estructura viral, ciclos de replicacion, respuesta inmunitaria del huesped y consideraciones de seguridad.
- Formato conversacional con soporte para dialogos de varios turnos (etiqueta `conversational` en los metadatos del Hub).
- Explicaciones simplificadas de conceptos, comparaciones entre opciones y ejemplos resueltos paso a paso, segun la model card.
- Generacion de preguntas tipo examen y simulacion de interrogatorios de estudio.
- Redaccion de borradores de preguntas para consultar a un experto humano.
- Ejecucion completamente offline, sin llamadas a la nube.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.

## Casos de uso

- Estudio academico offline: estudiantes de microbiologia pueden repasar ciclos de replicacion y estructura viral en un portatil sin conexion, usando el modelo como companero de estudio para explicaciones y preguntas de repaso.
- Generacion de cuestionarios de autoevaluacion: el modelo puede redactar preguntas plantilladas a partir de un temario de virologia, aprovechando que el ajuste se ha realizado sobre ejercicios de ese tipo.
- Consulta en entornos de campo o laboratorio sin red: al ejecutarse con Ollama o llama.cpp sobre hardware convencional, sirve de referencia rapida en instalaciones con conectividad restringida.
- Borrador de preguntas para expertos: el modelo puede ayudar a formular preguntas tecnicas concretas antes de una consulta con un virologo o autoridad sanitaria, reduciendo el coste de la interaccion.
- Prototipado de asistentes conversacionales de dominio: desarrolladores que necesiten un chatbot de nicho con licencia Apache-2.0 pueden usarlo como punto de partida y validar el pipeline de despliegue con GGUF.
- Formacion y divulgacion: redaccion de explicaciones introductorias sobre vacunas e inmunidad para materiales educativos, siempre con revision humana posterior.
- Evaluacion comparativa de ajustes de dominio: sirve como caso de estudio de un adaptador fusionado sobre un modelo base de 3B, util para investigadores que analicen el coste y beneficio de especializar modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es el declarado por el autor:

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Delta de F1 medio sobre conjuntos de tokens frente al modelo base | +0,7065 | Examen interno de virologia, ejercicios plantillados dentro de la distribucion |

No hay comparacion publicada con modelos similares ni resultados en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion Q4_K_M de 1,9 GB, mas la sobrecarga de la ventana de contexto (la longitud de contexto no esta documentada, por lo que la cifra es orientativa).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y superiores, asi como en GPUs de datacenter (A100, H100) donde quedaria infrautilizada.
- Ejecucion en CPU: viable en equipos de sobremesa y portatiles modernos con llama.cpp u Ollama, dado el tamano de 3B parametros a 4 bits.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-virology`), llama.cpp y cualquier runtime compatible con GGUF; los metadatos indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-virology | 3,075B | No disponible | Apache-2.0 | GGUF Q4_K_M | Virologia (ingles) |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,075B | No disponible en la informacion | Apache-2.0 | Safetensors y GGUF | Generalista |
| Otros modelos especializados de ~3B en GGUF | No disponible | No disponible | No disponible | GGUF | No disponible |

El unico comparable directo documentado es el modelo base `SmolLM3-3B`, del que este modelo hereda arquitectura, tamano y licencia, y frente al cual el autor reporta el delta de +0,7065 de F1 en su examen interno. No se dispone de datos para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El propio autor lo califica como un modelo de demostracion pequeno que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato critico contra fuentes primarias.
- Riesgo de alucinacion en contenido cientifico: no es un sustituto del juicio de un profesional licenciado, de la normativa vigente ni de los procedimientos de un centro.
- La metrica de rendimiento procede de ejercicios plantillados dentro de la distribucion; no garantiza generalizacion a consultas reales.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta publicada, lo que dificulta planificar cargas de trabajo con documentos largos.
- Solo se distribuye en GGUF Q4_K_M; no hay versiones en safetensors ni cuantizaciones alternativas (Q8, Q5, etc.) para ajustar el equilibrio precision/memoria.
- Sesgos conocidos: no documentados, pero hereda los del modelo base SmolLM3-3B, no evaluados en esta ficha.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no incluye garantia.
- El autor promociona un "Pro kit" de pago con biblioteca de referencia offline, lo que conviene tener en cuenta al evaluar el soporte a largo plazo del modelo gratuito.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-virology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-virology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/rrqlih
