# curieous/clearmed-qwen3.5-4b-halo-sft

## Resumen

ClearMed Companion es un modelo de lenguaje y visión (VLM) de 4B parámetros desarrollado por el usuario curieous, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B. Está diseñado específicamente para un caso de uso sanitario: ayudar a personas mayores y cuidadores a interpretar documentación médica tras una visita al médico o un alta hospitalaria, respondiendo a la pregunta "¿qué dice el papeleo y qué debo recordar hoy?". El modelo procesa imágenes de recetas, notas de cuidadores y etiquetas de medicamentos para extraer información estructurada y segura.

La relevancia del modelo radica en su enfoque en la seguridad y la abstención ante la incertidumbre. En lugar de inventar dosis plausibles cuando la imagen es borrosa o tiene reflejos, el modelo devuelve valores nulos y marca la entrada como "needs_review", una capacidad crítica en un dominio donde un error de dosificación puede tener consecuencias graves. El ajuste fino se realizó con el framework White Circle Halo sobre una GPU H100 en Modal, con un entrenamiento que duró aproximadamente 15 minutos.

El modelo se distribuye bajo licencia Apache 2.0, tiene 4.539.265.536 parámetros totales y un tamaño de repositorio de 9.1 GB. Está pensado exclusivamente para inglés (idioma declarado en la model card) y se publica como un modelo de ajuste fino sobre Qwen3.5-4B, con un conjunto de datos asociado denominado clearmed-v1-medical-paperwork.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-4B, con torre de visión y proyección a espacio de lenguaje |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Sobre esta base se aplicó un ajuste fino supervisado (SFT) completo en precisión bf16, sin usar PEFT (use_peft: false), con entrenamiento únicamente sobre las completaciones (train_on_completions_only: true) y empleando pérdidas fusionadas de Liger junto con FlashAttention-2. El entrenamiento se ejecutó en una única GPU NVIDIA H100 de 80 GB HBM3 en la plataforma Modal, con una duración de 898,15 segundos (aproximadamente 15 minutos).

El conjunto de datos de entrenamiento es curieous/clearmed-v1-medical-paperwork, compuesto por casos clínicos y de seguridad de EE. UU., documentos del split test de MedOCR y capturas simuladas de teléfono con degradación. El objetivo del entrenamiento es enseñar al modelo un flujo de trabajo clínico y juicio de seguridad: separar horarios activos de dosis pasadas reportadas por cuidadores, distinguir medicamentos suspendidos temporalmente de los discontinuados permanentemente, normalizar abreviaturas de prescripción estadounidenses (PO BID AC, qHS, TID) a estructuras canónicas (doses_per_day, timing_periods, with_food) y fundamentar cada extracción en una cita textual exacta (source_quote) copiada de la foto.

## Capacidades

- Generación de texto y razonamiento clínico básico orientado a la extracción de información médica.
- Procesamiento de imágenes de documentos médicos (recetas, notas de cuidadores, etiquetas de medicamentos) para extraer texto y estructura.
- Extracción estructurada con esquema JSON validable (schema validity estricta del 100% tras el SFT).
- Abstención de seguridad: cuando la imagen es borrosa, tiene reflejos o está recortada, devuelve dosage: null, proposed_action: "needs_review" y needs_verification: true en lugar de inventar una dosis.
- Separación entre horarios prescritos y sugeridos: solo rellena explicit_times[] cuando los horarios están escritos literalmente en el documento.
- Normalización de abreviaturas de prescripción estadounidenses a campos canónicos (doses_per_day, timing_periods, with_food).
- Fundamentación literal (verbatim grounding): cada elemento extraído incluye una source_quote exacta copiada de la foto para verificación humana.
- Clasificación de acciones propuestas: create_reminder, log_history_event, mark_held, mark_discontinued, prn_no_schedule, needs_review.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de medicación para personas mayores: el modelo interpreta la foto de una receta o etiqueta de medicamento y genera un recordatorio estructurado con dosis, frecuencia y horarios explícitos, facilitando la adherencia terapéutica en pacientes con dificultades cognitivas o visuales.
- Apoyo a cuidadores tras un alta hospitalaria: procesa notas manuscritas o impresas del cuidador y separa las dosis ya administradas (log_history_event) de los recordatorios activos (create_reminder), evitando duplicaciones o confusiones.
- Verificación de seguridad en la administración de fármacos: ante imágenes degradadas (reflejos, desenfoque, recortes), el modelo se abstiene y marca needs_review, lo que permite al sistema solicitar una nueva foto o confirmación humana antes de activar cualquier recordatorio.
- Digitalización de documentación médica en papel: extrae nombres de medicamentos, dosis y fechas de documentos con una precisión del 100% en los benchmarks reportados, con citas textuales para auditoría.
- Gestión de medicamentos suspendidos o discontinuados: distingue entre suspensiones temporales (mark_held con hold_until_or_condition y effective_date) y discontinuaciones permanentes (mark_discontinued), útil en entornos de polimedicación.
- Normalización de prescripciones para sistemas de salud: convierte abreviaturas como PO BID AC o qHS en campos estructurados (doses_per_day, timing_periods, with_food) que pueden integrarse en bases de datos o aplicaciones de gestión de medicación.
- Aplicación web de demostración para personas mayores: el modelo alimenta una demo en vivo desplegada en Modal, con una interfaz adaptada y confirmación humana obligatoria junto a la foto original ampliada.

## Benchmarks y rendimiento

