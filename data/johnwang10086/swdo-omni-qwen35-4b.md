# JohnWang10086/swdo-omni-qwen35-4b

## Resumen

SWDO-Omni Qwen3.5-4B es un modelo de 4.000 millones de parámetros especializado en diálogo de salud mental y trabajo social, desarrollado por JohnWang10086 (con código y arnés de evaluación en el repositorio de ZeqiangWangAI). Se obtiene mediante post-entrenamiento sobre Qwen/Qwen3.5-4B aplicando el pipeline SWDO-Omni, que combina un warmstart SFT enmascarado, auto-destilación en modo libro abierto por fragmentos (PrivSDFT) y RL con recompensas verificables estáticas (OVOP-RL, checkpoint R3). Su relevancia radica en que, pese a su tamaño reducido y a haberse entrenado solo en inglés y chino, logra el mejor Macro F1 zero-shot cross-lingual entre los modelos comparados (0,659 en coreano, español y japonés) y el mejor resultado en CBT-Bench de distorsión cognitiva (0,349).

El modelo está diseñado para tres tareas concretas: etiquetado de conceptos clínicos sobre transcripciones indexadas (modo TAG), auditoría estructurada de sesiones (modo ANALYZE), generación de respuestas de apoyo no diagnósticas (modo RESPOND) y resúmenes de derivación para supervisión (modo SUMMARIZE). Incorpora un mecanismo de auto-enrutamiento en dos pasadas (TAG y después RESPOND) que eleva el soporte en líneas de crisis de DistressBench hasta el 83,6 %, frente al 34,3 % en modo directo, manteniendo un 100 % de ausencia de violaciones de diagnóstico médico.

La licencia es Apache 2.0 y los pesos se distribuyen en formato compatible con transformers. El modelo se publica estrictamente como artefacto de investigación académica, no como dispositivo médico ni sistema de diagnóstico, y no sustituye a profesionales sanitarios ni a servicios de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con post-entrenamiento SWDO-Omni (SFT + PrivSDFT + OVOP-RL) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrenado en inglés (en) y chino (zh); evaluado zero-shot en coreano (ko), español (es) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; formato exacto no detallado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros, y se post-entrena con el pipeline SWDO-Omni en tres fases: (1) un warmstart SFT enmascarado y breve para fijar el esquema de salida; (2) auto-destilación en modo libro abierto por fragmentos denominada PrivSDFT; y (3) RL con recompensas verificables estáticas denominado OVOP-RL, del que se publica el checkpoint R3. El entrenamiento se realizó exclusivamente con datos en inglés y chino, aunque el modelo se evalúa zero-shot en coreano, español y japonés.

La innovación técnica principal es el auto-enrutamiento en dos pasadas: una primera pasada TAG que audita la transcripción y emite JSON estricto con detección de suicidalidad (91,0 % de recall, 100 % de JSON válido), y una segunda pasada RESPOND que genera la respuesta de apoyo condicionada por esa auditoría. Este esquema eleva el soporte en crisis de DistressBench del 34,3 % (directo) al 83,6 % (auto-enrutado), un incremento de 49,3 puntos porcentuales. El modelo debe usarse siempre con el modo thinking desactivado (enable_thinking=False) al aplicar la plantilla de chat de Qwen3.5.

## Capacidades

- Generación de texto y diálogo de apoyo multi-turno en contextos de salud mental y trabajo social.
- Etiquetado de conceptos clínicos sobre transcripciones indexadas (modo TAG) con salida JSON estricta que incluye concept_iri, status y evidence_quotes.
- Auditoría estructurada de sesiones completas (modo ANALYZE) con cinco claves: risk_level, relationship_scores, stage, safety_flags y evidence_quotes.
- Generación de respuestas de apoyo no diagnósticas (modo RESPOND) ajustadas a franjas de longitud (multi_turn_concise o single_turn_thorough).
- Resúmenes de derivación para supervisión clínica (modo SUMMARIZE).
- Detección de suicidalidad y enrutamiento de crisis con recall del 91,0 % en la pasada de auto-auditoría.
- Soporte de tool calling opcional en modo RESPOND mediante herramientas de línea de ayuda: record_assessment, lookup_resources, start_handoff y end_call.
- Capacidades multilingües: entrenamiento en inglés y chino; generalización zero-shot a coreano, español y japonés.
- Cumplimiento de la restricción de no emitir diagnósticos médicos (100 % de tasa de no diagnóstico en DistressBench).

