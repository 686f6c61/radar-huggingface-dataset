# flintglass/PrismVerify-Large-v2

## Resumen

PrismVerify-Large-v2 es un clasificador de texto de 395 millones de parámetros desarrollado por flintglass, especializado en la detección de alucinaciones y la verificación de groundedness en sistemas de generación aumentada por recuperación (RAG). El modelo clasifica una terna formada por pregunta, afirmación y contexto en tres categorías mutuamente excluyentes: FAITHFUL (fiel al contexto), CONTRADICTION (contradice el contexto) y UNSUPPORTED (no respaldado por el contexto). Está construido sobre answerdotai/ModernBERT-large, un encoder transformer de última generación con atención eficiente y contexto nativo de 8.192 tokens.

La versión v2 se endurece contra contraejemplos de edición mínima (cambios numéricos, de unidades, de atribución de entidades y temporales) mediante el corpus flintglass/PrismVerify-Hard-Corpus, lo que mejora su capacidad de detectar afirmaciones que difieren del contexto en un único dato crítico. Es relevante ahora porque ofrece un verificador ligero, desplegable en CPU con cuantización INT8 (67 ms por secuencia de 64 tokens con paridad top-1 del 100 %), pensado para insertarse como paso de validación en pipelines RAG de producción sin depender de un LLM generador.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y ONNX, y está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con atención eficiente y RoPE |
| Parámetros totales | 395.834.371 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (nativo) |
| Tipos de cuantización | ONNX INT8 (552 MB); FP32 (1.584 MB); safetensors en precisión completa |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning continuado de answerdotai/ModernBERT-large, un encoder transformer con atención de ventana deslizante y RoPE que soporta contexto nativo de 8.192 tokens. La cabeza de clasificación es una secuencia de clasificación de tres clases (FAITHFUL, CONTRADICTION, UNSUPPORTED). El entrenamiento parte de flintglass/PrismVerify-Large (v1) y se continúa sobre la unión de flintglass/PrismVerify-Corpus y flintglass/PrismVerify-Hard-Corpus, este último compuesto por pares de edición mínima en subdominios no vistos: cambios numéricos, de unidad o escala, consultas de tabla, atribución de entidades y contraejemplos temporales.

La innovación principal es el endurecimiento contra contraejemplos de edición mínima, que entrena al modelo a discriminar diferencias sutiles entre la afirmación y el contexto. El modelo card reporta mejoras medias en el benchmark OOD PrismVerify-Hard respecto a v1: +11,64 puntos de precisión por pares contrafactuales (42,21 % a 53,85 %), +5,66 puntos de ROC-AUC (0,7835 a 0,8401) y -15,76 puntos de tasa de falsos positivos (42,96 % a 27,20 %). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de groundedness en tres clases: FAITHFUL, CONTRADICTION y UNSUPPORTED.
- Detección de alucinaciones en respuestas generadas por LLM a partir de un contexto recuperado.
- Verificación de afirmaciones numéricas, de unidades y de escala frente al contexto.
- Verificación de atribución de entidades (quién dijo o hizo qué).
- Verificación temporal (fechas y orden de eventos).
- Verificación de consultas de tabla (table-lookup).
- Procesamiento de contexto largo de hasta 8.192 tokens, adecuado para documentos RAG extensos.
- Inferencia en CPU con ONNX INT8 y paridad top-1 del 100 % respecto a FP32.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un generador.
- Capacidad multilingüe limitada al inglés en este modelo (existe un hermano multilingüe separado).

## Casos de uso

- Validación de respuestas RAG en producción: insertar el modelo como paso posterior al LLM generador para etiquetar cada respuesta como fiel, contradictoria o no respaldada antes de mostrarla al usuario, con latencia de 67 ms por secuencia corta en CPU.
- Detección de alucinaciones numéricas en informes financieros: el endurecimiento contra cambios de escala y unidades permite detectar cuando una cifra del resumen no coincide con la del contexto recuperado, como en el ejemplo de margen operativo del model card.
- Verificación de atribución de entidades en resúmenes de noticias o actas: comprobar que la persona u organización citada en la respuesta es la que aparece en el documento fuente.
- Control de calidad en pipelines de atención al cliente: filtrar respuestas automáticas que contradigan la documentación interna recuperada antes de enviarlas.
- Auditoría de groundedness en conjuntos de datos: puntuar lotes de pares pregunta-respuesta-contexto para medir la tasa de alucinación de un sistema RAG existente.
- Verificación temporal en documentación legal o contractual: detectar afirmaciones sobre fechas o plazos que no coinciden con el texto fuente.
- Filtrado previo en sistemas de fact-checking: clasificar afirmaciones candidatas como no respaldadas por la evidencia recuperada para priorizar la revisión humana.
- Despliegue en entornos sin GPU: al caber en CPU con ONNX INT8 (552 MB), es adecuado para servicios edge o contenedores sin acelerador.

