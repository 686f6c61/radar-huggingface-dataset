# ambitionmagician/drbrentallenjensen-sedimentology

## Resumen

El modelo `drbrentallenjensen-sedimentology`, publicado por `ambitionmagician` bajo la marca Radical Blueprinting Research, es un ajuste fino especializado del modelo base `SmolLM2-1.7B` de Hugging Face orientado a responder preguntas de sedimentología. Está pensado como demostración o versión "starter" de un especialista que cubre tamaño de grano, clasificación, estructuras sedimentarias, transporte y depósito, procesos fluviales y eólicos, estratificación y procedencia de sedimentos.

El autor lo distribuye en formato GGUF cuantizado Q4_K_M (aproximadamente 1,1 GB de repositorio) y también en safetensors, con una licencia Apache-2.0. La propuesta es un asistente especialista de bajo coste que funcione offline en hardware convencional, con respuestas concisas de corte técnico. Los datos del autor indican escasas descargas (624) y un desarrollo reciente, con última actualización el 26 de diciembre de 2026.

La relevancia actual del modelo es acotada: se trata de un experimento de especialización sobre un modelo de 1,7B de parámetros, no de un modelo de propósito general. Su valor reside en demostrar que un ajuste fino pequeño sobre un LLM compacto puede mejorar la recuperación de conceptos técnicos de un dominio concreto en tareas de evaluación cerradas, si bien los propios datos del autor reflejan una mejora modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de SmolLM2-1.7B) |
| Parametros totales | no disponible (etiqueta de modelo base: SmolLM2-1.7B) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors |

Datos adicionales del repositorio: biblioteca `gguf`, pipeline `text-generation`, tamaño del repositorio 1,1 GB, 624 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo ni su procedimiento de entrenamiento más allá de la referencia al modelo base `SmolLM2-1.7B` de Hugging Face. Se trata, por tanto, de un ajuste fino de un transformer pequeño de 1,7B de parámetros, del que no se especifica la configuración de capas, cabezas de atención, longitud de contexto nativa ni el régimen de entrenamiento (número de tokens de ajuste, método de optimización, uso de RLHF o DPO).

El proceso de evaluación sí está documentado: 55 preguntas de sedimentología en conjunto de test retenido, puntuación F1 por conjuntos de tokens, decodificación greedy y el mismo evaluador para el modelo base y el ajustado. El ajuste alcanzó una F1 media de 0,2276 frente a 0,1443 del modelo base, una ganancia de +0,0833 con intervalo de confianza del 95 % por bootstrap emparejado de [+0,0428, +0,1221], superando el umbral preestablecido de +0,05. De las 55 preguntas, 36 mejoraron, 15 empeoraron y 4 empataron. La formación se apoya en fuentes de dominio público y de agencias gubernamentales estadounidenses: Grabau (1913), Colby (USGS Bulletin 1181-A), Guy (USGS TWRI Book 3 Ch. C1), Langbein y Leopold (USGS Professional Paper 422-L), McKee (USGS Water-Supply Paper 2326-B) y Simons, Richardson y Nordin (USGS Professional Paper 462-H).

## Capacidades

- Generación de texto en inglés orientada a consultas y respuestas técnicas del campo de la sedimentología.
- Cobertura de temas como tamaño y clasificación de grano, estructuras sedimentarias, transporte y depósito de sedimentos, procesos fluviales y eólicos, estratificación y procedencia.
- Respuestas concisas, formuladas en registro especialista y basadas en fuentes clásicas y publicaciones del USGS.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el propio repositorio declara únicamente inglés.
- Capacidades especiales (modo de razonamiento explícito, visión, audio): no disponibles.
- Despliegue mediante Ollama con el comando `ollama run ambitionmagician/drbrentallenjensen-sedimentology`.

## Casos de uso

