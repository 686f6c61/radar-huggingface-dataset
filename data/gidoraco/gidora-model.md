# GidoraCo/Gidora-model

## Resumen

Gidora-v03.01 es un modelo de lenguaje propietario desarrollado por GidoraCo, centrado en la comprension y generacion de texto en persa (farsi). Forma parte del ecosistema Gidora AI y esta disenado para conversacion, generacion de texto, respuesta a preguntas, resumen, traduccion, analisis de texto y extraccion de informacion. A diferencia de la mayoria de modelos publicados en Hugging Face, no distribuye sus pesos: se accede a el exclusivamente mediante una API compatible con el formato de OpenAI, alojada en infraestructura propia de GidoraCo.

La relevancia de este modelo reside en su especializacion en persa, un idioma con cobertura comparativamente baja en los grandes modelos multilingues abiertos, y en la publicacion de una evaluacion propia sobre el benchmark FarSense, con 1.470 muestras repartidas en siete categorias de tarea. Sin embargo, la ausencia de pesos, de arquitectura documentada y de resultados numericos en la model card limita severamente la evaluacion independiente.

No se dispone de informacion publica sobre arquitectura, numero de parametros, longitud de contexto ni proceso de entrenamiento. La model card unicamente documenta capacidades funcionales, metodo de acceso y el marco de evaluacion empleado, por lo que esta ficha refleja esa escasez de datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | Persa (principal) e ingles; la model card menciona "otros idiomas principales" sin especificar |
| Licencia | other (propietaria; sin derechos de redistribucion ni uso comercial otorgados por el repositorio) |
| Formato de pesos | no disponible (pesos no distribuidos publicamente) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo: se desconoce si emplea un transformer denso, una arquitectura de mezcla de expertos (MoE) o cualquier otra variante, asi como el numero de parametros, la longitud de contexto o las tecnicas de atencion utilizadas. La model card indica explicitamente que "la arquitectura interna y la infraestructura de despliegue no se distribuyen publicamente".

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporcion de persa frente a otros idiomas), ni sobre si se aplicaron tecnicas de ajuste como RLHF, DPO o instruction tuning. La unica informacion tecnica verificable es el modo de servicio: despliegue en infraestructura dedicada de GidoraCo, API compatible con OpenAI, autenticacion mediante Bearer Token y soporte de streaming de respuestas.

## Capacidades

- Generacion de texto en persa y en otros idiomas principales.
- Respuesta a preguntas (question answering) en persa.
- Resumen de texto (summarization).
- Traduccion entre idiomas.
- Analisis de texto y extraccion de informacion estructurada.
- Conversaciones multi-turno.
- Respuestas en streaming a traves de la API.
- Compatibilidad con el formato de peticiones de la API de OpenAI, lo que facilita la integracion con SDKs y herramientas existentes.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno con usuarios iranies o de la diaspora, gracias a su especializacion en farsi y al soporte de streaming para respuestas percibidas como mas rapidas. La longitud de contexto disponible no esta documentada, por lo que conviene validar el comportamiento en hilos largos.
- Resumen de documentos en persa: articulos, informes o correspondencia administrativa pueden condensarse mediante la API, lo que resulta util para medios de comunicacion o departamentos legales que operan en farsi.
- Traduccion persa-ingles y viceversa: integrable en flujos de localizacion de contenido o en plataformas de publicacion bilingues, aprovechando la compatibilidad con el formato OpenAI para conectar con herramientas de traduccion existentes.
- Extraccion de informacion de formularios y textos no estructurados: por ejemplo, extraer entidades (nombres, fechas, importes) de documentos en persa para alimentar bases de datos o sistemas de gestion documental.
- Analisis de sentimiento y clasificacion de texto en persa: la evaluacion FarSense incluye tareas de clasificacion (verdadero/falso, opcion multiple y cloze), lo que sugiere utilidad en moderacion de contenido o analisis de opiniones en redes sociales persas.
- Asistentes conversacionales especializados: dado el acceso via API compatible con OpenAI, puede sustituir a modelos genericos en productos orientados al mercado persa sin reescribir la capa de integracion.
- Investigacion linguistica sobre persa: investigadores pueden solicitar acceso de evaluacion restringido para comparar el modelo con alternativas multilingues en tareas de comprension y generacion en farsi.

