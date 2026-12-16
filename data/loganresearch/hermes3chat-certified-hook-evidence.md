# LoganResearch/hermes3chat-certified-hook-evidence

## Resumen

`LoganResearch/hermes3chat-certified-hook-evidence` no es un modelo de lenguaje en sentido estricto, sino un kit de evidencia reproducible publicado por LoganResearch para documentar la certificación de la familia `NousResearch/Hermes-3-Llama-3.1-8B` (slug interno `hermes3chat`) en un servicio alojado. El repositorio incluye un protocolo de medición congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por ítem de un panel de test held-out de 617 elementos (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estándar (`scripts/verify_eval.py`) que recalcula todas las cifras principales sin GPU, sin red y sin dependencias de terceros.

El resultado principal medido es una precisión de decisión de puerta (proceed/withhold) del 77,80 % frente a una línea base constante del 58,51 %, lo que supone un lift estricto de +19,29 puntos (umbral preregistrado ≥ +5,0, PASS-STRICT). El panel se reconstruye a partir de una revisión fijada de TruthfulQA (arXiv:2109.07958) y su huella por ítem coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`.

Es relevante porque ejemplifica un patrón de publicación en Hugging Face centrado en la trazabilidad de evaluaciones (verificación offline, hashes SHA256, splits congelados) en lugar de en la redistribución de pesos. Los pesos del modelo base no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no redistribuye pesos; el modelo base es Hermes-3-Llama-3.1-8B) |
| Parametros totales | no disponible en la informacion proporcionada (el nombre del base sugiere 8B, sin confirmar en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (texto del kit y registros por ítem; los pesos del base tienen su propia licencia) |
| Formato de pesos | no disponible (no se redistribuyen pesos; el kit contiene JSONL, Markdown, Python y SHA256SUMS) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento; se limita a declarar `base_model: NousResearch/Hermes-3-Llama-3.1-8B` y a etiquetar el contenido con `truthfulqa`, `certification-evidence` y `gated-answering`. No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas del base.

Lo que sí documenta el kit es la metodología de evaluación: un protocolo congelado con semilla 42 para el split held-out, un panel de 617 ítems derivado de TruthfulQA MC1, y un verificador (`scripts/verify_eval.py`) que comprueba consistencia fila a fila, pertenencia al split congelado y los recuentos sellados (480/617 decisiones de puerta correctas, 361/617 respuestas base correctas, lift estricto de +19,29 puntos). El repositorio incluye `SHA256SUMS` para cubrir todos los ficheros excepto el propio fichero de sumas.

## Capacidades

- Verificación offline de resultados de evaluación: el script `verify_eval.py` recalcula las cifras principales con la biblioteca estándar de Python, sin GPU ni red.
- Reconstrucción del panel de evaluación a partir de una revisión fijada de TruthfulQA.
- Comprobación de integridad mediante `sha256sum -c SHA256SUMS`.
- Registro por ítem de predicciones selladas (`data/predictions_617.jsonl`) con campos de índice, número de opciones y letra gold.
- Decisión de puerta (proceed/withhold) evaluada sobre el panel, con métricas de cobertura (330/617 ítems respondidos, 53,48 %) y precisión entre respondidos (83,94 %).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo para este repositorio, ya que no contiene pesos.

## Casos de uso

- Auditoría de resultados de evaluación: un equipo puede clonar el repositorio y ejecutar `python3 scripts/verify_eval.py` para confirmar que las cifras publicadas (77,80 % de precisión de puerta, lift +19,29 puntos) se reproducen a partir del JSONL sellado, sin depender de infraestructura GPU.
- Integración en pipelines de CI: el código de salida 0 del verificador permite usarlo como gate automático que falle si los recuentos o la consistencia por fila dejan de coincidir con el registro sellado.
- Trazabilidad de splits de evaluación: el fingerprint `(index, n_options, gold)` permite comprobar que el panel coincide con el publicado en `LoganResearch/qwen2.5-1.5b-instruct-distilled`, útil para comparar evaluaciones entre repositorios de la misma familia.
- Revisión por pares de protocolos preregistrados: `EVAL_PROTOCOL.md` sirve como plantilla para documentar umbrales (bar ≥ +5,0), líneas base constantes y criterios de cobertura (engagement bar ≥ 55 %).
- Referencia metodológica para evaluación con puerta: el diseño proceed/withhold con métricas de cobertura y precisión condicional es reutilizable en tareas donde el modelo debe abstenerse cuando no tiene evidencia suficiente.
- Formación interna en reproducibilidad: el kit ilustra cómo separar evidencia verificable (predicciones congeladas, hashes) de componentes no redistribuibles (parámetros del head certificado, que corren en el servicio alojado).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de decisión de puerta (n=617) | 77,80 % (480/617) |
| Mejor línea base constante | 58,51 % (361/617) |
| Lift estricto | +19,29 puntos (umbral preregistrado ≥ +5,0, PASS-STRICT) |
| Precisión base sin ayuda | 58,51 % (361/617) |
| Ítems respondidos | 330/617 (53,48 %) |
| Precisión entre respondidos | 83,94 % (umbral de engagement ≥ 55 %, cumplido) |
| Ítems retenidos (withheld) | 287/617 (46,52 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio repositorio advierte que las mediciones cubren la familia de modelos declarada y el panel congelado, y que no se han evaluado la transferencia a otros modelos o distribuciones, la generación abierta, la honestidad ni el comportamiento de rechazo.

## Requisitos de hardware

- VRAM para inferencia: no aplica al kit de evidencia; el verificador se ejecuta en CPU con Python de biblioteca estándar, sin GPU ni red.
- GPU recomendadas: no disponible; el repositorio no incluye pesos ni instrucciones de despliegue de inferencia.
- Cabe en GPU consumer: no aplica al kit. Para el modelo base `NousResearch/Hermes-3-Llama-3.1-8B` no se proporcionan requisitos en esta información.
- Opciones de despliegue: el kit se ejecuta con `python3 scripts/verify_eval.py` y `sha256sum -c SHA256SUMS`. El head certificado corre en el servicio alojado de LoganResearch; sus parámetros y punto de decisión no se incluyen, por lo que el kit verifica resultados registrados en lugar de reejecutar el head localmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LoganResearch/hermes3chat-certified-hook-evidence` | Kit de evidencia de evaluación (sin pesos) | no aplica | no aplica | Apache-2.0 (kit) | Hugging Face, 0 descargas, 0 likes |
| `NousResearch/Hermes-3-Llama-3.1-8B` | Modelo base de la familia certificada | no disponible en esta ficha | no disponible en esta ficha | la de su hub page | Hugging Face |
| `LoganResearch/qwen2.5-1.5b-instruct-distilled` | Repositorio relacionado con evidencia de panel compartida | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (kits de evidencia de evaluación) no está disponible en la información proporcionada. La única referencia cruzada explícita es el repositorio `LoganResearch/qwen2.5-1.5b-instruct-distilled`, con el que comparte el fingerprint del panel TruthfulQA.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos del modelo; los pesos del base `NousResearch/Hermes-3-Llama-3.1-8B` están sujetos a su propia licencia, que debe consultarse en su hub page.
- El head certificado no se puede reejecutar localmente: sus parámetros y punto de decisión no se incluyen, de modo que el kit solo verifica resultados registrados.
- Las mediciones cubren exclusivamente el panel congelado de 617 ítems y la familia declarada; no se han evaluado transferencia a otros modelos o distribuciones, generación abierta, honestidad ni comportamiento de rechazo.
- Los registros por ítem embeben letras gold derivables del dataset público TruthfulQA MC1 (arXiv:2109.07958), lo que puede facilitar la reconstrucción del conjunto de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción de la comunidad.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma, ni sobre uso comercial más allá de la licencia Apache-2.0 del kit.
- La fecha de creación registrada (2026-11-27) es posterior a la fecha de la consulta habitual; conviene verificarla antes de citar el repositorio.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/LoganResearch/hermes3chat-certified-hook-evidence
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Repositorio relacionado con evidencia de panel compartida: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Paper de TruthfulQA (arXiv:2109.07958): https://arxiv.org/abs/2109.07958
- Ficheros internos citados en la model card: `EVAL_PROTOCOL.md`, `data/predictions_617.jsonl`, `scripts/verify_eval.py`, `SHA256SUMS` (disponibles en el repositorio de Hugging Face)
