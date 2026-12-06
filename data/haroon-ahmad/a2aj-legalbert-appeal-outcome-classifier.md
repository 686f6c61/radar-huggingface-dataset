# haroon-ahmad/a2aj-legalbert-appeal-outcome-classifier

## Resumen

El A2AJ Legal-BERT Appeal Outcome Classifier es un modelo de clasificación de texto binaria desarrollado por Haroon Ahmad que predice si una apelación o revisión judicial canadiense fue estimada (allowed) o desestimada (dismissed) a partir de la sección de hechos de la resolución. Se trata de un fine-tune de `nlpaueb/legal-bert-base-uncased`, un BERT base especializado en dominio jurídico, y constituye el componente de predicción de resultados del trabajo *Validity-Aware Temporal Graph Retrieval for Case Law* (Ahmad, 2026).

El modelo aborda un problema clásico de la predicción judicial: estimar el desenlace de un caso a partir de su relato fáctico, evitando deliberadamente las secciones de análisis y las frases que revelan el resultado. Con 109,5 millones de parámetros y un contexto efectivo de 510 tokens por ventana (hasta 6 ventanas agregadas por media), está pensado para investigación y análisis empírico del derecho, no para asesoramiento legal.

Su relevancia radica en que se publica junto con el dataset de entrenamiento, el código de extracción de hechos y las métricas desglosadas por partición, incluida una evaluación fuera de distribución sobre el Tribunal Federal de Apelación de Canadá. Es un artefacto reproducible y auditable, con limitaciones documentadas de forma explícita por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, fine-tune de `nlpaueb/legal-bert-base-uncased`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens por ventana; hasta 6 ventanas de 510 tokens con paso de 446, agregadas por media |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación binaria (allowed vs. dismissed) |
| Umbral de decisión por defecto | 0,5 |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 86 |
| Fecha de creación | 2026-11-08 |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) con una cabeza de clasificación binaria, inicializado desde el checkpoint Legal-BERT de `nlpaueb`. El preprocesado es tan relevante como la arquitectura: el texto de entrada debe generarse con el script `pipeline/facts_extract.py`, que omite encabezados de decisión y resumen, corta en la sección de análisis y elimina frases que enuncian el resultado. Los textos largos se dividen en ventanas de 510 tokens con paso de 446 y se envuelven como `[CLS] … [SEP]`; un texto admite como máximo 6 ventanas y la probabilidad final es la media de las probabilidades de cada ventana. El autor advierte que las ventanas deben construirse manualmente porque el comportamiento del overflow de `tokenizers` cambió a partir de la versión 0.22.

El entrenamiento usó 34.087 decisiones canadienses del corpus A2AJ, excluyendo los casos vinculados a objetivos de test y aquellos que comparten un nombre de parte poco frecuente con ellos para evitar filtraciones. Se aplicaron 2 épocas, tasa de aprendizaje 2e-5, batch de 16 por GPU sobre 2 × T4 y semilla 42. El dataset de entrenamiento tiene SHA-256 `9750a6a913a308490e0ea78652c76a75b3530bd75f53ec4ab768244dbffc74ea`. Las etiquetas se generaron mediante reglas aplicadas al texto dispositivo, no mediante anotación humana; los resultados mixtos o parciales se excluyeron o se forzaron a una de las dos clases. No se documenta RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación binaria de resultados de apelaciones y revisiones judiciales canadienses (allowed frente a dismissed) a partir de los hechos.
- Salida de probabilidad calibrable, lo que permite ajustar el umbral de decisión según el coste relativo de falsos positivos y falsos negativos.
- Procesamiento de documentos largos mediante ventanas solapadas y agregación por media, hasta 6 ventanas por texto.
- Dominio jurídico canadiense: entrenado sobre decisiones de tribunales de apelación y tribunales administrativos del corpus A2AJ.
- Integración con un LLM juez: el autor publica `combiner_lb_snap.json`, que combina este modelo con SubQ Snap en log-odds y alcanza 0,770 de accuracy y 0,824 de AUC sobre los 913 casos de test (requiere acceso a la API de Snap).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido. Es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Triaje de expedientes en bufetes y clínicas jurídicas: dado el relato fáctico de una apelación, obtener una probabilidad de estimación que ayude a priorizar la revisión por abogados, usando el umbral ajustado al apetito de riesgo del despacho.
- Investigación empírica del derecho: analizar grandes volúmenes de jurisprudencia canadiense para estudiar patrones de desenlace por tribunal, materia o tipo de caso, aprovechando que el modelo se entrenó sobre 34.087 decisiones y publica métricas por partición.
- Construcción de líneas base en proyectos de legal judgment prediction: el modelo sirve como referencia reproducible (dataset, semilla y hash documentados) contra la que comparar sistemas generativos o de recuperación aumentada.
- Filtrado previo en pipelines de recuperación de precedentes: como componente del sistema de *Validity-Aware Temporal Graph Retrieval*, la probabilidad de resultado puede emplearse como señal auxiliar para ordenar o descartar candidatos antes de un análisis más costoso.
- Docencia y formación jurídica: generar escenarios de práctica donde el estudiante predice el desenlace y contrasta con la estimación del modelo, siempre con supervisión y sin presentarlo como consejo legal.
- Auditoría de sesgo judicial: comparar las tasas de predicción de "allowed" frente a las tasas reales por tribunal (el modelo predice aproximadamente un 20 % de casos estimados frente a una tasa real del 34 % en test), lo que permite estudiar sesgos sistemáticos en los datos del corpus A2AJ.
- Evaluación de la combinación con LLM juez: reproducir el pipeline de `combiner_lb_snap.json` para medir la ganancia de combinar un encoder especializado con un modelo generativo en log-odds.

