# ambitionmagician/drbrentallenjensen-petroleum-engineering

## Resumen

Petroleum Engineering Specialist (Demo) es un modelo de lenguaje especializado en ingenieria de petroleo publicado por ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research) el 19 de diciembre de 2026. Se trata de un fine-tune del modelo base HuggingFaceTB/SmolLM3-3B (3.075.098.624 parametros) al que se ha fusionado un adaptador especializado y que se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un tamano de repositorio de 1,9 GB.

El modelo esta disenado para responder preguntas directas sobre comportamiento de reservorios, estrategias de perforacion y fundamentos de produccion, con el objetivo de funcionar localmente en hardware convencional sin servicios en la nube ni registro de cuentas. Su relevancia practica radica en que permite consulta offline en campo y estudio de curvas de declinacion, informes de pozos y discusiones del sector energetico en equipos con recursos limitados.

El autor lo presenta explicitamente como una edicion demo complementaria, con una licencia Apache-2.0 permisiva y un unico idioma soportado, el ingles. El modelo acumula 423 descargas y no cuenta con likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only segun el modelo base SmolLM3-3B (no se detalla en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B como modelo base y le fusiona un adaptador especializado en ingenieria de petroleo elaborado por el autor. El resultado se cuantiza a GGUF Q4_K_M, lo que explica que el repositorio pese 1,9 GB frente a los 3.075 millones de parametros en precision completa.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica metrica de entrenamiento aportada es un "recibo de examen sellado": un incremento de +0,6473 en F1 medio de conjuntos de tokens sobre el modelo base en un examen interno de ingenieria de petroleo con ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en este tipo de ejercicios no constituye una garantia de rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre comportamiento de reservorios, estrategias de perforacion y fundamentos de produccion.
- Explicacion de conceptos del sector, comparacion entre opciones tecnicas y resolucion de ejemplos trabajados.
- Estudio guiado: el autor sugiere usarlo para repasar antes de un examen planteando preguntas.
- Apoyo en la interpretacion de informes de pozos y curvas de declinacion.
- Ejecucion local y offline en hardware cotidiano sin dependencia de la nube.
- Compatibilidad con endpoints y runners conversacionales; funciona con Ollama y con cualquier runner compatible con llama.cpp.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso con agentes, vision ni audio.

## Casos de uso

- Estudio previo a examenes: el modelo puede plantear preguntas, explicar conceptos de forma sencilla y resolver ejemplos trabajados paso a paso, funcionando como companero de estudio offline en ingles.
- Consulta en campo sin conectividad: al ejecutarse completamente local en formato GGUF Q4_K_M (1,9 GB), permite resolver dudas basicas sobre perforacion y produccion en ubicaciones sin acceso a internet, como plataformas o vuelos.
- Apoyo a la interpretacion de informes de pozos: el modelo ayuda a revisar terminologia y a entender la estructura de un informe, si bien toda cifra critica debe contrastarse con fuentes primarias.
- Analisis preliminar de curvas de declinacion: puede explicar la forma y las implicaciones de una curva de declinacion y comparar tendencias, util como primer paso antes de un analisis con software especializado.
- Preparacion de preguntas para especialistas: el modelo puede ayudar a redactar listas de preguntas tecnicas para plantear a un ingeniero cualificado o a un proveedor.
- Formacion y divulgacion en el sector energetico: puede servir para seguir discusiones del sector con soporte de consulta inmediata, entrenar personal junior en conceptos basicos y revisar material divulgativo.
- Prototipado y demos integrados con Ollama: al estar disponible en el registro de Ollama, se puede desplegar en minutos para demos internas o validar flujos conversacionales en ingles.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Examen interno de ingenieria de petroleo (F1 medio de conjuntos de tokens) | +0,6473 (delta sobre el modelo base) | Ejercicios plantillados en distribucion; no es una garantia de campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la delta de F1 sobre el modelo base en el examen interno del autor.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB; con overhead de contexto y KV cache se puede ejecutar con around 2,5-3 GB de memoria disponible.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4070 y RTX 4090; tambien en GPU de datacenter como A100 y H100, aunque estas estan sobredimensionadas para el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 3 GB o mas de VRAM; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petroleum-engineering`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-petroleum-engineering | 3,075 M | no disponible | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B | 3,075 M | no disponible en la informacion | Apache-2.0 | HF (modelo base) |
| Modelos generalistas de ~3B en GGUF (p. ej. familias Llama o Qwen) | ~3-4 M | no disponible en la informacion | variables | GGUF en HF |

La comparativa mas directa es frente a su modelo base, SmolLM3-3B: el specialista anade un adaptador de dominio con una mejora reportada de +0,6473 F1 en ejercicios internos del dominio, a costa de reducirse a un unico idioma (ingles) y una unica cuantizacion publicada (Q4_K_M). No hay datos en la informacion disponible sobre su rendimiento frente a modelos generalistas de tamano equivalente en tareas fuera del dominio de petroleo.

## Limitaciones y advertencias

- Es un modelo pequeno de 3B y el propio autor advierte que "puede ser fluido y equivocado": riesgo relevante de alucinacion en datos tecnicos, cifras y normativas.
- El examen interno se compone de ejercicios plantillados en distribucion; la mejora reportada no garantiza rendimiento en problemas de campo reales.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No sustituye el juicio de un ingeniero licenciado, la normativa vigente ni los procedimientos de sitio; cualquier dato critico debe verificarse con fuentes primarias.
- No se documenta la longitud de contexto soportada ni capacidades de tool calling o uso en agentes, lo que limita su integracion en pipelines automatizados.
- Licencia Apache-2.0 permisiva, sin restricciones documentadas para uso comercial, pero al ser una edicion demo complementaria conviene revisar los terminos del modelo base SmolLM3-3B.
- Repositorio con 423 descargas y 0 likes: poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petroleum-engineering
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petroleum-engineering
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
