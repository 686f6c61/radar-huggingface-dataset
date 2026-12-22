# dltmdgh/wku-run-01

## Resumen

wku-run-01 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario dltmdgh en Hugging Face. El modelo esta entrenado para responder en coreano a preguntas sobre la Universidad Wonkwang (Wonkwang University) devolviendo respuestas breves en formato JSON, apoyandose en documentos de referencia que el harness de la asignatura (`src/student_bot`) envia junto con la pregunta. Se trata, por tanto, de un modelo de dominio muy acotado, no de un asistente generalista.

El ajuste es deliberadamente pequeno: LoRA de rango 16 sobre 7 capas lineales, 3 epocas (30 pasos), 39 ejemplos de entrenamiento y un tiempo de entrenamiento de 23,7 segundos en CUDA, con una loss media de 0,1184. El resultado se fusiona con el modelo base y se convierte a GGUF en precision f16 (994 MB). El modelo hereda la licencia Apache 2.0 del base y esta etiquetado para generacion de texto en coreano.

Su relevancia es practica y limitada: sirve como ejemplo reproducible de ajuste fino de un LLM pequeno para una tarea estructurada de extraccion y respuesta con citas de fuentes, y como caso de estudio de evaluacion por conjunto de preguntas (fact, composite, unknown) con puntuacion detallada por tipo de fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | no disponible (el recuento no esta verificado; tamano del repo 1,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | GGUF f16 (wku-run-01.gguf, 994 MB); no se listan otras cuantizaciones |
| Idiomas soportados | coreano (ko); idiomas del modelo base no detallados en la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16); adaptador LoRA fusionado con el base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`) y aplica un ajuste LoRA de rango 16 sobre 7 capas lineales. Tras el entrenamiento, el adaptador se fusiona con el modelo base y se exporta a GGUF en f16. El entrenamiento se realizo durante 3 epocas (30 pasos) con tasa de aprendizaje 0,0002 en CUDA, con una duracion total de 23,7 segundos y una loss media de 0,1184.

El conjunto de entrenamiento consta de 40 preguntas (24 de tipo fact, 5 composite y 11 unknown) de las que se usaron 39 ejemplos (se excluyo train-25). Las preguntas de validacion y las 20 preguntas publicas no se incluyen en el entrenamiento; el harness (`uv run check` y `uv run train`) bloquea duplicados. El objetivo de salida es un JSON con los campos `answers`, `sources` y `abstain`, generado a partir de la pregunta y de documentos de referencia recuperados que el harness envia en el mismo prompt.

## Capacidades

- Generacion de respuestas breves en coreano sobre contenidos de la Universidad Wonkwang (historia, simbolos, valores, servicios, ubicacion).
- Salida estructurada en JSON con campos `answers`, `sources` y `abstain`.
- Citado de fuentes documentales (identificadores como `wku-values`, `wku-history`, `wku-services`, `wku-location`, `wku-symbols`).
- Manejo de preguntas compuestas que requieren combinar varios hechos y varias fuentes.
- Comportamiento de absteccion (`abstain`) para preguntas no respondibles con el contexto aportado, aunque con rendimiento nulo en el conjunto de evaluacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbot de preguntas frecuentes universitarias: el modelo responde en JSON a preguntas sobre historia, simbolos y servicios de la universidad, apoyandose en los documentos que el harness adjunta en cada consulta; su tamano reducido permite desplegarlo en CPU o GPU de gama baja.
- Extraccion estructurada con citas: en pipelines que necesitan respuestas verificables, el campo `sources` permite trazar cada afirmacion al documento de referencia, lo que facilita la auditoria de respuestas.
- Evaluacion academica de ajuste fino: sirve como referencia reproducible para comparar estrategias de LoRA, seleccion de datos y metricas por tipo de fallo (fact, composite, unknown).
- Prototipado de asistentes de dominio cerrado: al estar entrenado sobre un corpus pequeno y controlado, es adecuado para validar el diseno de prompts con contexto recuperado antes de escalar a modelos mayores.
- Clasificacion de preguntas respondibles frente a no respondibles: el campo `abstain` esta disenado para este fin, si bien en la evaluacion actual el modelo no lo activa correctamente en ninguno de los casos unknown.
- Despliegue local con Ollama: la ficha indica compatibilidad con Ollama 0.40.24 y el artefacto GGUF de 994 MB cabe en equipos sin GPU dedicada, util para demos y entornos de laboratorio.
- Generacion de respuestas para formularios o quizzes internos: el formato JSON con listas de respuestas encaja en tareas de rellenado automatico de campos a partir de preguntas cerradas.

## Benchmarks y rendimiento

Evaluacion con el corrector de la semana 14 (puntuacion sobre 100). Conjuntos: valid (20 preguntas de validacion) y public (20 preguntas publicas).

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 49,00 | 58,33 | 70,00 | 0,00 |
| public | 20 | 66,67 | 90,00 | 63,33 | 0,00 |

Desglose de fallos en valid:

| Tipo de fallo | Preguntas | Puntuacion perdida | Impacto en la media |
|---|---:|---:|---:|
| Tiempo agotado | 0 | 0,00 | 0,00 |
| Error de ejecucion | 0 | 0,00 | 0,00 |
| Error de formato | 0 | 0,00 | 0,00 |
| Respondio cuando debia abstenerse | 4 | 400,00 | 20,00 |
| Rechazo cuando podia responder | 0 | 0,00 | 0,00 |
| Omision de hechos o respuesta innecesaria | 6 | 600,00 | 30,00 |
| Fuente omitida o innecesaria | 3 | 20,00 | 1,00 |

Desglose de fallos en public:

| Tipo de fallo | Preguntas | Puntuacion perdida | Impacto en la media |
|---|---:|---:|---:|
| Respondio cuando debia abstenerse | 4 | 400,00 | 20,00 |
| Omision de hechos o respuesta innecesaria | 4 | 196,00 | 9,80 |
| Fuente omitida o innecesaria | 5 | 70,67 | 3,53 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el artefacto GGUF f16 ocupa 994 MB, por lo que la inferencia en f16 requiere aproximadamente 1-2 GB de memoria, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, dado el tamano del archivo GGUF (994 MB).
- Opciones de despliegue: Ollama (version 0.40.24 citada en la ficha), runtime compatible con GGUF (llama.cpp y derivados); no se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (23,7 segundos para 30 pasos), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wku-run-01 | no disponible (base 0,5B) | no disponible | valid 49,00 / public 66,67 (evaluacion propia) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B (segun nombre del base) | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Otros ajustes LoRA de dominio sobre modelos 0,5B | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base Qwen2.5-0.5B-Instruct, del que este modelo hereda arquitectura y licencia.

## Limitaciones y advertencias

- Rendimiento nulo en preguntas no respondibles: en ambos conjuntos (valid y public) el modelo respondio en las 4 preguntas de tipo unknown, sin activar `abstain`, lo que indica una tendencia fuerte a alucinar respuestas en lugar de reconocer la falta de informacion.
- Omision de hechos: 6 fallos de este tipo en valid y 4 en public, con respuestas incorrectas o incompletas en preguntas factuales (por ejemplo, confundir el lema institucional con los objetivos educativos o dar solo el ano en lugar de la fecha completa).
- Fuentes incompletas o incorrectas: 3 casos en valid y 5 en public con citas omitidas o atribuidas al documento equivocado, lo que reduce la trazabilidad.
- Entrenamiento muy limitado: 39 ejemplos y 30 pasos; el modelo esta sobreajustado al formato y al dominio del harness, y no se espera generalizacion fuera de las preguntas de la Universidad Wonkwang.
- Dependencia del harness: el modelo asume que la pregunta llega acompanada de documentos de referencia recuperados; sin ese contexto, su comportamiento no esta documentado.
- Idioma: etiquetado unicamente como coreano; no hay datos sobre calidad en otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Parametros totales no verificados: el recuento de parametros del repositorio no esta confirmado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Uso en produccion: dado el bajo rendimiento en absteccion y la omision de hechos, no es recomendable para atencion al cliente ni para respuestas factuales sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/dltmdgh/wku-run-01
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