## Benchmarks y rendimiento

Resultados publicados por el autor con umbral de decisión 0,5:

| Partición | n | Accuracy | Balanced accuracy | AUC | Baseline mayoritaria |
|---|---|---|---|---|---|
| Validación | 1.794 | 0,761 | 0,668 | 0,789 | 0,690 |
| Calibración | 2.000 | 0,755 | 0,665 | 0,783 | 0,681 |
| Test (limpio, 913 del paper) | 913 | 0,726 | 0,644 | 0,730 | 0,658 |
| Tribunal Federal de Apelación (fuera de distribución) | 1.168 | 0,725 | 0,591 | 0,722 | 0,703 |

El autor reporta además que el modelo infra-predice la clase *allowed*: etiqueta aproximadamente el 20 % de los casos de test como estimados, frente a una tasa real del 34 %. La combinación con el LLM juez SubQ Snap en log-odds alcanza 0,770 de accuracy y 0,824 de AUC sobre los mismos 913 casos. No se han publicado comparaciones con otros clasificadores jurídicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB de pesos, más activaciones y buffers; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, A100, H100, L4 o RTX 4090. El entrenamiento se hizo sobre 2 × T4, lo que da una idea del perfil de cómputo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, TorchServe, ONNX Runtime, Triton Inference Server, o FastAPI con batching dinámico. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un BERT base con ventanas de 510 tokens y hasta 6 ventanas por documento, el coste por documento es de hasta 6 pasadas de encoder, lo que conviene tener en cuenta al dimensionar el batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A2AJ Legal-BERT Appeal Outcome Classifier | 109,5 M | 512 por ventana (hasta 6 ventanas) | Clasificación binaria de resultado de apelación (Canadá) | CC BY-SA 4.0 | Hugging Face, 86 descargas |
| `nlpaueb/legal-bert-base-uncased` (modelo base) | ~110 M | 512 | Representaciones y fine-tune jurídico genérico (EE. UU./Reino Unido) | CC BY-SA 4.0 (según el autor) | Hugging Face, ampliamente usado |
| `nlpaueb/legal-bert-small-uncased` | ~29 M | 512 | Fine-tune jurídico genérico | CC BY-SA 4.0 | Hugging Face |
| LLM juez SubQ Snap (combinado en el paper) | no disponible | no disponible | Predicción de resultado vía LLM | no disponible | Requiere acceso a la API de Snap |

No se dispone de otros clasificadores específicos de resultado de apelación canadiense en la información proporcionada para una comparación directa de rendimiento. La comparación con el modelo base es de linaje, no de tarea: Legal-BERT base no está entrenado para predecir desenlaces.

## Limitaciones y advertencias

- Las etiquetas provienen de reglas aplicadas al texto dispositivo, no de anotación humana; los resultados mixtos o parciales se excluyeron o se forzaron a una de las dos clases, lo que introduce ruido en el objetivo de aprendizaje.
- El modelo infra-predice la clase *allowed* (aproximadamente 20 % de predicciones frente a una tasa real del 34 % en test), por lo que la accuracy bruta oculta un desequilibrio relevante; conviene usar balanced accuracy y AUC, y ajustar el umbral según el caso de uso.
- No ha sido evaluado sobre tribunales de primera instancia ni sobre jurisdicciones distintas de Canadá; la generalización fuera del corpus A2AJ es incierta.
- La mayor parte de la señal predictiva parece provenir del tribunal y del tipo de caso: en el paper, añadir precedentes recuperados no mejoró significativamente la predicción.
- El modelo no ha sido evaluado sobre texto crudo de sentencias, que suele revelar el desenlace; usarlo con texto sin el preprocesado de `facts_extract.py` produce resultados no válidos.
- La construcción de ventanas debe hacerse manualmente por el cambio de comportamiento del overflow de `tokenizers` a partir de la versión 0.22; reproducir el pipeline con versiones distintas puede alterar los resultados.
- Es un artefacto de investigación y no constituye asesoramiento legal; no debe usarse para tomar decisiones jurídicas sin revisión humana cualificada.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas; el texto de entrenamiento proviene del corpus A2AJ, donde cada decisión arrastra la licencia de su tribunal de origen, lo que puede añadir restricciones adicionales según el uso.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de sobreconfianza en las probabilidades; el modelo no explica sus predicciones.
- Solo soporta inglés; cualquier texto en otro idioma queda fuera de su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haroon-ahmad/a2aj-legalbert-appeal-outcome-classifier
- Modelo base: https://huggingface.co/nlpaueb/legal-bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/haroon-ahmad/canadian-precedent-validity
- Corpus A2AJ: https://huggingface.co/datasets/a2aj/canadian-case-law
- Código del proyecto: https://github.com/haroonahmaddata/canadian-precedent-validity
- Paper: *Validity-Aware Temporal Graph Retrieval for Case Law* (Ahmad, 2026, arXiv:XXXX.XXXXX); el identificador arXiv no está disponible en la información proporcionada.
