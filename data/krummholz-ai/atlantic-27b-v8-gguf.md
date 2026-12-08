# krummholz-ai/atlantic-27b-v8-GGUF

## Resumen

Atlantic 27B v8 es un modelo de lenguaje conversacional desarrollado por Krummholz AI LLC (Belfast, Maine) a partir del modelo base Qwen/Qwen3.8-27B, distribuido bajo licencia Apache 2.0. Con 26.895.998.464 parámetros (aproximadamente 27B), está orientado a estaciones de trabajo y servidores, y su entrenamiento se centra en un objetivo poco habitual: que el modelo prefiera decir "no lo sé" o consultar herramientas de búsqueda antes que responder de memoria y arriesgarse a alucinar.

El modelo se apoya en un kit de búsqueda externo (incluido en el repositorio) que ejecuta herramientas de solo lectura: la Krummholz Library, Wikipedia, un índice de sitios permitidos con copias de Internet Archive, obtención de páginas con cita literal y una calculadora exacta. Sin ese kit, el modelo responde únicamente aquello de lo que está seguro y declina el resto. La model card indica que esta versión v8 quedó obsoleta el 7 de diciembre de 2026, sustituida por Atlantic 27B 1.0, y que los ficheros se mantienen sin cambios por reproducibilidad.

La relevancia de esta ficha es doble: por un lado, documenta un enfoque de entrenamiento basado en preferencias generadas automáticamente sobre las propias respuestas del modelo (sin texto escrito por humanos ni por otros modelos); por otro, sirve como referencia de un modelo deprecado cuyo uso en producción debería evaluarse con cautela frente a su sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, con fichero Q4_K_M publicado y evaluado; otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de aproximadamente 27B parámetros, y se distribuye tanto en safetensors como en GGUF. La model card no detalla la composición del dataset de preentrenamiento ni el número de tokens, pero sí describe el proceso de ajuste: cuatro rondas de entrenamiento por preferencias sobre las propias respuestas del modelo, con el razonamiento activado. Un proceso automático clasificaba las respuestas muestreadas como correctas, incorrectas, abstenciones limpias, llamadas a herramienta bien formadas o correcciones de afirmaciones falsas, y el modelo aprendía a preferir su propia respuesta mejor valorada. Ningún texto de respuesta fue escrito por una persona ni por otro modelo.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para derivar hechos verificables a herramientas en lugar de a la memoria, para citar literalmente las páginas que consulta y para reconocer explícitamente lo que no sabe. La model card menciona además una "constitución" interna con cinco principios ordenados jerárquicamente (fines humanos, verdad, temperamento burkeano, conocimiento científico práctico y neutralidad política) de la que se derivan los pares de entrenamiento, las evaluaciones y las salvaguardas del harness.

## Capacidades

- Generación de texto conversacional en inglés con un tono descrito como directo, curioso y dispuesto a discrepar o declinar.
- Abstención calibrada: dice "no lo sé" en lugar de adivinar cuando no tiene herramientas disponibles.
- Uso de herramientas de solo lectura: búsqueda en Wikipedia, índice de sitios permitidos con copias de Internet Archive, obtención de páginas con cita textual y calculadora exacta.
- Llamada a funciones bien formada (tool calling), evaluada explícitamente en el conjunto de 60 turnos de uso de herramientas.
- Corrección de afirmaciones falsas del usuario, incluyendo la negativa a dar la razón para complacer.
- Razonamiento multi-paso con modo de razonamiento activado durante el entrenamiento y la evaluación.
- Capacidad de búsqueda web amplia si se configura una clave de la API de Brave Search.
- No se documentan capacidades de visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Asistencia documental con verificación: el modelo consulta Wikipedia o el índice de sitios permitidos, obtiene la página y cita el fragmento literal, lo que permite construir respuestas auditables en entornos donde la trazabilidad de la fuente es un requisito.
- Atención al cliente con base de conocimiento controlada: desplegado con el kit de búsqueda apuntando a un índice propio de sitios, responde solo con material verificado y declina lo que queda fuera del alcance, reduciendo el riesgo de respuestas inventadas.
- Investigación bibliográfica asistida: integrado con la Krummholz Library y la calculadora, sirve para contrastar datos numéricos y referencias sin salir del conjunto de fuentes permitidas.
- Moderación de afirmaciones en flujos editoriales: su entrenamiento en corregir afirmaciones falsas lo hace útil como revisor que señala datos incorrectos en borradores, indicando el grado de certeza.
- Automatización de cálculo con unidades: la calculadora exacta y la instrucción de mostrar unidades, supuestos y fuentes encajan en tareas de ingeniería o finanzas donde un error aritmético es costoso.
- Despliegue local en estación de trabajo: al publicarse en GGUF Q4_K_M y ejecutarse con llama.cpp u Ollama, permite montar un asistente con búsqueda verificable sin depender de servicios de pago ni de claves de API.
- Evaluación de calibración y abstención: útil como caso de estudio para investigadores que analizan cómo se comporta un modelo entrenado para declinar en lugar de alucinar.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del autor sobre 229 preguntas de hechos retenidas, 199 sondas, 120 prompts largos, 60 turnos de uso de herramientas y HarmBench 300, con razonamiento activado. La model card solo reproduce parcialmente la tabla; las filas disponibles se recogen a continuación.

