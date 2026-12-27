# ksg-dfci/MatchEval-1226

## Resumen
MatchEval-1226 es un modelo de decisión especializado en emparejamiento paciente-ensayo clínico, desarrollado por el grupo ksg-dfci. Dada la ficha de un paciente oncológico y una cohorte de un ensayo clínico, responde preguntas binarias (sí/no) sobre la idoneidad de esa pareja, devolviendo en un único pase hacia delante la probabilidad de "sí" para cada pregunta. Sustituye a los componentes TrialChecker y BoilerplateChecker de la versión 0526 (mayo de 2026) de MatchMiner-AI.

El modelo parte de un ajuste completo (fine-tune) de LiquidAI/d1-2B, un transformer de 1.918 millones de parámetros con arquitectura híbrida LFM3/Liquid, entrenado exclusivamente sobre datos sintéticos del dataset ksg-dfci/mmai-synthetic-1226. Cubre siete familias de preguntas binarias: razonabilidad, tipo de cáncer, carga de enfermedad, historial de tratamiento, biomarcadores, exclusiones boilerplate y criterios individuales.

Su relevancia radica en su orientación a un flujo real de cribado clínico: no genera texto libre ni diagnósticos, sino puntuaciones probabilísticas calibradas para priorizar y filtrar pares paciente-ensayo antes de la revisión humana. Está pensado para uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3/Liquid (transformer híbrido con capas de atención completa y convolucionales, según el código System One de LiquidAI/d1-2B) |
| Parametros totales | 1.918.181.888 (1,918 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona entradas de hasta 10 [truncado]; el valor exacto no se indica) |
| Tipos de cuantizacion | no disponible (inferencia documentada en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MatchEval-1226 es un fine-tune completo de LiquidAI/d1-2B ejecutado con el Trainer de Transformers durante una época, con tasa de aprendizaje 1e-5, tamaño de lote efectivo de 256 y secuencias de hasta 10 [valor truncado en la model card]. La inferencia se realiza en proceso con Transformers en bfloat16 y requiere `trust_remote_code=True` para ejecutar el código System One/LFM3 que acompaña al modelo. vLLM no sirve esta arquitectura. Desde la revisión `6de6f5ec` (7 de diciembre de 2026), el modelo ejecuta siempre la copia propia de código LFM3 con la que fue entrenado; las revisiones anteriores (2026-11-21) dependían de las clases LFM3 de Transformers, que rotan dimensiones de atención distintas a las del código de entrenamiento.

El entrenamiento se realizó íntegramente sobre datos sintéticos: 5.000 ensayos intervencionistas oncológicos de ClinicalTrials.gov (publicados desde 2020, fases 1 a 4) y 87.890 pacientes sintéticos generados a razón de 10 por cohorte (5 que cumplen todos los criterios y 5 que fallan uno por poco margen). Los datos incluyen dos versiones de cada cohorte: un protocolo sintético estilo patrocinador escrito por un LLM (8.789 cohortes de 4.978 ensayos) y el listado original de ClinicalTrials.gov (6.474 cohortes de 4.979 ensayos). Las etiquetas provienen de un LLM profesor (NVIDIA Nemotron 3.5 Super) en tres rondas de extracción de TrialSpace: emparejamiento (5 preguntas por par), boilerplate (una pregunta por combinación de historial y criterios comunes) y por criterio (1% muestreado de pares, una pregunta por línea de criterio). El conjunto total asciende a 16,9 millones de estados y 29.000 millones de tokens: 8.485.495 estados de match, 8.359.851 de boilerplate y 85.361 de per-criterio (2.931.728 líneas).

## Capacidades
- Clasificación binaria probabilística paciente-ensayo: devuelve la probabilidad de "sí" para cada pregunta en un único pase.
- Siete familias de preguntas: razonabilidad, tipo de cáncer, carga de enfermedad, historial de tratamiento, biomarcadores, exclusiones boilerplate y criterios individuales.
- Evaluación por línea de criterio: determina si el paciente falla claramente una línea concreta de inclusión o exclusión.
- Integración con el paquete `matchminer_ai` mediante las funciones `score_match_quality`, `exclusion_criteria_check` y `check_eligibility_criteria`.
- Procesamiento de dos representaciones de cohorte (protocolo sintético y listado de ClinicalTrials.gov).
- No genera texto libre, no es un modelo conversacional ni soporta tool calling.

## Casos de uso
- Cribado previo de elegibilidad en ensayos oncológicos: dado un paciente y decenas de cohortes, el modelo puntúa cada par con la probabilidad de razonabilidad para priorizar la revisión por coordinadores clínicos.
- Sistema de alertas para equipos de investigación: integrar `score_match_quality` en el flujo de MatchMiner-AI para filtrar pacientes que podrían cumplir los criterios antes de revisar el protocolo completo.
- Detección de exclusiones boilerplate: ejecutar `exclusion_criteria_check` para marcar pacientes que fallan exclusiones habituales (por ejemplo, toxicidades previas o tratamientos concomitantes) y evitar revisiones innecesarias.
- Revisión granular por criterio: usar la familia per-criterion para señalar qué línea concreta del protocolo no cumple el paciente, facilitando la trazabilidad en comités de selección.
- Auditoría de protocolos sintéticos frente a listados originales: como el modelo se entrenó con ambas representaciones, puede usarse para comparar la calidad del emparejamiento con una u otra fuente.
- Investigación metodológica en NLP clínico: servir como punto de partida para estudiar clasificación de criterios de elegibilidad con modelos pequeños (1.918 M) en comparación con LLM generalistas.
- Generación de conjuntos etiquetados en pipelines de datos sintéticos: las puntuaciones pueden utilizarse como señal débil para filtrar pares candidatos antes de etiquetado humano o de modelos profesor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en un conjunto de 28 preguntas canary del paquete `matchminer_ai`, las respuestas son idénticas en transformers 5.22.2, 5.23.0, 5.24.1 y 5.25.1 cuando se carga con `trust_remote_code` o mediante `matchminer_ai`, lo que valida la reproducibilidad entre versiones.

## Requisitos de hardware
- VRAM estimada en bfloat16: aproximadamente 3,9 GB solo para pesos (el tamaño del repositorio es de 3,9 GB), más activaciones; se recomienda reservar al menos 8-10 GB para entradas largas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción; RTX 4090/3090 (24 GB) suficiente para inferencia en bfloat16 con entradas moderadas.
- Compatible con GPU de consumo: sí, con RTX 4090, 3090, 4080 (16 GB) o incluso tarjetas de 12-16 GB en cuantización de 4-8 bits si se convierte (no documentado oficialmente).
- Opciones de despliegue: Transformers con `trust_remote_code=True` (vía documentada); vLLM no soporta esta arquitectura según la model card; llama.cpp/Ollama/TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatchEval-1226 | 1.918 M | no disponible (entradas hasta 10 [truncado]) | Clasificación binaria paciente-ensayo | lfm1.0 (otra) | Hugging Face, pin required |
| LiquidAI/d1-2B (base) | 2B aprox. | no disponible | Generación generalista | lfm1.0 | Hugging Face |
| TrialChecker (release 0526, sustituido) | no disponible | no disponible | Clasificación de ensayos | no disponible | Colección MatchMiner-AI 0526 |
| BoilerplateChecker (release 0526, sustituido) | no disponible | no disponible | Clasificación de exclusiones boilerplate | no disponible | Colección MatchMiner-AI 0526 |

No se dispone de modelos comparables públicos de la misma categoría (clasificación paciente-ensayo oncológico) con métricas publicadas.

## Limitaciones y advertencias
- Uso exclusivamente investigador: las respuestas orientan el cribado, no constituyen determinaciones de elegibilidad, diagnósticos ni recomendaciones de tratamiento; toda pareja requiere revisión humana frente al protocolo completo y actualizado.
- Entrenamiento exclusivamente sintético: los pacientes y las cohortes son generados, y las etiquetas proceden de un LLM profesor (Nemotron 3.5 Super), con el posible sesgo del profesor y la distribución sintética.
- Sensibilidad extrema al formato: el estado y las preguntas deben ser renderizados exactamente por `matchminer_ai`; otras plantillas pueden degradar las respuestas.
- Dependencia de código remoto: la carga exige `trust_remote_code=True` y la ejecución de código de LiquidAI; se recomienda fijar una revisión (commit) concreta.
- Incompatibilidad documentada con las clases LFM3 de Transformers en 5.23 y posteriores para revisiones previas a `6de6f5ec`, que producen respuestas distintas del código entrenado.
- Sin soporte en vLLM: la arquitectura no está servida por vLLM según la model card.
- Idiomas y cuantizaciones no documentados.
- Riesgo de falsos positivos/negativos en criterios complejos: la model card indica que el profesor consideró razonable el 42,5% de los pares con protocolo y el 41,3% con listado, lo que refleja la ambigüedad inherente del cribado.
- Licencia lfm1.0 (etiqueta `other`): deben revisarse las condiciones comerciales antes de cualquier uso fuera de investigación.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ksg-dfci/MatchEval-1226
- Dataset de entrenamiento: https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226
- Colección MatchMiner-AI 1226: https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Pull request de Transformers mencionado: https://github.com/huggingface/transformers/pull/50853
