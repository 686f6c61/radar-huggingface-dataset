# i5-8300h/relevance-hybrid

## Resumen

relevance-hybrid es un clasificador de relevancia de tipo híbrido publicado por el usuario i5-8300h en Hugging Face. Recibe como entrada un par formado por un enunciado de tarea (assignment) y una consulta de usuario (query), y devuelve una etiqueta binaria junto con una puntuación de probabilidad. La clase positiva (label 1) significa "irrelevante" y la clase negativa (label 0) significa "relevante". El modelo aplica una regla de decisión del tipo probabilidad mayor o igual que un umbral específico de cada variante de cuantización.

La particularidad del modelo es que no es un GGUF autónomo de extremo a extremo. Combina un backbone cross-encoder (Ettin) ejecutado mediante llama.cpp, que devuelve una representación CLS sin normalizar, con una cabeza clasificadora separada implementada en NumPy/SciPy que aplica una proyección Dense/GELU/LayerNorm, seguida de sigmoide y umbral. Por tanto, el GGUF por sí solo no produce la clasificación: es necesario usar conjuntamente el backbone, el archivo `classifier.npz` y el `hybrid_config.json` de cada variante.

El modelo cuenta con 149.014.272 parámetros en el backbone y un repositorio de 0,6 GB. Está pensado para tareas de filtrado de relevancia en pipelines de recuperación o evaluación de respuestas, no como modelo generativo. Su relevancia actual es limitada: cero descargas y cero likes en el momento de la consulta, licencia no especificada y ausencia de benchmarks independientes, lo que lo sitúa como un artefacto experimental más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (backbone Ettin) + cabeza clasificadora NumPy (Dense/GELU/LayerNorm + sigmoide) |
| Parametros totales | 149.014.272 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de tokens definido en `hybrid_config.json`, valor concreto no publicado) |
| Tipos de cuantizacion | f16, Q4_K_M (recomendada), Q8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (backbone) + `classifier.npz` (cabeza) + `hybrid_config.json` |
| Checkpoint seleccionado | `relevance_crossencoder_classifier_1` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador híbrido en dos etapas. La primera etapa es un backbone cross-encoder (Ettin) ejecutado a través de llama.cpp, que devuelve la representación CLS sin normalización. La segunda etapa es una cabeza clasificadora entrenada por separado e implementada en NumPy/SciPy: una proyección Dense/GELU/LayerNorm seguida de una función sigmoide. La tokenización de pares es conjunta, con separador `[SEP]`, tokens especiales y truncado del lado más largo hasta ajustarse al presupuesto de tokens definido en la configuración.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de alineación. La model card sí detalla la metodología de selección de umbral: validación cruzada agrupada y estratificada de cinco folds, manteniendo juntas las familias de asignaciones relacionadas y el texto fuente idéntico, con barrido exacto de todos los límites de puntuación distintos más un límite todo-negativo. El umbral se selecciona maximizando el F1 de la clase positiva en cuatro folds y se aplica al fold restante. Los pesos del modelo no se reentrenan durante este proceso. La variante ganadora se eligió maximizando el F1 agrupado out-of-fold de la clase positiva entre las doce variantes evaluadas, con desempate por menor VRAM de proceso y menor latencia.

## Capacidades

- Clasificación binaria de relevancia de pares (assignment, query): devuelve `{"label": 0|1, "probability": <score>}`.
- Extracción de características: el backbone produce embeddings CLS (etiqueta `feature-extraction` en el repo).
- Compatibilidad con endpoints: el repo incluye la etiqueta `endpoints_compatible`.
- Ejecución local mediante llama.cpp con backend GPU configurable.
- Tres variantes de cuantización con umbrales calibrados de forma independiente.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-step.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Filtrado de relevancia en pipelines RAG: dado un enunciado de tarea y una consulta de usuario, descartar consultas irrelevantes antes de recuperar documentos, usando la variante Q4_K_M y su umbral de 0,0527 para maximizar recall.
- Evaluación de respuestas de asistentes: comprobar si la consulta del usuario es relevante respecto a la tarea asignada al asistente, como paso previo a la generación.
- Enrutado de consultas: clasificar consultas entrantes para dirigirlas al módulo o agente adecuado según su relevancia respecto a una tarea declarada.
- Control de calidad en datasets: detectar pares assignment/query irrelevantes en conjuntos de datos de entrenamiento o evaluación antes de usarlos.
- Moderación de entradas en formularios: validar que la consulta enviada por el usuario guarda relación con el formulario o tarea concreta, rechazando entradas fuera de propósito.
- Clasificación de proximidad de código: la model card menciona el uso de "proximality" con candidatos de código extraídos, no con respuestas en prosa completa, para evaluar si un fragmento de código es relevante respecto a una consulta.
- Experimentación académica: servir como ejemplo reproducible de clasificador híbrido GGUF + cabeza NumPy con validación cruzada agrupada y selección de umbral por fold.