## Benchmarks y rendimiento

Resultados reportados en el model card con umbral 0,50. La puntuación binaria de alucinación se define como 1 - P(FAITHFUL).

Benchmark OOD de contraejemplos de edición mínima (PrismVerify-Hard, 1.066 filas / 533 pares):

| Modelo | F1 alucinación | Macro F1 | Precisión por pares | ROC-AUC | Tasa de falsos positivos |
|---|---:|---:|---:|---:|---:|
| PrismVerify-Large-v2 | 75,94 % | 75,31 % | 53,85 % | 0,8401 | 27,20 % |
| PrismVerify-Large (v1) | 73,74 % | 69,73 % | 42,21 % | 0,7835 | 42,96 % |
| Delta (v2 vs v1) | +2,20 pts | +5,58 pts | +11,64 pts | +0,0566 | -15,76 pts |

Suite original de cinco benchmarks sin fuga de datos (8.857 tareas):

| Modelo | RAGTruth F1 (AUC) | HaluEval F1 (AUC) | DocNLI F1 (AUC) | LongRAG-8K F1 (AUC) | FinQA-OOD FPR (F1) |
|---|---:|---:|---:|---:|---:|
| PrismVerify-Large-v2 | 0,7389 (0,8775) | 0,9061 (0,9742) | 0,6629 (0,7689) | 0,8988 (0,9476) | 9,10 % (0,0933) |
| PrismVerify-Large (v1) | 0,7409 (0,8782) | 0,9076 (0,9742) | 0,6793 (0,7553) | 0,8968 (0,9433) | 38,22 % (0,1879) |

Rendimiento en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (1.584 MB) | ONNX INT8 (552 MB) | Paridad |
|---|---:|---:|---|
| 64 tokens | 100,9 ms | 67,0 ms | Diferencia máxima FP32 8e-6 |
| 256 tokens | 271,9 ms | 137,4 ms | Concordancia top-1 INT8 100,0 % |
| 1.024 tokens | 1.231,9 ms | 718,2 ms | Contexto RoPE nativo de 8.192 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa aproximadamente 1,6 GB; en INT8 ONNX, 552 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; no requiere GPU para funcionar.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime (FP32 e INT8), text-embeddings-inference, endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 67 ms por secuencia de 64 tokens en CPU INT8; 137,4 ms a 256 tokens; 718,2 ms a 1.024 tokens. No se reporta throughput por lote en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-Large-v2 | 395 M | 8.192 | Verificador RAG de 3 clases | Apache-2.0 | Hugging Face |
| PrismVerify-Large (v1) | 395 M | 8.192 | Verificador RAG de 3 clases | Apache-2.0 | Hugging Face |
| GPT-OSS-20B-PrismVerify | 20 B (aproximado, no confirmado) | no disponible | Verificación con LLM generador | no disponible | Hugging Face |
| PrismVerify-Multilingual-v2 | no disponible | no disponible | Verificador RAG multilingüe | no disponible | Hugging Face |

El model card recomienda GPT-OSS-20B-PrismVerify para verificación aritmética compleja (F1 de 0,7444 en la suite de cinco benchmarks), dado que un encoder de 395 M no puede realizar divisiones de varios pasos. No se dispone de datos de benchmarks de los modelos comparables más allá de lo citado.

## Limitaciones y advertencias

- Solo soporta inglés; para otros idiomas debe usarse el hermano multilingüe PrismVerify-Multilingual-v2.
- No realiza razonamiento aritmético de varios pasos: en FinQA-OOD la reducción de falsos positivos a 9,10 % baja la exhaustividad con umbral 0,50, y el propio autor recomienda un LLM mayor para verificación aritmética compleja.
- Es un clasificador, no un generador: no produce texto, no soporta tool calling ni razonamiento agéntico.
- Riesgo de alucinación del propio verificador: las métricas de precisión por pares en PrismVerify-Hard son del 53,85 %, apenas por encima del azar, lo que indica dificultad considerable en contraejemplos de edición mínima.
- El umbral de decisión (0,50) afecta directamente al equilibrio entre falsos positivos y exhaustividad; debe calibrarse por caso de uso.
- No se han publicado datos sobre sesgos demográficos o culturales en la información disponible.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la calidad en dominios muy alejados del corpus de entrenamiento (subdominios no vistos) puede degradarse.
- El tamaño del repositorio (2,9 GB) incluye múltiples formatos de pesos; conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Large-v2
- Dataset PrismVerify-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Dataset PrismVerify-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Modelo v1: https://huggingface.co/flintglass/PrismVerify-Large
- Hermano multilingüe v2: https://huggingface.co/flintglass/PrismVerify-Multilingual-v2
- Verificador basado en LLM: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
