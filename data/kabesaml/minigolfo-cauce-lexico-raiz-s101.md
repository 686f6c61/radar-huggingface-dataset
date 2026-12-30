# kabesaml/minigolfo-cauce-lexico-raiz-s101

## Resumen

minigolfo-cauce-lexico-raiz-s101 es un checkpoint de investigación publicado por el usuario kabesaml en Hugging Face, un envío al leaderboard del proyecto minigolfo de Parametro golfo (QuijoteResearch). Se trata de pesos entrenados con la receta "Cauce Léxico" de EduardGilM, con una modificación: la caída del learning rate en el último cuarto del entrenamiento sigue la forma 1 − √t en lugar de ser lineal.

El repositorio incluye cinco checkpoints intermedios (ck_010, ck_025, ck_050, ck_075 y ck_100) con media móvil de pesos en formato safetensors, código de modelo propio en `modeling_cauce.py` que exige `trust_remote_code=True`, y el tokenizador oficial. Está orientado a modelado de lenguaje de baja escala en lenguas iberorrománicas (español, catalán, gallego y euskera), con evaluación mediante la métrica BPB sobre el conjunto spanislm_bpb_heldout.

El modelo no especifica parámetros, contexto ni arquitectura en la model card; el tamaño del repositorio (2,0 GB) sugiere un modelo pequeño, pero los datos exactos no están disponibles. Su relevancia actual es acotada: es una pieza de investigación reproducible en el marco del leaderboard de minigolfo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según `modeling_cauce.py`, receta Cauce Léxico); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (por carpeta de checkpoint) |

## Arquitectura y entrenamiento

La arquitectura se describe únicamente como "Cauce Léxico" dentro del proyecto Parametro golfo, con código de modelado propio en `modeling_cauce.py` que requiere `trust_remote_code=True`. La receta base proviene de EduardGilM (Apache-2.0), incorporada vía el pull request 48 del repositorio parametro-golfo. La modificación introducida en esta semilla (s101) afecta exclusivamente al scheduler del learning rate: en el último cuarto del entrenamiento se aplica una caída con forma 1 − √t en vez de una recta.

El modelo se entrena sobre las cuatro lenguas indicadas (ES, CA, GL, EU) y se evalúa con la tarea `spanislm_bpb_heldout` del examen BPB v1.2. Los checkpoints ck_010, ck_025, ck_050 y ck_075 son comunes con la receta original; solo ck_100 incorpora la variación del learning rate. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO.

## Capacidades

- Modelado de lenguaje autoregresivo en español, catalán, gallego y euskera.
- Evaluación estandarizada mediante la métrica BPB (bits-per-byte) sobre el conjunto spanislm_bpb_heldout.
- Uso en inferencia con la librería transformers mediante `trust_remote_code=True`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación comparativa de schedulers de learning rate: el checkpoint ck_100 permite medir el efecto de una caída 1 − √t frente a la recta original sobre el BPB ponderado en cuatro lenguas ibéricas.
- Reproducción de experimentos del leaderboard minigolfo: útil para replicar resultados del examen BPB v1.2 (1,0365 ponderado) con el comando de `lm_eval` proporcionado.
- Evaluación de modelado de lenguaje en lenguas minorizadas: el checkpoints permite estudiar el rendimiento diferencial en euskera (BPB 1,1933) frente a castellano (0,9336) y catalán/gallego.
- Base para ajuste fino en tareas de NLP ibérico de baja escala: modelo pequeño con licencia permisiva Apache-2.0 y pesos en safetensors, adecuado para adaptación a dominios específicos.
- Validación de infraestructura de evaluación: sirve como modelo de prueba para pipelines de `lm_eval` con tareas personalizadas (`--include_path evals/bpb_heldout/tasks`).
- Estudio de checkpoints intermedios: las cinco carpetas (10 %, 25 %, 50 %, 75 %, 100 %) permiten analizar la dinámica de entrenamiento y la evolución de la pérdida por byte a lo largo del entrenamiento.
- Benchmark de referencia interna para futuras semillas del proyecto Parametro golfo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB v1.2 ponderado | 1,0365 |
| BPB ES | 0,9336 |
| BPB CA | 1,0334 |
| BPB GL | 1,0888 |
| BPB EU | 1,1933 |

No se han publicado en la model card resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión (tamaño de parámetros no documentado; el repo de 2,0 GB con cinco checkpoints sugiere menos de aproximadamente 1 GB por checkpoint en fp32, pero es una estimación no confirmada).
- GPU recomendadas: no disponible; por el tamaño aparente, probablemente cabe en cualquier GPU consumer moderna, pero no se documenta.
- Cabida en GPU consumer: plausible dado el tamaño del repo, sin dato oficial.
- Opciones de despliegue: transformers (obligatorio `trust_remote_code=True`); endpoints de Hugging Face (tag `endpoints_compatible`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB v1.2 ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kabesaml/minigolfo-cauce-lexico-raiz-s101 | no disponible | no disponible | 1,0365 | apache-2.0 | Hugging Face |
| Receta Cauce Léxico original (EduardGilM, PR 48) | no disponible | no disponible | no disponible | apache-2.0 | Repositorio parametro-golfo |
| Otros envíos del leaderboard minigolfo | no disponible | no disponible | no disponible | no disponible | Leaderboard minigolfo |

No se dispone de datos suficientes para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta parámetros, ventana de contexto ni arquitectura exacta; la evaluación técnica en producción queda muy limitada por falta de información.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor al cargar el modelo: riesgo de seguridad si no se audita `modeling_cauce.py`.
- Riesgo de alucinación inherente a un modelo pequeño de modelado de lenguaje sin ajuste por preferencias documentado.
- Rendimiento notablemente inferior en euskera (BPB 1,1933) frente a español (0,9336), coherente con menor representación del idioma.
- Es un checkpoint de investigación de un leaderboard, sin validación publicada en tareas downstream ni en producción.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantía ni soporte del autor.
- Descargas y likes a cero en el momento del análisis: sin comunidad ni verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kabesaml/minigolfo-cauce-lexico-raiz-s101
- Repositorio Parametro golfo: https://github.com/QuijoteResearch/parametro-golfo
- Receta Cauce Léxico (PR 48): https://github.com/QuijoteResearch/parametro-golfo/pull/48
