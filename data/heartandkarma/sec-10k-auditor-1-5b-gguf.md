# heartandkarma/sec-10k-auditor-1.5b-GGUF

## Resumen

sec-10k-auditor-1.5b es un ajuste fino del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario heartandkarma, especializado en la verificación de extracciones de datos financieros a partir de extractos de informes SEC (formularios 10-K y 10-Q). Dado un fragmento de un informe (tabla, narrativa y notas al pie) junto con una extracción candidata, el modelo decide si dicha extracción es exacta, contiene un error de unidad o escala, es una alucinación no respaldada por el texto, o si omite una cualificación material de una nota al pie. Devuelve la respuesta en JSON estricto con etiquetas de auditoría.

El modelo se construye mediante LoRA (r=16, alpha=32) sobre Qwen2.5-1.5B-Instruct, entrenado con 1.010 casos sintéticos del corpus FilingAuditBench y posteriormente fusionado y cuantizado a GGUF. Está pensado para ejecutarse en CPU o GPU de consumo, con ficheros que van desde 940 MB (Q4_K_M) hasta 1570 MB (Q8_0). Su relevancia radica en abordar una tarea concreta y acotada (auditoría de extracciones) con un modelo pequeño y desplegable localmente, aunque con limitaciones importantes de generalización a datos reales.

