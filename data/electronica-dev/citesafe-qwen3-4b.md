# Electronica-dev/citesafe-qwen3-4b

## Resumen

CiteSafe Qwen3-4B es un adaptador LoRA sobre Qwen3-4B-Base desarrollado por Electronica-dev para responder preguntas de cumplimiento normativo bancario en India exclusivamente a partir de pasajes de las Master Directions del Banco de la Reserva de India (RBI) que el usuario proporciona en el prompt. El modelo no recupera documentos: su tarea es la fase de generacion aumentada por recuperacion (RAG), es decir, citar el pasaje exacto en el que se apoya cada afirmacion, respetar cifras, limites y fechas tal como aparecen en la fuente y abstenerse con la etiqueta `NOT_IN_CONTEXT` cuando la respuesta no esta en el contexto suministrado.

El adaptador se entrena para distinguir reglas casi identicas redactadas para tipos de entidad distintos (por ejemplo, bancos pequenos frente a bancos comerciales), un fallo frecuente en sistemas RAG sobre normativa. Se construyo para el hackathon Adaption con 2.294 pares pregunta/respuesta del dataset CiteSafe-RBI y se distribuye como adaptador PEFT en safetensors, con licencia MIT sobre el adaptador y Apache 2.0 en el modelo base. El autor lo describe explicitamente como una demo de investigacion y no como asesoramiento de cumplimiento.

Su relevancia actual radica en que aborda un problema de produccion muy concreto en entornos regulados: la verificabilidad de las respuestas generadas. En lugar de evaluar solo la correccion textual, el autor define un criterio de "aprobado" compuesto por abstencion correcta, citas exactas, ausencia de numeros inventados y limites de longitud, y reporta mejoras sustanciales frente al modelo base en ese criterio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128) sobre un transformer decoder-only Qwen3-4B-Base |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3-4B-Base; tamano del repo 0.5 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | No disponible; el ejemplo oficial usa float16 en GPU y bfloat16 en CPU |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT para el adaptador (`license_name: see-model-card`); modelo base Apache 2.0; datos de entrenamiento con condiciones propias |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 montado sobre Qwen3-4B-Base, un transformer decoder-only con atencion causal y tokenizador con plantilla de chat que admite el parametro `enable_thinking` (desactivado en el ejemplo de inferencia). El ajuste se realizo con Adaption AutoScientist sobre 2.294 filas de prompt/respuesta del dataset CiteSafe-RBI, con tasa de aprendizaje 1e-4, 4 epocas, calculo de perdida unicamente sobre las respuestas y sin filas sinteticas adicionales. La perdida de validacion alcanzo su minimo (0.873) alrededor de la epoca 2.4 y termino en 0.920, lo que el autor interpreta como sobreajuste leve.

La innovacion tecnica no esta en la arquitectura sino en el formato de entrenamiento y evaluacion: el prompt impone una plantilla estricta (responder solo con los pasajes etiquetados como `[P1]`, `[P2]`, etc., citar cada frase, conservar literalmente numeros y fechas, maximo 4 frases y 60 palabras, y responder `NOT_IN_CONTEXT` con una linea sobre lo que falta). El dataset deriva de las Master Directions del RBI, con cada pasaje prefijado por una etiqueta que indica numero de pasaje, tipo de institucion, tema y numero de clausula; las preguntas y respuestas son generadas por IA, no texto original del RBI.

## Capacidades

- Generacion de texto en ingles orientada a pregunta-respuesta con fundamentacion estricta en el contexto suministrado (grounded QA).
- Citacion por frase mediante etiquetas de pasaje (`[P1]`, `[P2]`), sin citar pasajes que no se hayan usado.
- Abstencion calibrada: devuelve `NOT_IN_CONTEXT` seguido de una linea indicando que falta, cuando los pasajes no contienen la respuesta.
- Distincion de reglas practicamente identicas aplicables a tipos de entidad bancaria diferentes.
- Fidelidad numerica y literal: conserva limites, cifras y fechas tal como aparecen en la fuente.
- Control de formato: respuestas de hasta 4 frases y 60 palabras.
- Soporte de conversacion multi-turno a traves de la plantilla de chat de Qwen3 (el ejemplo oficial usa un unico turno de usuario).
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente interno de cumplimiento en banca: el equipo legal introduce los pasajes recuperados de las Master Directions del RBI y el modelo redacta una respuesta breve con la cita exacta de la clausula, lo que reduce el tiempo de localizacion manual de la norma aplicable.
- Verificacion de respuestas en un pipeline RAG existente: el modelo actua como capa final de redaccion y control, sustituyendo a la generacion libre por respuestas citadas y con abstencion explicita cuando el retriever no ha devuelto evidencia suficiente.
- Auditoria de trazabilidad: cada frase queda ligada a una etiqueta de pasaje, lo que permite reconstruir que documento respalda cada afirmacion en un informe regulatorio o en una revision interna.
- Diferenciacion por tipo de entidad: en consultas como si un Small Finance Bank puede asignar objetivos comerciales a su responsable de auditoria interna, el modelo discrimina la regla correcta entre pasajes de redaccion casi identica para otras instituciones, escenario donde el modelo base falla con frecuencia.
- Formacion y onboarding de analistas: la salida acotada a 4 frases y 60 palabras con citas obligatorias sirve como borrador revisable por un experto, manteniendo la fuente visible.
- Evaluacion de calidad de pipelines RAG: el criterio de aprobado del autor (abstencion correcta, citas exactas, sin numeros ausentes, longitud) puede reutilizarse como metrica automatica para comparar configuraciones de recuperacion.
- Filtro de alucinacion en produccion: con una tasa de falsa abstencion del 0,8% en el conjunto de test, el adaptador puede enviar a revision humana las consultas marcadas como `NOT_IN_CONTEXT` sin bloquear la mayoria de las respondibles.