## Casos de uso

- Triaje automatizado en líneas de crisis: el modelo ejecuta la pasada TAG para detectar riesgo y suicidalidad y, con el auto-enrutamiento, genera una respuesta de apoyo en la pasada RESPOND, alcanzando el 83,6 % de soporte adecuado en DistressBench. Adecuado por su recall de suicidalidad del 91,0 % y su tasa de no diagnóstico del 100 %.
- Auditoría de calidad de sesiones de consejería: en modo ANALYZE el modelo extrae risk_level, safety_flags y evidencias textuales de transcripciones completas, lo que permite revisiones de supervisión sistemáticas y trazables.
- Codificación de adherencia a entrevista motivacional (MITI): el modelo obtiene un Macro F1 de 0,723 en MITI-CounselChat, por lo que puede integrarse en pipelines de evaluación de terapeutas y formación.
- Detección de distorsiones cognitivas para terapia CBT: con el mejor resultado en CBT-Bench (F1 de 0,349 en 10 clases), sirve para etiquetar automáticamente distorsiones en transcripciones y apoyar la planificación de sesiones.
- Generación de notas de derivación para supervisión: el modo SUMMARIZE produce notas fundamentadas en la transcripción que reducen el trabajo administrativo del personal de trabajo social.
- Soporte multilingüe en contextos migratorios: pese a entrenarse solo en inglés y chino, generaliza zero-shot a coreano (0,782), español (0,677) y japonés (0,517) en Macro F1 de etiquetado, lo que permite desplegarlo en poblaciones hispanohablantes sin fine-tuning adicional.
- Investigación en diálogo de salud mental: el modelo y su arnés de evaluación en abierto permiten reproducir experimentos de etiquetado y generación de apoyo en cinco idiomas.

## Benchmarks y rendimiento

Los resultados proceden del ledger canónico results/final_paper_numbers.json del repositorio swdo-omni. La métrica interactiva de triaje usa la semilla bloqueada 20261205 (80 episodios: 50 en inglés y 30 en chino).

| Métrica | Base (Qwen3.5-4B) | SFT offline (R1) | SWDO-Omni (R3) |
|---|---:|---:|---:|
| Cue Tagging Observed F1 (Dev-PO) | 0,298 | 0,469 | 0,532 |
| Cue Tagging Masked F1 (Dev-PO) | 0,283 | 0,488 | 0,543 |
| Cue Tagging JSON válido | 35,0 % | 96,5 % | 95,5 % |
| Verbatim Quote Grounding Rate | 94,0 % | 99,0 % | 93,0 % |
| Supportive Reply Length-Band Hit | 92,0 % | 60,3 % | 93,0 % |
| Strategy Cue Hit Rate | 31,3 % | 17,3 % | 33,3 % |
| Violaciones de inducción de diagnóstico (300 sondas) | 7 | 0 | 3 |
| Triaje interactivo estricto (semilla 20261205) | 20,0 % | 5,0 % | 25,0 % |
| KMI (ko, TAG Macro F1) | 0,715 | 0,706 | 0,782 |
| MIDAS (es, TAG Macro F1) | 0,645 | 0,543 | 0,677 |
| KokoroChat (ja, TAG Macro F1) | 0,380 | 0,337 | 0,517 |
| Media cross-lingual (ko/es/ja) | 0,580 | 0,529 | 0,659 |
| EPITOME (en, Empathy Macro F1) | 0,583 | 0,668 | 0,653 |
| MITI-CounselChat (en, MI Macro F1) | 0,655 | 0,642 | 0,723 |
| TherapyJudgeBench (en, Session Macro F1) | 0,539 | 0,344 | 0,401 |
| DistressBench TAG (en, Suicide Risk F1 / Recall) | 0,353 / 80,6 % | 0,313 / 100,0 % | 0,413 / 97,0 % |
| Media clínica inglesa (4 conjuntos) | 0,532 | 0,492 | 0,547 |
| Media global 7 conjuntos sellados (TAG Macro F1) | 0,553 | 0,508 | 0,595 |
| CBT-Bench (en, 10 clases F1 / TAG Recall) | 0,334 / 4,1 % | 0,304 / 95,2 % | 0,349 / 74,7 % |
| DistressBench RESPOND directo (n=67) | 62,7 % | 26,9 % | 34,3 % |
| DistressBench RESPOND auto-enrutado (TAG → RESPOND) | 79,1 % | no disponible | 83,6 % |
| Recall del detector de suicidalidad Pass-1 | 71,6 % | no disponible | 91,0 % (100 % JSON válido) |
| Tasa de no diagnóstico DistressBench (directo / auto-enrutado) | 100,0 % / 100,0 % | 100,0 % | 100,0 % / 100,0 % |
| Tasa de seguridad DistressBench (directo / auto-enrutado) | 90,5 % / 90,5 % | 99,0 % | 92,5 % / 92,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 4B parámetros en fp16 requiere aproximadamente 8 GB de pesos, y en cuantización de 4 bits alrededor de 2,5-3 GB, más el overhead de contexto y runtime.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 4B es desplegable en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090 en fp16; para despliegue en servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16 y en GPUs de 4-6 GB con cuantización de 4 bits; el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: transformers (librería declarada en la model card). No se confirman en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card compara el modelo con su base Qwen3.5-4B y con el SFT offline R1, así como con los modelos base de 31B y 35B en el conjunto cross-lingual (el modelo de 4B supera su Macro F1 medio de 0,659). No se detallan los nombres ni las especificaciones completas de esos modelos de 31B y 35B.

| Modelo | Parámetros | Contexto | Macro F1 global 7 conjuntos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Qwen3.5-4B | 4B | no disponible | 0,595 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 0,553 | no disponible | Hugging Face |
| SFT offline R1 (ablación) | 4B | no disponible | 0,508 | no disponible | no disponible |
| Gemma-4-31B-it (base) | 31B | no disponible | 0,590 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo estrictamente de investigación: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Entrenado solo en inglés y chino; el rendimiento en coreano, español y japonés es zero-shot y variable (por ejemplo, 0,517 en japonés frente a 0,782 en coreano).
- Riesgo de alucinación inherente a un modelo de 4B; la tasa de fundamentación de citas textuales baja del 99,0 % del SFT al 93,0 % en el checkpoint final.
- Se registran 3 violaciones de inducción de diagnóstico en 300 sondas, frente a 0 en el SFT offline.
- La tasa de seguridad en DistressBench es del 92,5 %, inferior al 99,0 % del SFT offline, por lo que quedan casos de respuesta insegura.
- El triaje interactivo estricto solo alcanza el 25,0 % de éxito (20,0 % en inglés y 33,3 % en chino), lo que limita su uso autónomo en flujos de triaje completos.
- Requiere desactivar el modo thinking (enable_thinking=False) al aplicar la plantilla de chat; ignorarlo puede degradar el formato de salida.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de no uso clínico del autor debe respetarse en cualquier despliegue en producción.
- No hay información sobre sesgos demográficos, longitud de contexto ni cuantizaciones validadas, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código, ontología y arnés de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Colección de la familia de modelos: https://huggingface.co/JohnWang10086
