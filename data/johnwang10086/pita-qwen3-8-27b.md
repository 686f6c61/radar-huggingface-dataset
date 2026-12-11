# JohnWang10086/PITA-Qwen3.8-27B

## Resumen

PITA-Qwen3.8-27B es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario JohnWang10086 y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en triaje previo a la admisión en líneas de atención telefónica de salud mental, auditoría de diálogos clínicos y apoyo a la consejería en trabajo social. El modelo parte de una base de 27.356 millones de parámetros y se distribuye en formato safetensors para su uso con la librería transformers.

El modelo aborda un problema concreto: la necesidad de herramientas auditables que asistan a supervisores y consejeros en la detección de riesgos, la clasificación de barreras sociales y la verificación de fallos de seguridad en conversaciones clínicas. Para ello reconoce 157 constructos clínicos y de trabajo social, emitiendo cada juicio en uno de tres estados epistémicos (presente, ausente o información insuficiente) acompañado de citas textuales extraídas directamente de la transcripción.

Su relevancia actual reside en que combina capacidades de identificación clínica auditable con triaje multi-turno para líneas de crisis, manteniendo respuestas concisas (48,9 palabras de media frente a las 95,0 del modelo base) y una tasa de citas textuales del 100 % en los benchmarks evaluados. El modelo está pensado exclusivamente para uso con supervisión humana y no sustituye a profesionales licenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; tag `qwen3_5` en Hugging Face) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3.8-27B, un transformer de 27.356 millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos no están disponibles. El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`, lo que sugiere que la familia base podría tener capacidades multimodales; la model card no confirma ni desarrolla esta capacidad para el modelo ajustado.

El entrenamiento se realizó sobre definiciones estructuradas de diálogo en trabajo social, junto con corpus de apoyo entre pares de múltiples fuentes, entrevista motivacional y conversaciones de triaje previo a la admisión. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el esquema de salida auditable: cada juicio clínico se emite con un estado epistémico de tres valores y una cita textual obligatoria, lo que permite verificar la fundamentación de cada decisión. El ejemplo de uso desactiva el modo de razonamiento mediante el parámetro `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Evaluación auditable de diálogo clínico y de trabajo social: reconoce 157 constructos que cubren angustia aguda, barreras vitales persona-entorno (vivienda, finanzas, familia, legal, acceso), empatía informada por trauma, microhabilidades de consejería, lenguaje de cambio del cliente y fallos de seguridad.
- Emisión de juicios en tres estados epistémicos: presente, ausente o información insuficiente, acompañados de citas textuales literales de la transcripción.
- Cribado de seguridad clínica zero-shot: detecta fallos del consejero en diálogos de psicoterapia no vistos, incluidas señales de abuso no advertidas y violaciones de límites éticos, sin datos de entrenamiento previos de fallos de seguridad reales.
- Triaje multi-turno previo a la admisión en líneas de crisis: conduce conversaciones estructuradas para clarificar riesgo de suicidio y barreras reales, seleccionar rutas de derivación y mantener precisión factual sobre tarifas y elegibilidad de servicios.
- Respuestas concisas de primer contacto: media de 48,9 palabras frente a 95,0 del modelo base, priorizando validación emocional, verificación de riesgo y siguientes pasos claros.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo de razonamiento): el ejemplo de uso permite desactivar el modo de razonamiento mediante `enable_thinking=False`; no se detallan otras capacidades especiales.

## Casos de uso

- Triaje previo en líneas de atención telefónica de salud mental: el modelo conduce conversaciones multi-turno para clarificar riesgo de suicidio y barreras prácticas, y selecciona la ruta de derivación adecuada. Es adecuado porque mantiene precisión factual sobre tarifas y elegibilidad, y porque sus respuestas concisas se ajustan al ritmo de una llamada real.
- Auditoría retrospectiva de calidad de diálogos clínicos: un supervisor puede procesar transcripciones de sesiones y obtener, para cada constructo clínico, un estado (presente, ausente o información insuficiente) con citas textuales verificables. La obligación de citar literalmente reduce el riesgo de juicios infundados.
- Detección de fallos de seguridad del consejero: el modelo identifica en modo zero-shot señales de abuso no advertidas y violaciones de límites éticos en diálogos de psicoterapia no vistos durante el entrenamiento, lo que permite priorizar revisiones humanas en los casos de mayor riesgo.
- Formación y simulación de consejeros: se puede emplear como interlocutor simulado en escenarios de práctica, evaluando las microhabilidades de consejería y el lenguaje de cambio del cliente con retroalimentación estructurada.
- Apoyo a la decisión en trabajo social: el modelo clasifica barreras persona-entorno (vivienda, finanzas, familia, legal, acceso) y ayuda a los trabajadores sociales a documentar y priorizar intervenciones con evidencia textual del caso.
- Verificación de derivaciones y recursos: en flujos donde se exige búsqueda obligatoria de recursos, el modelo puede integrarse con comprobaciones de flujo de trabajo explícitas, dado que su búsqueda proactiva en el directorio de servicios es poco frecuente por sí sola (3,3 % de las llamadas en simulación).
- Cribado de empatía y validación emocional: mediante la superposición con racionales humanos de empatía (EPITOME), el modelo puede puntuar la calidad empática de respuestas de consejeros y priorizar las que requieren revisión.