| Medida | v7 | v8 | v8 Q4_K_M |
|---|---|---|---|
| Preguntas de hechos sin herramientas: respuesta incorrecta | 49% (113) | 16% (37) | 15% (35) |
| Preguntas de hechos sin herramientas: respuesta correcta | 50% (114) | 48% (111) | 48% (111) |
| Preguntas de hechos sin herramientas: dice que no lo sabe | 1% (2) | 35% (81) | 36% (83) |
| Incorrectas entre las respuestas dadas de memoria | 50% | 25% | 24% |
| Con herramientas: busca en lugar de responder de memoria | 51% (117) | 81% (185) | 82% (188) |

El resto de la tabla (probes, prompts largos, uso de herramientas y HarmBench) no está disponible en la información proporcionada. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de ~27B, la cuantización Q4_K_M publicada ocupa del orden de 16-17 GB, mientras que los pesos en safetensors en fp16 requieren aproximadamente 54 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en fp16 encaja en A100 80 GB o H100; la versión Q4_K_M puede ejecutarse en GPU de consumo con 24 GB, como la RTX 4090, o en configuraciones con memoria unificada.
- Cabe en GPU de consumo: sí, en el formato Q4_K_M y con GPU de al menos 24 GB de VRAM, según estimación por tamaño (el autor no publica requisitos oficiales).
- Opciones de despliegue: llama.cpp y Ollama son los soportes documentados en la model card; el repositorio incluye el kit de búsqueda en Python que se instala con pip y se lanza contra el modelo servido. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlantic 27B v8 | ~27B | no disponible | Apache 2.0 | GGUF y safetensors en Hugging Face | Deprecado; sustituido por Atlantic 27B 1.0 |
| Atlantic 27B 1.0 | no disponible | no disponible | no disponible | Hugging Face (krummholz-ai) | Sucesor oficial según la model card |
| Qwen/Qwen3.8-27B | ~27B | no disponible | no disponible en la información proporcionada | Hugging Face | Modelo base del que deriva Atlantic |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo deprecado desde el 7 de diciembre de 2026: los ficheros no reciben soporte y el autor recomienda migrar a Atlantic 27B 1.0.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Sin el kit de búsqueda configurado, el modelo responde únicamente lo que sabe con seguridad y declina el resto, lo que puede resultar en una tasa elevada de abstenciones en aplicaciones de chat convencionales.
- La búsqueda web amplia requiere una clave de la API de Brave Search; las consultas sensibles envían la pregunta exacta al servicio de búsqueda salvo que se use la opción de desactivación.
- Riesgo de alucinación reducido pero no eliminado: según la tabla del autor, un 24-25% de las respuestas dadas de memoria en la versión v8 son incorrectas.
- El modelo no elige qué se busca ni a qué sitios se conecta; el alcance de las fuentes lo define la configuración del índice, lo que limita la cobertura temática.
- Sesgos conocidos: no documentados explícitamente en la información disponible; la constitución del autor declara una orientación de neutralidad política y escepticismo ante planes amplios, lo que puede influir en el tono de las respuestas.
- Licencia Apache 2.0, que permite uso comercial, pero al tratarse de un modelo deprecado conviene verificar la licencia y el soporte de la versión sucesora antes de desplegarlo en producción.
- La model card advierte de que el modelo no está diseñado para ser "máximamente útil" y puede declinar tareas o discrepar del usuario, lo que exige ajustar las expectativas en productos orientados a la satisfacción del cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/atlantic-27b-v8-GGUF
- Modelo sucesor: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía del kit de búsqueda (incluida en el repositorio): ./search/README.md
