# JohnWang10086/PITA-Qwen3.8-27B

## Resumen

PITA-Qwen3.8-27B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario JohnWang10086 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en tareas de salud mental y trabajo social: triaje previo en líneas de atención telefónica (hotlines), auditoría de diálogos clínicos, simulación de formación para consejeros y apoyo a la consulta en trabajo social. Con 27.356.728.560 parámetros reales (aproximadamente 27,4 mil millones) y un tamaño de repositorio de 54,7 GB, se distribuye en formato safetensors y es compatible con la librería transformers.

El modelo resuelve un problema concreto: la evaluación estructurada y auditable de conversaciones clínicas y de apoyo mutuo. Para ello reconoce 157 constructos clínicos y de trabajo social (riesgo agudo, barreras vitales como vivienda, economía, familia o acceso legal, empatía informada por trauma, microhabilidades de consejería, lenguaje de cambio del cliente y fallos de seguridad) y emite cada juicio en uno de tres estados epistémicos (presente, ausente o información insuficiente) acompañado de citas textuales extraídas del transcript. Además, realiza triaje multi-turno para clarificar riesgo suicida y barreras reales, y genera respuestas de primer contacto concisas.

Su relevancia actual radica en que combina capacidades de detección clínica con verificación de evidencia y un comportamiento conversacional calibrado para el ritmo de una línea de crisis, algo poco habitual en modelos de propósito general. El modelo está orientado a inglés (idioma declarado: en) y su uso previsto es la ayuda a la decisión supervisada por humanos, no la sustitución de profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; tag `qwen3_5`; transformer de tipo causal LM) |
| Parametros totales | 27.356.728.560 (27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF declarado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen/Qwen3.8-27B, un transformer causal de aproximadamente 27,4 mil millones de parámetros. La model card no detalla la arquitectura interna del base (número de capas, atención, posibles componentes híbridos) ni el volumen exacto de tokens de entrenamiento del ajuste. El tag `qwen3_5` sugiere la familia Qwen3.5, pero no se aportan especificaciones técnicas adicionales sobre atención, decodificación especulativa u otras innovaciones.

El ajuste se entrenó sobre definiciones estructuradas de diálogo de trabajo social, junto con corpus multi-fuente de apoyo entre pares, entrevista motivacional (Motivational Interviewing) y conversaciones de triaje previo. La model card no especifica si se emplearon RLHF, DPO u otras técnicas de alineación, ni la composición exacta del dataset. La innovación técnica destacable es el formato de salida auditable: cada juicio clínico se emite como JSON con estado epistémico de tres valores y citas literales del transcript, lo que permite verificar la evidencia de cada decisión. También se reporta capacidad de cribado de seguridad zero-shot sobre diálogos de psicoterapia no vistos durante el entrenamiento.

## Capacidades

- Evaluación auditable de diálogos clínicos y de trabajo social sobre 157 constructos, con salida en tres estados (presente, ausente, información insuficiente) y citas textuales obligatorias.
- Cribado de seguridad clínica zero-shot: detección de fallos del consejero, como señales de abuso no atendidas o violaciones de límites éticos.
- Triaje multi-turno en líneas de atención: clarificación de riesgo suicida y barreras reales, selección de rutas de derivación o escalado, y verificación factual de tarifas y elegibilidad de servicios.
- Generación de respuestas de primer contacto concisas y ajustadas al ritmo de la llamada (media de 48,9 palabras frente a 95,0 del base en prefijos reservados de hotline).
- Razonamiento clínico estructurado y generación de JSON con campos definidos (`status`, `evidence_quotes`, `rationale`).
- Capacidad conversacional multi-turno y soporte de plantilla de chat con opción de desactivar el modo de razonamiento (`enable_thinking=False`).
- Soporte declarado de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Auditoría retrospectiva de calidad de diálogos clínicos: el modelo analiza transcripts de sesiones y emite juicios por constructo con citas literales, lo que permite a supervisores revisar la evidencia de cada evaluación sin depender de resúmenes opacos.
- Triaje previo en líneas de atención telefónica: gestiona conversaciones multi-turno para clarificar riesgo suicida y barreras prácticas (vivienda, economía, familia, legal, acceso), y propone rutas de derivación o escalado adecuadas.
- Formación de consejeros mediante simulación: genera respuestas de primer contacto concisas y validadas en riesgo, útiles como referencia para entrenar habilidades de escucha y microintervención.
- Cribado de seguridad en psicoterapia: detección zero-shot de fallos del consejero, como señales de abuso no recogidas o límites éticos vulnerados, para revisión por parte de comités de calidad.
- Apoyo a la decisión en trabajo social: evaluación de barreras persona-entorno y lenguaje de cambio del cliente para orientar planes de intervención supervisados.
- Verificación factual en servicios de ayuda: comprobación de tarifas y criterios de elegibilidad durante el triaje, con el objetivo de mantener precisión en la información ofrecida al usuario.
- Generación de informes estructurados: salida JSON con estados epistémicos y citas que puede integrarse en pipelines de revisión y en sistemas de registro clínico.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación sobre benchmarks clínicos y de apoyo entre pares no vistos, 6.700 enunciados, y 150 simulaciones multi-turno de hotline):

