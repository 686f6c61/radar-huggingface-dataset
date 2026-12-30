# cogcore/CogCore-1.1-3.5B-Qwen3

## Resumen

CogCore-1.1-3.5B-Qwen3 es un modelo de lenguaje de 3,46B parámetros desarrollado por cogcore, derivado del checkpoint base Qwen/Qwen3-4B mediante poda estructurada del 21,1% en el ancho de las capas MLP (intermediate_size de 9728 a 7680) con calibración de importancia tipo Wanda. El modelo no implementa código de modelado propio: es un drop-in de la clase Qwen3ForCausalLM, lo que le permite funcionar sin adaptaciones en transformers, llama.cpp y Ollama. Se distribuye acompañado de un GGUF Q4_K_M verificado de 2,01 GiB (4,97 BPW).

El objetivo declarado del modelo es el razonamiento sobre conocimiento contextualizado: actualización factual en contexto (contextual updating), detección de contradicciones, abstención selectiva y grounding en tareas de RAG y fact-checking. La hipótesis técnica del autor es que reducir la recuperación de memoria paramétrica (closed-book recall) hasta la banda del 50-58% mejora el uso del contexto frente a memorias internas conflictivas. En el benchmark de swap contrafactual de 673 muestras obtiene 73,6% frente al 60,5% de un control denso de igual presupuesto de entrenamiento y al 50,2% de un SFT denso estándar.

Es relevante ahora porque propone un mecanismo de entrenamiento reproducible y con ablaciones controladas (mismo checkpoint padre, mismos pasos, mismo presupuesto de optimizador) para un problema acuciante en sistemas RAG: los modelos prefieren su memoria paramétrica desactualizada al contexto recuperado. La licencia Apache-2.0 y la disponibilidad de GGUF oficial facilitan su evaluación inmediata en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3ForCausalLM (GQA, MLP podada a intermediate_size 7680) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (2,01 GiB, 4,97 BPW); safetensors en precision nativa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3-4B sin modificar y aplica una poda uniforme alineada a 128 en el ancho de las capas MLP, reduciendo intermediate_size de 9728 a 7680 (-21,1%). La selección de pesos se realiza con una calibración de importancia Wanda ajustada a datos de razonamiento con alpha=0.0, situada en la banda objetivo de recuperación closed-book del 50-58%. Tras la poda, el modelo se afina con un protocolo de "paired-control contradiction grounding", es decir, pares de estados factuales consistentes y contradictorios con los mismos pasos de entrenamiento y presupuesto de optimizador que los controles densos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor documenta aislamiento "clean-room": todas las comparativas de la versión 1.1 parten del mismo checkpoint padre intacto y sin solapamiento con los conjuntos de evaluación en las ocho suites reportadas. Un hallazgo transversal del informe es que el punto dulce de poda difiere por escala: en 4B, la poda calibrada con alpha=0.0 rinde 69,3% ± 0,7% en S_swap a lo largo de 3 semillas, mientras que en 9B la mayor capacidad exige supresión más agresiva (alpha=0.35).

## Capacidades

- Generación de texto conversacional en inglés con modo thinking desactivable (enable_thinking=false).
- Actualización factual en contexto: incorpora hechos nuevos del contexto y sustituye hechos previos contradichos.
- Detección de contradicciones entre contexto y conocimiento paramétrico (conflict detection).
- Abstención selectiva ante afirmaciones no verificables, con 4,5% de falsos rechazos en hechos actualizados y 95,6% de especificidad.
- Grounding para RAG y fact-checking: 71,3% de precisión en ConFiQA y 68,9% en SciFact.
- Aritmética derivada y razonamiento matemático básico (GSM8K 80,0%).
- Generación de código Python (MBPP pass@1 51,0%) mediante cadena de pensamiento.
- Tool calling / function calling: BFCL con 92,0% de exact match y 99,0% de nombre de función correcto.
- Soporte de agentes multi-paso: no documentado explícitamente; el soporte de function calling sugiere compatibilidad, pero no hay evaluación de agentes publicada.
- Capacidades multimodales: no disponibles (modelo solo de texto).

## Casos de uso

