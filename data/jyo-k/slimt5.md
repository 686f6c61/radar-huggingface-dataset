# Jyo-K/SlimT5

## Resumen

SlimT5 es una familia de clasificadores de código derivados de CodeT5-small, desarrollada por Jyo-K (Jyotirmoy Konwar) para la competición de herramientas de clasificación de código NLBSE'27. El modelo resuelve dos tareas simultáneas sobre funciones de código: detección de vulnerabilidades y detección de deuda técnica auto-admitida (SATD, *self-admitted technical debt*), es decir, comentarios donde el propio desarrollador reconoce un atajo o trabajo pendiente.

Cada checkpoint es un encoder CodeT5-small de 4 bloques con tokenizador BPE a nivel de byte de 32k vocabulario y una cabeza sigmoide de dos salidas. La innovación principal es la compresión estructurada: los modelos podados conservan las top `f` neuronas FFN (de 2048) y las top `h` cabezas de atención (de 8) por bloque, seleccionadas por importancia de Taylor de primer orden, seguidas de 3 épocas de recuperación. El modelo enviado a competición (`L4_prune_f512_h8_s0`) tiene 22,9M de parámetros y alcanza un F1 medio de 0,9376 en el split público de validación.

La relevancia actual radica en su eficiencia: frente al modelo sin podar de 29,2M de parámetros, la versión comprimida reduce el coste computacional de 116.650 a 58.354 GFLOPs y el tiempo de ejecución de 23,8 s a 19,0 s en una T4, manteniendo un F1 prácticamente idéntico. Está pensado como herramienta de análisis estático ligera y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CodeT5-small) de 4 bloques, podado estructurado, con cabeza sigmoide de 2 salidas |
| Parametros totales | 22,9M (modelo enviado `L4_prune_f512_h8_s0`); rango de la familia: 20,8M–29,2M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el config expone `max_len`, pero no se indica su valor en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y `head.pt`; la model card reporta inferencia en fp16) |
| Idiomas soportados | No disponible (tokenizador BPE a nivel de byte de 32k, orientado a código) |
| Licencia | Apache 2.0 |
| Formato de pesos | `encoder/model.safetensors` (encoder) + `head.pt` (cabeza de clasificacion) + tokenizer |

## Arquitectura y entrenamiento

La arquitectura parte de CodeT5-small, un encoder Transformer de 4 bloques. Sobre esa base se aplica poda estructurada: en cada bloque se conservan las top `f` neuronas de la capa feed-forward (de 2048) y las top `h` cabezas de atención (de 8), seleccionadas por importancia de Taylor de primer orden. Tras la poda se realizan 3 épocas de recuperación. El tokenizador es un BPE a nivel de byte de 32k vocabulario específico del dominio, idéntico en todas las ejecuciones. La cabeza de clasificación es una sigmoide de dos salidas (vulnerabilidad y SATD) con umbrales de decisión ajustados sobre el split de desarrollo tras la exportación.

El entrenamiento se realizó sobre el dataset `NLBSE/nlbse27-code-comment-classification`, derivado de MADE-WIC, con un split de validación pública de 30.655 funciones. La model card documenta variantes con 6 épocas, EMA de pesos, label smoothing 0,1 y self-knowledge distillation para la recuperación de los modelos más agresivamente podados. La selección de checkpoint, umbrales y modelo se hizo sobre el split de desarrollo retenido.

## Capacidades

- Clasificación multi-tarea de funciones de código: detección de vulnerabilidades y detección de SATD en una sola pasada.
- Salida de dos probabilidades independientes mediante sigmoide, con umbrales de decisión configurables por tarea.
- Procesamiento de código fuente a nivel de función con tokenizador BPE de dominio.
- Inferencia eficiente en fp16 sobre GPU de consumo (validado en Kaggle T4).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües de código: no documentadas explícitamente en la información disponible.

## Casos de uso

- Análisis estático en CI/CD: integrar el clasificador en pipelines para marcar funciones con posible vulnerabilidad o SATD antes del merge, con un coste de 58.354 GFLOPs por el split completo y 19 s en una T4.
- Auditoría de deuda técnica: detectar comentarios SATD en bases de código legacy para priorizar refactorizaciones, aprovechando la cabeza dedicada y sus umbrales ajustados.
- Triaje de revisiones de código: preclasificar funciones candidatas a revisión manual de seguridad, reduciendo el volumen que llega a los revisores humanos.
- Monitorización de repositorios: ejecutar el modelo periódicamente sobre nuevos commits para generar alertas tempranas de vulnerabilidades introducidas.
- Investigación en NLBSE: usar los checkpoints como baseline reproducible para la competición de clasificación de código, con resultados públicos documentados.
- Despliegue en hardware modesto: servir el modelo en una única GPU de consumo o incluso CPU para equipos pequeños, dado su tamaño de 22,9M de parámetros.
- Estudio de compresión de modelos: emplear la familia de checkpoints podados como referencia para investigar poda estructurada y recuperación en modelos de código.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split público de validación (30.655 funciones, Kaggle T4, fp16):

