# khalit/t5gemma2-1b-enc-gemma3-270m-merged-attention

## Resumen
T5Gemma 2 1B encoder + Gemma 3 270M, merged attention es una fusión experimental que combina el codificador del modelo encoder-decoder google/t5gemma-2-1b-1b con el decodificador de google/gemma-3-270m para crear un modelo de tipo decoder-only con codificador previo. Desarrollado por el usuario independiente khalit dentro del proyecto encoder-decoder-vs-decoder-only, suma 1,27B de parámetros totales y está orientado a tareas de entrada larga y salida corta sobre transcripciones de conversaciones en inglés, como control de calidad en centros de atención telefónica o en visitas clínicas.

La innovación principal es lo que el autor llama "merged attention": cada capa del decodificador lee los vectores del codificador mediante una única transformación lineal inicializada por una regresión ridge, de modo que el acoplamiento no añade pesos de atención nuevos. El modelo se entrenó en dos fases (adaptación sobre unos 446M tokens de texto continuo y ajuste de una época sobre el conjunto etiquetado transcript-qa) y, según la model card, alcanza puntuaciones superiores a Gemma 3 1B ajustado con los mismos datos.

El contexto de uso es restringido: solo inglés, una única tarea de extracción de evidencias y respuesta con formato JSON, licencia Gemma y corpora de entrenamiento con restricciones no comerciales. Está disponible con 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción es aún incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder T5Gemma 2 (encoder de google/t5gemma-2-1b-1b) + decoder de google/gemma-3-270m, con "merged attention" (atención del encoder inyectada en cada capa del decoder) |
| Parametros totales | 1,27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens durante el entrenamiento; no disponible como límite nominal de inferencia |
| Tipos de cuantizacion | No disponible (no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma con restricciones de uso adicionales) |
| Formato de pesos | Pesos propios para carga con código del repositorio; repo de 2,6 GB |
| Libreria | transformers |
| Pipeline | No disponible |
| Tamaño del repo | 2,6 GB |
| Datasets de entrenamiento | khalit/transcript-qa (público) y otros conjuntos privados; datos de adaptación no comerciales/de investigación |

## Arquitectura y entrenamiento
La arquitectura parte de un decodificador Gemma 3 270M al que se antepone el codificador bidireccional de T5Gemma 2 1B-1B para leer la transcripción. En cada capa del decodificador, la atención original del decodificador también consume los vectores del codificador, proyectados a la anchura del decodificador mediante una capa lineal inicializada por un ajuste de regresión ridge. Con ello, el modelo logra una parte codificadora pesada para la lectura del contexto y una parte generativa pequeña para la respuesta, sin añadir pesos de atención adicionales en el paso de fusión.

El entrenamiento tuvo dos etapas. La primera fue una adaptación con entrenamiento continuo sobre 131.426 documentos no etiquetados (CallCenterEN, SPoRC, MeetingBank y CourtListener; unos 446 millones de tokens), donde el codificador lee un prefijo y el decodificador predice la continuación. La segunda fue un ajuste de una época sobre el conjunto etiquetado de pares (transcripción, pregunta) procedente de AppTek, Taskmaster, ACI-Bench y SPoRC, cuyas anotaciones las generaron LLM (un modelo abierto local para preguntas generales y Claude Sonnet para preguntas raras sobre vulnerabilidad, quejas e insatisfacción). El entrenamiento se realizó a parámetros completos con AdamW de 8 bits, tasa de aprendizaje 1e-5, lotes de 32 secuencias de hasta 16.384 tokens y paralelismo de datos en dos RTX 5090.

## Capacidades
- Generación de respuestas estructuradas en JSON con formato `{"evidence": [líneas], "answer": <opción>, "summary": "..."}`.
- Localización de evidencias: identifica los números de línea de la transcripción que sustentan la respuesta.
- Selección de opción entre alternativas definidas por el enunciado.
- Resumen breve de la respuesta o el razonamiento.
- Procesamiento de transcripciones largas con líneas numeradas (conversaciones de call center, podcasts, visitas clínicas), con atención bidireccional en el codificador y ventana de entrenamiento de hasta 16.384 tokens.
- No es un modelo conversacional ni soporta chat general.
- Sin soporte documentado de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso
- Control de calidad en centros de atención telefónica: dado un transcript numerado y una pregunta sobre cumplimiento o trato al cliente, el modelo devuelve la opción seleccionada, las líneas de evidencia y un resumen breve; su contexto de hasta 16K tokens permite cubrir llamadas completas o conversaciones extensas.
- Verificación de quejas y experiencias de vulnerabilidad en transcripciones: el modelo fue ajustado con preguntas sobre quejas, insatisfacción y vulnerabilidad, por lo que puede localizar líneas concretas como base para revisiones de calidad.
- Análisis de visitas clínicas (ACI-Bench): extracción de evidencias y respuestas según una lista de opciones sobre transcripciones médico-paciente, útil para anotación asistida y auditoría.
- QA sobre episodios de podcast (SPoRC): generación de respuestas estructuradas a preguntas de comprensión con evidencia localizada, como base para generar cuestionarios o resúmenes.
- Evaluación comparativa de arquitecturas: el repositorio encoder-decoder-vs-decoder-only lo concibe como uno de los modelos de referencia para medir el efecto de anteponer un codificador a un decodificador en tareas de entrada larga y salida corta.
- Investigación en eficiencia de entrenamiento: el enfoque "merged attention" y la inicialización ridge de una única capa lineal son reproducibles con el código proporcionado, útil para experimentos con otros codificadores y decodificadores.
- Generación de conjuntos de datos de evidencias: usar las salidas (líneas de evidencia) como etiquetas débiles para entrenar o filtrar datasets de QA sobre transcripciones.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre la partición limpia del conjunto de test de khalit/transcript-qa, evaluados con su `score.py`, con una sola semilla:

