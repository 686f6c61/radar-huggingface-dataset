# CobuildX-AI/cbx-rag-faithfulness-68M

## Resumen

cbx-rag-faithfulness-68M es un clasificador de texto especializado en evaluar la fidelidad (faithfulness) de respuestas generadas por sistemas RAG (Retrieval-Augmented Generation). Desarrollado por CobuildX-AI, el modelo recibe la pregunta, los pasajes recuperados y la respuesta generada, y determina oración por oración si cada afirmación está respaldada por el contexto recuperado, devolviendo además una puntuación global y una bandera de alucinación.

El modelo se construye mediante fine-tuning de jhu-clsp/ettin-encoder-68m, un encoder de arquitectura ModernBERT de 68 millones de parámetros. Forma parte de una familia de cuatro evaluadores RAG de CobuildX-AI que cubren fidelidad, relevancia de respuesta, relevancia de contexto y utilización de contexto, todos compartiendo el mismo wrapper de inferencia.

Su relevancia radica en que aborda uno de los problemas más críticos de los sistemas RAG en producción: detectar cuándo el modelo generador afirma cosas que no están respaldadas por los documentos recuperados. Al ser un modelo compacto (68M parámetros, 0,3 GB), puede ejecutarse en CPU con latencias razonables, lo que lo hace viable como componente de evaluación en pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 68.145.666 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.048 tokens para la selección de evidencia (BM25) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68M parámetros afinado para clasificación de texto a nivel de oración. La inferencia combina dos señales: por un lado, el encoder puntúa cada oración de la respuesta contra la evidencia recuperada; por otro, en el perfil `financial`, se aplica una comprobación numérica que verifica cada cifra de la oración contra los números de los pasajes, admitiendo operaciones aritméticas simples (diferencia, ratio, cambio porcentual, suma). Un combinador logístico fusiona ambas señales.

Los datos de entrenamiento provienen de los subconjuntos CUAD (contratos) y FinQA (informes financieros) del dataset RAGBench (CC BY 4.0). Se usaron 1.530 respuestas CUAD y 12.502 FinQA para entrenamiento, y 510 respuestas CUAD (102 contratos) y 2.294 FinQA para test. Las respuestas fueron generadas por claude-3-haiku y gpt-3.5-turbo, y las etiquetas provienen de gpt-4-turbo, con revisión adicional mediante voto mayoritario de LLMs (Claude Haiku y gpt-5.4-mini). Las etiquetas fueron revisadas por LLMs, no por humanos, y se realizaron auditorías ciegas con Claude Opus y Claude Sonnet.

## Capacidades

- Evaluación de fidelidad a nivel de oración: puntúa cada oración de la respuesta contra los pasajes recuperados.
- Detección de alucinaciones: emite una bandera global cuando alguna oración no está respaldada.
- Puntuación de respuesta: devuelve la puntuación máxima entre las oraciones evaluadas.
- Perfiles de configuración: `contract` (documento único tipo contrato), `financial` (múltiples pasajes cortos con números y tablas) y `auto` (selección automática según el número de pasajes).
- Verificación numérica: en el perfil `financial`, comprueba cifras contra los pasajes, incluyendo una operación aritmética.
- Punto de operación configurable: `default` o `high_recall`, con umbral que marca aproximadamente el 4,5% de las oraciones de validación.
- Segmentación de oraciones integrada: división por saltos de línea y NLTK punkt (contratos) o pysbd (financiero), o admite oraciones pre-segmentadas por el usuario.
- Selección de evidencia para documentos largos: recuperación BM25 de las oraciones más cercanas a la pregunta y a la oración evaluada, hasta 2.048 tokens.

## Casos de uso

- Monitorización de pipelines RAG en producción: el modelo se inserta como paso de evaluación tras la generación y marca respuestas con oraciones no respaldadas, permitiendo filtrar o regenerar antes de entregar al usuario.
- Auditoría de contratos asistida por IA: con el perfil `contract`, evalúa si un resumen o respuesta sobre un contrato cita correctamente las cláusulas del documento original.
- Verificación de respuestas sobre informes financieros: el perfil `financial` añade comprobación numérica que detecta cifras inventadas o mal calculadas en respuestas sobre estados financieros.
- Evaluación de calidad de proveedores LLM: permite comparar la fidelidad de distintos modelos generadores sobre el mismo corpus recuperado, midiendo la tasa de alucinación por oración.
- Investigación en detección de alucinaciones: sirve como baseline reproducible (Apache 2.0) para experimentos sobre faithfulness en dominios contractuales y financieros.
- Control de calidad en sistemas de atención al cliente con base de conocimiento: verifica que las respuestas generadas se apoyan en los artículos recuperados antes de enviarlas.
- Etiquetado automático de datos de evaluación: al devolver puntuaciones por oración, puede usarse para construir datasets de evaluación de fidelidad a escala.

## Benchmarks y rendimiento

La model card reporta métricas de validación parciales, no benchmarks estándar de la comunidad:

| Metrica | Valor |
|---|---|
| AUROC respuesta completa (CUAD), splitter del wrapper | 0,797 |
| AUROC respuesta completa (CUAD), splits de RAGBench | 0,797 |
| AUROC respuesta completa (FinQA), splitter del wrapper | 0,739 |
| AUROC respuesta completa (FinQA), splits de RAGBench | 0,744 |
| Tasa de marcado en validación (umbral por defecto) | ~4,5% de oraciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia en fp16 (68M parámetros); el repo pesa 0,3 GB.
- GPU: funciona en cualquier GPU con al menos 1 GB de VRAM; probado en NVIDIA TITAN RTX en fp16. GPU recomendadas para mayor throughput: T4, L4, RTX 4090, A100.
- Consumer GPU: sí, cabe en cualquier GPU de consumo reciente (GTX 1060 en adelante) e incluso en CPU.
- CPU: viable; probado con 8 hilos en fp32. Latencia de 15,18 s para un contrato de ~414 oraciones y 2,13 s para varios pasajes cortos (~29 oraciones).
- GPU (TITAN RTX fp16): 0,73 s para un contrato (~414 oraciones) y 0,13 s para varios pasajes cortos (~29 oraciones).
- Despliegue: el wrapper propio `cbx_rag_eval.py` con dependencias en `requirements.txt`; al ser un encoder estándar, también es desplegable con frameworks de clasificación de texto (por ejemplo, Transformers o TGI), aunque la lógica de segmentación, perfiles y combinador numérico reside en el wrapper.
- Requiere descarga con `hf download CobuildX-AI/cbx-rag-faithfulness-68M --revision v0.2`.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-rag-faithfulness-68M | 68M | Fidelidad por oración + flag de alucinación | 2.048 tokens (evidencia BM25) | Apache 2.0 | Hugging Face |
| cbx-hallucination-detector-68M | 68M | Detección de spans no respaldados | no disponible | Apache 2.0 | Hugging Face |
| cbx-rag-response-relevance-68M | 68M | Relevancia respuesta-pregunta | no disponible | Apache 2.0 | Hugging Face |
| cbx-rag-context-relevance-68M | 68M | Relevancia contexto-pregunta | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a evaluadores de fidelidad de otros autores (por ejemplo, basados en LLM juez) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Entrenado exclusivamente con datos de contratos (CUAD) y informes financieros (FinQA); el rendimiento en otros dominios no está validado y puede degradarse.
- Las etiquetas de entrenamiento fueron generadas y revisadas por LLMs, no por anotadores humanos; pueden heredar sesgos o errores de los modelos anotadores (gpt-4-turbo, Claude Haiku, gpt-5.4-mini).
- Las respuestas de entrenamiento fueron escritas por claude-3-haiku y gpt-3.5-turbo, lo que puede introducir un sesgo de estilo hacia esos generadores.
- El modelo evalúa fidelidad respecto a los pasajes proporcionados; si la recuperación es deficiente, la evaluación refleja esa deficiencia, no necesariamente una alucinación real.
- El umbral por defecto marca aproximadamente el 4,5% de las oraciones de validación; en dominios distintos puede requerir calibración.
- La segmentación de oraciones del wrapper altera ligeramente los resultados respecto a los splits originales de RAGBench (AUROC 0,744 → 0,739 en FinQA); para máxima precisión se recomienda pasar oraciones pre-segmentadas.
- La verificación numérica solo aplica en el perfil `financial` y admite una única operación aritmética; cálculos más complejos pueden no detectarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset RAGBench (CC BY 4.0) y de los modelos generadores usados en el entrenamiento.
- El modelo devuelve puntuaciones y banderas, no explicaciones en lenguaje natural; requiere integrar la lógica de presentación en el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-rag-faithfulness-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Detector de alucinaciones relacionado: https://huggingface.co/CobuildX-AI/cbx-hallucination-detector-68M
- Evaluador de relevancia de respuesta: https://huggingface.co/CobuildX-AI/cbx-rag-response-relevance-68M
- Evaluador de relevancia de contexto: https://huggingface.co/CobuildX-AI/cbx-rag-context-relevance-68M
- Evaluador de utilización de contexto: https://huggingface.co/CobuildX-AI/cbx-rag-context-utilization-68M
- Dataset RAGBench: https://huggingface.co/datasets/galileo-ai/ragbench