| Run | Parametros | FFN | Cabezas | Dev F1 | Public F1 | Runtime (s) | GFLOPs |
|---|---|---|---|---|---|---|---|
| **L4_prune_f512_h8_s0** (enviado) | 22,9M | 512 | 8 | 0,9353 | 0,9376 | 19,0 | 58.354 |
| L4_prune_f512_h8_e6_s0 | 22,9M | 512 | 8 | 0,9353 | 0,9383 | 18,9 | 58.354 |
| L4_prune_f512_h6_s0 | 21,9M | 512 | 6 | 0,9330 | 0,9366 | 16,1 | 48.639 |
| L4_prune_f512_h4_s0 | 20,8M | 512 | 4 | 0,9276 | 0,9317 | 13,4 | 38.923 |
| L4_prune_f1024_h8_s0 | 25,0M | 1024 | 8 | 0,9341 | 0,9374 | 20,4 | 77.786 |
| L4_pretrained_s0 (sin podar) | 29,2M | 2048 | 8 | 0,9329 | 0,9378 | 23,8 | 116.650 |

Puntuación de competición del modelo enviado: 0,9549, frente a 0,9501 del modelo sin podar de 4 bloques y 0,730 del baseline CodeBERT. La fórmula es `0,6 × F1 medio + 0,2 × max((1000 − runtime_s)/1000, 0) + 0,2 × max((3e6 − GFLOPs)/3e6, 0)`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 para los 22,9M de parámetros del encoder más la cabeza; el repo completo ocupa 1,4 GB por incluir múltiples ejecuciones.
- GPU recomendadas: cualquier GPU con soporte fp16; validado en Kaggle T4. A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 4090, RTX 3060, T4) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga mediante `flib.load_run` del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (es un clasificador con cabeza personalizada, no un modelo generativo estándar).
- Latencia y throughput: 19,0 s para 30.655 funciones en una T4 en fp16, es decir, aproximadamente 1.613 funciones por segundo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimT5 (L4_prune_f512_h8_s0) | 22,9M | No disponible | 0,9376 | Apache 2.0 | Hugging Face + GitHub |
| CodeT5-small sin podar (4 bloques) | 29,2M | No disponible | 0,9378 | Licencia propia de Salesforce | Hugging Face |
| CodeBERT baseline | No disponible | No disponible | 0,730 (score competicion) | No disponible | Hugging Face |

La comparativa se limita a los datos reportados en la model card; no se dispone de resultados de otros clasificadores de vulnerabilidad o SATD en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario multi-tarea, no un modelo generativo: no puede explicar sus decisiones ni generar parches.
- El F1 reportado se mide sobre un único split público; el rendimiento en otros dominios o lenguajes de programación no está documentado.
- Los modelos marcados con † se entrenaron sobre todo el split de train con umbrales ajustados en el split público, por lo que su F1 es optimista y no comparable.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; los umbrales deben recalibrarse por dominio.
- Sesgos conocidos: no documentados en la información disponible; el dataset deriva de MADE-WIC y puede heredar sus sesgos de anotación.
- La licencia Apache 2.0 aplica al modelo, pero los pesos derivan de CodeT5-small de Salesforce, que tiene su propia licencia; conviene revisar ambas para uso comercial.
- El dataset de entrenamiento no se incluye en el repositorio.
- La carga requiere el código de `final/flib.py` del repositorio GitHub; no es un `AutoModelForSequenceClassification` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jyo-K/SlimT5
- Repositorio de código: https://github.com/JyotirmoyKonwar/SlimT5
- Paper (manuscrito): https://github.com/JyotirmoyKonwar/SlimT5/blob/main/manuscript/main.pdf
- Código de carga: https://github.com/JyotirmoyKonwar/SlimT5/blob/main/final/flib.py
- Ejemplo de inferencia: https://github.com/JyotirmoyKonwar/SlimT5#using-the-model
- Licencia: https://github.com/JyotirmoyKonwar/SlimT5/blob/main/LICENSE
- Modelo base: https://huggingface.co/Salesforce/codet5-small
