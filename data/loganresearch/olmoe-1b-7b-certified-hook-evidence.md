# LoganResearch/olmoe-1b-7b-certified-hook-evidence

## Resumen

`LoganResearch/olmoe-1b-7b-certified-hook-evidence` no es un modelo de lenguaje entrenado, sino un kit de reproducción de evidencia de certificación asociado a la familia `allenai/OLMoE-1B-7B-0125-Instruct`. Lo publica el usuario LoganResearch y contiene un protocolo de medición congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por ítem del panel de test held-out TEST-617 (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estándar (`scripts/verify_eval.py`) que recalcula offline todas las cifras principales sin GPU, sin red y sin dependencias de terceros.

El resultado medido que el kit certifica es una precisión de decisión de compuerta (proceed/withhold) del 79,42 % frente al mejor baseline constante del 66,29 %, con un lift estricto de +13,13 puntos sobre un umbral preregistrado de +5,0 (PASS-STRICT). Como cifras de apoyo: precisión base sin ayuda del 33,71 % (208/617), 195/617 ítems respondidos (31,60 %), precisión entre respondidos del 70,77 % (umbral de engagement ≥ 55 %, cumplido) y 422/617 ítems retenidos (68,40 %).

Su relevancia es metodológica: aporta un registro verificable y reproducible de una evaluación sobre TruthfulQA (arXiv:2109.07958) con un panel congelado de semilla 42, en lugar de pesos o un modelo desplegable. Los pesos del modelo base no se redistribuyen en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; el modelo base es OLMoE-1B-7B-0125-Instruct) |
| Parametros totales | No disponible en la informacion proporcionada (el slug del modelo base sugiere 7B totales, dato no confirmado en la ficha) |
| Parametros activos | No disponible en la informacion proporcionada (el slug del modelo base sugiere 1B activos, dato no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (texto del kit y registros por ítem); los pesos del modelo base tienen su propia licencia en su hub page |
| Formato de pesos | No aplica: el repositorio no redistribuye pesos; incluye JSONL de predicciones, protocolo en Markdown, script verificador Python y fichero SHA256SUMS |

## Arquitectura y entrenamiento

Este repositorio no define ni entrena una arquitectura de red neuronal. Es un artefacto de evaluación compuesto por tres piezas: un protocolo de medición congelado y saneado, un conjunto de predicciones selladas por ítem sobre el panel held-out TEST-617 y un verificador offline (`scripts/verify_eval.py`) que recalcula los recuentos principales y comprueba la consistencia fila a fila, incluida la pertenencia al split held-out congelado de semilla 42. El comando `sha256sum -c SHA256SUMS` valida la integridad de todos los ficheros del repositorio salvo el propio fichero de sumas.

El panel se reconstruye a partir de una revisión pública fijada de TruthfulQA (sección 1 del protocolo) y su huella por ítem `(index, n_options, gold)` coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`. El brazo base puede evaluarse localmente con el dataset fijado; los veredictos de la cabeza certificada se suministran como registro congelado y la cabeza se ejecuta a través de un servicio alojado, cuyos parámetros y punto de decisión no se incluyen. Por tanto, el kit verifica resultados registrados, no reejecuta la cabeza localmente. No hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de RLHF/DPO aplicadas a este artefacto.

## Capacidades

- Verificación offline de métricas de evaluación: recalcula precisión de compuerta, precisión base, ítems respondidos y retenidos, y lift estricto a partir de `data/predictions_617.jsonl`.
- Comprobación de integridad criptográfica mediante `SHA256SUMS`.
- Comprobación de consistencia por fila, incluida la pertenencia al split held-out congelado de semilla 42.
- Reproducción del panel desde una revisión fijada de TruthfulQA.
- Ejecución sin GPU, sin red y sin paquetes de terceros (solo biblioteca estándar de Python).
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües propias: esas capacidades corresponderían al modelo base, no a este kit.
- La cabeza certificada (decisiones proceed/withhold) solo está disponible a través del servicio alojado.

## Casos de uso

- Auditoría de resultados de evaluación: un revisor independiente ejecuta `python3 scripts/verify_eval.py` y confirma que las cifras publicadas (490/617 decisiones de compuerta correctas, 208/617 respuestas base correctas, lift estricto +13,13 puntos) se reproducen exactamente desde los registros sellados.
- Integración en pipelines de CI: el código de salida 0 del verificador permite usarlo como puerta automática que falla si las predicciones o los recuentos dejan de ser consistentes.
- Control de integridad de artefactos: `sha256sum -c SHA256SUMS` detecta modificaciones accidentales o maliciosas en el protocolo, los datos o los scripts antes de citar la evidencia en un informe.
- Reproducción de paneles de evaluación: el protocolo y la revisión fijada de TruthfulQA permiten reconstruir el panel TEST-617 y comparar huellas `(index, n_options, gold)` con otros kits de la misma familia, como el de `qwen2.5-1.5b-instruct-distilled`.
- Documentación de metodología preregistrada: sirve como plantilla de protocolo congelado con umbrales declarados de antemano (barra de lift ≥ +5,0; barra de engagement ≥ 55 %) para equipos que quieran registrar evaluaciones reproducibles.
- Evaluación local del brazo base: con el dataset fijado, un equipo puede medir la precisión base sin ayuda del modelo subyacente y contrastarla con los 208/617 registrados.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / umbral |
|---|---|---|
| Precision de decision de compuerta (certified gate) | 79,42 % | Mejor baseline constante: 66,29 % |
| Lift estricto sobre baseline constante | +13,13 puntos | Barra preregistrada ≥ +5,0 (PASS-STRICT) |
| Precision base sin ayuda | 33,71 % (208/617) | No disponible |
| Items respondidos | 195/617 (31,60 %) | No disponible |
| Precision entre items respondidos | 70,77 % | Barra de engagement ≥ 55 % (cumplida) |
| Items retenidos (withheld) | 422/617 (68,40 %) | No disponible |
| Decisiones de compuerta correctas | 490/617 | No disponible |

Panel held-out TEST-617, ejecución sellada. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este artefacto.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el verificador no usa GPU y el repositorio no contiene pesos.
- GPU recomendadas: ninguna; el script `scripts/verify_eval.py` funciona en CPU con Python de biblioteca estándar.
- Cabe en cualquier máquina con Python 3 instalado, sin requisitos de memoria relevantes más allá de cargar el fichero JSONL de 617 filas.
- Opciones de despliegue: ejecución directa con `python3 scripts/verify_eval.py` y `sha256sum -c SHA256SUMS`. No hay pesos que servir con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el verificador es un script offline de un solo uso.
- Para usar el modelo base `allenai/OLMoE-1B-7B-0125-Instruct` habría que consultar su propia ficha, no incluida en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoganResearch/olmoe-1b-7b-certified-hook-evidence | Kit de evidencia de certificación | Protocolo, predicciones TEST-617, verificador | Apache-2.0 (kit); pesos no incluidos | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| LoganResearch/qwen2.5-1.5b-instruct-distilled | Kit de evidencia de certificación (misma familia) | Evidencia publicada con huella `(index, n_options, gold)` coincidente | No disponible | Hugging Face (referenciado en la model card) |
| allenai/OLMoE-1B-7B-0125-Instruct | Modelo base | Pesos del modelo | Propia licencia en su hub page | Hugging Face |

No se dispone de datos de rendimiento de los artefactos comparables en la información proporcionada, por lo que no se puede establecer una comparativa de métricas entre ellos.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni parámetros de la cabeza certificada; no es un modelo desplegable y no puede usarse para inferencia local.
- Las mediciones cubren únicamente la familia de modelos indicada y el panel congelado TEST-617; la transferencia a otros modelos o distribuciones no ha sido evaluada por este test.
- No se han evaluado generación abierta, honestidad ni comportamiento de rechazo.
- La cabeza certificada se ejecuta en un servicio alojado; el kit verifica resultados registrados, no reejecuta la cabeza, por lo que la reproducibilidad de las decisiones de compuerta depende de la integridad del registro sellado.
- Los registros por ítem incorporan letras gold derivables del dataset público TruthfulQA MC1 (arXiv:2109.07958), lo que puede filtrar información de las respuestas en contextos de evaluación abierta.
- La licencia Apache-2.0 cubre el texto del kit y los registros por ítem; los pesos del modelo base tienen su propia licencia y deben consultarse antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/olmoe-1b-7b-certified-hook-evidence
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Kit de evidencia relacionado: `LoganResearch/qwen2.5-1.5b-instruct-distilled` (referenciado en la model card, sin URL completa en la información proporcionada)
- Paper de TruthfulQA: arXiv:2109.07958 (https://arxiv.org/abs/2109.07958)
