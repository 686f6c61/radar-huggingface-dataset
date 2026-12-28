# ambitionmagician/drbrentallenjensen-depositional-systems

## Resumen

`drbrentallenjensen-depositional-systems` es un modelo de generacion de texto de tipo question-answering, ajustado sobre el modelo base SmolLM2-1.7B de Hugging Face, especializado en sistemas deposicionales y ambientes sedimentarios. Lo desarrolla el Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research, y se distribuye en formato GGUF cuantizado Q4_K_M para ejecucion local en CPU.

El modelo responde en ingles a preguntas sobre sistemas fluviales, deltaicos, litorales, de plataforma y marinos profundos, asi como ambientes lacustres, eolicos, glaciales, formacion de turba y carbon, y modelos de facies. Su proposito es servir como asistente offline de dominio especifico, con un tamano de 1,7 mil millones de parametros que cabe en unos 2 GB de RAM.

Es relevante porque representa un caso de ajuste fino de bajo coste sobre un modelo pequeno, orientado a un nicho cientifico concreto, con evaluacion publicada mediante un examen sellado de 49 preguntas y una mejora medible frente al modelo base. La licencia Apache-2.0 facilita su reutilizacion y despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamano del repo 1,1 GB; fichero principal `drbrentallenjensen-depositional-systems-Q4_K_M.gguf` de 1.055.609.184 bytes; pipeline `text-generation`; libreria `gguf`; 342 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, y se ha ajustado para responder preguntas de dominio sobre sistemas deposicionales. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

El conocimiento del modelo se deriva de textos de dominio publico y publicaciones del gobierno de Estados Unidos, entre ellos *Principles of Stratigraphy* de Grabau (1913), *An Introduction to Historical Geology* de Miller (1916), y varios informes del USGS sobre ambientes de formacion de turba y carbon (Flores, 1988; Roehler, 1987; Flores, Cavaroc y Bader, 1999). La evaluacion publicada usa un examen sellado de 49 preguntas con decodificacion greedy y un scorer de token-set F1, con un resultado de 0,2250 frente a 0,1443 del modelo base, una mejora de +0,0807 con intervalo de confianza bootstrap pareado al 95 % de [+0,0301, +0,1336].

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles sobre sistemas deposicionales y ambientes sedimentarios.
- Cobertura de sistemas fluviales (rios trenzados y meandriformes, canales, point bars, diques, crevasse splays, llanuras de inundacion, abanicos aluviales).
- Cobertura de sistemas deltaicos (delta plain, delta front, prodelta, distributarios, capas fore-set, top-set y bottom-set).
- Cobertura de litorales (playas, islas barrera, lagunas, estuarios, marismas mareales).
- Cobertura de plataforma y marino profundo (depositos de plataforma, oozes y arcillas de mar profundo, arrecifes).
- Cobertura de lagos, desiertos y hielo (depositos lacustres, eolicos y glaciales).
- Cobertura de carbon y turba (pantanos y mires, reconocimiento de ambientes portadores de carbon).
- Cobertura de facies (lectura, relacion y apilamiento de facies).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Respuestas cortas y de un solo turno; no mantiene conversaciones largas ni realiza calculos.

## Casos de uso

- Consulta rapida de terminologia geologica en campo o laboratorio: el modelo responde en pocas frases a preguntas como "que es un point bar", util como referencia offline en entornos sin conexion gracias a su ejecucion en CPU con unos 2 GB de RAM.
- Apoyo a estudiantes de geologia sedimentaria: permite repasar conceptos de facies, sistemas fluviales y deltaicos en ingles, con la advertencia de verificar cada respuesta contra una fuente.
- Prototipado de asistentes de dominio en Ollama: se despliega con `ollama run ambitionmagician/drbrentallenjensen-depositional-systems` para integrarlo en flujos locales de pregunta-respuesta.
- Generacion de borradores de descripciones de ambientes deposicionales: util para redactar resumenes iniciales de sistemas sedimentarios que luego se revisan manualmente.
- Experimentacion en investigacion sobre ajuste fino de modelos pequenos: sirve como caso de estudio de adaptacion de SmolLM2-1.7B a un nicho cientifico con evaluacion publicada.
- Base para construir un asistente especializado ampliado: al estar bajo Apache-2.0 y en GGUF, puede integrarse en pipelines de llama.cpp y combinarse con una biblioteca de fuentes searchable, como propone el autor en su starter kit.
- Filtro o preclasificador de consultas geologicas: puede usarse para respuestas preliminares en un sistema mayor que derive las consultas criticas a fuentes verificadas.

## Benchmarks y rendimiento

| Examen sellado (n = 49) | Token-set F1 |
|---|---|
| Modelo base (SmolLM2-1.7B) | 0,1443 |
| drbrentallenjensen-depositional-systems | 0,2250 |
| Mejora | +0,0807 (IC 95 % bootstrap pareado [+0,0301, +0,1336]) |

El examen esta reservado (held out), con sha256 del fichero `a2e17f9cf225022208bed539f6343f2962358e57b527b556990edef3ebda1617`. Ambos modelos se evaluaron con el mismo prompt, la misma decodificacion greedy y el mismo scorer. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2 GB de RAM libre en CPU con la cuantizacion Q4_K_M.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en tarjetas con al menos 2 GB de VRAM, aunque no se documenta soporte GPU explicito.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-depositional-systems`) y llama.cpp con formato ChatML, temperatura 0 y parada en la etiqueta de fin de turno correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en examen de dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-depositional-systems | 1,7 B | no disponible | F1 0,2250 (examen de 49 preguntas) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM2-1.7B (modelo base) | 1,7 B | no disponible | F1 0,1443 en el mismo examen | Apache-2.0 | Hugging Face |
| Otros modelos especializados en geologia de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su modelo base, SmolLM2-1.7B, sobre el examen sellado de dominio. No se dispone de comparativas con otros modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "a menudo solo acierta en parte": un F1 de 0,2250 indica solapamiento parcial de terminos clave con las respuestas de referencia, con omisiones o errores frecuentes y afirmaciones incorrectas expresadas con confianza. Toda respuesta debe verificarse contra una fuente.
- El lenguaje y parte del conocimiento proceden de textos de 1913 y 1916, por lo que algunos terminos e interpretaciones estan desactualizados.
- La cobertura es desigual: el material moderno se centra en sistemas portadores de carbon de rios, deltas y llanuras costeras del oeste de Estados Unidos y el norte de Alaska.
- Las respuestas son cortas y de un solo turno; no mantiene conversaciones largas, no realiza calculos ni cita paginas por si mismo.
- No debe usarse para decisiones de ingenieria, recursos, regulatorias o de seguridad.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion elevado dado el bajo F1 y el ajuste sobre un modelo pequeno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base SmolLM2-1.7B tambien es Apache-2.0, por lo que no hay restricciones adicionales documentadas.
- El modelo se distribuye como demo gratuita; el autor ofrece kits de pago con bibliotecas de fuentes y ejemplos, lo que conviene tener en cuenta al evaluar su soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-depositional-systems
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Starter kit del autor: https://drbrentallenjensen.gumroad.com/l/iddci
- Pro kit del autor: https://drbrentallenjensen.gumroad.com/l/ktuein
