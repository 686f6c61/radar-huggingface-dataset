# Horizon-Labs/hallucination-guard-small

## Resumen

Hallucination Guard (small) es un clasificador de texto multilingüe de 140,6 millones de parámetros desarrollado por Horizon-Labs que evalúa si una respuesta o afirmación generada por un modelo está respaldada por una fuente dada (documentos recuperados, transcripciones, resultados de herramientas). Su tarea es la detección de alucinaciones y la verificación de groundedness en pipelines RAG, resúmenes y salidas de agentes, devolviendo una etiqueta binaria SUPPORTED o UNSUPPORTED junto a una probabilidad de soporte.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT, y se distribuye con licencia Apache-2.0 sin restricciones de acceso. Su ventana de contexto es de 8.000 tokens (entrenado a 2.000), lo que permite evaluar fuentes largas sin trocear en exceso, y cubre 30 idiomas de entrenamiento con especial atención a los no ingleses, donde los verificadores solo-inglés se degradan notablemente.

Su relevancia actual radica en que ofrece una alternativa abierta y ligera para guardrails de salida en sistemas LLM en producción: 141M de parámetros, pesos en safetensors y ONNX, compatible con transformers.js, y con una evaluación comparativa pública frente a MiniCheck y HHEM-2.1-open, incluyendo una auditoría de solapamiento entrenamiento/evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base mmBERT-small) para clasificación de pares de texto (NLI) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (entrenado a 2.000) |
| Tipos de cuantizacion | ONNX incluido; no se detallan cuantizaciones específicas |
| Idiomas soportados | 30 idiomas de entrenamiento; etiquetados: en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un ajuste fino de jhu-clsp/mmBERT-small (versión cuantizada/base de 308M en las comparativas). Realiza una tarea de inferencia de relación textual (NLI) sobre pares (fuente, afirmación) y produce una clasificación binaria con dos etiquetas: UNSUPPORTED (0) y SUPPORTED (1), donde la puntuación de SUPPORTED es la probabilidad de soporte. La ventana de 8.000 tokens permite procesar fuentes largas, y para respuestas extensas la model card recomienda trocear por frases y agregar tomando el mínimo de las puntuaciones por frase.

El entrenamiento combina datos con licencias permisivas y datos sintéticos generados con Qwen, e incluye los conjuntos wandb/RAGTruth-processed y alisawuffles/WANLI. La model card indica que se entrenó sobre el split de entrenamiento de RAGTruth, y las filas marcadas con † en las evaluaciones usan su split de test. En noviembre de 2026 se realizó una auditoría de solapamiento entre entrenamiento y evaluación mediante búsqueda por embeddings y similitud Jaccard de 5-gramas de caracteres (solapamiento con Jaccard ≥ 0,5; casi literal ≥ 0,8).

## Capacidades

- Clasificación binaria de soporte/faithfulness entre una fuente y una afirmación o respuesta.
- Detección de alucinaciones a nivel de respuesta y, mediante troceado por frases, a nivel de oración.
- Verificación de groundedness en respuestas RAG, resúmenes, transcripciones y salidas de agentes.
- Soporte multilingüe en 30 idiomas, con rendimiento mantenido en inglés, alemán, español, chino, japonés, árabe e hindi según las evaluaciones publicadas.
- Uso como guardrail en pipelines de evaluación de LLM y fact-checking automatizado.
- Exportación ONNX y compatibilidad con transformers.js para inferencia en navegador o en el borde.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por sí mismo; su función es clasificar pares de texto.

## Casos de uso

- Guardrail de salida en RAG: antes de devolver una respuesta al usuario, se pasa la fuente recuperada como primer texto y cada frase de la respuesta como segundo texto; si alguna frase obtiene SUPPORTED por debajo del umbral, se marca o se bloquea la respuesta. Es adecuado por su contexto de 8.000 tokens y su coste de inferencia bajo (141M).
- Evaluación automática de resúmenes: dado un documento y un resumen generado, se puntúa cada frase del resumen contra el documento fuente para detectar añadidos o contradicciones.
- Verificación de salidas de agentes: cuando un agente ejecuta herramientas y redacta una conclusión, se compara la conclusión con los resultados de las herramientas para detectar afirmaciones no respaldadas.
- Moderación de contenido factual en atención al cliente: se valida que las respuestas del bot sobre políticas o productos estén respaldadas por la documentación oficial antes de enviarlas.
- Auditoría offline de datasets de evaluación: se ejecuta sobre lotes de pares (contexto, afirmación) para medir la tasa de alucinación de un sistema LLM antes de desplegarlo.
- Despliegue en el navegador o en el borde: gracias al formato ONNX y a transformers.js, se puede integrar en aplicaciones web para validar respuestas sin enviar datos a un servidor.
- Fact-checking multilingüe: se usa en flujos en español, alemán, chino o árabe donde los verificadores solo-inglés pierden precisión (Mean no-inglés de 0,714 frente a 0,634 de MiniCheck-RoBERTa-L y 0,591 de HHEM-2.1-open).

## Benchmarks y rendimiento

Evaluación con balanced accuracy a umbral 0,5, ejecutada por el autor con el mismo script para todos los modelos. † indica conjuntos in-distribution (entrenamiento en RAGTruth train, evaluación en test).

LLM-AggreFact (verificación de afirmaciones en inglés, 11 conjuntos):