| Modelo | Preguntas entrenadas | Preguntas fuera de entrenamiento, sin gemelas | Evidencia |
|---|---|---|---|
| Este modelo (1,27B) | 0,795 | 0,590 | 0,696 |
| Línea base (respuesta mayoritaria, sin evidencia) | 0,553 | 0,582 | 0,204 |
| Gemma 3 1B ajustado (según model card) | 0,735 | 0,488 | 0,624 |

El autor advierte de que las puntuaciones corresponden a la concordancia con el etiquetado por LLM del conjunto, no con etiquetas humanas, y que diferencias de 0,01 a 0,05 podrían cambiar con otra semilla. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamaño (1,27B parámetros) se situaría en torno a 2,5-3 GB en fp16 y 1-2 GB en cuantizaciones de 8 o 4 bits, aunque no se han publicado cuantizaciones oficiales ni mediciones.
- GPU recomendadas: no disponible; el entrenamiento se realizó en dos RTX 5090.
- Cabe en GPU de consumo: previsiblemente en GPUs consumer moderadas para inferencia, pero no hay datos oficiales.
- Despliegue: no compatible con `transformers` estándar por defecto, ya que la arquitectura está definida en el repositorio github.com/khalit7/encoder-decoder-vs-decoder-only (commit 25daddb); requiere clonar el código y fijar el entorno con `uv`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Carga: es necesario aceptar los términos de Gemma 3 270M y T5Gemma 2 1B-1B en Hugging Face y descargar los pesos del modelo (2,6 GB) y, opcionalmente, el dataset transcript-qa.
- Latencia y throughput: no disponible. La decodificación evaluada es greedily y usa el prompt definido en `src/train/data.record_prompt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto máximo | Rendimiento (transcript-qa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 1,27B | Encoder T5Gemma 2 + decoder Gemma 3 270M, merged attention | 16K (entrenamiento) | 0,795 / 0,590 / 0,696 | Gemma Terms of Use | Repo público, requiere código del repositorio |
| Gemma 3 1B ajustado | 1B | Decoder-only Gemma 3 | no disponible | 0,735 / 0,488 / 0,624 | Gemma | No disponible |
| google/t5gemma-2-1b-1b | 1B (1B enc + 1B dec) | Encoder-decoder T5Gemma 2 | no disponible | no disponible | Gemma | Disponible en HF |
| google/gemma-3-270m | 270M | Decoder-only Gemma 3 | no disponible | no disponible | Gemma | Disponible en HF |

La comparación con estos dos modelos base no es directa: el modelo aquí documentado reutiliza el codificador de t5gemma-2-1b-1b y el decodificador de gemma-3-270m, por lo que su valor reside en el ajuste específico para la tarea y en la técnica de fusión.

## Limitaciones y advertencias
- Solo inglés y solo el formato de tarea para el que fue entrenado; no es un modelo conversacional ni un chat.
- Entrenado y evaluado contra etiquetas generadas por LLM, por lo que hereda los errores de los etiquetadores; las puntuaciones son acuerdo, no exactitud contra humanos.
- Un único seed y sin intervalos de confianza; las diferencias de 0,01 a 0,05 podrían invertirse con otro entrenamiento.
- Licencia Gemma: es un Model Derivative de Gemma y está sujeto a las restricciones de la sección 3.2 de los términos y a la Gemma Prohibited Use Policy.
- Los datos de la etapa de adaptación incluyen corpora con licencia no comercial o de investigación (CallCenterEN CC BY-NC 4.0; MeetingBank CC BY-NC-SA 4.0; SPoRC research use), por lo que el autor recomienda tratar el modelo como solo para investigación.
- Parte del conjunto de entrenamiento es privado (AppTek, Taskmaster, ACI-Bench, SPoRC), lo que limita la reproducibilidad completa.
- Riesgo de alucinación en respuestas o evidencias no presentes en la transcripción; el formato JSON reduce el riesgo de texto libre, pero no lo elimina.
- No hay cuantizaciones oficiales ni soporte en ecosistemas estándar (vLLM, llama.cpp, Ollama); el despliegue exige mantener el código del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se desconoce el comportamiento en producción y la comunidad de soporte.
- El límite efectivo de longitud de entrada queda fijado por el entrenamiento (16.384 tokens) y no se documenta comportamiento fiable por encima.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-enc-gemma3-270m-merged-attention
- Dataset: https://huggingface.co/datasets/khalit/transcript-qa
- Repositorio de código: https://github.com/khalit7/encoder-decoder-vs-decoder-only
- Commit de referencia: https://github.com/khalit7/encoder-decoder-vs-decoder-only/tree/25daddb
- Artículo técnico ("Improving Decoder-Only Models by Putting an Encoder in Front"): https://levelup.gitconnected.com/encoder-in-front-of-decoder-only-llm-86a0c4359f40
- Modelo base 1: https://huggingface.co/google/t5gemma-2-1b-1b
- Modelo base 2: https://huggingface.co/google/gemma-3-270m
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
