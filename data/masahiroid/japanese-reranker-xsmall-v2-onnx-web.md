# masahiroid/japanese-reranker-xsmall-v2-onnx-web

## Resumen

`masahiroid/japanese-reranker-xsmall-v2-onnx-web` es una exportación no oficial a ONNX del reranker japonés `hotchpotch/japanese-reranker-xsmall-v2`, empaquetada específicamente para ejecutarse en el navegador mediante transformers.js y ONNX Runtime Web (WebGPU o WASM). Se trata de un cross-encoder de clasificación de texto que recibe un par consulta-documento y devuelve un logit de relevancia (aplicando sigmoid se obtiene una puntuación entre 0 y 1), lo que lo hace útil como segunda fase de un pipeline de recuperación de información en japonés.

El modelo resuelve el problema de reordenar candidatos recuperados por un retriever de primera fase (por ejemplo, un bi-encoder de embeddings) en aplicaciones de búsqueda y RAG completamente del lado del cliente, sin enviar datos a un servidor. Al estar basado en ModernBERT y ser de tamaño "xsmall", el peso es reducido: 147 MB en fp32, 74 MB en fp16 y 37 MB en int8 dinámico, lo que permite cargarlo en un navegador de escritorio moderno.

Su relevancia actual radica en que democratiza el reranking de calidad para japonés en entornos web y edge, con una validación cuantitativa del impacto de la cuantización sobre el orden de los documentos (nDCG@10 de 0,728 en fp32 frente a 0,730 en int8), un aspecto poco documentado en otras exportaciones. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (cross-encoder para clasificación de pares) |
| Parametros totales | no disponible (el modelo base se denomina "xsmall"; no se especifica el número exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud de secuencia dinámica; el truncamiento lo controla el tokenizador en tiempo de ejecución) |
| Tipos de cuantizacion | fp32, fp16 (recomendado para WebGPU), int8 dinámico (para WASM/CPU) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con atención bidireccional optimizada para eficiencia, empleado aquí como cross-encoder: la consulta y el documento se concatenan y se procesan conjuntamente, y la cabeza de clasificación produce un único logit por par `[batch, 1]`. Las entradas son `input_ids` y `attention_mask` en int64, con batch y longitud de secuencia dinámicos, lo que permite procesar lotes de tamaño variable en el navegador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; esos datos corresponden a `hotchpotch/japanese-reranker-xsmall-v2` y no se detallan en la información disponible. La innovación destacable de esta exportación es la validación rigurosa de la cuantización: fp32 coincide con PyTorch con una diferencia máxima de logit de 2e-6, y fp16 mantiene el orden de documentos con solo un 0,03 % de pares invertidos, mientras que int8 conserva el nDCG@10 agregado pero reordena aproximadamente el 4,6 % de los pares y desplaza las puntuaciones hasta 2,85 logits.

## Capacidades

- Clasificación de relevancia consulta-documento mediante cross-encoding, con salida de un logit convertible a probabilidad vía sigmoid.
- Reranking de resultados de búsqueda en japonés como segunda fase de un pipeline de recuperación.
- Ejecución en navegador con WebGPU (fp16) o WASM/CPU (int8), sin backend de servidor.
- Soporte de batch dinámico y longitud de secuencia variable para adaptarse a cargas de trabajo web.
- Integración nativa con transformers.js mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Capacidad multilingüe limitada al japonés; no se documentan otras lenguas.
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Búsqueda semántica en aplicaciones web japonesas: el retriever de primera fase devuelve candidatos y este cross-encoder los reordena en el cliente con WebGPU, evitando enviar consultas a un servidor y reduciendo la latencia percibida.
- RAG del lado del cliente para asistentes en japonés: tras recuperar fragmentos con un bi-encoder, el modelo puntúa cada par pregunta-fragmento para seleccionar el contexto más relevante antes de pasarlo a un LLM.
- Filtrado de resultados en buscadores de documentación técnica: dado que el modelo es ligero (37-74 MB), puede cargarse bajo demanda y aplicarse a los resultados de una caja de búsqueda sin infraestructura adicional.
- Sistemas de preguntas frecuentes (FAQ) en portales japoneses: se compara la consulta del usuario con las respuestas candidatas y se ordenan por relevancia, aprovechando que int8 es suficiente cuando solo importa el ranking.
- Detección de prompt injection en demos de seguridad: el modelo se emplea para puntuar la similitud entre una instrucción maliciosa y documentos legítimos, como se muestra en la demo Ruri Atlas.
- Herramientas de anotación o curación de datasets en japonés: reordenar pares de frases para priorizar la revisión humana de los candidatos más relevantes.
- Aplicaciones de escritorio o extensiones de navegador que necesitan reranking offline sin dependencias de red, usando el artefacto int8 sobre WASM.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación de la exportación frente a fp32, medida sobre 100 consultas aleatorias del split de test de JQaRA, con 100 candidatos cada una (10.000 pares consulta-documento y 495.000 pares de documentos intra-consulta), con ONNX Runtime 1.20 en CPU.