| Conjunto | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| AggreFact-CNN | 0,607 | 0,618 | 0,664 | 0,622 | 0,629 |
| AggreFact-XSum | 0,644 | 0,622 | 0,709 | 0,688 | 0,706 |
| ClaimVerify | 0,682 | 0,737 | 0,783 | 0,744 | 0,753 |
| ExpertQA | 0,553 | 0,593 | 0,606 | 0,597 | 0,568 |
| FactCheck-GPT | 0,657 | 0,674 | 0,754 | 0,728 | 0,729 |
| LFQA | 0,726 | 0,813 | 0,863 | 0,838 | 0,839 |
| RAGTruth † | 0,796 | 0,815 | 0,788 | 0,773 | 0,734 |
| Reveal | 0,798 | 0,834 | 0,896 | 0,871 | 0,865 |
| TofuEval-MediaS | 0,654 | 0,707 | 0,696 | 0,676 | 0,679 |
| TofuEval-MeetB | 0,677 | 0,736 | 0,765 | 0,724 | 0,721 |
| Wice | 0,719 | 0,732 | 0,717 | 0,664 | 0,751 |
| Media | 0,683 | 0,716 | 0,749 | 0,721 | 0,725 |

HaluEval QA y diálogo traducidos (400 elementos por idioma):

| Idioma | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| Inglés | 0,657 | 0,720 | 0,589 | 0,670 | 0,701 |
| Alemán | 0,719 | 0,724 | 0,691 | 0,672 | 0,670 |
| Español | 0,691 | 0,714 | 0,650 | 0,675 | 0,675 |
| Chino | 0,713 | 0,738 | 0,627 | 0,621 | 0,546 |
| Japonés | 0,729 | 0,751 | 0,626 | 0,669 | 0,546 |
| Árabe | 0,700 | 0,710 | 0,616 | 0,691 | 0,544 |
| Hindi | 0,730 | 0,740 | 0,595 | 0,670 | 0,564 |
| Media de los 6 no ingleses | 0,714 | 0,729 | 0,634 | 0,666 | 0,591 |

Otros benchmarks:

| Benchmark | Este modelo | Base (308M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| HaluEval QA | 0,691 | 0,782 | 0,635 | 0,768 | 0,762 |
| HaluEval diálogo | 0,643 | 0,635 | 0,522 | 0,524 | 0,625 |
| HaluEval resumen | 0,548 | 0,559 | 0,648 | 0,623 | 0,526 |
| RAGTruth test, nivel respuesta † | 0,798 | 0,829 | 0,604 | 0,626 | 0,750 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6M de parámetros; en fp32 ocupa aproximadamente 0,56 GB, y en fp16/bf16 alrededor de 0,28 GB. No se proporcionan medidas de cuantización específicas más allá de la versión ONNX.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; modelos como RTX 4090, A100 o H100 lo ejecutan con margen amplio.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (p. ej. serie RTX 30/40) e incluso en CPU sin problema.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, transformers.js, y text-embeddings-inference según los tags del repositorio. La model card solo muestra ejemplos con la librería transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medio AggreFact | Multilingüe | Licencia |
|---|---|---|---|---|---|
| Hallucination Guard small | 140,6M | 8.000 tokens | 0,683 | 30 idiomas (media no inglés 0,714) | Apache-2.0 |
| Base mmBERT-small | 308M | No disponible en la información | 0,716 | Sí (media no inglés 0,729) | No disponible en la información |
| MiniCheck-RoBERTa-L | No disponible | No disponible | 0,749 | Media no inglés 0,634 | No disponible en la información |
| MiniCheck-DeBERTa-L | No disponible | No disponible | 0,721 | Media no inglés 0,666 | No disponible en la información |
| HHEM-2.1-open | No disponible | Evaluado con contextos limitados a 12.000 caracteres | 0,725 | Media no inglés 0,591 | No disponible en la información |

En inglés, MiniCheck y HHEM superan a este modelo; en idiomas no ingleses, este modelo mantiene su rendimiento y supera a los verificadores solo-inglés. En RAGTruth test a nivel de respuesta (in-distribution) el modelo obtiene 0,798, frente a 0,604 de MiniCheck-RoBERTa-L y 0,750 de HHEM-2.1-open.

## Limitaciones y advertencias

- En verificación de afirmaciones en inglés (LLM-AggreFact), MiniCheck y HHEM-2.1-open obtienen mejores resultados que este modelo; la model card lo reconoce explícitamente y recomienda compararlos si solo se necesita inglés.
- Las traducciones multilingües de HaluEval se generaron con la misma familia de modelos (Qwen3.8-27B) que la usada para datos sintéticos de entrenamiento, lo que puede favorecer al modelo en esas evaluaciones.
- Las filas marcadas con † son in-distribution (entrenamiento sobre RAGTruth train); conviene interpretar esos resultados con cautela.
- La auditoría de solapamiento de noviembre de 2026 se describe como pendiente de completar en el texto disponible; no se exponen conclusiones finales.
- No es un modelo generativo ni un verificador de hechos frente al mundo real: solo comprueba si una afirmación está respaldada por una fuente concreta, no si es verdadera.
- La agregación a nivel de respuesta mediante el mínimo por frase puede ser sensible a una sola frase incorrecta; requiere calibración del umbral en datos propios.
- No se detallan sesgos conocidos en la información disponible.
- Licencia Apache-2.0 sin restricciones de acceso ni de uso comercial; no obstante, el entrenamiento con datos sintéticos de terceros conviene revisarlo en el contexto de cumplimiento propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/hallucination-guard-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Horizon-Labs/hallucination-guard
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset RAGTruth procesado: https://huggingface.co/datasets/wandb/RAGTruth-processed
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