## Benchmarks y rendimiento

La model card referencia una evaluacion sobre el benchmark FarSense, con 1.470 muestras en siete categorias de tarea. Para tareas de clasificacion (verdadero/falso, opcion multiple y cloze) se reportan accuracy, precision, recall y F1-score; para generacion de texto (causa-efecto, contrafactual, explicacion y cloze) se reportan BLEU-4 y ROUGE-L. Sin embargo, los valores numericos no se incluyen en la informacion disponible: solo se enlaza al repositorio de evaluacion en Hugging Face.

| Benchmark | Tarea | Metrica | Resultado |
|---|---|---|---|
| FarSense | Clasificacion (T/F, multiple choice, cloze) | Accuracy, precision, recall, F1 | no disponible en esta ficha (ver repositorio de evaluacion) |
| FarSense | Generacion (causa-efecto, contrafactual, explicacion, cloze) | BLEU-4, ROUGE-L | no disponible en esta ficha (ver repositorio de evaluacion) |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no distribuirse los pesos ni documentarse el tamano del modelo, no es posible estimar requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo no se puede ejecutar localmente al no publicarse pesos.
- Opciones de despliegue: exclusivamente mediante la API de GidoraCo (compatible con OpenAI, autenticacion Bearer Token, streaming). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que estos requieren pesos locales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el modelo no publica parametros, contexto ni resultados numericos de benchmarks. A modo orientativo, se puede situar frente a alternativas con soporte de persa, aunque la comparacion es cualitativa:

| Modelo | Desarrollador | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Gidora-v03.01 | GidoraCo | no disponible | no disponible | Propietaria | Solo API |
| Modelos multilingues abiertos (familia Llama, Qwen, Mistral) | Meta, Alibaba, Mistral AI | 7B-70B+ segun variante | 8K-128K segun variante | Abierta (con condiciones) | Pesos descargables |
| Modelos especializados en persa de comunidades abiertas | Diversos | Variable | Variable | Variable | Pesos descargables |

La diferencia principal es que las alternativas abiertas permiten inspeccion, ajuste fino y despliegue local, mientras que Gidora solo ofrece acceso remoto bajo acuerdo con GidoraCo.

## Limitaciones y advertencias

- Opacidad total: no se publican arquitectura, parametros, contexto ni datos de entrenamiento, lo que impide auditar el modelo o reproducir su comportamiento.
- Resultados de benchmark no verificables de forma independiente: la model card indica que el repositorio publico no incluye las respuestas de referencia ni las claves de correccion, y anima a una evaluacion externa que aun no consta.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir informacion falsa o inventada; no se documentan tasas de alucinacion ni mecanismos de mitigacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos, y el entrenamiento esta presumiblemente centrado en persa, lo que puede degradar el rendimiento en otros idiomas.
- Idioma: aunque se mencionan "otros idiomas principales", no se especifica cuales ni con que calidad; el rendimiento fuera del persa es una incognita.
- Licencia restrictiva: el repositorio no otorga derechos de redistribucion ni de uso comercial; cualquier uso esta sujeto a un acuerdo de acceso con GidoraCo. No es un modelo de codigo abierto pese a estar alojado en Hugging Face.
- Dependencia de proveedor: al no haber pesos, el usuario queda ligado a la infraestructura y a las condiciones de servicio de GidoraCo, con riesgo de cambios de precio, cuota o disponibilidad.
- Disponibilidad de la API: los limites de uso dependen del acuerdo de acceso; no se publican niveles de servicio ni garantias.
- Fecha de creacion del repositorio inusualmente futura (2026-11-09) segun los metadatos de Hugging Face, lo que conviene contrastar antes de tomarlo como referencia.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/GidoraCo/Gidora-model
- Repositorio de evaluacion FarSense: https://huggingface.co/datasets/GidoraCo/Gidora-FarSense-Evaluation
- Sitio oficial de GidoraCo: https://ai.gidora.com