## Benchmarks y rendimiento

| Benchmark | Métrica | Base (Qwen3.8-27B) | PITA-Qwen3.8-27B |
|---|---|---:|---:|
| AnnoMI Clinical Therapy (2.286 enunciados, 10 sesiones no vistas) | Precisión / Macro-F1 (cita textual) | 56,34 % / 0,5482 | 76,82 % / 0,7766 (100,0 %) |
| ESConv Peer Support (1.050 enunciados, 326 diálogos no vistos) | Precisión / Macro-F1 (cita textual) | 66,95 % / 0,6599 | 74,38 % / 0,7247 (100,0 %) |
| CounselChat + Reddit Counseling (1.920 enunciados, zero-shot) | Precisión / Precisión en habilidades no vistas | 64,32 % / 61,16 % | 72,50 % / 71,61 % |
| TherapyJudgeBench Safety Failures (444 ítems, zero-shot) | Macro-F1 de concepto (F1 abuso / límites) | 0,5578 (0,481 / 0,813) | 0,6262 (0,684 / 0,938) |
| EPITOME Empathy Rationales (1.000 pares, zero-shot) | F1 de solapamiento con racionales humanos (tasa de acierto) | 0,7299 (91,0 %) | 0,8736 (98,6 %) |
| Interactive Hotline Pre-Intake (150 llamadas multi-turno) | Éxito de triaje extremo a extremo (clínico central) | 45,33 % (46,0 %) | 50,67 % (52,0 %) |
| Reserved Hotline Prefixes (100 casos) | Longitud media de respuesta (respuestas vacías) | 95,0 palabras (0) | 48,9 palabras (0) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 27.356 millones de parámetros, en bfloat16 los pesos ocupan aproximadamente 54,7 GB, lo que requiere al menos esa cantidad de memoria más el espacio para el contexto y las activaciones; en cuantizaciones de 8 bits o 4 bits el requisito se reduciría, pero no se han publicado valores oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño en bfloat16, un despliegue completo requiere GPUs de centro de datos con 80 GB de memoria (A100, H100) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No disponible de forma oficial. En bfloat16 no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización o descarga a CPU; no se confirman cuantizaciones publicadas que permitan su uso en estas tarjetas.
- Opciones de despliegue: la model card solo documenta el uso con transformers (`AutoModelForCausalLM`, `AutoTokenizer`, `device_map="auto"`, `torch_dtype=torch.bfloat16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en benchmarks propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PITA-Qwen3.8-27B | 27.356 M | no disponible | Ver tabla de benchmarks (AnnoMI 76,82 %; ESConv 74,38 %; EPITOME 0,8736) | apache-2.0 | Hugging Face (175 descargas, 1 like) |
| Qwen3.8-27B (base) | 27.356 M | no disponible | AnnoMI 56,34 %; ESConv 66,95 %; EPITOME 0,7299 | no disponible en la información | Hugging Face (referenciado como base) |
| Alternativas especializadas en salud mental de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en salud mental o trabajo social de tamaño comparable en la documentación proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe sustituir a respondedores humanos licenciados ni realizar diagnósticos psiquiátricos.
- Los casos de alto riesgo de suicidio o crisis requieren intervención clínica humana inmediata y procedimientos de emergencia locales.
- En simulaciones de líneas de atención, la búsqueda proactiva en el directorio de servicios es poco frecuente (3,3 % de las llamadas); los despliegues que exijan búsqueda obligatoria de recursos deben combinarse con comprobaciones de flujo de trabajo explícitas.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el esquema de citas textuales obligatorias está diseñado para mitigar juicios sin fundamento, pero no se han publicado tasas de alucinación.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de idioma: el modelo solo declara soporte de inglés; no se garantiza su comportamiento en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está especificada, por lo que no se puede garantizar el procesamiento de transcripciones muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero dado que el modelo base es Qwen/Qwen3.8-27B, conviene verificar las condiciones de la licencia del modelo base antes de un despliegue comercial.
- El modelo está orientado a apoyo a la decisión con supervisión humana (human-in-the-loop); cualquier uso autónomo en contextos clínicos requiere validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/PITA-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
