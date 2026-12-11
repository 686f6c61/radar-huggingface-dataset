# exaflux/laya-decisions

## Resumen

laya-decisions es un modelo de clasificación de intenciones (decision model) desarrollado por exaflux para la aplicación de escritorio Axon. Su función no es generar texto, sino puntuar opciones: dado un mensaje de usuario, determina cuál de las habilidades de la aplicación se solicita (una presentación, un artículo de revisión, un informe, un resumen de documento, una comparación) o si no se solicita ninguna. Es, por tanto, un enrutador semántico que se ejecuta en la máquina del propio usuario.

Técnicamente es un fine-tune de convaiinnovations/laya-multilingual, un modelo de base mmBERT con 321.908.998 parámetros totales (aproximadamente 322 millones), entrenado con la herramienta laya-train 0.6.0. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia local en CPU o GPU de consumo.

Su relevancia radica en que cubre una necesidad concreta de los asistentes de escritorio: decidir qué herramienta invocar antes de invocar un modelo generativo grande. Al ser multilingüe (diez idiomas, incluidos varios del subcontinente indio) y tener licencia Apache 2.0, puede integrarse en productos comerciales sin fricción legal. La model card no publica datos de arquitectura interna más allá de la referencia a mmBERT, ni longitud de contexto, ni detalles del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT (transformer encoder), según la model card; detalles internos no disponibles |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en, de, es, fr, hi, ja, zh, ta, te, kn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de convaiinnovations/laya-multilingual, que a su vez se basa en mmBERT-base. Se trata, por tanto, de un encoder transformer de tipo BERT multilingüe, no de un modelo generativo: la salida es una puntuación sobre un conjunto cerrado de opciones (las habilidades de la aplicación Axon más la opción "ninguna"), no texto libre. La model card no detalla el número de capas, dimensiones ocultas ni cabezas de atención, por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó con laya-train 0.6.0 sobre un conjunto de datos no especificado en la model card. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por preferencias (RLHF/DPO). La evaluación se hizo sobre datos reservados: 171 mensajes (64 con petición de habilidad y 107 sin ella) y 39 mensajes nuevos en diez idiomas (20 con petición y 19 sin ella). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de intenciones: identifica si un mensaje solicita una de las habilidades de Axon (presentación, artículo de revisión, informe, resumen de documento, comparación) o ninguna.
- Puntuación de opciones: no genera texto; produce puntuaciones sobre un conjunto cerrado de etiquetas.
- Multilingüe: cubre inglés, alemán, español, francés, hindi, japonés, chino, tamil, telugu y canarés.
- Ejecución local: diseñado para correr en la máquina del usuario dentro de la aplicación de escritorio Axon.
- Integración con tooling: cargable mediante la librería laya 0.6.0 (`laya.load(path)`) y mediante el port en Rust de Axon (`axon-laya`).
- Sin soporte documentado de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido; su alcance es la decisión de enrutado.

## Casos de uso

- Enrutado de habilidades en asistentes de escritorio: el modelo recibe el mensaje del usuario y decide qué herramienta de la aplicación invocar antes de llamar a un modelo generativo, reduciendo llamadas innecesarias a modelos grandes.
- Filtrado de peticiones irrelevantes: al distinguir mensajes que no solicitan ninguna habilidad, evita que el asistente lance tareas costosas ante mensajes conversacionales o ambiguos.
- Asistentes multilingües en mercados diversos: su cobertura de diez idiomas, incluidos tamil, telugu y canarés, permite desplegar el mismo enrutador en productos dirigidos a India y a Europa sin modelos separados por idioma.
- Despliegue en local con requisitos mínimos: con 322 millones de parámetros y 0,7 GB de pesos, puede ejecutarse en el portátil del usuario dentro de una aplicación de escritorio sin depender de la nube.
- Clasificación de documentos entrantes en pipelines internos: dado un mensaje o encabezado, decide si corresponde a un informe, un resumen o una comparación, lo que permite encaminar el documento al procesamiento adecuado.
- Integración en aplicaciones Rust: mediante `axon-laya`, el modelo puede incorporarse a un backend en Rust para decidir la acción a ejecutar en un flujo de trabajo de escritorio.
- Componente de evaluación en sistemas de agentes: sirve como clasificador previo que reduce el espacio de acciones disponibles antes de que un agente planifique, limitando el coste y los errores de enrutado.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre datos reservados, no benchmarks estándar (MMLU, HumanEval, GSM8K). Los resultados son:

| Conjunto | Peticiones detectadas | Falsos arranques |
|---|---|---|
| 171 mensajes de evaluación (64 peticiones, 107 no peticiones) | 63/64 | 3/107 |
| 39 mensajes nuevos en diez idiomas (20 peticiones, 19 no peticiones) | 19/20 | 3/19 |

El autor indica que los errores restantes requieren contexto conversacional, como en el caso de "resume lo que acabas de decirme". No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 321,9 millones de parámetros ocupan aproximadamente 1,3 GB; en fp16, unos 0,65 GB; en int8, unos 0,32 GB. Son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluidas GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 y H100; el modelo es lo bastante pequeño como para no necesitar GPU de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU, dado su tamaño.
- Opciones de despliegue: la model card solo menciona la librería laya 0.6.0 y el port Rust `axon-laya`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se compara con clasificadores de intenciones de tamaño similar:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| laya-decisions | 321,9 M | no disponible | Apache 2.0 | Clasificación de intenciones multilingüe para Axon |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | no disponible | Modelo base mmBERT multilingüe |
| Clasificadores BERT multilingües genéricos | ~100-300 M | 512 típicamente | variable | Clasificación de texto general |

La comparación con alternativas concretas queda como no disponible al no haberse publicado datos comparables.

## Limitaciones y advertencias

- Alcance restringido: solo distingue entre las habilidades de Axon y "ninguna"; no es un clasificador de intenciones general.
- Errores dependientes de contexto: la model card reconoce que algunos fallos requieren el historial de la conversación, como "resume lo que acabas de decirme", por lo que el modelo puede fallar en mensajes anafóricos sin contexto previo.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad entre idiomas o grupos.
- Riesgo de falsos arranques: la evaluación reporta 3 falsos arranques sobre 107 mensajes sin petición en el conjunto de 171, y 3 sobre 19 en el conjunto multilingüe, lo que implica que en producción puede lanzar habilidades no solicitadas.
- Idiomas no cubiertos: el modelo no soporta idiomas fuera de los diez declarados; el rendimiento en códigos mezclados o en variantes dialectales no está documentado.
- Sin datos de contexto máximo: se desconoce la longitud máxima de entrada, lo que limita la planificación de integraciones con mensajes largos.
- Licencia permisiva: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE del modelo base.
- Madurez: el repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción fuera de la aplicación Axon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exaflux/laya-decisions
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