## Benchmarks y rendimiento

Resultados publicados en la model card. La metrica "aprobado" exige que la respuesta se abstenga exactamente cuando debe, cite todos los pasajes necesarios y ninguno sobrante, no contenga numeros ausentes de las fuentes y respete el limite de 4 frases y 60 palabras. Ambos modelos recibieron los mismos prompts.

| Prueba | Modelo base | CiteSafe |
|---|---|---|
| Preguntas de test que pasan todas las comprobaciones (279) | 41,9% | 81,0% |
| Preguntas sobre temas no familiares que pasan todas las comprobaciones (90) | 42,2% | 80,0% |
| Test: reglas parecidas para tipos de banco distintos (53) | 45,3% | 81,1% |
| Test: requieren varios pasajes (39) | 30,8% | 79,5% |
| Test: dicen correctamente `NOT_IN_CONTEXT` (33) | 5 | 33 |
| Test: dicen `NOT_IN_CONTEXT` por error (246) | 10,2% | 0,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un modelo base de 4.000 millones de parametros, el ejemplo oficial en float16 requiere aproximadamente 8 GB de memoria de pesos, mas la cache KV segun la longitud de contexto.
- GPU recomendadas: el ejemplo oficial funciona en CUDA o CPU; para float16 se necesita una GPU consumer con al menos 8-10 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090). No se indican GPUs de datacenter concretas (A100, H100) en la informacion disponible.
- Cabe en GPU consumer: si, ejecutando el modelo base Qwen3-4B-Base en float16 y fusionando el adaptador con `merge_and_unload()`. En CPU es posible con bfloat16, a costa de la latencia.
- Opciones de despliegue: el flujo documentado usa `transformers` + `peft` + `accelerate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque la fusion del adaptador permite servir el modelo resultante con stacks compatibles con Qwen3-4B-Base.
- Latencia y throughput: no disponibles. El ejemplo fija `max_new_tokens=256` y decodificacion voraz (`do_sample=False`), lo que acota el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la metrica del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CiteSafe Qwen3-4B | LoRA sobre Qwen3-4B-Base | No disponible | 81,0% aprobado en test (279) | MIT (adaptador), Apache 2.0 (base) | Hugging Face, adaptador PEFT |
| Qwen3-4B-Base | 4B | No disponible | 41,9% aprobado con el mismo prompt | Apache 2.0 | Hugging Face |
| Otros modelos RAG con citas | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no hay comparativas frente a otros modelos de la misma categoria (RAG con citas por frase sobre normativa), por lo que la unica referencia cuantitativa es el modelo base bajo el mismo prompt.

## Limitaciones y advertencias

- Un "aprobado" no prueba que la respuesta sea correcta: las comprobaciones son basadas en reglas y no juzgan la redaccion. En una lectura de 10 respuestas aprobadas, al menos una era erronea.
- Token final espurio: casi todas las respuestas terminan con un token basura, normalmente `NdrFc`. El ejemplo oficial lo recorta con una expresion regular; las puntuaciones reportadas son posteriores a recortar un token final y un "Assistant:" ecoico en ambos modelos.
- Citas sobrantes y longitud: el 13% de las preguntas de test respondibles citan un pasaje que no deberian y el 8% de las respuestas de test superan el limite de longitud.
- Los pasajes se suministran en el prompt: las puntuaciones no miden la recuperacion, solo la respuesta a partir de los pasajes dados.
- Sin revision experta: las preguntas de test fueron revisadas por un segundo modelo de IA (Claude Opus 5.5), no por un especialista bancario. Se compararon tres ejecuciones de entrenamiento sobre el mismo conjunto de test.
- Sesgo y dominio: entrenado unicamente sobre normativa del RBI y en ingles; las respuestas fuera de ese dominio deben tratarse como `NOT_IN_CONTEXT` y no como conocimiento general. Las Master Directions cambian, por lo que hay que comprobar siempre la version vigente con el RBI.
- Sobreajuste leve en el entrenamiento (perdida de validacion minima en la epoca 2.4, final 0.920).
- Licencia: el adaptador es MIT, pero el modelo base es Apache 2.0 y los datos de entrenamiento tienen condiciones propias descritas en la model card; el texto de los pasajes proviene de documentos del RBI y el proyecto no cuenta con el aval, patrocinio ni afiliacion del RBI.
- Uso en produccion: el autor lo declara demo de investigacion, no asesoramiento de cumplimiento. Cualquier salida debe pasar por revision humana y por el texto normativo vigente.

## Enlaces

- Hugging Face: https://huggingface.co/Electronica-dev/citesafe-qwen3-4b
- Seccion de licencia y fuente: https://huggingface.co/Electronica-dev/citesafe-qwen3-4b#licence-and-source
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://www.kaggle.com/datasets/electronicadev/citesafe-rbi
- Codigo: https://github.com/Electronica-dev/citesafe
