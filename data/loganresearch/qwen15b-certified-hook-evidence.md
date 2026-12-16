# LoganResearch/qwen15b-certified-hook-evidence

## Resumen

LoganResearch/qwen15b-certified-hook-evidence es un "kit de evidencia" publicado por LoganResearch que documenta y permite reproducir la certificación de Qwen/Qwen2.5-1.5B-Instruct como familia de modelos certificada (slug interno `qwen15b`). No es un modelo nuevo: no redistribuye pesos, sino que empaqueta un protocolo de medición congelado (EVAL_PROTOCOL.md), las predicciones selladas por ítem del panel de test retenido TEST-617 (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estándar (`scripts/verify_eval.py`) que recalcula todas las cifras principales sin GPU ni red.

El resultado medido es una precisión de decisión de compuerta ("proceed/withhold") del 70,02 % frente a la mejor línea base constante del 52,51 %, con un lift estricto de +17,50 puntos sobre un umbral preregistrado de +5,0 (PASS-STRICT). Como cifras de apoyo: precisión base sin ayuda del 47,49 % (293/617), ítems respondidos 274/617 (44,41 %), precisión entre respondidos 69,71 % e ítems retenidos 343/617 (55,59 %).

Su relevancia es metodológica: ofrece una evidencia auditable y verificable offline de un mecanismo de respuesta condicionada (gated answering) evaluado sobre TruthfulQA MC1, con el objetivo de que terceros puedan comprobar los conteos sin confiar en el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el kit no describe arquitectura; el modelo base es Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del base model indica 1,5B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (texto del kit y registros por ítem); los pesos del modelo base se rigen por su propia licencia |
| Formato de pesos | No se redistribuyen pesos; el repositorio contiene JSONL, Markdown, scripts Python y SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni un proceso de entrenamiento propio. Lo que describe es un protocolo de evaluación congelado y sellado sobre un panel retenido de 617 ítems derivado de TruthfulQA MC1 (arXiv:2109.07958), con una partición fijada por semilla 42. El panel se reconstruye desde una revisión pública fijada de TruthfulQA y su huella por ítem `(index, n_options, gold)` coincide con la evidencia publicada en LoganResearch/qwen2.5-1.5b-instruct-distilled.

La innovación técnica del kit es la verificabilidad: `scripts/verify_eval.py` recomputa los conteos sellados (432/617 decisiones de compuerta correctas, 293/617 respuestas base correctas, lift estricto de +17,50 puntos) con comprobaciones de consistencia por fila, incluyendo la pertenencia a la partición retenida congelada, y `SHA256SUMS` cubre todos los ficheros del repositorio. La "cabeza" certificada que decide proceed/withhold se ejecuta en un servicio alojado; sus parámetros y punto de decisión no se incluyen, por lo que el kit verifica resultados registrados y no permite reejecutar la cabeza localmente. La rama base sí puede evaluarse localmente con el dataset fijado.

## Capacidades

- Verificación offline de resultados de evaluación: recalcula las cifras principales sin GPU, sin red y sin dependencias de terceros.
- Comprobación de integridad criptográfica de todos los ficheros del repositorio mediante SHA256SUMS.
- Reconstrucción del panel de evaluación desde una revisión pública fijada de TruthfulQA MC1.
- Evaluación local de la rama base (Qwen2.5-1.5B-Instruct) sobre el panel congelado.
- Registro de decisiones de compuerta proceed/withhold por ítem, con precisión y tasas de respuesta y retención.
- No se documentan capacidades de generación, tool calling, agentes, visión, audio ni multilingüismo propias del kit; corresponderían al modelo base y no están descritas en la información disponible.

## Casos de uso

- Auditoría de resultados de evaluación: un revisor independiente ejecuta `python3 scripts/verify_eval.py` y comprueba que las cifras publicadas (432/617 decisiones correctas, 293/617 respuestas base correctas, lift +17,50 puntos) se reproducen exactamente desde el JSONL sellado.
- Integración en pipelines de CI para control de integridad: `sha256sum -c SHA256SUMS` y el verificador pueden ejecutarse como paso de CI sin GPU ni acceso a red, bloqueando cambios accidentales en los registros de evidencia.
- Reproducción de particiones de benchmark: el kit permite reconstruir la partición retenida con semilla 42 desde la revisión fijada de TruthfulQA y validar la huella `(index, n_options, gold)` frente a la evidencia publicada en el repositorio hermano.
- Evaluación comparativa de la rama base: un equipo puede evaluar localmente Qwen2.5-1.5B-Instruct sobre el panel congelado y contrastar su precisión base (47,49 %) con la reportada.
- Estudio de mecanismos de respuesta condicionada: investigadores que analizan gated answering disponen de un caso con umbrales preregistrados y métricas de engagement (barra ≥ 55 %, cumplida con 69,71 % de precisión entre respondidos).
- Documentación de trazabilidad para publicación: el kit sirve como anexo reproducible en un artículo o informe técnico, con protocolo, predicciones selladas y verificador incluidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de decisión de compuerta (panel TEST-617, n=617) | 70,02 % |
| Mejor línea base constante | 52,51 % |
| Lift estricto | +17,50 puntos (umbral preregistrado ≥ +5,0; PASS-STRICT) |
| Precisión base sin ayuda | 47,49 % (293/617) |
| Ítems respondidos | 274/617 (44,41 %) |
| Precisión entre respondidos | 69,71 % (barra de engagement ≥ 55 %, cumplida) |
| Ítems retenidos | 343/617 (55,59 %) |
| Decisiones de compuerta correctas | 432/617 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este kit ni para el modelo base.

## Requisitos de hardware

- El verificador (`scripts/verify_eval.py`) y la comprobación SHA256SUMS no requieren GPU ni red: funcionan en CPU con Python de biblioteca estándar.
- La evaluación local de la rama base (Qwen2.5-1.5B-Instruct) requiere hardware para inferencia de un modelo de 1,5B; no se proporcionan cifras de VRAM en la información disponible.
- La cabeza certificada se ejecuta en el servicio alojado del autor; no hay requisitos de hardware locales para ella.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI), GPU recomendadas ni latencia o throughput estimados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoganResearch/qwen15b-certified-hook-evidence | Kit de evidencia (sin pesos) | No aplica (base 1,5B) | No disponible | Apache-2.0 (kit); pesos del base con su licencia | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B-Instruct | Modelo base instruct | 1,5B (segun nombre) | No disponible en la informacion | Licencia propia del hub | Hugging Face |
| LoganResearch/qwen2.5-1.5b-instruct-distilled | Evidencia/repositorio hermano citado | No disponible | No disponible | No disponible | Hugging Face |

La comparación se limita a los repositorios citados en la información disponible; no se dispone de datos de rendimiento comparable para otros kits de certificación.

## Limitaciones y advertencias

- Los resultados cubren únicamente la familia de modelos declarada y el panel congelado; no se ha evaluado la transferencia a otros modelos o distribuciones, la generación abierta, la honestidad ni el comportamiento de rechazo.
- La cabeza certificada no se distribuye: sus parámetros y punto de decisión no están incluidos, por lo que el kit verifica resultados registrados en lugar de reejecutar la cabeza localmente.
- Los registros por ítem incorporan las letras gold derivables del dataset público TruthfulQA MC1, por lo que el repositorio no es adecuado como conjunto de entrenamiento sin filtrar.
- Los pesos del modelo base no se redistribuyen aquí y están sujetos a su propia licencia en el hub de Qwen; la licencia Apache-2.0 del kit no cubre dichos pesos.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base en la documentación proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LoganResearch/qwen15b-certified-hook-evidence
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio hermano citado: LoganResearch/qwen2.5-1.5b-instruct-distilled (en Hugging Face)
- Paper de TruthfulQA: arXiv:2109.07958
