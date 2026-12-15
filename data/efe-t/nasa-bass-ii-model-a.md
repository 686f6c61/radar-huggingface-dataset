# efe-T/nasa-bass-ii-model-a

## Resumen

NASA BASS-II model_a es un modelo de regresión tabular desarrollado por el usuario efe-T que estima la velocidad de propagación de llama (mm/s) en losas de PMMA bajo condiciones de microgravedad con flujo opuesto, a partir de datos del experimento BASS-II de la NASA. El modelo se entrenó con datos experimentales reales (18 muestras físicas, 39 segmentos de flujo de aire) procedentes de la Tabla 5.1 del informe de la NASA, sin datos sintéticos.

Técnicamente es un Random Forest de 200 árboles con `min_samples_leaf=3` y `random_state=42`, exportado también como JSON portable que puede ejecutarse solo con la biblioteca estándar de Python. Las entradas son cuatro variables tabulares (`thickness_mm`, `width_cm`, `velocity_cm_s`, `initial_o2_vol_pct`) y la salida es una estimación de velocidad de propagación junto con metadatos de dominio y advertencias.

Su relevancia es metodológica más que operativa: documenta de forma transparente un flujo completo de validación cruzada agrupada por muestra física, comparación de siete candidatos, exportación reproducible y verificación de cobertura OOD. El propio autor advierte explícitamente que el modelo no es apto para certificación, decisiones operativas de seguridad contra incendios ni afirmaciones sobre extinción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), 200 árboles, `min_samples_leaf=3`, `random_state=42`, `n_jobs=2` |
| Parámetros totales | No disponible (modelo de árboles; no se reporta número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantización | No aplica; exportación en JSON portable y pipeline joblib original |
| Idiomas soportados | Inglés (metadatos y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON portable (`model.json` con scaler y arrays del bosque) y joblib (pipeline completo para auditoría) |
| Librería | scikit-learn (`sklearn`) |
| Pipeline | `tabular-regression` |
| Tamaño del repositorio | 0.0 GB (reportado por Hugging Face) |
| Entradas | `thickness_mm`, `width_cm`, `velocity_cm_s`, `initial_o2_vol_pct` |
| Salida | Velocidad de propagación estimada en mm/s, versión del modelo, dominio y advertencias |
| Material restringido | Losas de PMMA clear-cast |

## Arquitectura y entrenamiento

El modelo es un Random Forest entrenado con scikit-learn sobre datos tabulares extraídos de la Tabla 5.1 del informe BASS-II de la NASA (página impresa 57 / página PDF 65). El conjunto contiene 20 quemas de losas de PMMA, de las cuales M6 y M12 aparecen como "Not tracked"; los 39 segmentos de flujo de aire restantes pertenecen a 18 muestras físicas distintas, verificadas contra el CSV del experimento PSI. Cada celda de la tabla se comprobó contra el PDF renderizado. Las tasas reportadas fueron derivadas por los autores originales a partir de pendientes posición/tiempo de vídeo; este proyecto no afirma haber re-seguido los vídeos. No se emplearon datos sintéticos.

La selección del modelo final se realizó mediante validación cruzada anidada con cinco folds externos agrupados por muestra física y cuatro folds internos agrupados para elegir el candidato dentro de cada fold de entrenamiento. Se compararon siete candidatos (`extra_trees`, `hist_gradient_boosting`, `inverse_thickness_ridge`, `mean`, `nested_selection`, `random_forest`, `rbf_svr`, `ridge`) con peso total de entrenamiento igualado por experimento y sin búsqueda de hiperparámetros. La métrica primaria fue MAE macro por experimento; como métricas secundarias se usaron RMSE y R² sobre filas de segmento dentro de cada fold. El Random Forest fue seleccionado por MAE agrupado y una regla de estabilidad de una desviación estándar entre folds.

El modelo exportado incluye además un mecanismo de cobertura OOD (`ood.json`) que almacena 39 condiciones únicas de características, identificadores de experimento/grupo y media/desviación poblacional de entrenamiento (ddof=0). En inferencia se calcula la distancia euclídea estandarizada a la condición de entrenamiento más cercana de un grupo distinto y se marca `out_of_distribution` si supera el umbral (máximo de las distancias de referencia). El umbral se basa solo en 18 grupos, por lo que es una comprobación aproximada de cobertura, no una probabilidad calibrada de novedad ni un intervalo de incertidumbre predictiva.

## Capacidades

- Regresión tabular sobre cuatro variables físicas para estimar velocidad de propagación de llama en PMMA bajo microgravedad.
- Inferencia sin dependencias de ML: el JSON portable reproduce la evaluación float32 de los árboles usando solo la biblioteca estándar de Python, verificado contra scikit-learn en las 39 filas de origen.
- Detección de entradas inválidas: campos faltantes o extra, valores no finitos, unidades incorrectas, material no soportado y valores fuera de rango lanzan `ValueError`.
- Comprobación de cobertura OOD con aviso condicional (`out_of_distribution`, `nearest_experiment_id`) que solo se muestra cuando la condición se detecta fuera de distribución.
- Reproducibilidad completa mediante comandos (`python -m model_a.data`, `python -m model_a.train`, `python -m pytest -q tests`) y notebook de Colab ejecutado.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente un regresor tabular.

## Casos de uso

- Análisis exploratorio de propagación de llama en microgravedad: el modelo permite obtener una estimación rápida de la velocidad de propagación a partir de espesor, anchura, velocidad de flujo y oxígeno inicial, útil para comparar escenarios dentro del dominio observado (losas PMMA clear-cast).
- Docencia e investigación en ciencia de datos de pequeño tamaño muestral: sirve como ejemplo reproducible de validación cruzada agrupada por muestra física, comparación de candidatos y exportación portable sin dependencias.
- Auditoría de pipelines de ML científico: el repositorio conserva el pipeline joblib original, los informes de métricas por fold, predicciones OOF y casos de fallo, lo que facilita revisar decisiones de selección de modelo.
- Integración en herramientas de análisis de datos de laboratorio: al ejecutarse solo con la biblioteca estándar de Python, puede incrustarse en scripts de post-procesado sin instalar scikit-learn.
- Verificación de cobertura de dominio en experimentos nuevos: el mecanismo OOD avisa cuando una combinación de entradas se aleja de las 18 muestras de entrenamiento, señalando que la predicción no está respaldada por datos comparables.
- Referencia metodológica para modelos de datos pequeños: documenta explícitamente la adaptividad del investigador (comparación inicial de 5 candidatos ampliada a 7 tras inspeccionar fallos) y la ausencia de conjunto de test intacto, como ejemplo de transparencia en reportes.

## Benchmarks y rendimiento

Resultados de validación cruzada anidada agrupada por muestra física (media ± desviación estándar poblacional entre folds). Las filas de candidatos comparten los folds que seleccionan el modelo final, por lo que son resultados comparativos, no confirmación independiente de la selección. `nested_selection` estima el procedimiento de selección; no existe un conjunto de test final intacto.

| Candidato | MAE (mm/s) | RMSE (mm/s) | R² |
|---|---|---|---|
| extra_trees | 0,016862 ± 0,005360 | 0,020700 ± 0,008301 | 0,036937 ± 0,557532 |
| hist_gradient_boosting | 0,019006 ± 0,003805 | 0,025866 ± 0,010040 | -0,240459 ± 0,437544 |
| inverse_thickness_ridge | 0,015538 ± 0,006265 | 0,020783 ± 0,010625 | -0,068609 ± 1,069377 |
| mean | 0,021566 ± 0,007809 | 0,028435 ± 0,013943 | -0,331376 ± 0,328203 |
| nested_selection | 0,018556 ± 0,005184 | 0,026734 ± 0,010710 | -0,443989 ± 0,953252 |
| random_forest | 0,014971 ± 0,003429 | 0,019721 ± 0,007136 | 0,217304 ± 0,333606 |
| rbf_svr | 0,016651 ± 0,006614 | 0,025476 ± 0,011688 | -0,353513 ± 1,071644 |
| ridge | 0,017333 ± 0,004978 | 0,025616 ± 0,010743 | -0,226101 ± 0,439281 |

El Random Forest obtiene el mejor MAE (0,014971 mm/s) y el mejor R² (0,217304) entre los candidatos. El R² medio anidado es negativo y solo hay 18 muestras, lo que limita sustancialmente la generalización. No se reportan intervalos de incertidumbre calibrados ni afirmaciones de significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un Random Forest tabular de 200 árboles que se ejecuta en CPU.
- GPU recomendadas: ninguna; el entrenamiento y la evaluación se realizaron en CPU de Google Colab mediante Colab CLI.
- Cabe en cualquier equipo consumer: la inferencia en JSON portable solo requiere la biblioteca estándar de Python; el pipeline joblib requiere scikit-learn con versiones fijadas.
- Opciones de despliegue: script Python con `model_a.inference.predict_model_a` sobre `model.json`; carga opcional del pipeline joblib para auditoría; ejecución del notebook de Colab para reproducir el entrenamiento.
- Latencia y throughput estimados: no disponible (no se reportan medidas de latencia; el modelo es de tamaño reducido y la inferencia es prácticamente instantánea en CPU, pero no hay cifras publicadas).
- Almacenamiento: repositorio de 0.0 GB según Hugging Face.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresión tabular de velocidad de propagación de llama en microgravedad sobre datos BASS-II). Los siete candidatos comparados internamente (`extra_trees`, `hist_gradient_boosting`, `inverse_thickness_ridge`, `mean`, `rbf_svr`, `ridge`) se detallan en la sección de benchmarks.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es apto para certificación, decisiones operativas de seguridad contra incendios, afirmaciones sobre extinción ni puntuaciones arbitrarias de peligro.
- Tamaño muestral muy reducido: 18 muestras físicas y 39 segmentos; el R² medio anidado es negativo, lo que indica generalización pobre fuera de los folds de entrenamiento.
- Adaptividad del investigador: la comparación inicial de 5 candidatos se amplió a 7 tras inspeccionar fallos; la validación cruzada anidada no elimina esta adaptividad y todos los resultados siguen siendo exploratorios.
- No existe conjunto de test final intacto; las métricas de los candidatos comparten folds y no constituyen confirmación independiente de la selección.
- La comprobación OOD se basa en 18 grupos y no es una probabilidad calibrada de novedad ni un intervalo de incertidumbre predictiva; superar la comprobación no garantiza predicciones fiables.
- El oxígeno inicial es un proxy medido antes de la combustión del oxígeno cambiante durante la quema; la geometría e historia de combustión no modeladas confunden las estimaciones.
- Material restringido a losas PMMA clear-cast; el número de caras en combustión, el oxígeno final y la duración de la quema están excluidos como entradas.
- Las tasas reportadas provienen de pendientes posición/tiempo derivadas por los autores originales a partir de vídeo; este proyecto no re-rastreó los vídeos.
- Solo se admite inglés en metadatos y documentación; no hay soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor sobre idoneidad operativa siguen aplicando.
- Solo deben cargarse ficheros pickle/joblib de fuentes de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/efe-T/nasa-bass-ii-model-a
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