| Metrica | fp16 | int8 |
|---|---|---|
| Diferencia maxima de logit (todos los pares) | 0,023 | 2,85 |
| Diferencia maxima de logit por consulta, mediana / percentil 95 | 0,011 / 0,019 | 1,38 / 2,03 |
| Diferencia maxima de puntuacion sigmoid | 0,005 | 0,60 |
| Pares de documentos cuyo orden se invierte | 0,03 % | 4,6 % |
| Consultas con el mismo top-1 | 100 % | 95 % |
| Solapamiento top-10 (sobre 10) | 9,99 | 9,27 |
| nDCG@10 (referencia fp32: 0,728) | 0,728 | 0,730 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada: 147 MB en fp32, 74 MB en fp16 y 37 MB en int8 para los pesos; el consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para fp16; el modelo es lo bastante pequeño para ejecutarse en GPUs de portátil y móviles de gama alta con WebGPU.
- Cabe en GPU de consumo sin problema: incluso una GPU integrada moderna puede cargar la variante int8 en WASM/CPU.
- Opciones de despliegue: transformers.js con `device: "webgpu"` y `dtype: "fp16"` (recomendado), o `device: "wasm"` con la variante int8; también puede ejecutarse con ONNX Runtime en servidor si se necesita.
- Latencia y throughput: no disponibles de forma numérica; la model card solo reporta que la evaluación se hizo en CPU con ONNX Runtime 1.20, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| masahiroid/japanese-reranker-xsmall-v2-onnx-web | no disponible (xsmall) | no disponible | MIT | ONNX (fp32/fp16/int8) | Cross-encoder japonés para navegador |
| hotchpotch/japanese-reranker-xsmall-v2 | no disponible (xsmall) | no disponible | MIT | safetensors (PyTorch) | Modelo base original, sin exportación web |
| Rerankers japoneses de mayor tamano (p. ej. basados en BERT/RoBERTa) | no disponible | no disponible | variable | safetensors, ONNX | Mayor precisión potencial a costa de más peso y sin soporte web nativo |

La ventaja diferencial de esta exportación frente al modelo base es la ejecución en navegador y la validación de cuantización; frente a rerankers más grandes, sacrifica capacidad potencial a cambio de un tamaño de 37-147 MB y despliegue sin servidor.

## Limitaciones y advertencias

- Solo soporta japonés; su uso en otras lenguas no está validado y probablemente degrade la calidad del ranking.
- Es un modelo de clasificación, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización int8 conserva el nDCG@10 agregado pero reordena aproximadamente el 4,6 % de los pares y desplaza las puntuaciones hasta 2,85 logits; no deben usarse sus puntuaciones con umbrales fijos.
- Para orden exacto o puntuaciones fiables debe usarse fp16 o fp32.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la relevancia según el dominio.
- No se documentan sesgos específicos; al ser un modelo entrenado en japonés, puede reflejar sesgos presentes en sus datos de entrenamiento, no disponibles.
- La licencia MIT permite uso comercial, pero al ser una exportación no oficial el autor original no la respalda explícitamente; conviene revisar `SECURITY.md` y el linaje ML-BOM antes de producción.
- El rendimiento en WebGPU depende del navegador y del dispositivo; no se garantiza en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/japanese-reranker-xsmall-v2-onnx-web
- Modelo base: https://huggingface.co/hotchpotch/japanese-reranker-xsmall-v2
- Dataset de evaluación JQaRA: https://huggingface.co/datasets/hotchpotch/JQaRA
- Demo Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- transformers.js: https://github.com/huggingface/transformers.js
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite
