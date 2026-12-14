# CobuildX-AI/cbx-rag-response-relevance-68M

## Resumen

cbx-rag-response-relevance-68M es un clasificador de texto de 68 millones de parámetros desarrollado por CobuildX-AI, diseñado específicamente para evaluar sistemas de generación aumentada por recuperación (RAG). Su función concreta es juzgar si una respuesta aborda la pregunta formulada, analizando únicamente el par pregunta-respuesta y devolviendo una de tres etiquetas con sus probabilidades asociadas: `direct`, `partial` o `irrelevant`.

El modelo se construye mediante fine-tuning del encoder Ettin (jhu-clsp/ettin-encoder-68m), una arquitectura ModernBERT de 68M de parámetros. Forma parte de una familia de cuatro evaluadores RAG complementarios (faithfulness, response relevance, context relevance y context utilization) que comparten el mismo wrapper de Python (`cbx_rag_eval.py`) y la misma base arquitectónica. Su relevancia radica en que permite automatizar la evaluación de la calidad de respuestas en pipelines RAG sin depender de APIs de modelos generativos grandes, con latencias de 0,02 s en GPU y 0,04 s en CPU.

La versión actual es v0.2 y su licencia Apache-2.0 permite uso comercial. Está entrenado exclusivamente en inglés y su ámbito de aplicación se limita a dominios de contratos (CUAD) e informes financieros (FinQA), aunque puede aplicarse a otros textos eligiendo el perfil más cercano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 68.146.179 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors fp32/fp16; sin GGUF publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68M de parámetros, fine-tuneado desde `jhu-clsp/ettin-encoder-68m`. La tarea es clasificación de texto con tres clases (`direct`, `partial`, `irrelevant`). El wrapper `cbx_rag_eval.py` gestiona la carga del checkpoint, la inicialización en `meta` y la asignación de pesos en CPU antes de mover el modelo al dispositivo seleccionado (GPU o CPU).

Los datos de entrenamiento provienen del conjunto rr-v0.1, construido específicamente para esta tarea: Claude Haiku generó respuestas variadas a las preguntas de RAGBench y las etiquetó. RAGBench a su vez se compone de los subconjuntos CUAD (contratos) y FinQA (informes financieros) con licencia CC BY 4.0. Las etiquetas fueron revisadas por LLMs (no por humanos): votos mayoritarios de RAGBench y revisores LLM, con auditorías ciegas de Claude Opus y Claude Sonnet. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO; el proceso es fine-tuning supervisado sobre un encoder preentrenado.

## Capacidades

- Clasificación de relevancia de respuestas RAG en tres categorías: `direct`, `partial`, `irrelevant`, con probabilidades por clase.
- Evaluación de pares pregunta-respuesta sin acceso al contexto recuperado (por diseño).
- Procesamiento por lotes mediante `judge.batch([(q1, a1), (q2, a2)])`.
- Soporte de perfiles de configuración (`contract`, `financial`, `auto`) que ajustan el comportamiento según el tipo de documento.
- Inferencia rápida: 0,02 s por llamada en GPU (NVIDIA TITAN RTX, fp16) y 0,04 s en CPU (8 hilos, fp32).
- Integración con el ecosistema Hugging Face mediante `huggingface_hub` y descarga por revisión (`--revision v0.2`).
- No soporta tool calling, agentes, visión, audio ni modo thinking; es un clasificador puro.

## Casos de uso

- Monitorización de calidad en producción RAG: ejecutar el clasificador sobre cada par pregunta-respuesta generado por el sistema para detectar respuestas `irrelevant` o `partial` y activar alertas o reintentos. Su latencia de 0,02 s en GPU permite evaluar en tiempo real sin cuello de botella.
- Evaluación offline de pipelines RAG: calcular métricas agregadas de relevancia de respuesta sobre conjuntos de test para comparar versiones del sistema (cambios de retriever, prompt o modelo generador) antes de desplegar.
- Filtrado de datos de entrenamiento: descartar pares pregunta-respuesta de baja calidad (`irrelevant`) en la construcción de datasets de fine-tuning para modelos generativos, usando el clasificador como filtro automático.
- Detección de respuestas evasivas: identificar non-answers o respuestas que eluden la pregunta en asistentes conversacionales, para derivar a revisión humana o reformular la consulta.
- Control de calidad en dominios contractuales y financieros: con el perfil `contract` o `financial`, evaluar respuestas sobre contratos (estilo CUAD) o informes con tablas y cifras (estilo FinQA), donde el modelo fue entrenado y validado.
- Orquestación con los otros tres evaluadores CBX: combinar response relevance con faithfulness y context relevance/utilization para obtener una evaluación multidimensional del pipeline RAG (relevancia de la respuesta, fidelidad al contexto y precisión del contexto recuperado).
- Investigación en evaluación automática de RAG: usar el modelo como baseline ligero y determinista frente a evaluadores basados en LLMs generativos, reduciendo coste y latencia en experimentos a gran escala.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test rr-v0.1:

| Test set | Macro-F1 [95% CI] | Accuracy | F1 direct / partial |
|---|---|---|---|
| rr-v0.1 | no disponible (tabla truncada en la información proporcionada) | no disponible | no disponible |

La model card incluye una tabla de resultados con Macro-F1, intervalo de confianza al 95 %, accuracy y F1 por clase (`direct` / `partial`), pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (68M de parámetros, ~0,14 GB de pesos) más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor reporta tiempos sobre NVIDIA TITAN RTX (fp16). Funciona también en CPU con 8 hilos (fp32) a 0,04 s por llamada.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.) e incluso en placas integradas con suficiente memoria.
- Opciones de despliegue: el wrapper oficial `cbx_rag_eval.py` (PyTorch), y por ser un encoder estándar de Hugging Face, es compatible con `transformers`, `vLLM`, `TGI` y `llama.cpp` (si se convierte a GGUF, no publicado oficialmente).
- Latencia y throughput: 0,02 s por llamada en GPU (TITAN RTX, fp16) y 0,04 s en CPU (8 hilos, fp32) para un par pregunta-respuesta. El throughput escala con el tamaño de lote mediante `judge.batch`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-rag-response-relevance-68M | 68M | no disponible | Clasificación de relevancia de respuesta RAG (3 clases) | Apache-2.0 | Hugging Face |
| cbx-rag-faithfulness-68M | 68M | no disponible | Fidelidad de respuesta al contexto | Apache-2.0 | Hugging Face |
| cbx-rag-context-relevance-68M | 68M | no disponible | Relevancia de contexto a la pregunta | Apache-2.0 | Hugging Face |
| cbx-rag-context-utilization-68M | 68M | no disponible | Utilización del contexto en la respuesta | Apache-2.0 | Hugging Face |

Los tres modelos hermanos de la familia CBX comparten base (Ettin 68M), licencia y wrapper, pero evalúan dimensiones distintas del pipeline RAG, por lo que son complementarios y no alternativas directas. No se dispone de datos de benchmarks comparativos con RAGAS, GPT-3.5 o TruLens en la información proporcionada (la model card menciona que los scores de esas herramientas son los almacenados en RAGBench, no re-ejecuciones, pero no se incluyen los valores).

## Limitaciones y advertencias

- El modelo no ve el contexto recuperado, por lo que no puede determinar si una negativa a responder ("el documento no lo dice") era apropiada; sus veredictos sobre negativas son conjeturas. El autor recomienda usarlo junto con los modelos de faithfulness y context.
- Las etiquetas de entrenamiento fueron generadas y revisadas por LLMs (Claude Haiku, gpt-5.4-mini, auditorías de Claude Opus y Sonnet), no por humanos, lo que introduce sesgos del etiquetador.
- Entrenado exclusivamente en inglés; no soporta otros idiomas de forma fiable.
- Dominio limitado a contratos (CUAD) e informes financieros (FinQA); para otros tipos de texto hay que elegir el perfil más cercano y validar los resultados en datos propios.
- La corrección de la respuesta no se evalúa: una respuesta con una cifra errónea que aborda la pregunta se etiqueta como `direct`.
- Riesgo de alucinación inherente a todo clasificador: puede producir etiquetas erróneas en entradas fuera de distribución.
- Los scores son estimaciones estadísticas para evaluar sistemas RAG; no garantizan que una respuesta sea correcta, completa o segura, y no deben usarse como única base para decisiones legales, financieras o de otro tipo consecuente.
- La tabla de resultados de la model card está truncada en la información disponible; no se pueden verificar los valores de Macro-F1, accuracy ni F1 por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-rag-response-relevance-68M
- Modelo base Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- cbx-rag-faithfulness-68M: https://huggingface.co/CobuildX-AI/cbx-rag-faithfulness-68M
- cbx-rag-context-relevance-68M: https://huggingface.co/CobuildX-AI/cbx-rag-context-relevance-68M
- cbx-rag-context-utilization-68M: https://huggingface.co/CobuildX-AI/cbx-rag-context-utilization-68M
- Dataset RAGBench: https://huggingface.co/datasets/galileo-ai/ragbench
- Paper RAGBench (Friel et al., 2024): no disponible en la información proporcionada
- Paper FinQA (Chen et al., 2021): no disponible en la información proporcionada
- CUAD (The Atticus Project): no disponible en la información proporcionada
