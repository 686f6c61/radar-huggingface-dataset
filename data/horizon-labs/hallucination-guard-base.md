# Horizon-Labs/hallucination-guard-base

## Resumen

Hallucination Guard (base, 308M) es un clasificador de texto multilingüe desarrollado por Horizon-Labs que evalúa la fidelidad de una respuesta o afirmación generada por IA respecto a una fuente de referencia (documentos recuperados, transcripciones, resultados de herramientas). El modelo predice si la afirmación está respaldada por la fuente, con dos etiquetas: `UNSUPPORTED` (0) y `SUPPORTED` (1).

Está construido sobre el modelo base jhu-clsp/mmBERT-base, un transformer encoder moderno del linaje ModernBERT, con 307 millones de parámetros y una ventana de contexto de 8.000 tokens (entrenado a 2k). Se distribuye bajo licencia Apache-2.0 sin restricciones de acceso, e incluye pesos en safetensors y ONNX, lo que facilita su despliegue tanto en servidores como en el navegador mediante transformers.js.

Su relevancia actual radica en que proporciona una capa de guardrails ligera y multilingüe (30 idiomas) para sistemas RAG, resúmenes y salidas de agentes, donde la verificación de hechos es crítica. El propio autor reconoce que en fact-checking a nivel de afirmación en inglés (LLM-AggreFact) modelos como MiniCheck y HHEM son superiores, pero el modelo mantiene su rendimiento en múltiples idiomas donde los detectores solo en inglés caen notablemente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parámetros totales | 307.531.778 (~308M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (entrenado a 2k; se recomienda truncar a 2048 en inferencia) |
| Tipos de cuantización | ONNX incluido; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Multilingüe: 30 idiomas, incluyendo en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder tipo ModernBERT adaptado a multilingüismo. Se trata de un modelo de clasificación de pares de texto (NLI-style): recibe una fuente y una afirmación, y produce una probabilidad de que la afirmación esté respaldada por la fuente.

El entrenamiento combina datos con licencia permisiva y datos sintéticos generados con Qwen. Los conjuntos de datos citados son wandb/RAGTruth-processed (cuyo split de entrenamiento se usó, y el split de test para evaluación) y alisawuffles/WANLI. La versión v1.1 añade aproximadamente 147.000 pares de afirmaciones multi-frase (afirmaciones cuyos hechos están repartidos en varias frases de la fuente, y los mismos pares con una frase necesaria eliminada), lo que mejora el fact-checking a nivel de afirmación en inglés (LLM-AggreFact). El autor señala que el AUC en HaluEval traducido es aproximadamente 0,02 inferior con los datos de v1.1, por lo que parte de esa diferencia es real. La versión anterior está disponible fijando `revision="v1.0"`.

## Capacidades

- Detección de alucinaciones y verificación de fidelidad (groundedness) entre una fuente y una afirmación o respuesta.
- Clasificación binaria con etiquetas `UNSUPPORTED` (0) y `SUPPORTED` (1), donde la puntuación de `SUPPORTED` es la probabilidad de respaldo.
- Evaluación a nivel de frase: dividiendo la respuesta en oraciones y puntuando cada una contra la fuente; la puntuación a nivel de respuesta se obtiene con el mínimo sobre las oraciones.
- Soporte multilingüe en 30 idiomas, con rendimiento estable en HaluEval traducido a seis idiomas (alemán, español, chino, japonés, árabe e hindi).
- Manejo de fuentes largas mediante ventana de 8k tokens o troceado (chunking) de la fuente.
- Integración con transformers, transformers.js (navegador), ONNX y text-embeddings-inference; compatible con endpoints.
- No es un modelo generativo: no produce texto, solo clasifica pares (fuente, afirmación).

## Casos de uso

- Verificación de respuestas RAG: dado un conjunto de documentos recuperados y la respuesta generada por un LLM, el modelo puntúa cada oración de la respuesta contra la fuente y marca las no respaldadas. Es adecuado porque está entrenado específicamente en RAGTruth y evalúa pares fuente-afirmación en 8k tokens de contexto.
- Guardrails en pipelines de agentes: el modelo actúa como filtro de salida antes de que un agente ejecute acciones o devuelva respuestas al usuario, detectando afirmaciones añadidas o contradictorias respecto a los resultados de herramientas. Su tamaño de 308M permite latencia baja en producción.
- Evaluación automática de resúmenes: comparando el resumen con el documento original, se identifican frases que introducen hechos no presentes en la fuente. El enfoque por oraciones con mínimo a nivel de respuesta da una métrica interpretable.
- Fact-checking multilingüe: en productos con usuarios en varios idiomas, el modelo mantiene rendimiento en seis idiomas no ingleses (media 0,729 en HaluEval traducido) donde los detectores solo en inglés caen a 0,591 (HHEM-2.1-open).
- Moderación de contenido generado en atención al cliente: verificar que las respuestas automáticas no contradicen la documentación interna o las transcripciones de soporte, usando la fuente como texto de referencia.
- Detección de afirmaciones no respaldadas en transcripciones de reuniones: las notas o resúmenes generados se comparan contra la transcripción; el modelo puede trocear transcripciones largas y evaluar cada afirmación de forma independiente.
- Despliegue en navegador: mediante transformers.js y los pesos ONNX incluidos, la verificación puede ejecutarse en el cliente sin enviar datos a servidores, útil para aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

Los resultados se presentan como balanced accuracy con umbral 0,5, ejecutados por el autor con el mismo script de evaluación. La marca † indica conjuntos in-distribution (RAGTruth, donde se entrenó con el split de train y se evalúa con el de test).

LLM-AggreFact (verificación de afirmaciones en inglés, 11 conjuntos, hasta 1.000 ejemplos cada uno):

| Conjunto | Hallucination Guard (base) | small (141M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| AggreFact-CNN | 0.618 | 0.607 | **0.664** | 0.622 | 0.629 |
| AggreFact-XSum | 0.622 | 0.644 | **0.709** | 0.688 | 0.706 |
| ClaimVerify | 0.737 | 0.682 | **0.783** | 0.744 | 0.753 |
| ExpertQA | 0.593 | 0.553 | **0.606** | 0.597 | 0.568 |
| FactCheck-GPT | 0.674 | 0.657 | **0.754** | 0.728 | 0.729 |
| LFQA | 0.813 | 0.726 | **0.863** | 0.838 | 0.839 |
| RAGTruth † | **0.815** | 0.796 | 0.788 | 0.773 | 0.734 |
| Reveal | 0.834 | 0.798 | **0.896** | 0.871 | 0.865 |
| TofuEval-MediaS | **0.707** | 0.654 | 0.696 | 0.676 | 0.679 |
| TofuEval-MeetB | 0.736 | 0.677 | **0.765** | 0.724 | 0.721 |
| Wice | 0.732 | 0.719 | 0.717 | 0.664 | **0.751** |
| **Media** | 0.716 | 0.683 | **0.749** | 0.721 | 0.725 |

HaluEval QA y diálogo traducidos (400 ítems por idioma):

| Idioma | Hallucination Guard (base) | small (141M) | MiniCheck-RoBERTa-L | MiniCheck-DeBERTa-L | HHEM-2.1-open |
|---|---|---|---|---|---|
| Inglés | **0.720** | 0.657 | 0.589 | 0.670 | 0.701 |
| Alemán | **0.724** | 0.719 | 0.691 | 0.672 | 0.670 |
| Español | **0.714** | 0.691 | 0.650 | 0.675 | 0.675 |
| Chino | **0.738** | 0.713 | 0.627 | 0.621 | 0.546 |
| Japonés | **0.751** | 0.729 | 0.626 | 0.669 | 0.546 |
| Árabe | **0.710** | 0.700 | 0.616 | 0.691 | 0.544 |
| Hindi | **0.740** | 0.730 | 0.595 | 0.670 | 0.564 |
| **Media de los 6 idiomas no ingleses** | **0.729** | 0.714 | 0.634 | 0.666 | 0.591 |

El autor advierte que las traducciones de HaluEval se generaron con Qwen3.8-27B, de la misma familia que el modelo usado para datos sintéticos de entrenamiento, lo que puede favorecer ligeramente a su modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB (308M parámetros × 4 bytes). En fp16/bf16: alrededor de 0,6 GB.
- Con cuantización ONNX: el consumo puede reducirse a varios cientos de MB, aunque el modelo incluye ONNX sin especificar variantes cuantizadas concretas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluyendo consumer GPUs como RTX 3060, RTX 4070 o RTX 4090. También cabe en CPU para cargas moderadas.
- En consumer GPU: sí, con holgura en cualquier tarjeta moderna de 4 GB o más.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js (navegador), text-embeddings-inference, y compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño del repositorio en el Hub: 6,3 GB (incluye múltiples artefactos: safetensors, ONNX, etc.).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media LLM-AggreFact (bacc) | Media 6 idiomas HaluEval (bacc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hallucination Guard (base) | 308M | 8k tokens | 0.716 | 0.729 | Apache-2.0 | Abierto, sin gate |
| Hallucination Guard (small) | 141M | no disponible | 0.683 | 0.714 | Apache-2.0 (misma familia) | Abierto, sin gate |
| MiniCheck-RoBERTa-L | no disponible | no disponible | 0.749 | 0.634 | no disponible | no disponible |
| MiniCheck-DeBERTa-L | no disponible | no disponible | 0.721 | 0.666 | no disponible | no disponible |
| HHEM-2.1-open | no disponible | no disponible | 0.725 | 0.591 | no disponible | no disponible |

En inglés, MiniCheck-RoBERTa-L supera al modelo en media (0.749 frente a 0.716), mientras que en los seis idiomas no ingleses el modelo de Horizon-Labs mantiene 0.729 frente a 0.634 de MiniCheck-RoBERTa-L y 0.591 de HHEM-2.1-open. Para contextos largos, el autor indica que usó troceado con máximo sobre fragmentos para MiniCheck, y que HHEM se limitó a 12.000 caracteres por falta de memoria en los documentos más largos.

## Limitaciones y advertencias

- En fact-checking a nivel de afirmación en inglés (LLM-AggreFact), MiniCheck y HHEM obtienen mejores resultados; el autor recomienda compararlos en datos propios si solo se necesita inglés.
- Las traducciones de HaluEval se generaron con Qwen3.8-27B, familia usada también para datos sintéticos de entrenamiento, lo que puede introducir un sesgo favorable al modelo.
- La versión v1.1 rinde peor que v1.0 en HaluEval traducido (AUC aproximadamente 0,02 inferior); parte de esa diferencia es real y parte es ruido de entrenamiento (el autor muestra variación entre semillas). Se puede fijar `revision="v1.0"` si se prioriza multilingüismo sobre fact-checking en inglés.
- Riesgo de falsos positivos/negativos al evaluar afirmaciones compuestas; se recomienda dividir la respuesta en oraciones y usar el mínimo como puntuación a nivel de respuesta.
- El modelo no genera texto ni razona: solo clasifica pares (fuente, afirmación); no detecta alucinaciones en afirmaciones sin una fuente de referencia.
- Ventana de contexto de 8k tokens (entrenado a 2k); fuentes más largas requieren troceado.
- Sesgos específicos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones significativas; se deben cumplir las condiciones estándar de atribución y avisos de la licencia.
- Tamaño del repositorio (6,3 GB) considerable para un modelo de 308M, debido a los múltiples formatos incluidos; conviene descargar solo los artefactos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/hallucination-guard-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Horizon-Labs/hallucination-guard
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Código fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
