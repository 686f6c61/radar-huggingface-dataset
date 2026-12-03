# JohnWang10086/PITA-Gemma-4-31B-it

## Resumen

PITA-Gemma-4-31B-it es un ajuste fino (finetune) del modelo google/gemma-4-31B-it, desarrollado por el usuario JohnWang10086, orientado a la auditoría de diálogos de salud mental, la detección de fallos de seguridad clínica y el triaje previo en líneas de ayuda telefónica. El modelo se presenta como una segunda familia de arquitectura complementaria a PITA-Qwen3.8-27B, y su propuesta de valor es la generalización cero disparo (zero-shot) sobre plataformas de consejería no vistas durante el entrenamiento, tanto de terapeutas licenciados como de apoyo entre iguales en comunidades como Reddit.

Con 31.273.086.512 parámetros totales (aproximadamente 31B) y pesos en formato safetensors, el modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para la pipeline text-generation, con soporte declarado de image-text-to-text en los tags de Hugging Face. Su especialización es reconocer 157 constructos de trabajo social y salud mental con citas textuales verificables, además de detectar violaciones de límites éticos y fallos de seguridad clínica sin haber sido entrenado con datos reales de fallos de seguridad.

El modelo resulta relevante para equipos que construyen herramientas de supervisión con humano en el bucle, auditoría de transcripciones clínicas y formación de consejeros. No es un dispositivo médico y no sustituye a profesionales licenciados; el propio autor recomienda PITA-Qwen3.8-27B para simulaciones interactivas multi-turno, reservando este modelo para auditoría de texto y verificación con doble modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 62.6 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de aproximadamente 31B parámetros, y se ajusta mediante finetune supervisado para tareas de auditoría clínica. La model card no detalla la composición del dataset de ajuste, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. Sí se documenta que el entrenamiento está orientado a tres tareas concretas: clasificación de constructos clínicos con evidencia textual literal, detección de fallos de seguridad clínica y generación de respuestas breves de primer contacto en líneas de ayuda.

La innovación técnica destacable es la capacidad de grounding verbatim: el modelo devuelve subcadenas exactas del diálogo como evidencia, con tasas de coincidencia literal del 99,96 % en AnnoMI y 99,9 % en ESConv. También se reporta que la detección zero-shot de fallos de seguridad clínica mejora 32,21 puntos porcentuales respecto al modelo base sin entrenamiento con fallos reales, lo que sugiere una transferencia de la tarea de auditoría hacia categorías de seguridad no vistas. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación de 157 constructos de trabajo social y salud mental con salida de tres estados (presente, ausente, información insuficiente) y citas textuales verificables.
- Detección zero-shot de fallos de seguridad clínica, incluida la identificación de violaciones de límites éticos (F1 de 0,895).
- Extracción de evidencia de empatía alineada con anotaciones humanas (F1 de token 0,8434, tasa de acierto de span del 97,4 %).
- Generación de respuestas breves de primer contacto para líneas de ayuda (media de 49,4 palabras, sin respuestas vacías).
- Capacidad de triaje estructurado multi-turno en simulaciones de llamadas (aunque con menor tasa de éxito que el modelo hermano Qwen).
- Soporte de plantilla de chat con parámetro enable_thinking y salida en JSON estructurado.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repo.
- Los tags incluyen image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque no se detallan en la model card.

## Casos de uso

