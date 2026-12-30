# MarkL02/offline-answers-phone-GGUF

## Resumen

Offline Answers phone models (GGUF) es una familia de dos modelos pequenos cuantizados en formato GGUF, derivados mediante fine-tuning LoRA de Qwen3.5 0.8B y Qwen3.5 2B, desarrollada por el usuario MarkL02. Su proposito es responder preguntas en un telefono movil a partir de una biblioteca local sin conexion a red, siguiendo un esquema de generacion aumentada por recuperacion (RAG): el modelo recibe una serie de pasajes numerados y debe responder unicamente con la informacion contenida en ellos, citando cada afirmacion con el numero de la fuente correspondiente.

El modelo estrella es la variante de 0.8B (752.393.024 parametros), que ocupa 501 MB en cuantizacion Q4_0 y se ejecuta con llama.cpp en dispositivos con 3,4 GB de memoria, como un Samsung Galaxy A16. La variante de 2B ocupa 1,20 GB y requiere telefonos de 4,5 GB o mas. Ambos modelos estan entrenados para rechazar explicitamente preguntas cuya respuesta no figure en los pasajes proporcionados, un comportamiento clave para evitar alucinaciones en un asistente offline.

La relevancia de esta publicacion radica en su enfoque practico: demuestra que un modelo de menos de mil millones de parametros, tras un ajuste fino dirigido a respuestas fundamentadas en fuentes, puede mejorar sustancialmente la precision en tareas de QA sobre documentos locales respecto a su modelo base, con un coste computacional minimo apto para moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (fine-tuning LoRA), cuantizada a GGUF |
| Parametros totales | 752.393.024 (variante 0.8B); la variante 2B no detalla su numero exacto en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (ambas variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Las dos variantes parten de Qwen3.5 0.8B y Qwen3.5 2B respectivamente, que son modelos transformer densos de la familia Qwen3.5 de Alibaba. Sobre ellos se aplico un fine-tuning con LoRA de una epoca usando 20.000 pares de pregunta y respuesta fundamentados en pasajes de una Wikipedia inglesa offline, generados por un modelo profesor (Gemma 4 26B-A4B). El conjunto completo de datos generados comprende 48.753 pares, e incluye preguntas que los pasajes no pueden responder, con el objetivo de ensenar al modelo a declinar correctamente. Tras el entrenamiento, el adaptador se fusiono con el modelo base y se convirtio a GGUF con cuantizacion Q4_0 mediante llama.cpp. Los umbrales de aceptacion para publicar cada modelo se fijaron antes de evaluarlos.

No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o variantes hibridas; el proceso se limita a un fine-tuning supervisado estandar sobre el modelo base.

## Capacidades

- Generacion de texto conversacional restringida a preguntas y respuestas sobre pasajes proporcionados.
- Respuestas fundamentadas: el modelo cita cada afirmacion con marcas [N] que referencian el pasaje correspondiente.
- Rechazo explicito: cuando los pasajes no contienen la respuesta, el modelo declina responder en lugar de inventarla.
- Comprension de prompts estructurados con pasajes numerados y una pregunta final.
- Formato de entrada especifico con etiquetas [1], [2], etc. seguidas de titulo y texto del pasaje.
- Ejecucion completamente offline mediante llama.cpp.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistente de consulta en telefono sin cobertura: un usuario con una biblioteca de articulos locales (por ejemplo, Wikipedia descargada) puede preguntar y obtener respuestas citadas sin conexion, usando la variante 0.8B en dispositivos de gama media con 3,4 GB de memoria.
- Aplicaciones de primera linea en zonas rurales o sin red: el modelo permite a aplicaciones moviles responder sobre manuales, normativas o guias descargadas previamente, sin depender de servidores en la nube.
- Sistemas de soporte en campo: tecnicos con terminales portatiles pueden consultar documentacion tecnica descargada (procedimientos, fichas de producto) y obtener respuestas trazables con su fuente.
- Reduccion de alucinaciones en entornos criticos: el comportamiento de rechazo (139 de 150 declinaciones en la evaluacion con preguntas sobre entidades inexistentes) lo hace apto para aplicaciones donde inventar informacion es inaceptable, como consulta de documentacion legal o sanitaria local.
- Integracion en pipelines RAG moviles: combinado con un recuperador local (embeddings en el propio dispositivo), puede servir como generador final que cite la fuente recuperada, cerrando el ciclo de RAG completamente en el terminal.
- Demostraciones y prototipos de bajo coste: servir como modelo de referencia para desarrolladores que quieran prototipar sistemas de QA fundamentado en recursos limitados de hardware, con la variante 2B para telefonos de 4,5 GB o mas.
- Educacion asistida offline: aplicaciones de estudio con apuntes o libros de texto cargados localmente, donde el modelo responde preguntas citando los parrafos del material del alumno.

## Benchmarks y rendimiento

| Prueba | Qwen3.5 0.8B fino | Base 0.8B | Qwen3.5 2B fino | Base 2B |
|---|---|---|---|---|
| Precision de respuestas (389 preguntas de articulos Wikipedia fuera de entrenamiento, juez Gemma 4 E4B) | 83% | 69% (p = 0,0001) | 86% | 81,5% (p = 0,049) |
| Declinacion en 150 preguntas sobre entidades inexistentes | 139/150 | 22/150 | 139/150 | 28/150 |
| Prueba manual previa de 54 preguntas | 34/54 | 2/54 | no disponible | no disponible |

Adicionalmente, en un Samsung Galaxy A16 (3,4 GB de memoria) la variante 0.8B empieza a responder en aproximadamente 4,4 segundos a 17,5 tokens por segundo, consumiendo unos 843 MB. La variante 2B no cabe con holgura en un telefono de ese tamano y se destina a dispositivos de 4,5 GB o mas.

## Requisitos de hardware

- VRAM/memoria estimada: 843 MB en ejecucion para la variante 0.8B Q4_0 (medido en Galaxy A16); 1,20 GB de archivo para la variante 2B, que requiere telefonos con 4,5 GB de memoria o mas.
- GPU recomendadas: no disponibles en la informacion proporcionada; el diseno es para CPU movil via llama.cpp.
- Cabe en GPU de consumo: si, la variante 0.8B cabe con holgura en cualquier GPU de consumo (menos de 1 GB de memoria); la 2B tambien cabe en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF, el objetivo principal); otras herramientas compatibles con GGUF (no confirmadas en la informacion disponible).
- Latencia y throughput: en Galaxy A16, 4,4 segundos hasta la primera respuesta y 17,5 tokens por segundo para la variante 0.8B; la variante 2B intercambia memoria intensivamente en dispositivo de 3,4 GB, por lo que su rendimiento en ese caso es pobre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento QA | Licencia | Disponible |
|---|---|---|---|---|---|
| Offline Answers phone 0.8B (este) | 752 M | no disponible | 83% en QA fundamentado propio | Apache-2.0 | GGUF en HF |
| Offline Answers phone 2B (este) | no disponible | no disponible | 86% en QA fundamentado propio | Apache-2.0 | GGUF en HF |
| Qwen3.5 0.8B base | 752 M | no disponible | 69% en el mismo conjunto | Apache-2.0 | Si |
| Qwen3.5 2B base | no disponible | no disponible | 81,5% en el mismo conjunto | Apache-2.0 | Si |

