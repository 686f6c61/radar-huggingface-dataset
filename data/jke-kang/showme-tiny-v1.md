# jke-kang/showme-tiny-v1

## Resumen

ShowMe-Tiny-v1 es un modelo neuronal de proposición de fórmulas para hojas de cálculo desarrollado por Null Labs (publicado en Hugging Face por el usuario jke-kang) como componente del sistema ShowMe. Con 605.160 parámetros y un fichero de pesos de 580.881 bytes (567,3 KB), es un parser semántico estructurado entrenado desde cero exclusivamente con datos sintéticos originales bajo licencia Apache-2.0, sin pesos de ningún LLM preentrenado.

Su propósito es sustituir a los proposers LLM de 1,5B parámetros de ShowMe (unos 3.000 MB en fp16 o 1.600 MB en GGUF) en entornos donde el espacio, la conectividad y las dependencias son críticas: funciona con Python estándar puro (`python3 -S`, sin numpy, torch ni acceso a red), con una latencia de 15-35 ms por consulta en CPU, y también dentro de un build WebAssembly de Pyodide de un solo fichero sin conexiones salientes (`connect-src 'none'`).

Es relevante ahora porque demuestra que la generación de propuestas de fórmulas sobre una DSL JSON de tabla única puede resolverse con un modelo de menos de 1 MB, cien por cien offline y auditable, frente a la alternativa de desplegar un LLM de miles de millones de parámetros. La evaluación ciega frente a ShowMe-1.5B-v5 está pendiente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP ReLU compacto con embeddings subword/token hasheados y pooling de contexto de columna |
| Parametros totales | 605.160 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 cuantizado en JSON (format_version = 2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON cuantizado a int8 (`showme-tiny.json`, 580.881 bytes) |

## Arquitectura y entrenamiento

ShowMe-Tiny-v1 combina 8192 embeddings hasheados de tamaño 64 (subword/token) con cinco cabezas MLP ReLU compactas: una compuerta de alcance (scope gate), una cabeza de esqueleto de programa sobre 28 clases, un scorer de columnas con 7 roles, un scorer de filtros anclados a la tabla y un scorer de recuento de filtros, todo ello con pooling ponderado de contexto de columna. El modelo no genera texto libre: produce propuestas de fórmulas en la DSL JSON de ShowMe, que cubre agregaciones (`agg`), búsquedas (`lookup`), agrupaciones (`group`), binning, fechas, filtros de texto y numéricos, ambigüedad de límites y abstención contrastiva fuera de alcance.

El entrenamiento se hizo desde cero con inicialización aleatoria (semilla 810) sobre 34.000 ejemplos de entrenamiento y 1.500 de validación, generados íntegramente por `scripts/train_tiny.py` sobre 24 dominios sintéticos de entrenamiento y 6 de validación disjuntos (`DOMAINS[:24]` frente a `DOMAINS[24:]`). La ejecución `job_213` se completó en una RTX 4070 Ti local en 4,4 minutos con 20 épocas, batch 64, learning rate 1.5e-3, weight decay 5e-3, dropout 0.35, tok-drop 0.25; el mejor checkpoint de validación se seleccionó en la época 8 con `val_loss = 0.5945`. No se usaron datos externos como WikiTableQuestions, WikiSQL o DataBench, ni tampoco RLHF, DPO ni ajuste de instrucciones. El runtime es `showme/tiny.py` en Python estándar puro, verificado byte a byte idéntico con `PYTHONHASHSEED ∈ {0, 1, 42, 999}`.

## Capacidades

- Generación de propuestas de fórmulas para hojas de cálculo en la DSL JSON de ShowMe (`agg`, `lookup`, `group`, `bin`, filtros de fecha, texto y numéricos).
- Parseo semántico de preguntas en inglés sobre una tabla de una sola hoja (columnas y celdas conocidas).
- Extracción de filtros anclados léxicamente a cabeceras y celdas (numéricos, de fecha y de texto).
- Abstención contrastiva fuera de alcance: aprendida de categorías sintéticas, con 208/208 abstenciones en validación sintética disjunta.
- Integración con desambiguación interactiva de ShowMe (`DisambiguationSession.from_seeds`, con seeds sugeridos en 8 de 8 demos guiados).
- Ejecución offline en el navegador mediante Pyodide/WebAssembly, junto con soporte en `python3 -S`.
- No dispone de tool calling, visión, audio, modo de razonamiento explícito ni generación de lenguaje natural general.

## Casos de uso

- Automatización de informes de ventas en Excel offline: el proposer recibe una tabla parseada con `parse_table` y una pregunta como "What is the average revenue per customer?" y devuelve hasta `k` candidatas de fórmula con la agregación y el filtro correctos; encaja en entornos sin red porque el modelo pesa 567 KB y corre con la biblioteca estándar.
- Aplicación web autoalojada de análisis de hojas de cálculo: el build de Pyodide con `connect-src 'none'` permite cargar `showme-tiny.json` dentro del navegador y responder en decenas de milisegundos sin enviar datos de la hoja a ningún servidor.
- Asistente integrado en herramientas de BI o ERP para crear columnas calculadas: las propuestas en la DSL JSON son deterministas (verificadas con distintas semillas de hash) y auditables antes de ejecutarse, lo que reduce el riesgo frente a código generado por un LLM general.
- Eliminación de fricción en la primera etapa de un pipeline de análisis: como solo propone fórmulas iniciales, se empareja con el reparador local en CPU (`showme/repair.py`) y con la sesión de desambiguación para corregir límites y columnas ambiguas con intervención del usuario.
- Procesamiento de datos sensibles en entornos aislados (sanidad, administración, banca interna): sin dependencias de terceros ni conexiones, el modelo se despliega en máquinas con Python 3 pelado y medidas de compliance estrictas.
- Corrección guiada de tablas en investigación reproducibles: un investigador puede versionar el fichero de pesos junto con su SHA-256 y reproducir exactamente las propuestas en cada ejecución, algo útil para pipelines de datos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye diagnósticos de desarrollo, explícitamente etiquetados como no definitivos:

| Diagnóstico de desarrollo | Métrica | Resultado | Notas |
|---|---|---:|---|
| Val sintética disjunta (`DOMAINS[24:]`, n=1.500) | Top-1 / Model / Pool (+variantes) | 1.151 / 1.225 / 1.230 de 1.292 (95,2%) | 208/208 (100%) fuera de alcance con abstención; media 10,7 ms/q |
| `data/scope_blind_v02.json` (n=60) | En alcance propuesto / fuera de alcance rechazado | 30/30 (100%) / 25/30 (89,3% sobre 28 no ambiguos) | 4 fuera de alcance propuestos (`date_math`, `relative_date`, `streak`, `list_topn`) |
| WTQ-train Numeric Set A (n=300, skip=0) | Top-1 / Model / Pool (+variantes) | 82 / 137 / 165 de 300 (55,0%) | 16 vacías/abstenidas; media 29,4 ms/q |
| WTQ-train Text T (n=150, skip=0) | Top-1 / Model / Pool (+variantes) | 34 / 75 / 83 de 150 (55,3%) | 7 vacías/abstenidas; media 34,6 ms/q |
| WTQ-train Numeric Set B (n=200, skip=300, una sola pasada) | Top-1 / Model / Pool (+variantes) | 56 / 88 / 102 de 200 (51,0%) | 7 vacías/abstenidas; mediana 16,8 ms, p95 75,7 ms |
| 8 demos guiados de ShowMe (`DisambiguationSession.from_seeds`) | Seeds manuales presentes | 8/8 (100%) | 2,1-8,8 ms por demo |

La evaluación ciega portátil frente a ShowMe-1.5B-v5 sobre tareas de test de WikiSQL y benchmarks de regresión retenidos está pendiente de ejecutarse sobre código congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. El modelo corre en CPU con un fichero de 580.881 bytes en int8; el uso de memoria adicional corresponde al proceso Python.
- GPU recomendadas: ninguna. El entrenamiento se realizó en una RTX 4070 Ti, pero la inferencia está pensada para CPU.
- Cabe en cualquier ordenador consumer, incluso en un navegador mediante Pyodide/WebAssembly; no requiere CUDA ni numpy ni torch.
- Opciones de despliegue: `python3 -S` con la biblioteca de ShowMe (`showme.tiny.load`), o build WebAssembly de un solo fichero en el navegador con política `connect-src 'none'`.
- Latencia: 10,7 ms por consulta de media en validación sintética y 29,4 ms en WTQ Numeric Set A; en el conjunto retenido Numeric Set B la mediana es de 16,8 ms y el p95 de 75,7 ms. En los 8 demos guiados, entre 2,1 y 8,8 ms.
- No está soportado en vLLM, llama.cpp, Ollama ni TGI: el formato de pesos es JSON int8 con topología propia (embeddings hasheados y cinco cabezas específicas del DSL de ShowMe).

## Comparativa con modelos similares

| Modelo | Parámetros | Peso en disco | Contexto | Licencia | Despliegue | Rendimiento declarado |
|---|---:|---:|---|---|---|---|
| ShowMe-Tiny-v1 | 605.160 | 567,3 KB (int8 JSON) | No disponible | Apache 2.0 | Python estándar / Pyodide offline | Diagnósticos de desarrollo; evaluación ciega pendiente |
| ShowMe-1.5B-v5 (LLM proposer de ShowMe) | 1,5B (según la model card de ShowMe-Tiny) | ~3.000 MB fp16 / ~1.600 MB GGUF | No disponible en esta información | No disponible en esta información | Requiere stack LLM con pesos GGUF o fp16 | Pendiente de comparación ciega contra ShowMe-Tiny-v1 |
| Modelos generales tipo LLM de ~1B para texto a SQL/fórmulas | ~1B (referencia genérica) | ~1-2 GB cuantizado | No disponible | Variable | llama.cpp, vLLM, Ollama | No disponible para esta tarea específica |

No se dispone de más modelos directamente comparables en la información proporcionada; la propia categoría (proposer de fórmulas sobre una DSL JSON de tabla única, sin dependencias) es muy estrecha.

## Limitaciones y advertencias

- Diseñado exclusivamente para la DSL JSON de tabla única de ShowMe (`showme/dsl.py`); no es un modelo de lenguaje general ni de chat.
- Depende de extracción léxica, numérica y de fechas anclada a la tabla: sinónimos o abreviaturas que no aparezcan en cabeceras o celdas (por ejemplo, "US" cuando la tabla dice "United States") y frases de dominio raras fuera de la cobertura sintética se fallarán más a menudo que con un LLM preentrenado de 1,5B parámetros.
- Solo genera propuestas iniciales de fórmula; no realiza reparación neuronal de contraejemplos. Debe combinarse con el reparador local en CPU de ShowMe (`showme/repair.py`) y con la desambiguación interactiva con vista previa y auditoría.
- La abstención fuera de alcance se aprende de categorías sintéticas contrastivas y no está garantizada ante peticiones inexpresables arbitrarias no vistas.
- Riesgo de alucinación estructural: puede proponer fórmulas válidas sintácticamente pero semánticamente incorrectas en preguntas ambiguas; los diagnósticos sobre WTQ-train muestran Top-1 de 51-55% en los conjuntos medidos.
- Solo inglés; no hay soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones estándar de atribución y NOTICE (Copyright 2026 Null Labs).
- Cualquier número de rendimiento publicado hasta la fecha son diagnósticos de desarrollo no ciegos; la comparación con ShowMe-1.5B-v5 sobre datos retenidos aún no se ha publicado.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/showme-tiny-v1
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
