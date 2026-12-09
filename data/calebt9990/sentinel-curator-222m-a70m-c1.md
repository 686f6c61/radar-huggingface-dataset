# calebt9990/sentinel-curator-222m-a70m-c1

## Resumen

Sentinel-Curator-222M-A70M-C1 es un modelo de clasificación de calidad de datos de preentrenamiento desarrollado por el usuario calebt9990. No es un modelo generativo: se trata de un regresor de 5 ejes que puntúa cualquier documento en una escala de 0 a 10 en las dimensiones `reasoning_depth`, `knowledge_importance`, `procedural_transfer`, `signal_density` y `overall_iq_utility`. Deriva del backbone causal pretreinado SentinelLooped-MoE-222M-A70M, al que se le ha eliminado la cabeza `lm_head`, se le ha preservado la atención causal y se le ha añadido una cabeza de regresión `concat[masked_mean, last_nonpad]`.

El modelo resuelve un problema concreto en pipelines de curación de datos: filtrar y priorizar documentos de alta calidad para el preentrenamiento de modelos de lenguaje. Con 222,5 millones de parámetros totales y 70 millones activos (arquitectura MoE con transformer en bucle), ofrece un equilibrio entre coste computacional y precisión de puntuación, con un throughput de 63,5 documentos por segundo en una RTX 3060 con `num_loops=3`.

Su relevancia actual radica en que compite directamente con clasificadores densos más grandes como ModernBERT-base (149M) en métricas de correlación de rango (Spearman), superándolo en detección fuera de distribución de documentos de alto valor intelectual (AUROC 0,9786 frente a 0,9638) y manteniendo una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal en bucle con mezcla de expertos (looped MoE), cabeza de regresión `concat[masked_mean, last_nonpad]` |
| Parametros totales | 222.568.389 (222,5M) |
| Parametros activos | 70M (aproximado, segun nomenclatura A70M) |
| Longitud de contexto | 3.200 caracteres por ventana (ventana de entrada documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte del backbone causal SentinelLooped-MoE-222M-A70M, una arquitectura de transformer con atención causal que aplica un esquema de "looping" (reutilización de capas en múltiples pasadas, controlado por el parámetro `num_loops`) combinado con mezcla de expertos que activa aproximadamente 70M de parámetros por token sobre un total de 222,5M. Para convertirlo en clasificador, el autor elimina la cabeza de generación `lm_head` y añade una cabeza de regresión que concatena el pooling medio enmascarado (`masked_mean`) con el último token no-padding (`last_nonpad`), produciendo cinco puntuaciones continuas por documento.

El entrenamiento se realizó como fine-tuning directo desde el backbone pretreinado, con el objetivo de regresión sobre las cinco dimensiones de calidad. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta una innovación práctica relevante: la opción `strip_latex=True` (activa por defecto) elimina preámbulos `\documentclass` y macros de fuentes `.tex` de arXiv, de modo que la ventana de 3.200 caracteres captura el abstract y la demostración en lugar de las cabeceras LaTeX. El modelo admite ejecución con `num_loops=1` (más rápido) o `num_loops=3` (más preciso).

## Capacidades

- Puntuación de calidad documental en 5 ejes independientes sobre escala 0–10: `reasoning_depth`, `knowledge_importance`, `procedural_transfer`, `signal_density` y `overall_iq_utility`.
- Regresión de ranking: produce puntuaciones continuas correlacionadas con juicios humanos y con clasificadores de referencia (Spearman frente a ModernBERT de +0,9469 en 800 documentos no vistos).
- Detección fuera de distribución de documentos de alto valor intelectual (AUROC 0,9786 en el conjunto `s1K+LIMO` frente a `pile-dedup`).
- Procesamiento por lotes con API `score_texts(docs, tok, tracks="MATH", num_loops=3)`.
- Soporte de modo rápido (`num_loops=1`, 155,5 docs/s) y modo preciso (`num_loops=3`, 63,5 docs/s).
- Limpieza automática de fuentes LaTeX de arXiv mediante `strip_latex=True`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador de regresión.
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Curación de datasets de preentrenamiento: puntuar millones de documentos web, libros o artículos y filtrar por `overall_iq_utility` para construir mezclas de alta calidad antes de entrenar un LLM, usando el modo `num_loops=1` para el primer cribado masivo.
- Filtrado de fuentes matemáticas de arXiv: con `strip_latex=True` y `tracks="MATH"`, el modelo puntúa `reasoning_depth` en abstracts y demostraciones, permitiendo seleccionar los documentos con mayor densidad de razonamiento para dominios STEM.
- Priorización de datos procedimentales: usar la dimensión `procedural_transfer` para identificar tutoriales, documentación técnica y recetas que aportan capacidad de transferencia procedimental a un modelo base.
- Detección de documentos de alto valor intelectual: emplear el AUROC de 0,9786 en OOD para separar textos tipo `s1K` o `LIMO` de volcados genéricos de `pile-dedup`, útil en pipelines de destilación de razonamiento.
- Etapa 1 de una cascada de curación: combinar con el partner `sentinel-curator-34m-a19m-c1` para un cribado rápido y barato seguido de una puntuación fina con el modelo de 222M, reduciendo el coste total de clasificación.
- Auditoría de calidad de corpus existentes: puntuar un dataset ya recolectado y generar histogramas por eje para detectar sesgos de composición (por ejemplo, exceso de `signal_density` baja) antes de reentrenar.
- Investigación sobre calidad de datos: usar las cinco puntuaciones como variables dependientes en estudios de correlación entre calidad documental y rendimiento downstream de modelos entrenados con esos datos.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación con ModernBERT-base 149M):