## Benchmarks y rendimiento

Los datos disponibles provienen de la propia model card y usan 100 ejemplos de benchmark. Las métricas "originales" usan el umbral fijo original (0,5); las métricas OOF agrupan decisiones held-out de la selección de umbral por validación cruzada. La model card advierte que estos no son resultados de test independientes: los mismos datos seleccionaron la variante ganadora.

| Variante | Ejemplos | F1 (umbral original) | Precision | Recall | Macro F1 | ROC AUC |
|---|---|---|---|---|---|---|
| f16 | 100 | 0,2609 | 1,0 | 0,15 | 0,5200 | 0,9979 |
| q4 | 100 | 0,5965 | 1,0 | 0,425 | 0,7178 | 0,9987 |
| q8 | 100 | 0,2979 | 1,0 | 0,175 | 0,5411 | 0,9979 |

| Variante | F1 original | F1 OOF | Precision OOF | Recall OOF | Macro F1 OOF |
|---|---|---|---|---|---|
| f16 | 0,2609 | 0,9630 | 0,9512 | 0,975 | 0,9689 |
| q4 | 0,5965 | 0,9744 | 1,0 | 0,95 | 0,9790 |
| q8 | 0,2979 | 0,9630 | 0,9512 | 0,975 | 0,9689 |

Umbrales de despliegue ajustados sobre el dataset completo (no son los umbrales de fold):

| Variante | Umbral original | Umbral final full-data | Media de fold | SD poblacional de fold | Mínimo de fold | Máximo de fold |
|---|---|---|---|---|---|---|
| f16 | 0,5 | 0,006003 | 0,005122 | 0,001762 | 0,001599 | 0,006003 |
| q4 | 0,5 | 0,052683 | 0,053322 | 0,001277 | 0,052683 | 0,055876 |
| q8 | 0,5 | 0,005567 | 0,004790 | 0,001553 | 0,001685 | 0,005567 |

La gran diferencia entre F1 original y F1 OOF refleja que el umbral por defecto (0,5) está mal calibrado para este modelo; el rendimiento real depende críticamente del umbral ajustado. El ROC AUC alto en todas las variantes indica buen poder de ranking de las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone de 149 M de parámetros ocupa aproximadamente 0,3 GB en f16, 0,1 GB en Q4 y 0,15 GB en Q8, más el overhead de llama.cpp y el contexto.
- GPU recomendadas: no especificadas; cualquier GPU compatible con el backend de llama.cpp (CUDA, Metal, ROCm) debería servir.
- Cabe en GPU de consumo: sí, por el tamaño del backbone; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (requerido, commit fijado `9dcf84e5ae2718947188b539aab8b9c2b15d3ba1`), servidor llama-server en loopback, script `run_inference.py` con `--variant f16|q4|q8`. No se mencionan vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no disponibles como cifras; la selección de variante usó latencia como criterio de desempate, pero no se publican valores.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni benchmarks cruzados. Como referencia de categoría, el backbone Ettin pertenece a la familia de cross-encoders de 149 M de parámetros, pero no se aportan datos de otros clasificadores de relevancia para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| relevance-hybrid (este) | 149 M (backbone) | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El GGUF por sí solo no es el clasificador completo: requiere el `classifier.npz` y el `hybrid_config.json` correspondientes a la misma variante. Mezclar backbone, cabeza y configuración de variantes distintas produce resultados incorrectos.
- Los umbrales de despliegue se ajustaron sobre el dataset completo y son in-sample; no deben presentarse como rendimiento held-out. La model card reconoce que hace falta un conjunto de test no tocado para una evaluación válida.
- El umbral original de 0,5 está mal calibrado: con él, el recall cae al 15-42 % según la variante. Usar el umbral ajustado es imprescindible.
- Las puntuaciones no están establecidas como probabilidades calibradas.
- La clase positiva significa "irrelevante", lo que invierte la intuición habitual y facilita errores de interpretación.
- Solo 100 ejemplos de benchmark; el tamaño muestral es reducido y los intervalos de confianza no se publican.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; no hay evidencia de cobertura multilingüe.
- Dependencia de un commit concreto de llama.cpp (`9dcf84e5ae2718947188b539aab8b9c2b15d3ba1`); otras versiones no están validadas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con truncado del lado más largo.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/i5-8300h/relevance-hybrid
- Repositorio llama.cpp (commit fijado): https://github.com/ggerganov/llama.cpp/commit/9dcf84e5ae2718947188b539aab8b9c2b15d3ba1
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