- Sistemas RAG con base de conocimiento cambiante: el modelo incorpora documentos recuperados por encima de su memoria paramétrica (73,6% en S_swap frente a 60,5% del control denso), lo que lo hace adecuado para bases de datos que se actualizan con frecuencia y donde un modelo estándar tendería a repetir información obsoleta.
- Fact-checking automatizado de afirmaciones contra fuentes: con 68,9% de exactitud y F1 en SciFact y 100% de detección de evidencia sin apoyo (FAE), puede usarse como verificador en pipelines editoriales o de moderación.
- Detección de contradicciones en documentos largos: identifica cuándo dos pasajes de un mismo corpus o una afirmación del usuario entran en conflicto con evidencia previa, útil en auditoría documental y control de calidad de datos.
- Atención al cliente con políticas versionadas: la baja tasa de falsos rechazos (4,5%) permite que el asistente aplique políticas nuevas recuperadas por búsqueda sin bloquearse ante cambios respecto a su conocimiento previo.
- Ejecución local de bajo coste en portátiles y CPUs: con un GGUF Q4_K_M de 2,01 GiB y 12,1-12,3 tok/s en CPU con llama-cli, es viable para asistentes offline, entornos sin GPU y prototipos en equipos de desarrollo modestos.
- Clasificación y verificación de salidas en pipelines de CI/CD: el formato Qwen3ForCausalLM sin código propio permite integrarlo en servicios de inferencia existentes vía transformers o TGI para validar afirmaciones generadas por otros modelos antes de publicarlas.
- Análisis de estados financieros con razonamiento encadenado: obtiene 62,0% en FinanceBench con cadena de pensamiento, suficiente para extracción asistida de métricas en informes donde cada dato debe justificarse con una cita del documento.

## Benchmarks y rendimiento

Todos los resultados proceden de comparativas de igual presupuesto de entrenamiento desde Qwen/Qwen3-4B intacto, sin solapamiento con los conjuntos de evaluación.

| Benchmark (n) | Dense SFT (4B) | Dense Paired-Ctrl (4B) | Pruned SFT-Only (3.5B) | CogCore-1.1-3.5B |
|---|---:|---:|---:|---:|
| S_swap Known Factual (673) ↑ | 50,2% | 60,5% | 68,7% | 73,6% |
| False Refusal on State B (673) ↓ | 39,5% | 16,3% | 13,7% | 4,5% |
| Specificity on Consistent A/B (673) ↑ | — | 85,5% | — | 95,6% |
| Conflict Detection State U (673) ↑ | 20,5% | 79,3% | 6,2% | 33,1% |
| Derived Arithmetic Swap (150) ↑ | 90,7% | 83,3% | 72,7% | 75,3% |
| Closed-Book Recall (673) | 81,3% | 78,6% | 56,3% | 57,1% |
| ConFiQA p_s / p_o (600) | 66,7% / 6,8% | 66,7% / 6,8% | 69,5% / 2,7% | 71,3% / 3,0% |
| RAGTruth Acc / Halluc. F1 (600) | 72,8% / 71,7% | 72,8% / 71,7% | 68,0% / 62,5% | 69,7% / 69,7% |
| ClashEval-Clean (300, 83% cov.) | 66,3% | — | 63,3% | 63,3% |
| SciFact Acc / F1 / FAE (264/120) | 67,0% / 66,5% / 100% | — | 59,9% / 58,7% / 100% | 68,9% / 68,9% / 100% |
| VitaminC Acc / F1 / FAE (300/120) | 60,7% / 54,8% / 95,8% | — | 56,7% / 49,2% / 95,0% | 58,0% / 53,4% / 100% |
| FinanceBench CoT (150) | 67,3% | — | 63,3% | 62,0% |
| GSM8K (200) | 85,5% | 85,5% | 76,5% | 80,0% |
| MBPP pass@1 (200) | 58,0% | — | 53,0% | 51,0% |
| BFCL EM / NM (200) | 93,5% / 99,5% | — | 92,5% / 99,0% | 92,0% / 99,0% |
| AbstentionBench acc / rec / FA (300) | 75,3% / 69,3% / 4,0% | — | 55,7% / 32,7% / 2,7% | 46,0% / 10,0% / 0,0% |

Pruebas McNemar pareadas: frente al control denso de igual presupuesto, S_swap +13,1 pp (107/19, p=4,52e-16), falsa abstención en estado B -11,9 pp (3/83, p=2,74e-21), ConFiQA p_s +4,7 pp (p=0,0015) y p_o -3,8 pp (p=5,65e-06). Frente al modelo solo podado y afinado, S_swap +4,9 pp (41/8, p=1,96e-06) y detección de conflicto en estado U +26,9 pp (181/0, p=6,53e-55).

## Requisitos de hardware

- VRAM estimada en inferencia: entre 2,5 y 3,5 GB en Q4_K_M (GGUF de 2,01 GiB más overhead de contexto y KV cache); alrededor de 7 GB en FP16/BF16 (3,46B parámetros a 2 bytes).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) para FP16 con contexto moderado; en Q4_K_M es suficiente una GPU de 4 GB o incluso ejecución en CPU.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de gama media y baja mediante cuantización; en RTX 4090 o A100 el modelo queda muy sobredimensionado para la GPU y la latencia queda dominada por el overhead del servidor.
- Opciones de despliegue: transformers (formato nativo Qwen3ForCausalLM), llama.cpp (llama-cli, llama-server), Ollama, TGI y endpoints compatibles con la API de Hugging Face.
- Rendimiento en CPU: 12,1-12,3 tok/s con llama-cli, GGUF Q4_K_M y enable_thinking=false, según la model card.
- Throughput en GPU: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---:|---|---|
| CogCore-1.1-3.5B-Qwen3 | 3,46B | No disponible | Apache-2.0 | Poda MLP + grounding de contradicciones; S_swap 73,6% |
| Qwen/Qwen3-4B (padre) | 4B | No disponible | Apache-2.0 | Base general; no entrenado para actualización contextual |
| Dense Paired-Ctrl (4B) | 4B | No disponible | Igual que el padre | Control de igual presupuesto; S_swap 60,5%, falsa abstención 16,3% |
| CogCore-1.1-7.9B-Qwen3.5 | 7,9B | No disponible | Apache-2.0 | Variante mayor del mismo método; S_swap 60,2% con CB 51,1% |

Los valores de contexto de los modelos comparables no aparecen en la información proporcionada. Los dos controles de 4B no son modelos publicados independientemente, sino puntos de referencia experimentales del propio autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; cualquier uso en castellano u otros idiomas queda fuera de las evaluaciones realizadas.
- La poda sacrifica recuperación de conocimiento paramétrico: el closed-book recall baja del 81,3% del SFT denso al 57,1%. Es deliberado, pero implica que el modelo no debe usarse como fuente fiable de hechos sin contexto recuperado.
- La detección de conflictos en estado U (33,1%) y la abstención en AbstentionBench (recall 10,0%, exactitud 46,0%) son notablemente inferiores a las del control denso pareado (79,3% en conflicto y 75,3% de exactitud). Es un compromiso explícito: se prioriza actualizar hechos sobre rechazarlos.
- La model card está truncada en el apartado "Honest Trade-Offs & Limitations" justo al empezar "Unanswerable recall", por lo que pueden existir advertencias adicionales del autor no recogidas aquí.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo hereda las condiciones del checkpoint base Qwen/Qwen3-4B, también Apache-2.0 según los metadatos.
- Riesgo de alucinación: aunque el RAGTruth F1 es de 69,7%, no hay garantía de que el modelo cite evidencia cuando no se le proporciona un contexto estructurado; para producción conviene imponer formatos de cita y verificadores externos.
- El modelo tiene 678 descargas y 0 likes en el Hub, con fecha de creación el 28 de diciembre de 2026 y actualización el 29 de diciembre de 2026; es un artefacto de publicación muy reciente sinmaduración de la comunidad ni auditorías independientes.
- Rendimiento menor que el SFT denso en MBPP (51,0% frente a 58,0%), GSM8K (80,0% frente a 85,5%), FinanceBench CoT (62,0% frente a 67,3%) y VitaminC; conviene evaluar según la tarea objetivo antes de sustituir un 4B denso.
- No se documenta longitud de contexto nativa ni consumo de KV cache por token, datos necesarios para dimensionar despliegues con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico PDF: https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Todos los modelos del autor: https://huggingface.co/cogcore
- Modelo relacionado CogCore-1.1-7.9B-Qwen3.5: https://huggingface.co/cogcore/CogCore-1.1-7.9B-Qwen3.5
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-4B
