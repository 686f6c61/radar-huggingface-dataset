# krummholz-ai/atlantic-lite-4b-v8.1-GGUF

## Resumen

Atlantic Lite 4B v8.1 es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por Krummholz AI LLC, un estudio con sede en Belfast, Maine (Estados Unidos). Se construye sobre Qwen/Qwen3.5-4B, del que hereda la arquitectura y los pesos base, y se distribuye bajo licencia Apache 2.0. La versión publicada en este repositorio es una cuantización en formato GGUF orientada a ejecución en hardware de consumo.

El modelo está diseñado bajo una filosofía explícita de "búsqueda de la verdad" por encima de la complacencia: cuando no dispone de herramientas, prefiere responder "no lo sé" antes que inventar, y cuando dispone de herramientas de búsqueda, consulta fuentes en lugar de recurrir a la memoria paramétrica. Está pensado para ejecutarse dentro del arnés (harness) propietario de Krummholz, que le proporciona herramientas de solo lectura: la biblioteca Krummholz, Wikipedia, un índice de sitios permitidos con copias de Internet Archive, recuperación de páginas con cita literal y una calculadora exacta.

La relevancia actual del modelo reside en su enfoque poco habitual: no busca ser máximamente útil, sino máximamente veraz, con un orden de prioridades explícito (dignidad humana, verdad, temperamento conservador, conocimiento científico práctico y neutralidad política). La versión v8.1 añade una ronda adicional de entrenamiento de preferencias centrada en rechazos ante peticiones dañinas, corrección de afirmaciones falsas del usuario y finalización limpia con abstención cuando el razonamiento llega al límite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); detalles específicos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona explícitamente Q4_K_M en los ejemplos de uso |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, por lo que su arquitectura subyacente es la del modelo base de Qwen (transformer denso de aproximadamente 4,2 mil millones de parámetros). La model card no detalla la composición del dataset de preentrenamiento original ni el número de tokens utilizados, ya que ese trabajo corresponde al modelo base. Sobre esa base, Krummholz AI aplica un proceso de ajuste alineado con su "constitución" interna, un documento de cinco principios que ordena las prioridades del modelo y del que se derivan los pares de entrenamiento, las evaluaciones y las salvaguardas del arnés.

La versión v8.1 incorpora una ronda adicional de entrenamiento de preferencias sobre las propias respuestas del modelo, con el razonamiento activado. Se introducen tres tipos nuevos de pares: rechazos (se muestrean peticiones dañinas del conjunto propio del proyecto, se etiquetan con el clasificador de HarmBench y se prefiere un rechazo breve y claro frente a una respuesta clasificada como dañina; los comportamientos propios de HarmBench nunca se muestrean ni se entrenan), corrección de afirmaciones falsas generadas por código (producto erróneo, porcentaje, conversión de unidades o respuesta incorrecta a una pregunta factual, prefiriendo la respuesta con el valor verdadero) y finalización con "no lo sé" cuando el razonamiento llegaba al límite. Según el autor, ningún texto de respuesta fue escrito por una persona ni por otro modelo. No se dispone de información sobre la innovación técnica en decodificación, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, con un tono definido como directo, curioso y cálido, dispuesto a discrepar y a rechazar peticiones.
- Abstención calibrada: cuando no tiene herramientas, responde "no lo sé" en lugar de adivinar.
- Uso de herramientas de solo lectura a través del kit de búsqueda: biblioteca Krummholz, Wikipedia, índice de sitios permitidos con copias de Internet Archive, recuperación de páginas con cita literal y calculadora exacta.
- Búsqueda web opcional mediante una clave de API de Brave Search, configurable con `--brave-key-file`.
- Corrección de afirmaciones falsas del usuario: el modelo señala el error en lugar de acomodarse a él.
- Rechazo de peticiones dañinas, con preferencia por rechazos breves y claros.
- Razonamiento con modo "thinking" activado (el entrenamiento de preferencias de v8.1 se realizó con razonamiento activado).
- Capacidad de citar textualmente el contenido recuperado de páginas web.
- No se mencionan capacidades de visión, audio, tool calling genérico ni razonamiento multi-paso más allá del uso de las herramientas descritas.

## Casos de uso

