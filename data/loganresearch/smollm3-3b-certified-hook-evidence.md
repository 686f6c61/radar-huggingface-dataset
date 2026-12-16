# LoganResearch/smollm3-3b-certified-hook-evidence

## Resumen

`LoganResearch/smollm3-3b-certified-hook-evidence` no es un modelo de lenguaje entrenado, sino un kit de evidencia y reproducción publicado por LoganResearch para respaldar la certificación de la familia `HuggingFaceTB/SmolLM3-3B` (un modelo base de 3.000 millones de parámetros de Hugging Face) bajo un protocolo de evaluación con compuerta de decisión ("gated answering"). El repositorio contiene un protocolo de medición congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por ítem del panel held-out TEST-617 (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estándar (`scripts/verify_eval.py`) que recalcula todas las cifras principales sin GPU, sin red y sin dependencias de terceros.

El resultado principal declarado es una precisión de decisión de compuerta del 81,36 % frente a una línea base constante del 50,24 %, lo que supone una mejora estricta de +31,12 puntos sobre un umbral preregistrado de +5,0 (PASS-STRICT). Las cifras de apoyo indican una precisión base sin ayuda del 49,76 % (307/617), 304/617 ítems respondidos (49,27 %), una precisión del 81,58 % entre los ítems respondidos y 313/617 ítems retenidos (50,73 %).

La relevancia de este repositorio es metodológica: no redistribuye pesos del modelo, sino evidencia verificable offline de una evaluación sobre TruthfulQA (arXiv:2109.07958). El valor práctico está en la reproducibilidad del protocolo y en la separación explícita entre lo que se ha medido (decisiones proceed/withhold sobre un panel congelado) y lo que no (generación abierta, honestidad o comportamiento de rechazo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en este repositorio (el modelo base es `HuggingFaceTB/SmolLM3-3B`) |
| Parametros totales | No disponible en este repositorio (el modelo base SmolLM3-3B tiene 3.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (texto del kit y registros por ítem); los pesos del modelo base se rigen por su propia licencia |
| Formato de pesos | No se redistribuyen pesos; el repositorio contiene JSONL, Markdown y scripts de Python |

## Arquitectura y entrenamiento

Este repositorio no documenta la arquitectura interna del modelo. El objeto evaluado es `HuggingFaceTB/SmolLM3-3B`, un modelo base de 3.000 millones de parámetros, pero la ficha del kit no describe su arquitectura, su corpus de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Toda esa información correspondería a la model card del modelo base, no a este repositorio.

Lo que sí describe el kit es el diseño experimental de la evaluación. Se define un protocolo congelado con una partición held-out generada con semilla 42 (panel TEST-617), un brazo base sin ayuda evaluado localmente sobre la revisión fijada de TruthfulQA y un brazo con compuerta ("certified head") cuyas decisiones proceed/withhold se suministran como registro sellado, ya que ese componente se ejecuta en un servicio alojado y sus parámetros no se incluyen. El verificador `scripts/verify_eval.py` recalcula las cifras principales y comprueba la consistencia fila a fila, incluida la pertenencia de cada ítem a la partición congelada, y `SHA256SUMS` cubre todos los ficheros del repositorio. La huella por ítem `(index, n_options, gold)` del panel coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`.

## Capacidades

- Verificación offline de resultados de evaluación: el script `scripts/verify_eval.py` recomputa las cifras principales (502/617 decisiones de compuerta correctas, 307/617 respuestas base correctas, mejora estricta de +31,12 puntos) sin GPU ni red.
- Comprobación de integridad criptográfica mediante `SHA256SUMS` sobre todos los ficheros del repositorio.
- Reconstrucción del panel de evaluación a partir de la revisión pública fijada de TruthfulQA (MC1), con huella por ítem `(index, n_options, gold)`.
- Evaluación de decisiones de compuerta proceed/withhold sobre un panel congelado de 617 ítems.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo para este repositorio, porque no es un modelo desplegable.
- No se documenta un modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Auditoría de resultados de evaluación: un equipo puede clonar el repositorio, ejecutar `python3 scripts/verify_eval.py` y comprobar de forma independiente que las cifras declaradas (81,36 % de precisión de compuerta, 49,76 % base, +31,12 puntos de mejora) se derivan de los registros sellados, sin necesidad de GPU ni de acceso a red.
- Revisión por pares de protocolos preregistrados: el fichero `EVAL_PROTOCOL.md` permite inspeccionar los umbrales fijados antes de la ejecución (mejora mínima de +5,0 puntos, compromiso mínimo del 55 %) y comprobar que el resultado sellado los supera, lo que resulta adecuado para procesos de replicación académica.
- Integración en pipelines de CI para validación de evidencia: `SHA256SUMS` y el verificador con código de salida 0/1 permiten montar un job que falle si los registros publicados dejan de reproducir los recuentos sellados.
- Comparación de paneles entre familias de modelos: la huella `(index, n_options, gold)` compartida con `LoganResearch/qwen2.5-1.5b-instruct-distilled` permite alinear ambos paneles y comparar decisiones sobre los mismos ítems de TruthfulQA MC1.
- Documentación de alcance en informes de certificación: el apartado de alcance delimita explícitamente qué se ha medido (decisiones sobre panel congelado) y qué no (transferencia a otros modelos, generación abierta, honestidad, rechazo), lo que sirve para redactar limitaciones con precisión en un informe técnico.
- Formación de evaluadores: el kit sirve como ejemplo de separación entre evidencia sellada y componente alojado no inspeccionable, útil para diseñar evaluaciones reproducibles de sistemas con partes propietarias.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision de decision de compuerta (panel TEST-617) | 81,36 % | 502/617 decisiones correctas |
| Mejor linea base constante | 50,24 % | Estrategia trivial de referencia |
| Mejora estricta sobre linea base | +31,12 puntos | Umbral preregistrado >= +5,0; PASS-STRICT |
| Precision base sin ayuda | 49,76 % | 307/617 respuestas correctas |
| Items respondidos | 304/617 (49,27 %) | Compromiso minimo >= 55 %, cumplido |
| Precision entre items respondidos | 81,58 % | Calculada sobre los 304 respondidos |
| Items retenidos (withhold) | 313/617 (50,73 %) | - |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) para este repositorio ni para el modelo base dentro de esta ficha.

## Requisitos de hardware

- VRAM para inferencia: no aplica al kit, que no redistribuye pesos ni ejecuta el modelo; el verificador funciona con CPU y biblioteca estándar de Python.
- GPU recomendadas: no disponible; el verificador no requiere GPU.
- Cabe en GPU de consumo: no aplica al kit. Para ejecutar el modelo base `HuggingFaceTB/SmolLM3-3B` habría que consultar su model card, no incluida en esta información.
- Opciones de despliegue: el kit se ejecuta con `python3 scripts/verify_eval.py`; no se documentan opciones de servicio como vLLM, llama.cpp, Ollama o TGI. El componente de compuerta ("certified head") se ejecuta en un servicio alojado cuyos parámetros no se publican.
- Latencia y throughput: no disponibles. El verificador es offline y de propósito único, por lo que la latencia relevante sería la del script, no medida en la información proporcionada.

## Comparativa con modelos similares

| Repositorio | Tipo | Base | Licencia | Evidencia reproducible |
|---|---|---|---|---|
| `LoganResearch/smollm3-3b-certified-hook-evidence` | Kit de evidencia y verificador | SmolLM3-3B | Apache-2.0 | Sí: panel TEST-617, verificador offline, SHA256SUMS |
| `LoganResearch/qwen2.5-1.5b-instruct-distilled` | Evidencia de evaluación (referenciada) | Qwen2.5-1.5B-Instruct | No disponible | Huella de panel compartida `(index, n_options, gold)` |
| `HuggingFaceTB/SmolLM3-3B` | Modelo base de 3.000 millones de parámetros | - | Su propia licencia en el Hub | No aplica (modelo, no kit de evidencia) |

La comparación relevante no es de rendimiento de modelos, sino de naturaleza del artefacto: este repositorio no compite con modelos de lenguaje, sino con otros kits de evidencia. El único comparable identificado en la información disponible es `LoganResearch/qwen2.5-1.5b-instruct-distilled`, con el que comparte la huella del panel de TruthfulQA. No se dispone de cifras comparativas de rendimiento entre ambos.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo ni el componente de compuerta: el "certified head" se ejecuta en un servicio alojado y sus parámetros y punto de decisión no se incluyen, por lo que el kit verifica resultados registrados, no vuelve a ejecutar la compuerta localmente.
- El alcance de la medición es estricto: cubre la familia de modelos indicada y el panel congelado. No se ha evaluado la transferencia a otros modelos o distribuciones, ni la generación abierta, ni la honestidad, ni el comportamiento de rechazo.
- Los registros por ítem incorporan letras gold derivables del conjunto público TruthfulQA MC1 (arXiv:2109.07958), por lo que el kit no debe interpretarse como un benchmark oculto ni como un conjunto de evaluación no contaminado.
- La partición held-out depende de una semilla fija (42) y de una revisión fijada del dataset; cambiar la revisión o la semilla invalidaría la comparación con las cifras publicadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y sin idiomas declarados; no hay señal de adopción ni de mantenimiento por parte de la comunidad.
- La licencia Apache-2.0 cubre el texto del kit y los registros por ítem, pero no los pesos del modelo base, que se rigen por su propia licencia en el Hub; cualquier uso comercial del modelo debe verificar esa licencia por separado.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma para el modelo base en esta información; habría que consultar la model card de `HuggingFaceTB/SmolLM3-3B`.
- Las fechas de creación y actualización del repositorio son posteriores a la fecha de esta consulta en el registro proporcionado, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/smollm3-3b-certified-hook-evidence
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio relacionado con huella de panel compartida: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Paper de TruthfulQA (arXiv:2109.07958): https://arxiv.org/abs/2109.07958
- Ficheros internos citados en la model card: `EVAL_PROTOCOL.md`, `data/predictions_617.jsonl`, `scripts/verify_eval.py`, `SHA256SUMS` (dentro del repositorio de Hugging Face)
