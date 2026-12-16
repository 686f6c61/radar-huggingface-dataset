# mg37121/mDeBERTa-v3-wanli

## Resumen

mDeBERTa-v3-wanli es un modelo de clasificación de texto publicado por el usuario mg37121 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base sberbank-ai/ruRoberta-large, un transformer encoder de tipo RoBERTa en ruso, especializado en la tarea de inferencia del lenguaje natural (NLI) sobre el conjunto de datos WANLI, según se deduce del nombre del repositorio.

El modelo cuenta con 355.362.819 parámetros y se distribuye en formato safetensors bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Su relevancia radica en ofrecer un clasificador NLI en ruso con métricas de evaluación publicadas (accuracy de 0,8333 y F1 macro de 0,8295), aunque la documentación del autor es mínima y no detalla el conjunto de datos de entrenamiento ni los idiomas soportados.

Al ser un modelo encoder de tamaño medio (aproximadamente 355 millones de parámetros), resulta adecuado para tareas de clasificación de pares de frases en entornos con recursos computacionales moderados, aunque su adopción es muy limitada (42 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), fine-tune de sberbank-ai/ruRoberta-large |
| Parametros totales | 355.362.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es en ruso; el autor no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de sberbank-ai/ruRoberta-large, un transformer encoder de tipo RoBERTa entrenado originalmente en ruso. La arquitectura sigue el paradigma estándar de encoder bidireccional para clasificación de texto, con una cabeza de clasificación añadida para la tarea de NLI (inferencia del lenguaje natural), que determina la relación lógica entre dos frases (implicación, contradicción o neutralidad).

El entrenamiento se realizó con el framework Transformers (versión 5.24.1) y PyTorch 2.14.1, usando el optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, una tasa de aprendizaje de 1e-05, un scheduler lineal con 0,1 pasos de warmup, batch size de entrenamiento de 16 y de evaluación de 32, semilla 42, y 3 épocas con precisión mixta nativa (Native AMP). El conjunto de datos de entrenamiento no está especificado en la model card ("unknown dataset"), aunque el nombre del modelo sugiere que se trata de WANLI. No se menciona el uso de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación de pares de frases para inferencia del lenguaje natural (NLI): implicación, contradicción y neutralidad.
- Generación de embeddings de texto a nivel de secuencia para tareas de clasificación.
- Compatible con la librería Transformers y con text-embeddings-inference.
- Soporte de endpoints compatibles (endpoints_compatible) para despliegue como servicio.
- Capacidades multilingües: no disponibles (el modelo base es en ruso; el autor no declara idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo encoder de clasificación, no un modelo generativo).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Clasificación NLI en ruso: el modelo puede determinar si una hipótesis se sigue de una premisa, es contradictoria o es neutral, lo que resulta útil para sistemas de verificación de afirmaciones y detección de contradicciones en corpus rusos.
- Detección de contradicciones en bases de conocimiento: integrado en pipelines de control de calidad para detectar afirmaciones inconsistentes entre documentos o entradas de una KB.
- Filtrado de pares de preguntas y respuestas: en sistemas de FAQ o atención al cliente, el modelo puede evaluar si una respuesta candidata implica la pregunta del usuario.
- Anotación asistida de datos: como clasificador previo para etiquetar pares de frases en proyectos de anotación, reduciendo el esfuerzo manual en tareas de NLI.
- Evaluación de resúmenes: comparar si un resumen implica o contradice el texto original, como métrica auxiliar en pipelines de evaluación de resúmenes en ruso.
- Búsqueda semántica y re-ranking: usar las representaciones del encoder para reordenar resultados de búsqueda según la relación lógica entre consulta y documento.
- Clasificación de textos en producción: al ser un encoder de 355M parámetros con licencia MIT, puede desplegarse en servicios de clasificación con requisitos de latencia moderados y sin restricciones comerciales.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (model-index vacío, sin comparativas con otros modelos):

| Metrica | Valor |
|---|---|
| Loss | 0,4380 |
| Accuracy | 0,8333 |
| F1 Macro | 0,8295 |

Evolución durante el entrenamiento (selección de los hitos más relevantes):

| Epoca | Step | Validation Loss | Accuracy | F1 Macro |
|---|---|---|---|---|
| 0,02 | 100 | 1,0924 | 0,3605 | 0,2035 |
| 0,10 | 500 | 0,9917 | 0,4857 | 0,4277 |
| 0,20 | 1000 | 0,4763 | 0,8129 | 0,8059 |
| 0,30 | 1500 | 0,3918 | 0,8508 | 0,8435 |
| 0,36 | 1800 | 0,4380 | 0,8333 | 0,8295 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp16 (355M parámetros × 2 bytes), alrededor de 0,7 GB en int8 y 0,35 GB en int4, sin contar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna (incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: Transformers, text-embeddings-inference, endpoints compatibles; también es posible exportarlo a ONNX o cuantizarlo con herramientas externas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mDeBERTa-v3-wanli | 355M | no disponible | Accuracy 0,8333; F1 macro 0,8295 (eval. propio) | MIT | Hugging Face (42 descargas) |
| sberbank-ai/ruRoberta-large (base) | ~355M | no disponible | no disponible | no disponible | Hugging Face |
| mDeBERTa-v3-base (Microsoft) | ~278M | 512 tokens (típico en DeBERTa-v3) | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a estos modelos porque no se dispone de datos de benchmarks de alternativas en la información proporcionada. El modelo base ruRoberta-large es el punto de partida del fine-tune; mDeBERTa-v3-base es un encoder multilingüe de tamaño similar, aunque no se han encontrado métricas comparables en la información disponible.

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica el conjunto de datos de entrenamiento, los idiomas soportados ni la longitud de contexto, lo que dificulta evaluar su robustez fuera del dominio de evaluación.
- Sesgos conocidos: no disponibles; al derivar de un modelo base en ruso, es probable que herede sesgos del corpus de entrenamiento original, pero no se documentan.
- Riesgo de alucinación: al ser un modelo de clasificación (no generativo), el riesgo de alucinación se manifiesta como clasificaciones erróneas en pares de frases ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: no se declara la longitud máxima de contexto; el modelo base es en ruso, por lo que su rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Caveats para producción: las métricas declaradas (accuracy 0,8333) provienen de un conjunto de evaluación no descrito; se recomienda validar el modelo en el dominio objetivo antes de desplegarlo. El número de descargas (42) y likes (0) indica una adopción muy baja, por lo que no hay evidencia comunitaria de robustez.
- El nombre del repositorio sugiere una tarea NLI sobre WANLI, pero el autor no lo confirma explícitamente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mg37121/mDeBERTa-v3-wanli
- Modelo base: https://huggingface.co/sberbank-ai/ruRoberta-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