La licencia es Apache-2.0, el idioma soportado es únicamente inglés y su pipeline no está especificado. El modelo está claramente orientado a la verificación estructurada, no a la generación abierta de texto financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con ajuste LoRA fusionado |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en los ejemplos de llama.cpp y llama-server) |
| Tipos de cuantizacion | Q4_K_M (940 MB), Q8_0 (1570 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste se realiza mediante LoRA con r=16, alpha=32 y dropout 0.05 aplicado a todas las proyecciones de atención y MLP, en precisión bf16, con una longitud máxima de secuencia de 1024 tokens, batch de 16, learning rate de 0.0002 y una única época (64 pasos de optimizador) sobre una NVIDIA L4. La pérdida evolucionó de 0.6082 a 0.0723. Posteriormente, los adaptadores se fusionan con el modelo base y se cuantizan a GGUF en dos variantes.

El conjunto de entrenamiento consta de 1.010 casos sintéticos del corpus FilingAuditBench, generados con plantillas y trampas controladas (errores de unidad, alucinaciones, omisiones de notas al pie). Se documenta una prueba de fuga cero: 0 identificadores de caso compartidos entre entrenamiento y conjunto de evaluación, 0 hashes de texto canónico compartidos y 0 textos duplicados dentro del entrenamiento. No se registraron correctamente las estadísticas de longitud de tokens por un error de reporte del script. No se menciona uso de RLHF ni DPO; el ajuste es supervisado.

## Capacidades

- Verificación de extracciones financieras: clasifica una extracción candidata en una de cuatro categorías (exacta, error de unidad/escala, alucinación no soportada, cualificación de nota al pie omitida).
- Salida en JSON estricto con las claves `verdict`, `citation_span_valid`, `unit_scale_correct`, `footnote_qualification_preserved` y `trap_type`.
- Razonamiento fundamentado (grounded) sobre el texto del informe: comprueba si el número o la cita está respaldado por el extracto.
- Detección de errores de escala (por ejemplo, miles reportados como millones).
- Detección de cualificaciones materiales en notas al pie que afectan a la interpretación de una cifra.
- Soporte de conversación multi-turno en formato chat (system + user) mediante llama.cpp, llama-server u Ollama.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría automatizada de extracciones de datos de informes 10-K y 10-Q: el modelo recibe el extracto y la extracción candidata y devuelve un veredicto estructurado que puede integrarse en un pipeline de validación previa a la publicación de datos financieros.
- Control de calidad en pipelines de extracción con LLM: tras un modelo extractor, este auditor actúa como segunda pasada que detecta errores de unidad o escalas (miles frente a millones) antes de que los datos lleguen a un sistema contable.
- Detección de alucinaciones en tablas financieras: verifica si un número extraído aparece realmente en el texto o la tabla del informe, marcando como no soportadas las cifras inventadas.
- Validación de citas y trazabilidad: comprueba si la cita asociada a una cifra es válida y coherente con el extracto, útil para sistemas que exigen evidencia documental.
- Procesamiento por lotes en CPU: gracias a su tamaño reducido (940 MB en Q4_K_M) y a llama.cpp, puede ejecutarse en servidores sin GPU para auditar grandes volúmenes de extracciones de forma económica.
- Prototipado e investigación en verificación de extracciones: sirve como referencia reproducible (con esquema JSON, prueba de fuga cero y benchmark publicado) para experimentos sobre auditoría de datos financieros sintéticos.
- Filtro previo en herramientas de análisis de informes: puede integrarse en un flujo donde un modelo mayor extrae y este modelo pequeño audita, reduciendo el coste de revisión manual.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto de evaluación de 200 filas sintéticas (balanceado 50/50/50/50), con decodificación greedy y el mismo parser para ambos modelos.

| Modelo | Exact verdict accuracy | Macro-F1 | JSON válido según esquema |
|---|---|---|---|
| Base Qwen2.5-1.5B-Instruct | 25.0% | 0.100 | 0.0% |
| sec-10k-auditor-1.5b (fusionado f16) | 47.5% | 0.443 | 97.0% |

Recall por clase en las 200 filas retenidas (base → F1 ajustado, recall ajustado):

| Clase | F1 base | F1 ajustado | Recall ajustado |
|---|---|---|---|
| `exact_grounded` | 40.0% | 49.6% | 58.0% |
| `unit_scale_error` | 0.0% | 57.8% | 78.0% |
| `unsupported_hallucination` | 0.0% | 51.2% | 42.0% |
| `footnote_qualification_omitted` | 0.0% | 18.5% | 12.0% |

Una re-ejecución local independiente con Q4_K_M (`verify_release.py`) emitió JSON válido según esquema en 8 de 8 filas y coincidió con el veredicto de referencia en 4 de 8 filas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el fichero Q4_K_M ocupa 940 MB y el Q8_0 1570 MB, por lo que la inferencia cabe holgadamente en GPU de consumo con suficiente memoria para el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para Q4_K_M; una NVIDIA L4 fue suficiente para el entrenamiento. Para Q8_0 se recomienda al menos 3-4 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. El endpoint `/v1/chat/completions` de llama-server permite integración compatible con la API de OpenAI.
- Latencia y throughput: no disponibles. El contexto configurado en los ejemplos es de 4096 tokens y la generación se limita a 96 tokens con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sec-10k-auditor-1.5b | no disponible (base 1.5B) | 4096 | Auditoría de extracciones SEC | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 (modelo base) | Generación general | Apache-2.0 | Hugging Face |
| Modelos de auditoría financiera especializados | no disponible | no disponible | Verificación de extracciones | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados comparables en la misma categoría de auditoría de informes SEC. La comparación más directa es con su modelo base, que obtiene un 25.0% de exactitud frente al 47.5% del ajustado en la tarea específica.

## Limitaciones y advertencias

- Todos los casos de entrenamiento y evaluación son 100% sintéticos: emisores ficticios, sin informes reales ni información material no pública. El modelo no está validado sobre informes SEC reales.
- El benchmark mide aprendizaje de tarea, esquema y patrones de trampa, no precisión en el mundo real. No hay ruido OCR, páginas escaneadas ni variabilidad de formatos reales.
- El recall en la clase `footnote_qualification_omitted` es muy bajo (12.0%), por lo que omite con frecuencia cualificaciones materiales de notas al pie.
- Las banderas `citation_span_valid`, `unit_scale_correct` y `footnote_qualification_preserved` están en gran medida implicadas por la clase de veredicto en este corpus; deben tratarse como alineación de esquema, no como señal independiente.
- La exactitud global es del 47.5%, insuficiente para uso autónomo en producción sin revisión humana.
- El modelo solo soporta inglés y está limitado a la tarea de auditoría; no es un modelo de generación general ni de razonamiento abierto.
- No debe usarse para decisiones de inversión, contabilidad, auditoría o presentación de informes, según advierte el propio autor.
- La licencia Apache-2.0 permite uso comercial, pero la falta de validación con datos reales desaconseja su despliegue en producción sin una evaluación adicional sobre informes reales o con dígitos corrompidos.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/sec-10k-auditor-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/sec-10k-extraction-eval-200-sample
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Prueba de procedencia (dentro del repositorio): `eval/provenance.json`
- Benchmark (dentro del repositorio): `eval/benchmark.json`
- Muestras de evaluación (dentro del repositorio): `eval/samples.jsonl`
