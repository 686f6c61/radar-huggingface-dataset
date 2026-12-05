# i5-8300h/proximality-hybrid

## Resumen

`proximality-hybrid` es un clasificador binario de similitud de código desarrollado por el usuario i5-8300h. Su tarea consiste en determinar si un fragmento de código candidato es "proximal" (equivalente o suficientemente próximo) respecto a un código de referencia. Se trata de un modelo de 149 millones de parámetros construido sobre un backbone tipo Ettin, con una arquitectura híbrida que separa la extracción de representaciones (backbone GGUF ejecutado en llama.cpp) de la cabeza clasificadora (implementada en NumPy/SciPy con proyección Dense/GELU/LayerNorm y activación sigmoide).

El modelo no es un clasificador GGUF autónomo: el backbone GGUF por sí solo no produce la predicción final. Es necesario combinar el backbone, la cabeza clasificadora empaquetada (`classifier.npz`) y un fichero de configuración (`hybrid_config.json`) que define el umbral de decisión específico por cuantización. Esta separación es relevante para cualquiera que quiera desplegarlo, ya que las herramientas genéricas de chat o embeddings de llama.cpp no generan la clasificación de la tarea.

El modelo está pensado para evaluación automatizada de código en contextos educativos o de benchmarking, donde se compara una solución candidata con una solución de referencia. Su licencia no está especificada, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone transformer (Ettin) para representaciones CLS + cabeza clasificadora Dense/GELU/LayerNorm con sigmoide |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se trunca la pareja de entrada hasta el presupuesto de tokens definido en `hybrid_config.json`) |
| Tipos de cuantizacion | F16 (recomendada), Q8, Q4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF (backbone) + `classifier.npz` (cabeza) + `hybrid_config.json` |

## Arquitectura y entrenamiento

La arquitectura es híbrida en dos etapas. El backbone (Ettin) se ejecuta mediante llama.cpp y devuelve una representación CLS sin normalización. Sobre esa representación se aplica, fuera de llama.cpp, una proyección Dense/GELU/LayerNorm seguida de la cabeza clasificadora entrenada, que produce una sigmoide. La decisión final es `probability >= threshold`, con un umbral distinto por variante de cuantización (F16: 0.9985040740589484; Q8: 0.9984226754271631; Q4: 0.9980331635242136). El preprocesado tokeniza la pareja de forma conjunta con `[SEP]`, añade tokens especiales y trunca el lado más largo hasta que la pareja cabe en el presupuesto de tokens.

Los umbrales de despliegue se ajustaron sobre el conjunto de datos completo tras validación cruzada agrupada y estratificada (cinco folds, grupos formados por identificadores de asignación y texto fuente idéntico). La selección de la variante recomendada (F16) maximizó el F1 de clase positiva agrupado en validación out-of-fold entre las doce variantes evaluadas, con desempate por menor VRAM de proceso y luego por latencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. Los pesos no se reentrenan durante la evaluación.

## Capacidades

- Clasificación binaria de proximidad entre un código de referencia y un código candidato (clase 1 = proximal, clase 0 = not_proximal).
- Devuelve una probabilidad (score sigmoide de clase uno) además de la etiqueta; el autor advierte que no está establecido que sean probabilidades calibradas.
- Entrada en JSON con dos cadenas no vacías: `reference_code` y `candidate_code`.
- Salida en JSON: `{"label": <0 o 1>, "probability": <float>}`.
- Ejecución mediante llama.cpp con backend GPU configurable, más post-procesado en Python (NumPy/SciPy).
- Tres variantes de cuantización empaquetadas (F16, Q8, Q4) con umbrales independientes.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador de tarea única.

## Casos de uso