| Metrica | Sentinel-Curator-222M (K=3) | Sentinel-Curator-222M (K=1) | ModernBERT-base (149M) |
|---|---:|---:|---:|
| Val-1.473 Spearman ρ ↑ | +0,8989 | +0,8828 | +0,9041 |
| Val-1.473 MAE ↓ | 0,3721 | 0,4096 | 0,3776 |
| Val `reasoning_depth` ρ ↑ | +0,9205 | — | +0,9202 |
| External Pile-200 ρ ↑ | +0,9066 | +0,8898 | +0,9133 |
| Blind Human-200 vs Human ρ ↑ | +0,5803 | +0,5942 | +0,5667 |
| OOD High-IQ AUROC (s1K+LIMO vs pile-dedup) ↑ | 0,9786 | — | 0,9638 |
| OOD Spearman ρ vs ModernBERT (n=800 no vistos) ↑ | +0,9469 | — | +1,0000 |
| Throughput (RTX 3060, bs=32) | 63,5 docs/s | 155,5 docs/s | 101,7 docs/s |

El modelo queda ligeramente por debajo de ModernBERT-base en Spearman de validación (0,8989 frente a 0,9041) y en Pile-200 (0,9066 frente a 0,9133), pero lo supera en MAE de validación (0,3721 frente a 0,3776), en correlación con juicios humanos ciegos (0,5803 frente a 0,5667) y en AUROC OOD de alto valor intelectual (0,9786 frente a 0,9638). El modo K=1 sacrifica precisión a cambio de 2,4 veces más throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,45 GB solo para pesos (222,5M × 2 bytes); con overhead de activaciones y batch pequeño, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: RTX 3060 (medida de referencia del autor, 63,5 docs/s con K=3 y bs=32), RTX 4090, A100 o H100 para pipelines de alto volumen; también funciona en CPU para lotes pequeños.
- Cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4070, 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (único método documentado); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador de regresión con código personalizado es improbable que funcionen sin adaptación.
- Latencia y throughput: 63,5 docs/s en RTX 3060 con `num_loops=3` y batch 32; 155,5 docs/s con `num_loops=1`. A mayor GPU, el throughput escala aproximadamente con el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman val | AUROC OOD high-IQ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Sentinel-Curator-222M-A70M-C1 | 222,5M (70M activos) | 3.200 caracteres | 0,8989 (K=3) | 0,9786 | Apache-2.0 | Hugging Face |
| ModernBERT-base | 149M | 8.192 tokens (nativo) | 0,9041 | 0,9638 | Apache-2.0 | Hugging Face |
| Sentinel-Curator-34M-A19M-C1 | 34M (19M activos) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Frente a ModernBERT-base, el modelo de Sentinel ofrece menor tamaño de parámetros activos, mejor detección OOD de documentos de alto valor y mejor correlación con juicios humanos ciegos, a costa de una ventana de contexto expresada en caracteres (3.200) en lugar de tokens y de requerir `trust_remote_code`. El partner de 34M está pensado como etapa 1 de una cascada, no como sustituto directo.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La ventana de 3.200 caracteres es corta para documentos largos: solo se puntúa la parte inicial (tras el stripping de LaTeX), lo que puede infravalorar documentos cuya calidad se concentra al final.
- Es un regresor, no un generador: no puede explicar sus puntuaciones ni generar justificaciones; la interpretabilidad de los cinco ejes depende de la calibración del fine-tuning, no documentada.
- La correlación con juicios humanos ciegos es moderada (ρ ≈ 0,58), muy inferior a la correlación con ModernBERT (ρ ≈ 0,95): las puntuaciones son consistentes entre clasificadores pero solo parcialmente alineadas con la percepción humana.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar el repositorio antes de usarlo en producción.
- Sin datos publicados sobre composición del dataset de entrenamiento, número de tokens, sesgos demográficos o de dominio; el riesgo de sesgo hacia dominios sobrerrepresentados (matemáticas, arXiv) es plausible pero no cuantificado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sobreconfianza: puntuaciones altas en `overall_iq_utility` no garantizan que el documento sea factualmente correcto.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye "tal cual", sin garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Partner etapa 1 (34M): https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Repositorio de código y CLI Cascade: https://github.com/calebtt/sentinel-looped-moe