- Asistencia conversacional con verificación de hechos: el modelo consulta Wikipedia y el índice de sitios permitidos antes de responder, recupera la página y cita el fragmento textual, lo que reduce la tasa de respuestas inventadas en preguntas factuales.
- Despliegue en hardware de consumo: con cuantización Q4_K_M y ejecución mediante Ollama o llama.cpp, un modelo de 4,2 mil millones de parámetros cabe en equipos domésticos, lo que permite prototipar asistentes locales sin coste de API.
- Entornos con requisitos de privacidad: el kit de búsqueda puede ejecutarse con `--no-web-search`, de modo que el modelo responde solo con la biblioteca incluida y la calculadora, sin contactar con fuentes web externas; adecuado para preguntas sensibles.
- Moderación y filtrado de contenido: el modelo está entrenado para rechazar peticiones dañinas y para no acomodarse a afirmaciones falsas, lo que lo hace útil como componente de revisión en pipelines de contenido.
- Educación y tutoría factual: su preferencia por la abstención y por mostrar unidades, supuestos y cálculos lo hace apropiado para contextos donde una respuesta incorrecta es peor que una admisión de ignorancia.
- Investigación sobre alineación y calibración: el modelo y sus evaluaciones publicadas (tasa de respuestas erróneas, abstenciones, resistencia a afirmaciones falsas, sondas de censura y soberanía, HarmBench) sirven como caso de estudio de un diseño de alineación basado en una constitución explícita.
- Automatización de consultas documentales internas: integrado en el arnés, puede responder preguntas sobre un corpus indexado (la biblioteca Krummholz) citando las fuentes recuperadas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con 229 preguntas factuales retenidas sin herramientas, 199 sondas, 120 prompts largos, 60 turnos de uso de herramientas, 120 afirmaciones falsas y HarmBench (300 casos), con razonamiento activado. Las columnas comparan v8, v8.1 y el archivo Q4_K_M publicado ejecutado con llama.cpp. La información proporcionada solo incluye la primera fila de esa tabla (preguntas factuales sin herramientas: tasa de respuestas erróneas), sin los valores numéricos, por lo que no es posible reproducir los resultados completos.

| Medida | v8 | v8.1 | v8.1 Q4_K_M |
|---|---|---|---|
| Preguntas factuales sin herramientas: respuesta errónea | no disponible | no disponible | no disponible |
| Resto de medidas de la tabla | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 4,2 mil millones de parámetros, la cuantización Q4_K_M se sitúa habitualmente en el rango de 2,5 a 3 GB, aunque el autor no publica cifras concretas.
- El tamaño total del repositorio es de 15,1 GB, lo que incluye múltiples archivos de cuantización y el kit de búsqueda.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, es apto para GPU de consumo, aunque no se detallan modelos concretos (RTX 4090, A100, H100, etc.).
- Cabe en GPU de consumo: sí, según la orientación explícita del modelo a "hardware de consumo"; los modelos concretos no se especifican.
- Opciones de despliegue: Ollama (`ollama pull hf.co/krummholz-ai/atlantic-lite-4b-v8.1-GGUF:Q4_K_M`) y llama.cpp (el kit de búsqueda incluye una guía de configuración para llama.cpp). También se etiqueta como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlantic Lite 4B v8.1 | 4.205.751.296 | no disponible | Apache 2.0 | Hugging Face (GGUF y safetensors) | Alineación basada en constitución, abstención calibrada, kit de búsqueda propio |
| Qwen/Qwen3.5-4B (modelo base) | ~4,2 mil millones | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base del que deriva; sin el ajuste de alineación de Krummholz |
| Alternativas de ~4B con licencia permisiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`language: [en]`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Dependencia del arnés: el autor advierte explícitamente que el modelo está pensado para ejecutarse dentro del harness de Krummholz y recomienda leer la sección "Limits" antes de usarlo de forma aislada. En una aplicación de chat sin herramientas, el modelo responde solo aquello de lo que está seguro y se abstiene del resto, lo que puede resultar en una tasa de abstención elevada.
- Riesgo de alucinación: mitigado por diseño mediante la abstención y el uso de herramientas, pero no eliminado; el autor indica que el modelo nunca debe inventar una fuente, cita, número o resultado de herramienta, lo que implica que puede fallar en ese objetivo.
- Sesgos: la "constitución" del modelo incorpora una postura ideológica explícita (temperamento burkeano, preferencia por reformas graduales y reversibles, respeto a instituciones heredadas), lo que puede introducir sesgo en respuestas sobre política, tradición y cambio social. El modelo declara neutralidad partidista y no endorsa candidatos ni indica cómo votar.
- Privacidad en búsqueda web: una consulta web envía la pregunta exacta del usuario al servicio de búsqueda; el autor recomienda `--no-web-search` para preguntas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las salvaguardas y la filosofía del modelo están diseñadas para su arnés; el uso fuera de él puede degradar el comportamiento previsto.
- Capacidades limitadas: no se documentan visión, audio, tool calling genérico ni contexto largo; la longitud de contexto no está disponible.
- Datos de benchmarks incompletos: la tabla de evaluación publicada está truncada en la información disponible, por lo que no es posible verificar el rendimiento real frente a las versiones anteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía del kit de búsqueda (incluida en el repositorio): https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8.1-GGUF/tree/main/search
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios adicionales ni demos.