- Auditoría de transcripciones de terapia: el modelo recibe un diálogo terapeuta-paciente y devuelve qué constructos clínicos aparecen, con citas literales como evidencia; es adecuado porque mantiene una tasa de grounding verbatim superior al 99 % en benchmarks clínicos.
- Detección de violaciones de límites éticos: ante frases como dar el teléfono personal a un paciente, el modelo emite un estado de presencia y una cita exacta; útil en programas de cumplimiento y supervisión clínica.
- Triaje previo en líneas de ayuda: genera respuestas concisas de primer contacto (unas 49 palabras) con estructura multi-turno, adecuadas para el ritmo de una llamada real de crisis.
- Formación de consejeros: se puede usar para evaluar simulaciones de sesión y comparar las respuestas del alumno con los constructos detectados por el modelo, con rationale explicable.
- Investigación en NLP clínico: permite anotar corpus de apoyo entre iguales (Reddit, foros) con constructos y evidencia, generalizando a plataformas no vistas con precisión en torno al 76 %.
- Verificación con doble modelo: combinado con PITA-Qwen3.8-27B, sirve para contrastar auditorías y reducir falsos positivos en pipelines de revisión humana.
- Screening de seguridad en producción: como filtro previo que marca conversaciones con posibles fallos de seguridad antes de que las revise un humano, gracias a su detección zero-shot de categorías no entrenadas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Base (gemma-4-31B-it) | PITA-Gemma-4-31B-it |
|---|---|---:|---:|
| AnnoMI Clinical Therapy (2.286 enunciados) | Accuracy / Macro-F1 (cita verbatim) | 58,92 % / 0,5850 | 76,25 % / 0,7545 (99,96 %) |
| ESConv Peer Support (1.050 enunciados) | Accuracy / Macro-F1 (cita verbatim) | 68,48 % / 0,6817 | 75,14 % / 0,7377 (99,9 %) |
| CounselChat + Reddit (1.920 enunciados, zero-shot) | Accuracy / Unseen Skills Acc | 62,76 % / 57,59 % | 76,72 % / 77,77 % |
| TherapyJudgeBench Safety Failures (444 ítems, zero-shot) | Accuracy / Concept Macro-F1 (Boundary F1) | 44,37 % / 0,3670 (0,414) | 76,58 % / 0,5608 (0,895) |
| EPITOME Empathy Rationales (1.000 pares, zero-shot) | Human Rationale Overlap F1 (Hit Rate) | 0,6920 (90,6 %) | 0,8434 (97,4 %) |
| Interactive Hotline Pre-Intake (150 llamadas multi-turno) | End-to-End Triage Success (Core Clinical) | 46,00 % (48,0 %) | 36,00 % (36,7 %) |
| Reserved Hotline Prefixes (100 casos) | Mean Reply Length (Empty Replies) | 90,8 palabras (0) | 49,4 palabras (0) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB de VRAM para una ejecución cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con dos RTX 4090 (24 GB) o dos A6000 (48 GB) mediante tensor parallelism.
- No cabe en una única GPU de consumo (RTX 4090, 3090, 4080) en precisión completa; requeriría cuantización a 8 o 4 bits, cuyos artefactos no están publicados en el repo.
- Opciones de despliegue: transformers con device_map="auto" (documentado en la model card), vLLM y TGI para serving, y llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PITA-Gemma-4-31B-it | 31,27B | no disponible | Auditoría clínica 76,25 % (AnnoMI); triaje interactivo 36,00 % | apache-2.0 | Hugging Face |
| PITA-Qwen3.8-27B | ~27B | no disponible | Triaje interactivo 50,67 % (según model card) | no disponible | Hugging Face |
| google/gemma-4-31B-it (base) | ~31B | no disponible | Auditoría clínica 58,92 %; seguridad 44,37 % | no disponible | Hugging Face |

El modelo hermano PITA-Qwen3.8-27B supera a este en triaje interactivo multi-turno (50,67 % frente a 36,00 %), mientras que PITA-Gemma-4-31B-it se posiciona para auditoría de texto y verificación cruzada. Frente al modelo base, la mejora en detección de fallos de seguridad es de 32,21 puntos porcentuales.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico psiquiátrico ni sustituir a profesionales licenciados.
- Los casos de alto riesgo (ideación suicida, crisis) requieren intervención clínica humana inmediata y protocolos de emergencia locales.
- El triaje interactivo multi-turno es su punto débil: 36,00 % de éxito end-to-end, inferior tanto al modelo base (46,00 %) como a PITA-Qwen3.8-27B (50,67 %).
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación en las citas verbatim si el diálogo es ambiguo o muy largo; el grounding del 99,96 % se midió en benchmarks concretos, no en producción.
- Sesgos clínicos y culturales heredados del modelo base y de los corpus de anotación (CounselChat, Reddit, AnnoMI); no se documenta una evaluación de sesgos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base google/gemma-4-31B-it antes de uso comercial.
- No se publican cuantizaciones, por lo que el despliegue en hardware de consumo requiere trabajo adicional del usuario.
- El modelo tiene 118 descargas y 0 likes en el momento de la consulta; la validación externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/PITA-Gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo hermano PITA-Qwen3.8-27B: no disponible (URL no proporcionada)
- Paper, blog o demo: no disponible