La comparacion directa con los modelos base es la mas informativa: el fine-tuning eleva la precision en QA fundamentado entre 4,5 y 14 puntos porcentuales y multiplica por mas de cinco la tasa de rechazo de preguntas sin respaldo. No se dispone de datos de otros modelos de QA fundamentado comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No son modelos de chat general: fuera de la tarea de responder sobre la biblioteca proporcionada, rinden peor que sus modelos base, segun advierte el propio autor.
- Los datos de evaluacion fueron generados por el mismo modelo profesor que creo los datos de entrenamiento, por lo que la mejora en preguntas escritas por humanos puede ser menor.
- Sesgos conocidos: no disponibles explicitamente, pero al estar entrenados sobre Wikipedia inglesa heredan los sesgos de esa fuente.
- Riesgo de alucinacion: reducido por diseno mediante rechazo, pero no eliminado; la evaluacion muestra 11 de 150 declinaciones fallidas en preguntas inexistentes.
- Confianza estadistica de la variante 2B: la mejora sobre el base solo alcanza p = 0,049 sobre 389 preguntas, por lo que es marginal.
- Idioma: solo ingles; no hay soporte multilingue.
- Longitud de contexto: no disponible; el modelo espera los pasajes dentro del prompt, y no se documenta el limite de tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los pasajes de entrenamiento provienen de Wikipedia (CC BY-SA 4.0), y las respuestas que citen un pasaje deberian acreditar la fuente.
- Advertencia de produccion: el rendimiento de la variante 2B en dispositivos de 3,4 GB de RAM se degrada por intercambio de memoria; verificar el espacio disponible antes del despliegue.
- Los archivos publicados incluyen hash SHA-256 verificable para ambas cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarkL02/offline-answers-phone-GGUF
- Modelos base: Qwen/Qwen3.5-0.8B y Qwen/Qwen3.5-2B en Hugging Face
- Aplicacion acompanante: Offline Answers (aplicacion de unidad de IA offline; sin enlace disponible en la informacion proporcionada)
