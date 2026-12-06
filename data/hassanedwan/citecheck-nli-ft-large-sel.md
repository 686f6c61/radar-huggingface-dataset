# hassanedwan/citecheck-nli-ft-large-sel

## Resumen

CiteCheck verifier es un modelo de clasificación de texto en inglés especializado en verificación de afirmaciones científicas. Se trata de un fine-tuning de DeBERTa-v3-large sobre el conjunto de datos SciFact, entrenado para determinar si una oración de evidencia extraída del resumen de un artículo científico respalda (SUPPORT), contradice (CONTRADICT) o es neutra (NEUTRAL) respecto a una afirmación dada. Lo desarrolla el usuario hassanedwan en el contexto de un proyecto de curso de la Universidad de Maryland (UMD).

El modelo forma parte de un pipeline mayor denominado CiteCheck, que combina un selector de oraciones aprendido (`hassanedwan/citecheck-sentence-selector`) con este verificador NLI. El verificador no procesa el abstract completo de forma autónoma: espera recibir las oraciones ya seleccionadas por dicho selector, por lo que su uso correcto requiere replicar esa etapa previa en inferencia.

Con 435 millones de parámetros y una arquitectura encoder-only (DeBERTa-v3-large), el modelo está pensado para clasificación de pares premisa-hipótesis en dominios biomédicos. Su relevancia radica en que aborda una tarea concreta y medible (verificación de citas científicas) con métricas reportadas end-to-end y control explícito de falsos positivos de tipo SUPPORT, un aspecto crítico en aplicaciones de verificación factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (transformer encoder-only, atención desacoplada) |
| Parametros totales | 435.064.835 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DeBERTa-v3 soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SciFact, corpus en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli`, un checkpoint de DeBERTa-v3-large ya ajustado para inferencia de lenguaje natural (NLI) sobre MNLI, FEVER, ANLI y ling-wanli. Sobre esa base, el autor ha realizado un ajuste adicional con el conjunto SciFact (licencia CC BY 4.0), descartando 200 afirmaciones para el ajuste de umbrales (documentado en `train_log.json`). El entrenamiento se realiza sobre las oraciones seleccionadas por el selector `hassanedwan/citecheck-sentence-selector`, no sobre el abstract completo.

La tarea es clasificación de tres clases (SUPPORT / CONTRADICT / NEUTRAL) sobre pares de afirmación y oración de evidencia. El autor reporta cinco semillas de entrenamiento con una macro-F1 media de 0,780 ± 0,010; el checkpoint publicado es un reentrenamiento de la semilla 1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de SciFact, ni si se aplicaron técnicas de RLHF o DPO (no procede en un encoder de clasificación).

## Capacidades

- Clasificación de relaciones NLI en tres clases: SUPPORT, CONTRADICT y NEUTRAL.
- Verificación de afirmaciones científicas contra oraciones de evidencia de resúmenes biomédicos.
- Integración en pipelines de verificación de citas junto al selector de oraciones del mismo autor.
- Control de umbral de decisión (tau 0,85 reportado) para modular la tasa de falsos SUPPORT.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el entrenamiento es sobre corpus en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Verificación de citas en revisión sistemática: dado un claim extraído de un manuscrito y las oraciones candidatas de un abstract, el modelo clasifica si la evidencia respalda, contradice o es neutra, permitiendo priorizar la revisión manual.
- Control de calidad de referencias en editoriales científicas: integrado en un pipeline que selecciona oraciones y luego aplica este verificador, se pueden marcar citas potencialmente mal atribuidas antes de publicación.
- Asistencia a revisores pares: el modelo señala afirmaciones cuya evidencia citada no las respalda, reduciendo el tiempo de comprobación manual de referencias.
- Construcción de bases de conocimiento factual: clasificar pares claim-evidencia para poblar grafos de conocimiento con relaciones de soporte o contradicción verificadas.
- Filtrado de falsos SUPPORT en sistemas de QA biomédico: con el umbral tau 0,85 el autor reporta una tasa de falsos SUPPORT de 0,045, útil para descartar respuestas mal fundamentadas.
- Detección de contradicciones en literatura: identificar abstracts que contradicen afirmaciones establecidas, como apoyo a tareas de vigilancia científica.
- Evaluación de resúmenes generados: comprobar si las afirmaciones de un resumen automático están respaldadas por las oraciones del abstract original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 end-to-end en SciFact dev (300 claims, tau 0,85) | 0,771 (IC 95 %: 0,720-0,821) |
| Tasa de falsos SUPPORT (tau 0,85) | 0,045 |
| Macro-F1 de paper citado | 0,818 |
| Macro-F1 media en 5 semillas de entrenamiento | 0,780 ± 0,010 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks generales; las métricas reportadas son específicas de la tarea SciFact.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos, más overhead de activaciones; en la práctica cabe en GPUs consumer de 4 GB o más.
- En fp16: alrededor de 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para despliegues de alto throughput; también es viable en CPU para volúmenes moderados.
- Cabe en GPUs consumer de gama baja y en entornos sin GPU.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), ONNX Runtime, TorchScript; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos generativos y no aplican directamente a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CiteCheck verifier (este modelo) | 435 M | no disponible | NLI científico (SciFact) | MIT | Hugging Face |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | ~435 M | no disponible | NLI general (MNLI, FEVER, ANLI) | MIT | Hugging Face |
| DeBERTa-v3-base NLI (variantes) | ~184 M | no disponible | NLI general | MIT | Hugging Face |
| Modelos NLI sobre SciFact (p. ej. fine-tunes de SciBERT) | ~110 M | no disponible | NLI científico | variable | Hugging Face |

La comparación se limita a alternativas de la misma familia y tarea; no se dispone de datos de rendimiento de esos modelos en la información proporcionada para contrastar con las métricas reportadas por CiteCheck.

## Limitaciones y advertencias

- Validado únicamente sobre resúmenes biomédicos; el autor advierte explícitamente que no está validado en otros campos científicos.
- Requiere usar el mismo selector de oraciones (`hassanedwan/citecheck-sentence-selector`) en inferencia; usar otro selector o el abstract completo puede degradar el rendimiento.
- El umbral tau 0,85 está ajustado sobre un conjunto retenido; cambiarlo altera la tasa de falsos SUPPORT y la macro-F1.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas (falsos SUPPORT o CONTRADICT) en evidencia ambigua o incompleta.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Idiomas soportados no documentados; el entrenamiento es sobre corpus en inglés, por lo que el uso en otros idiomas no está validado.
- Licencia MIT permite uso comercial, pero el modelo base y el dataset SciFact tienen sus propias condiciones (SciFact es CC BY 4.0); conviene revisar la cadena de licencias.
- Proyecto de curso (UMD) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- No se han publicado resultados en benchmarks generales; las métricas son específicas de la tarea y del pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hassanedwan/citecheck-nli-ft-large-sel
- Selector de oraciones asociado: https://huggingface.co/hassanedwan/citecheck-sentence-selector
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli
- Dataset SciFact: https://huggingface.co/datasets/allenai/scifact
