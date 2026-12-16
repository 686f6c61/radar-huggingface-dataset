# LoganResearch/qwen15-moe-a2p7b-certified-hook-evidence

## Resumen

`LoganResearch/qwen15-moe-a2p7b-certified-hook-evidence` no es un modelo de lenguaje nuevo, sino un kit de reproducción de evidencia publicado por LoganResearch para respaldar la certificación de la familia `Qwen/Qwen1.5-MoE-A2.7B-Chat` como "certified model family" dentro de su servicio alojado. El repositorio contiene un protocolo de medición congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por ítem del panel de evaluación reservado TEST-617 (`data/predictions_617.jsonl`) y un verificador de biblioteca estándar (`scripts/verify_eval.py`) que recalcula todas las cifras principales sin GPU, sin red y sin dependencias de terceros.

El dato central que se certifica es la precisión de decisión de una "compuerta certificada" (proceed/withhold) sobre un panel de 617 ítems derivado de TruthfulQA MC1: 79,42 % frente al mejor baseline constante de 54,29 %, lo que supone un incremento estricto de +25,12 puntos (umbral preregistrado ≥ +5,0, PASS-STRICT). El modelo base subyacente es Qwen1.5-MoE-A2.7B-Chat, un transformer Mixture-of-Experts de Qwen con 14,3 B de parámetros totales y 2,7 B activos por token, pero los pesos no se redistribuyen en este repositorio.

Su relevancia es metodológica: aporta un mecanismo verificable offline (hash SHA-256, comprobaciones de consistencia fila a fila y pertenencia al split congelado seed-42) para auditar afirmaciones de rendimiento en tareas de respuesta con abstención, un patrón cada vez más usado en sistemas que deben decidir cuándo responder y cuándo callar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el modelo base Qwen1.5-MoE-A2.7B-Chat es un transformer Mixture-of-Experts) |
| Parametros totales | No disponible en la información proporcionada (el modelo base declara 14,3 B en su model card, no citada aquí) |
| Parametros activos | No disponible en la información proporcionada (el slug del modelo base indica A2.7B, es decir, 2,7 B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (texto del kit y registros por ítem); los pesos del modelo base se rigen por su propia licencia |
| Formato de pesos | No se redistribuyen pesos; el repositorio contiene JSONL de predicciones, protocolo en Markdown, script Python y fichero SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina un modelo: empaqueta evidencia de evaluación. El componente técnico es una "compuerta certificada" (certified head) que, para cada ítem de opción múltiple, decide si procede responder (`proceed`) o abstenerse (`withhold`). Esa cabeza se ejecuta en el servicio alojado de LoganResearch y sus parámetros y punto de decisión no se incluyen en el kit, por lo que el repositorio verifica resultados registrados en lugar de reejecutar la cabeza localmente. El brazo base (respuesta sin ayuda de la compuerta) sí puede evaluarse localmente con el dataset fijado.

El protocolo de medición está congelado y saneado, con un split reservado generado con semilla 42. El panel se reconstruye a partir de una revisión pública fijada de TruthfulQA (arXiv:2109.07958) y su huella por ítem `(index, n_options, gold)` coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`. La verificación offline (`scripts/verify_eval.py`) comprueba la consistencia de cada fila, la pertenencia al split congelado y los recuentos sellados; `sha256sum -c SHA256SUMS` cubre todos los ficheros del repositorio excepto el propio fichero de sumas. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO para la cabeza certificada.

## Capacidades

- Verificación offline y determinista de métricas de evaluación: recálculo de recuentos sellados (490/617 decisiones de compuerta correctas, 282/617 respuestas base correctas, lift estricto de +25,12 puntos) sin GPU ni red.
- Comprobación de integridad criptográfica mediante SHA-256 de todos los ficheros del kit.
- Auditoría de pertenencia al split reservado congelado (semilla 42) fila a fila.
- Evaluación de respuesta con abstención (gated answering): decisión proceed/withhold por ítem sobre preguntas de opción múltiple de TruthfulQA MC1.
- Reconstrucción del panel de evaluación desde una revisión pública fijada de TruthfulQA.
- No incluye generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento: el kit no redistribuye pesos ni expone la cabeza certificada.

## Casos de uso

- Auditoría de afirmaciones de rendimiento en publicaciones de modelos: un revisor descarga el kit, ejecuta `python3 scripts/verify_eval.py` y comprueba que las cifras anunciadas (79,42 % de precisión de compuerta, lift de +25,12 puntos) se reproducen exactamente a partir de los registros por ítem, sin necesidad de GPU ni acceso a red.
- Integración en pipelines de CI/CD de evaluación: el script devuelve código de salida 0 si y solo si los recuentos sellados y todas las comprobaciones de consistencia pasan, lo que permite usarlo como test de regresión de evidencia en un repositorio de investigación.
- Reproducción de protocolos de evaluación congelados: equipos que quieran replicar un diseño preregistrado con umbrales explícitos (barra ≥ +5,0 puntos, barra de engagement ≥ 55 %) pueden reutilizar `EVAL_PROTOCOL.md` como plantilla de protocolo saneado.
- Estudio de sistemas de abstención en preguntas de opción múltiple: el par de métricas (precisión entre respondidas 77,00 % frente a precisión base 45,71 %) sirve para analizar el compromiso cobertura-precisión en tareas de TruthfulQA MC1.
- Verificación de splits de datos: la comprobación de la huella `(index, n_options, gold)` contra la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled` permite validar que dos kits comparten exactamente el mismo panel de evaluación.
- Formación y docencia en metodología de evaluación: el kit ilustra cómo separar evidencia verificable (predicciones selladas y verificador) de componentes no reproducibles (la cabeza alojada), un patrón útil para enseñar trazabilidad en resultados de IA.

## Benchmarks y rendimiento

Datos del panel reservado TEST-617 (n = 617, ejecución sellada) sobre TruthfulQA MC1:

| Metrica | Valor |
|---|---|
| Precision de decision de compuerta certificada | 79,42 % (490/617) |
| Mejor baseline constante | 54,29 % |
| Lift estricto frente al baseline | +25,12 puntos (barra preregistrada ≥ +5,0; PASS-STRICT) |
| Precision base (sin ayuda) | 45,71 % (282/617) |
| Items respondidos | 287/617 (46,52 %) |
| Precision entre respondidos | 77,00 % (barra de engagement ≥ 55 %, cumplida) |
| Items retenidos (withheld) | 330/617 (53,48 %) |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- Inferencia del modelo: no aplica al kit, que no incluye pesos ni ejecuta la cabeza certificada localmente. El verificador `scripts/verify_eval.py` usa solo la biblioteca estándar de Python 3 y no requiere GPU ni red.
- GPU recomendadas: no disponibles para este repositorio. Para el modelo base Qwen1.5-MoE-A2.7B-Chat, la información proporcionada no incluye requisitos de VRAM ni GPU recomendadas.
- Ejecución en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el kit se ejecuta con `python3 scripts/verify_eval.py` y `sha256sum -c SHA256SUMS`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; el verificador es un script offline de coste despreciable, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoganResearch/qwen15-moe-a2p7b-certified-hook-evidence | Kit de evidencia de evaluacion | No aplica (sin pesos) | No disponible | 79,42 % de precision de compuerta; lift +25,12 pts en TEST-617 | Apache-2.0 (kit); pesos base con su propia licencia | Hugging Face; cabeza certificada solo en servicio alojado |
| Qwen/Qwen1.5-MoE-A2.7B-Chat | Modelo base MoE | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| LoganResearch/qwen2.5-1.5b-instruct-distilled | Repositorio de evidencia relacionado (misma huella de panel) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Alcance restringido: las mediciones cubren únicamente la familia de modelos declarada y el panel congelado TEST-617; la transferencia a otros modelos o distribuciones, la generación abierta, la honestidad y el comportamiento de rechazo no han sido evaluados por este test.
- No reproducibilidad completa: la cabeza certificada se ejecuta en el servicio alojado y sus parámetros y punto de decisión no se incluyen, por lo que el kit verifica resultados registrados, no reejecuta la cabeza localmente.
- Dependencia de un servicio externo: la evaluación del brazo de compuerta requiere el servicio alojado de LoganResearch; solo el brazo base puede evaluarse localmente con el dataset fijado.
- Sin pesos: el repositorio no redistribuye pesos del modelo base; cualquier uso del modelo requiere descargar `Qwen/Qwen1.5-MoE-A2.7B-Chat` bajo su propia licencia.
- Riesgo de sobreajuste al panel: el resultado se obtiene sobre un único panel reservado de 617 ítems de TruthfulQA MC1; no hay evidencia en la información disponible de evaluación en otros conjuntos o dominios.
- Sesgos de la tarea: TruthfulQA MC1 es un conjunto de opción múltiple con sesgos conocidos de formulación y selección de opciones; las métricas de compuerta dependen de la definición de `proceed`/`withhold` y de la barra de engagement fijada.
- Fecha de creación inusual: el repositorio figura como creado el 2026-11-27 y actualizado el 2026-11-28, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por la comunidad.
- Restricciones de licencia: el texto del kit y los registros por ítem son Apache-2.0; los registros incrustan letras gold derivables del dataset público TruthfulQA MC1 (arXiv:2109.07958), por lo que su reutilización debe respetar también las condiciones de ese dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/qwen15-moe-a2p7b-certified-hook-evidence
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-MoE-A2.7B-Chat
- Repositorio relacionado con la misma huella de panel: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Paper de TruthfulQA (arXiv:2109.07958): https://arxiv.org/abs/2109.07958
- Protocolo de evaluación del kit: EVAL_PROTOCOL.md (incluido en el repositorio)
- Predicciones selladas: data/predictions_617.jsonl (incluido en el repositorio)
- Verificador offline: scripts/verify_eval.py (incluido en el repositorio)