- Consulta rápida de conceptos para estudiantes de geología: el modelo responde preguntas del tipo "qué indica una mala clasificación en una arenisca sobre su depósito" con respuestas breves y en registro técnico, útil como refuerzo fuera de clase.
- Repaso de terminología histórica en sedimentología fluvial: al partir de textos clásicos como Grabau (1913) y de publicaciones del USGS, permite consultar definiciones y conceptos sobre procesos fluviales y transporte de sedimentos.
- Apoyo a la documentación interna de un laboratorio: se puede integrar el GGUF en un entorno sin conexión para resolver dudas de nomenclatura o clasificación durante la redacción de informes preliminares no regulados.
- Asistente de estudio offline en hardware doméstico: el modelo ocupa aproximadamente 1,1 GB en Q4_K_M y puede ejecutarse con Ollama en equipos modestos sin uso de GPU de gama alta.
- Filtro o generador de borradores de definiciones en una wiki geológica: sirve para obtener una primera redacción sobre términos sedimentológicos que luego un especialista revisaría y contrastaría.
- Evaluación de técnicas de ajuste fino de bajo coste: el par base/ajustado y el test retenido de 55 preguntas permiten a investigadores reproducir o tomar como referencia una metodología sencilla de evaluación de ajustes sobre modelos de menos de 2B de parámetros.
- Demostración educativa en asignaturas de sedimentología: el tamaño reducido del modelo facilita mostrarlo en un aula con conexión limitada, siempre aclarando que las respuestas no sustituyen a las publicaciones vigentes.

## Benchmarks y rendimiento

El autor publica una única medición, sobre 55 preguntas de sedimentología retenidas y con F1 por conjuntos de tokens en decodificación greedy:

| Modelo | F1 media |
|---|---|
| Base (HuggingFaceTB/SmolLM2-1.7B) | 0,1443 |
| Sedimentology Specialist | 0,2276 |
| Diferencia | +0,0833 (IC bootstrap 95 %: [+0,0428, +0,1221]) |

El umbral de aprobación fijado de antemano fue +0,05 y se supera. Detalle por filas: 36 mejoradas, 15 empeoradas y 4 empatadas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 1,1 GB y el único formato de cuantización declarado es GGUF Q4_K_M, lo que orienta a un uso en torno a 1,1-1,5 GB de memoria en inferencia con ese archivo, sin cifras confirmadas por el autor.
- GPU recomendadas: no disponibles; el autor no detalla GPU concretas ni recomienda modelos como A100, H100 o RTX 4090.
- Uso en GPU de consumo: viable en principio por tamaño del archivo GGUF Q4_K_M, aunque el autor no publica requisitos ni mediciones que lo confirmen.
- Opciones de despliegue: Ollama mediante `ollama run ambitionmagician/drbrentallenjensen-sedimentology`; el repo también contiene safetensors y la librería declarada es `gguf`. No se documentan vLLM, llama.cpp, TGI ni otros despliegues alternativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. La única comparación publicada es con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | F1 en el test de sedimentología | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentology Specialist | no disponible (base SmolLM2-1.7B) | no disponible | 0,2276 | Apache-2.0 | Hugging Face y Ollama |
| SmolLM2-1.7B (base) | 1,7B | no disponible | 0,1443 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El propio autor califica el modelo de demostración/versión starter y la mejora en el examen como real pero modesta (+0,08 sobre el base).
- Riesgo de alucinación: el autor advierte explícitamente de que el modelo puede ser fluido y estar equivocado ("can still be fluent and wrong").
- Cobertura sesgada: la mayor parte del material de origen es un texto de 1913 y publicaciones del USGS sobre sedimento fluvial, por lo que ciertos términos e interpretaciones son históricos y el foco se concentra en procesos fluviales.
- Idioma: solo inglés declarado; no hay información sobre calidad en otros idiomas.
- Longitud de contexto: no documentada; el tamaño del modelo base tampoco consta en la información suministrada.
- Aviso de uso: no debe emplearse para decisiones de ingeniería, regulatorias o de seguridad; se presenta como apoyo de estudio y referencia, con necesidad de verificar cualquier dato crítico contra publicaciones actuales.
- Restricciones de licencia: Apache-2.0, que permite uso comercial siempre que se cumplan sus condiciones de atribución y avisos; el modelo card, no obstante, recomienda limitar su uso a estudio y referencia.
- Datos de adopción muy bajos (0 likes, 624 descargas) y ausencia de validación independiente; conviene tratar sus resultados con cautela.
- No hay datos públicos sobre sesgos, metodología de ajuste ni evaluación más allá del test de 55 preguntas del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentology
- Página en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentology
- Starter kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/lavsuq
- Pro kit en Gumroad: https://drbrentallenjensen.gumroad.com/l/sxmps
- Modelo base referenciado: HuggingFaceTB/SmolLM2-1.7B (disponible en Hugging Face; no se ha enlazado desde la model card)