- Evaluación automática de ejercicios de programación: comparar la solución de un estudiante con una solución de referencia para detectar equivalencia funcional más allá de la coincidencia literal de texto, usando el par `reference_code`/`candidate_code` y el umbral F16 recomendado.
- Detección de plagio o reutilización de código: clasificar pares de fragmentos como proximales para señalar posibles copias entre repositorios o entregas, aprovechando la tokenización conjunta con `[SEP]`.
- Filtrado en pipelines de datos de entrenamiento: descartar pares de código casi duplicados antes de construir datasets, usando la variante Q4 para minimizar VRAM en procesamiento por lotes.
- Verificación de parches y refactorizaciones: comprobar si un parche candidato preserva la semántica del código de referencia, integrándolo como paso de validación en CI/CD.
- Clasificación de respuestas de modelos generadores de código: extraer el código de la respuesta en prosa y pasarlo como `candidate_code` para determinar si es proximal a la referencia esperada.
- Deduplicación de bases de código en herramientas de análisis estático: comparar fragmentos entre módulos para identificar implementaciones redundantes antes de consolidar.
- Investigación en evaluación de código: usar los umbrales y métricas OOF publicados como línea base reproducible en experimentos de proximidad semántica de código.

## Benchmarks y rendimiento

Métricas con umbral fijo original sobre 75 ejemplos del benchmark guardado:

| Variante | Ejemplos | F1 | Precision | Recall | Macro F1 | ROC AUC |
|---|---|---|---|---|---|---|
| F16 | 75 | 0.8772 | 0.7813 | 1.0 | 0.7442 | 0.7928 |
| Q4 | 75 | 0.8772 | 0.7813 | 1.0 | 0.7442 | 0.7720 |
| Q8 | 75 | 0.8772 | 0.7813 | 1.0 | 0.7442 | 0.8000 |

Métricas con umbral seleccionado por validación cruzada (out-of-fold):

| Variante | F1 original | F1 OOF | Precision OOF | Recall OOF | Macro F1 OOF |
|---|---|---|---|---|---|
| F16 | 0.8772 | 0.8952 | 0.8545 | 0.94 | 0.8254 |
| Q4 | 0.8772 | 0.8491 | 0.8036 | no disponible en la información | no disponible en la información |
| Q8 | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

El autor advierte que la selección de variante y el ajuste de umbral consumen los mismos datos del benchmark, por lo que estos resultados no son estimaciones independientes de rendimiento post-selección. Las puntuaciones con ajuste sobre datos completos son in-sample y no deben presentarse como rendimiento held-out.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0.6 GB y el modelo tiene 149 M de parámetros, por lo que las variantes Q4 y Q8 caben holgadamente en GPUs de consumo (8 GB o menos), y F16 también.
- GPU recomendadas: no especificadas por el autor; cualquier GPU compatible con el backend de llama.cpp elegido (CUDA, Metal, etc.) debería bastar dado el tamaño.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (149 M de parámetros, repo de 0.6 GB).
- Despliegue: llama.cpp compilado con backend GPU (commit fijado `9dcf84e5ae2718947188b539aab8b9c2b15d3ba1`), más Python con NumPy/SciPy para la cabeza clasificadora. El helper `run_inference.py` levanta un `llama-server` en loopback, clasifica y lo apaga.
- Latencia y throughput: no disponibles; la selección de variante desempata por VRAM de proceso y latencia, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de proximidad de código con arquitectura híbrida backbone + cabeza).

## Limitaciones y advertencias

- No es un clasificador GGUF autónomo: usar solo el backbone con clientes genéricos de chat o embeddings no produce la clasificación de la tarea.
- Los scores no están establecidos como probabilidades calibradas.
- Los umbrales de despliegue se ajustaron sobre el conjunto completo tras validación cruzada; no son los umbrales de fold usados para las métricas OOF.
- La selección de variante y el ajuste de umbral consumen los mismos datos del benchmark, por lo que las métricas no son estimaciones independientes; se necesita un conjunto de test no visto para evaluar el rendimiento real.
- El benchmark es pequeño (75 ejemplos), lo que limita la fiabilidad estadística de las métricas.
- Licencia no especificada: no hay autorización explícita para uso comercial.
- Idiomas soportados no disponibles.
- Se debe alimentar con código extraído del candidato, no con la respuesta en prosa completa.
- Es necesario usar conjuntamente backbone, cabeza y configuración de la misma variante; mezclarlos invalida la predicción.
- La versión de llama.cpp está fijada a un commit concreto; otras versiones no están validadas.
- Riesgo de sesgo y alucinación: no documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/i5-8300h/proximality-hybrid
- Repositorio llama.cpp (commit fijado por el autor): https://github.com/ggerganov/llama.cpp/commit/9dcf84e5ae2718947188b539aab8b9c2b15d3ba1
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