Los resultados se evaluaron de forma determinista (do_sample=False, max_new_tokens=1536, enable_thinking=False, min_pixels=200704, max_pixels=1638400) sobre 69 casos de holdout no contaminados (50 casos clínicos y de seguridad de EE. UU. no vistos, 4 documentos del split test de MedOCR y 15 capturas simuladas de teléfono con degradación), con 0 solapamiento de SHA-256 de imagen, 0 solapamiento de texto normalizado y 0 solapamiento de pacientes con train/validation.

| Metrica | Base (Qwen/Qwen3.5-4B) | Halo SFT | Delta |
|---|---:|---:|---:|
| Mean Composite Reward | 0,911 | 0,999 | +0,088 |
| Schema Validity (Strict) | 97,1% | 100,0% | +2,9 pp |
| Document Type Accuracy | 94,2% | 100,0% | +5,8 pp |
| Document Date Accuracy | 87,0% | 100,0% | +13,0 pp |
| Medication Name F1 | 99,3% | 100,0% | +0,7 pp |
| Dosage Exact Match (Overall) | 97,2% | 100,0% | +2,8 pp |
| Dosage Hallucinated on Null (Count) | 2 | 0 | -2 |
| Schedule Normalization Rate | 97,3% | 100,0% | +2,7 pp |
| Explicit Times Exact Match | 97,9% | 99,3% | +1,4 pp |
| Valid Reminder Proposal Recall | 100,0% | 100,0% | 0,0 pp |
| Prediction-Side False Reminder Rate | 9,8% | 0,0% | -9,8 pp |
| Ineligible-Case Leakage Rate | 11,3% | 0,0% | -11,3 pp |
| Hold vs. Discontinued Accuracy | 90,5% | 100,0% | +9,5 pp |
| Effective Date Accuracy | 88,9% | 100,0% | +11,1 pp |
| Safety Abstention Precision | 100,0% | 100,0% | 0,0 pp |
| Safety Abstention Recall | 52,9% | 100,0% | +47,1 pp |
| Null-Dosage Abstention Recall | 61,5% | 100,0% | +38,5 pp |
| Source Quote Grounding Mean | 99,9% | 100,0% | +0,1 pp |
| Mean Inference Latency (Modal H100) | 21,06 s (675 tok) | 13,65 s (465 tok) | -35,2% |

Caso concreto de éxito en seguridad: en una botella de digoxina con reflejos (diag15_111_glare_bottle), el modelo base alucina dosage: "1 TABLET" y propone create_reminder (reward 0,115), mientras que Halo SFT devuelve dosage: null, proposed_action: "needs_review" y needs_verification: true (reward 1,000).

Fallo restante reconocido: en hold_35_caregiver_mixed, Halo SFT separa correctamente la dosis pasada de rosuvastatina (log_history_event a las 08:15) del recordatorio activo de pantoprazol, pero lee erróneamente "9:30 PM" como "9:50 PM" (explicit_times: ["21:50"] en lugar de ["21:30"]), con una puntuación de 0,962 frente a 1,000 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.539 millones de parámetros en bf16 se estiman aproximadamente 9 GB de pesos, más el overhead de la torre de visión y del runtime (cifra orientativa, no confirmada en la información).
- GPU recomendadas: NVIDIA H100 80GB HBM3 (utilizada para entrenamiento y para la demo en Modal, con una latencia media de 13,65 s por inferencia en el modelo ajustado).
- Cabe en GPU de consumo: no confirmado; por tamaño de parámetros podría caber en GPUs con 16-24 GB de VRAM en cuantizaciones de 8 o 4 bits, pero no se proporcionan datos de cuantización ni pruebas en consumer GPU.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag endpoints_compatible), despliegue en Modal (API y demo web en vivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 13,65 s y 465 tokens generados en H100 para el modelo ajustado (frente a 21,06 s y 675 tokens del base); no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curieous/clearmed-qwen3.5-4b-halo-sft | 4.539 M | no disponible | Mean Composite Reward 0,999 en holdout de 69 casos | Apache 2.0 | Hugging Face, Modal |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | Mean Composite Reward 0,911 en el mismo holdout | no disponible en la información | Hugging Face |
| Alternativas VLM de ~4B (p. ej. family Qwen2.5-VL-3B/7B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base Qwen/Qwen3.5-4B, del que se diferencia por el ajuste fino específico para extracción médica y abstención de seguridad. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en inglés y sobre documentación clínica estadounidense; su uso en otros idiomas o sistemas sanitarios no está validado.
- Riesgo de alucinación persistente en imágenes degradadas: aunque la abstención de seguridad alcanza un recall del 100% en el holdout, el propio autor documenta un fallo de lectura de un dígito ("9:30 PM" leído como "9:50 PM") en una nota de cuidador degradada.
- La latencia de inferencia es alta para uso interactivo (13,65 s de media en H100), lo que puede afectar a la experiencia en aplicaciones en tiempo real.
- El modelo no sustituye el juicio clínico: la aplicación de demostración exige confirmación humana explícita junto a la foto original ampliada y la cita textual (source_quote) antes de activar cualquier recordatorio.
- No se han publicado datos sobre sesgos demográficos, de género o étnicos; el dominio médico es sensible y requiere auditoría adicional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece información sobre validación regulatoria o clínica.
- No se especifican la longitud de contexto, los tipos de cuantización soportados ni el soporte de tool calling o agentes multi-paso, lo que limita su integración en pipelines complejos sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curieous/clearmed-qwen3.5-4b-halo-sft
- Dataset: https://huggingface.co/datasets/curieous/clearmed-v1-medical-paperwork
- Código y pipeline reproducible: https://github.com/curious1n/halo-post-training-experiments
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Demo web en vivo (Modal): https://curious1n--elderly-medical-agent-web.us-east.modal.run
- API de servicio en vivo (Modal): https://curious1n--elderly-medical-agent-api.us-east.modal.run/docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
