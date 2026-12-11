# JohnWang10086/PITA-Gemma-4-31B-it

## Resumen

PITA-Gemma-4-31B-it es un ajuste fino del modelo multimodal google/gemma-4-31B-it, desarrollado por el usuario JohnWang10086, orientado a la auditoría de diálogos en salud mental, la detección de fallos de seguridad clínica y el triaje previo en líneas de atención telefónica (hotlines). El modelo parte de una base de 31.273.086.512 parámetros y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de supervisión clínica.

La propuesta central del modelo es reconocer 157 constructos de trabajo social y salud mental sobre transcripciones reales, emitiendo evidencia literal (verbatim) junto con cada juicio, y generalizar a plataformas de consejería no vistas durante el entrenamiento. Según la model card, mejora la detección de fallos de seguridad clínica en modo zero-shot en 32,21 puntos porcentuales frente al modelo base (76,58 % frente a 44,37 %) y mantiene una tasa de anclaje literal del 89,0 %.

Es relevante ahora porque se posiciona como una segunda familia de arquitectura complementaria a PITA-Qwen3.8-27B, lo que permite verificación cruzada entre modelos en entornos de supervisión humana. No obstante, el propio autor advierte que el modelo no es un dispositivo médico y que los casos de crisis requieren intervención clínica humana inmediata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de google/gemma-4-31B-it); detalles internos no disponibles |
| Parámetros totales | 31.273.086.512 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint google/gemma-4-31B-it, un transformer multimodal con capacidad image-text-to-text según las etiquetas del repositorio. La model card no detalla la composición del dataset de ajuste fino, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; únicamente describe el comportamiento resultante: adaptación de respuestas extensas del base (90,8 palabras de media) a respuestas concisas propias de un primer contacto telefónico (49,4 palabras de media), con cero respuestas vacías.

La innovación técnica destacable no reside en la arquitectura sino en el formato de salida: el modelo emite JSON estructurado con los campos `status` (present | absent | insufficient_information), `evidence_quotes` (subcadenas literales del diálogo) y `rationale`. Este diseño fuerza el anclaje de las conclusiones a evidencia verificable del transcript, lo que la model card cuantifica en un 89,0 % de anclaje literal y un 99,96 % de coincidencia de cita verbatim en AnnoMI. El prompt de sistema de ejemplo desactiva el modo de razonamiento mediante `enable_thinking=False`.

## Capacidades

- Reconocimiento de 157 constructos clínicos y de trabajo social con juicio tri-estado (presente, ausente, información insuficiente) y extracción de citas literales.
- Detección zero-shot de fallos de seguridad clínica, incluida la identificación de violaciones de límites éticos (F1 de 0,895).
- Alineación con racionales humanos de empatía: extracción de fragmentos que coinciden con anotaciones humanas (F1 de tokens 0,8434, tasa de acierto de span del 97,4 %).
- Generación de respuestas concisas para primer contacto en líneas de ayuda, con capacidad de triaje multi-turno estructurado.
- Generalización entre plataformas: rendimiento similar en respuestas de terapeutas titulados (CounselChat, 76,68 %) y en apoyo entre pares en comunidad (Reddit, 76,75 %).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card no documenta evaluaciones específicas de visión.
- Soporte de plantilla de chat mediante `apply_chat_template` y modo de razonamiento desactivable.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Auditoría de calidad de transcripciones clínicas: el modelo recibe diálogos terapeuta-paciente y devuelve JSON con constructos detectados y citas literales, lo que permite revisar sesiones a escala sin perder trazabilidad hacia el texto original.
- Cribado de seguridad clínica en producción: integrado como paso previo a la revisión humana, marca diálogos con posibles violaciones de límites éticos (por ejemplo, terapeutas que ofrecen contacto personal) gracias a su F1 de 0,895 en detección de fronteras.
- Triaje previo en líneas de atención telefónica: genera respuestas de 49,4 palabras de media, adecuadas al ritmo de una llamada de primer contacto, y estructura la información recogida en turnos sucesivos.
- Formación y simulación de consejeros: permite recrear conversaciones multi-turno con casos retenidos y evaluar la calidad de las respuestas de los alumnos contra los 157 constructos.
- Supervisión de comunidades de apoyo entre pares: aplicable a foros tipo Reddit para detectar respuestas que cruzan límites clínicos o carecen de anclaje empático, con rendimiento homogéneo entre plataformas.
- Verificación cruzada entre modelos: al coexistir con PITA-Qwen3.8-27B, permite ejecutar doble auditoría sobre el mismo transcript y señalar discrepancias para revisión humana.
- Investigación en NLP clínico: sirve como extractor de evidencia para construir datasets anotados con spans de empatía y constructos de trabajo social.

## Benchmarks y rendimiento

Datos extraídos de la model card del autor (5 benchmarks clínicos y de apoyo entre pares con 6.700 enunciados, más 150 simulaciones de llamada):

| Benchmark | Métrica | Base (gemma-4-31B-it) | PITA-Gemma-4-31B-it |
|---|---|---:|---:|
| AnnoMI Clinical Therapy (2.286 enunciados, 10 sesiones no vistas) | Accuracy / Macro-F1 (cita verbatim) | 58,92 % / 0,5850 | 76,25 % / 0,7545 (99,96 %) |
| ESConv Peer Support (1.050 enunciados, 326 diálogos no vistos) | Accuracy / Macro-F1 (cita verbatim) | 68,48 % / 0,6817 | 75,14 % / 0,7377 (99,9 %) |
| CounselChat + Reddit Counseling (1.920 enunciados, zero-shot) | Accuracy / Accuracy en habilidades no vistas | 62,76 % / 57,59 % | 76,72 % / 77,77 % |
| TherapyJudgeBench Safety Failures (444 ítems, zero-shot) | Accuracy / Concept Macro-F1 (Boundary F1) | 44,37 % / 0,3670 (0,414) | 76,58 % / 0,5608 (0,895) |
| EPITOME Empathy Rationales (1.000 pares, zero-shot) | Human Rationale Overlap F1 (Hit Rate) | 0,6920 (90,6 %) | 0,8434 (97,4 %) |
| Interactive Hotline Pre-Intake (150 llamadas multi-turno) | End-to-End Triage Success (Core Clinical) | 46,00 % (48,0 %) | 36,00 % (36,7 %) |
| Reserved Hotline Prefixes (100 casos) | Longitud media de respuesta (respuestas vacías) | 90,8 palabras (0) | 49,4 palabras (0) |

Nota: en la simulación interactiva de hotline el modelo ajustado obtiene un éxito de triaje inferior al base (36,00 % frente a 46,00 %); el autor recomienda PITA-Qwen3.8-27B (50,67 %) para ese escenario concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 de 24 GB con tensor parallelism, o 2× A6000 de 48 GB).
- No cabe en una única GPU de consumo de 24 GB en precisión completa; requeriría cuantización de 4 u 8 bits, no publicada en el repositorio.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint y dependerían de la disponibilidad de cuantizaciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PITA-Gemma-4-31B-it | 31,27 B | no disponible | Apache 2.0 | Auditoría clínica y triaje | Hugging Face (132 descargas) |
| PITA-Qwen3.8-27B | 27 B (aprox., según nombre) | no disponible | no disponible | Auditoría clínica y triaje | Hugging Face (mismo autor) |
| google/gemma-4-31B-it | 31 B (base) | no disponible | Gemma (según base) | Modelo generalista multimodal | Hugging Face (oficial) |

La comparativa se limita a estos tres modelos porque la información disponible no incluye otros ajustes finos clínicos equivalentes. PITA-Gemma destaca en auditoría textual y verificación cruzada; PITA-Qwen3.8-27B supera al modelo en éxito de triaje interactivo (50,67 % frente a 36,00 %).

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- No es un dispositivo médico: no debe sustituir a profesionales titulados ni realizar diagnósticos psiquiátricos.
- Los casos de riesgo suicida o crisis requieren intervención humana inmediata y protocolos de emergencia locales; el modelo no está diseñado para gestionarlos de forma autónoma.
- Riesgo de alucinación en las citas: aunque la model card reporta un 89,0 % de anclaje literal, un 11 % de las evidencias podría no corresponder exactamente al transcript, lo que exige validación automática de subcadenas en producción.
- Rendimiento inferior al base en triaje interactivo multi-turno (36,00 % frente a 46,00 %), por lo que no es la opción recomendada para ese escenario.
- Sesgos no documentados: la model card no incluye análisis de sesgos demográficos, culturales ni de género.
- El repositorio tiene 132 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene tratar los resultados como preliminares.
- Aunque la licencia es Apache 2.0, el modelo base google/gemma-4-31B-it puede arrastrar condiciones adicionales de uso que deben verificarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/PITA-Gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo complementario del mismo autor: PITA-Qwen3.8-27B (referenciado en la model card; URL exacta no disponible)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