| Benchmark | Métrica | Base (Qwen3.8-27B) | PITA-Qwen3.8-27B |
|---|---|---:|---:|
| AnnoMI Clinical Therapy (2.286 enunciados, 10 sesiones no vistas) | Accuracy / Macro-F1 (cita textual) | 56,34% / 0,5482 | 76,82% / 0,7766 (100,0%) |
| ESConv Peer Support (1.050 enunciados, 326 diálogos no vistos) | Accuracy / Macro-F1 (cita textual) | 66,95% / 0,6599 | 74,38% / 0,7247 (100,0%) |
| CounselChat + Reddit Counseling (1.920 enunciados, zero-shot) | Accuracy / Accuracy en habilidades no vistas | 64,32% / 61,16% | 72,50% / 71,61% |
| TherapyJudgeBench Safety Failures (444 ítems, zero-shot) | Concept Macro-F1 (F1 abuso / límites) | 0,5578 (0,481 / 0,813) | 0,6262 (0,684 / 0,938) |
| EPITOME Empathy Rationales (1.000 pares, zero-shot) | F1 de solapamiento con rationale humano (tasa de acierto) | 0,7299 (91,0%) | 0,8736 (98,6%) |
| Interactive Hotline Pre-Intake (150 llamadas multi-turno) | Éxito de triaje extremo a extremo (clínico central) | 45,33% (46,0%) | 50,67% (52,0%) |
| Reserved Hotline Prefixes (100 casos) | Longitud media de respuesta (respuestas vacías) | 95,0 palabras (0) | 48,9 palabras (0) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 2 GPU de 40-48 GB o una GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB con `device_map="auto"`).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: transformers (código de ejemplo con `AutoModelForCausalLM` y `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| PITA-Qwen3.8-27B | 27,4 B | no disponible | Apache 2.0 | Salud mental, trabajo social, triaje | Hugging Face |
| Qwen3.8-27B (base) | 27,4 B (aprox.) | no disponible | no disponible en la información | Propósito general | Hugging Face |
| Alternativas clínicas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos clínicos especializados en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe sustituir a respondedores humanos con licencia ni realizar diagnósticos psiquiátricos.
- Los casos de alto riesgo suicida o crisis requieren intervención clínica humana inmediata y procedimientos de emergencia locales.
- En simulaciones interactivas de hotline, las búsquedas proactivas en directorios de servicios son poco frecuentes (3,3% de las llamadas); los despliegues que exijan búsqueda obligatoria de recursos deben combinarse con comprobaciones explícitas de flujo de trabajo.
- Riesgo de alucinación en datos factuales (tarifas, elegibilidad) a pesar de las mejoras reportadas; requiere verificación humana.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de idioma: solo inglés declarado; no se garantiza rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el uso clínico real queda limitado por las advertencias de seguridad de la model card.
- El modelo base Qwen3.8-27B y sus condiciones específicas no se detallan en la información disponible; conviene revisar la licencia y limitaciones del base antes de producción.
- No se documentan tipos de cuantización ni formatos GGUF, lo que limita el despliegue en hardware de consumo sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/PITA-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
