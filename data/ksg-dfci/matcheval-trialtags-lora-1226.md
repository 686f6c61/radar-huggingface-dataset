# ksg-dfci/MatchEval-TrialTags-LoRA-1226

## Resumen
MatchEval-TrialTags-LoRA-1226 es un adaptador LoRA (PEFT) publicado por el equipo ksg-dfci sobre el modelo base MatchEval-1226. No es un modelo generativo generalista, sino un clasificador binario especializado que responde dos preguntas de sí/no utilizadas por el sistema MatchMiner-AI para preparar ensayos clínicos de oncología de cara al emparejamiento con pacientes.

En concreto, el adaptador resuelve la pregunta «screen» (¿evalúa este ensayo un tratamiento oncológico?) a partir del documento del ensayo (listado de ClinicalTrials.gov con título, resumen y criterios de elegibilidad) y la pregunta «key or boilerplate» (¿es esta línea de un criterio de elegibilidad una condición general compartida por la mayoría de ensayos, o un criterio que define la población del cohorte?). Cada respuesta se obtiene como una probabilidad de «sí» leída en un único forward pass, devolviendo una probabilidad por cada línea del cohorte.

La relevancia actual radica en que el adaptador ha sido destilado de las respuestas de NVIDIA Nemotron 3.5 Super durante el entrenamiento sintético de la release MatchMiner-AI 1226, lo que permite sustituir llamadas a un LLM grande en los pasos más repetitivos de extracción de criterios con un cálculo mucho más ligero sobre el propio modelo MatchEval-1226. Su uso declarado es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MatchEval-1226; el modelo base expone la API System One para clasificación de pares estado/pregunta |
| Parametros totales | No disponible (no se especifica el rango de LoRA ni el conteo del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el ejemplo oficial carga el modelo base en bfloat16 |
| Idiomas soportados | No disponible (los prompts y datos de entrenamiento están en inglés) |
| Licencia | lfm1.0 (etiqueta «other», fichero LICENSE en el repositorio) |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft / transformers (con trust_remote_code=True) |
| Modelo base | ksg-dfci/MatchEval-1226 (revisión 6de6f5ece6c2ef387f1076a80066d23335fd46f0) |
| Dataset de entrenamiento | ksg-dfci/mmai-synthetic-1226 |
| Articulo asociado | arXiv:2412.17228 |

## Arquitectura y entrenamiento
El artefacto publicado es un adaptador LoRA que se acopla al modelo base MatchEval-1226 mediante PEFT. El modelo base encapsula la API System One, con la que se construuyen pares de estado y pregunta: el estado contiene el documento del ensayo (campos `Title:`, `Brief summary:` y `Eligibility criteria:`) o el cohorte con sus criterios numerados `[1]`, `[2]`, …, y la pregunta nombra cada línea por número y texto. La salida es una probabilidad `noul` (sí/no) por respuesta, calculada en un solo forward pass y devuelta en lote por `system_one_batch`.

El entrenamiento es una destilación de las respuestas que generó NVIDIA Nemotron 3.5 Super en los pasos correspondientes del pipeline de MatchMiner-AI (el filtro «cancer treatment screen» y el paso que separa criterios clave de boilerplate) sobre el conjunto sintético ksg-dfci/mmai-synthetic-1226. La definición de «boilerplate» que se proporciona al adaptador procede del prompt del paso LLM tal como estaba cuando se generaron las etiquetas (2026-11-05). El adaptador no etiqueta inclusión/exclusión, ya que esa información la aportan los encabezados del propio texto. No se informa de número de tokens, composición del dataset ni técnicas adicionales como RLHF o DPO.

## Capacidades
- Clasificación binaria con probabilidad de salida para el filtro «screen»: distingue ensayos que evalúan un tratamiento oncológico (destinado a matar, reducir o controlar el cáncer en personas con cáncer actual o pasado) de los que cubren diagnóstico, cribado, cuidados de soporte, prevención, supervivencia, estudios en población sin cáncer u otras condiciones.
- Clasificación binaria por línea de criterio: determina si cada línea de elegibilidad de un cohorte es un requisito general (consentimiento, cumplimiento, muestras, enfermedad medible, esperanza de vida, estado funcional, función de órganos, metástasis del SNC, toxicidades previas, washouts de 30 días o menos, cirugía reciente, otras condiciones médicas, otros cánceres, ensayos concurrentes, requisitos administrativos, vacunas, discreción del investigador, personal del estudio, anticoncepción y embarazo) o un criterio clave.
- Reglas explícitas: el tipo de cáncer, estadio, extensión y biomarcadores, el tratamiento previo, la edad y el sexo nunca se consideran boilerplate, salvo que sean centrales para la población objetivo del ensayo.
- Procesamiento por lotes de un cohorte completo: una lectura del cohorte con una pregunta por línea, devolviendo todas las probabilidades.
- Interfaz programática dual: directamente con Transformers + PEFT o a través del framework MatchMiner-AI.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; no etiqueta inclusión/exclusión.

## Casos de uso
- Prefiltrado de ensayos en un pipeline de emparejamiento: antes de aplicar la lógica de MatchMiner-AI, se pasa cada listado de ClinicalTrials.gov por el filtro «screen» para descartar ensayos que no son de tratamiento oncológico y reducir el número de documentos que llegan a los pasos siguientes.
- Extracción de criterios clave frente a boilerplate: al construir la ficha de un cohorte, se etiqueta cada línea de criterio para quedarse solo con los criterios que definen la población objetivo, lo que simplifica la posterior comparación con las variables del paciente.
- Reducción de coste frente al LLM: al ser un adaptador sobre un modelo evaluable en un único forward pass, evita invocar a un LLM grande como Nemotron 3.5 Super en los pasos de filtrado y etiquetado repetitivo por línea.
- Revisión asistida por un curador humano: las probabilidades actúan como señales de cribado ordenables; las líneas con probabilidad intermedia son las candidatas prioritarias a revisión manual.
- Validación y control de calidad del propio pipeline: comparar las salidas del adaptador con las del paso LLM original permite detectar derivas en los prompts del framework y en el etiquetado de criterios.
- Construcción de conjuntos de datos anotados a escala: procesar lotes grandes de ensayos y cohortes para generar etiquetas sintéticas de «screen» y «key/boilerplate» que alimenten experimentos de investigación en emparejamiento paciente-ensayo.
- Integración en flujos existentes de Transformers y PEFT: el ejemplo oficial muestra cómo fusionar el adaptador con `merge_and_unload()` y conservar la referencia `engine` de System One, lo que permite desplegarlo en el mismo entorno que el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; el ejemplo oficial carga el modelo base en bfloat16 en una GPU (`to("cuda")`), pero el tamaño del modelo base no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (sin datos del tamaño del modelo base).
- Opciones de despliegue: Transformers + PEFT en Python, con `trust_remote_code=True` y fusión del adaptador mediante `merge_and_unload()`; también como parte del framework MatchMiner-AI. No se menciona vLLM, llama.cpp, Ollama ni TGI, y estos no son aplicables al formato de adaptador PEFT sin conversión.
- Latencia y throughput: no disponibles; el modelo procesa un documento por pregunta «screen» y un cohorte completo por lotes de preguntas «key or boilerplate».
- Recomendación operativa de la model card: fusionar el adaptador en una copia privada del modelo base y dejar intacta la copia que se usa para puntuar pacientes frente a ensayos, fijando las revisiones de ambos repositorios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MatchEval-TrialTags-LoRA-1226 | Adaptador LoRA sobre MatchEval-1226 | No disponible | No disponible | Sin benchmarks publicados | lfm1.0 | Hugging Face (repo ksg-dfci) |
| MatchEval-1226 (base) | Modelo base del adaptador, API System One | No disponible | No disponible | Sin datos en la información disponible | No disponible | Hugging Face (repo ksg-dfci) |
| NVIDIA Nemotron 3.5 Super (profesor de la destilación) | LLM generativo maestro | No disponible | No disponible | No aplica en este contexto | No disponible | No disponible |

No hay benchmarks comparables publicados en la información proporcionada ni alternativas directas de la misma tarea (clasificación de ensayos y criterios oncológicos) listadas en la model card.

## Limitaciones y advertencias
- Uso exclusivamente de investigación: el autor indica explícitamente «Research use only». Las salidas son señales de cribado para revisión, no determinaciones de elegibilidad, y cada ensayo debe revisarse contra su protocolo completo y vigente.
- No sustituye al LLM original: las definiciones de «screen» y «boilerplate» se destilaron de los prompts de Nemotron 3.5 Super con las etiquetas a fecha 2026-11-05; si esos prompts cambian en MatchMiner-AI, las salidas del adaptador pueden quedar desalineadas.
- El adaptador no etiqueta inclusión/exclusión; depende de que los encabezados del texto original estén presentes y bien formados.
- Idolatría de formato en la entrada: el prompt espera los campos `Title:`, `Brief summary:` y `Eligibility criteria:`, y el relleno de plantillas debe hacerse campo a campo para que las llaves del texto del ensayo se mantengan literales.
- Riesgo de alucinación o de probabilidad mal calibrada: no hay benchmarks ni métricas de calibración publicadas; las probabilidades deben tratarse como ordenables, no como certezas.
- Idiomas: no se declaran idiomas soportados; los prompts están en inglés, por lo que el rendimiento en textos en castellano u otros idiomas no está garantizado.
- Licencia: `license: other` con licencia lfm1.0; conviene leer el fichero LICENSE del repositorio antes de cualquier uso comercial o redistribución.
- Repositorio de 0.0 GB y con 0 descargas en el momento de la consulta: el artefacto puede ser muy reciente o incompleto en su publicación pública.
- Sesgos: no se documentan sesgos específicos, pero al ser destilado de etiquetas sintéticas hereda los sesgos del pipeline y de los criterios boilerplate enumerados por el autor.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/ksg-dfci/MatchEval-TrialTags-LoRA-1226
- Modelo base: https://huggingface.co/ksg-dfci/MatchEval-1226
- Dataset sintético: https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226
- Colección MatchMiner-AI 1226: https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c
- Artículo (arXiv): https://arxiv.org/abs/2412.17228
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/ksg-dfci/MatchEval-TrialTags-LoRA-1226/blob/main/LICENSE
