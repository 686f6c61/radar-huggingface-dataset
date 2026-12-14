# ma-pmo/release-outcome-baseline

## Resumen

release-outcome-baseline es un modelo de clasificación tabular publicado por ma-pmo que predice, para una incidencia abierta de Jira, qué ocurrirá con ella en la fecha de release. Distingue tres resultados: que se resuelva a tiempo (`on_time`), que se retire del release como decisión de alcance (`moved_out`) o que se mantenga en el release pero quede sin terminar (`open`). El problema que resuelve es separar una decisión de recorte de alcance de un problema real de entrega, algo que un PMO necesita distinguir para actuar de forma distinta en cada caso.

Técnicamente no es un modelo de lenguaje: es un `HistGradientBoostingClassifier` de scikit-learn con calibración isotónica, entrenado sobre las 29 características (v1 y v2) del dataset ma-pmo/jira-release-slip. Se publican dos variantes según el horizonte temporal: 14 días y 28 días antes de la fecha de release. Los pesos se distribuyen en formato skops.

Su relevancia es acotada y práctica: sirve como línea base reproducible para analítica de gestión de proyectos sobre historial de Jira, con métricas declaradas, intervalos de confianza por bootstrap y código de entrenamiento incluido. No compite con modelos generativos ni con LLM; compite con heurísticas simples como la frecuencia de clase o el estado de progreso de la incidencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (`HistGradientBoostingClassifier` de scikit-learn) con calibración isotónica, 3 folds |
| Parámetros totales | no disponible (modelo de árboles; el número de parámetros no es una medida aplicable) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 29 características) |
| Tipos de cuantización | no aplica (no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo tabular; no procesa texto libre) |
| Licencia | CC BY 4.0 |
| Formato de pesos | skops (`outcome_k14.skops`, `outcome_k28.skops`) |
| Hiperparámetros | learning rate 0.03, 15 hojas, mínimo 200 muestras por hoja, regularización L2 1.0, 400 iteraciones |
| Pipeline | tabular-classification |
| Librería | sklearn (skops) |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador multiclase de gradient boosting implementado con `HistGradientBoostingClassifier`, con calibración isotónica posterior y validación en 3 folds. Se entrena una instancia independiente por horizonte temporal: `outcome_k14` para predicción a 14 días del release y `outcome_k28` para 28 días. La entrada son las 29 características de las versiones v1 y v2 del dataset ma-pmo/jira-release-slip, expuestas al consumidor mediante el atributo `feature_names_in_` del estimador.

Los datos de entrenamiento provienen del Public Jira Dataset (Montgomery, Lüders, Maalej; Zenodo v7), con historial de Jira de código abierto, mayoritariamente de proyectos de Red Hat y Apache. El autor indica que el repositorio es una versión adaptada del dataset original y remite a la documentación de procedencia para detallar qué se conservó, qué se descartó y qué se calculó. No se mencionan fases de RLHF ni DPO, algo que no aplica a este tipo de modelo. La reproducibilidad está soportada: el autor afirma que reentrenar con MA-PMO 0.9.0 o 0.10.0 reproduce `metrics.json` exactamente.

## Capacidades

- Clasificación tabular multiclase en tres categorías: `on_time`, `moved_out` y `open`.
- Predicción de probabilidades calibradas por clase mediante `predict_proba`, con columnas en el orden `on_time`, `moved_out`, `open`.
- Cálculo implícito de probabilidad de deslizamiento: la suma `p_moved_out + p_open` funciona como probabilidad de slip y ordena deslizamientos con PR-AUC superior a 0.93 en test, según el autor.
- Dos horizontes temporales de predicción: 14 y 28 días antes de la fecha de release.
- Integración directa con el ecosistema scikit-learn y con el cargador seguro de skops.
- Reproducibilidad del entrenamiento mediante el script `train_outcome.py` y el paquete `ma-pmo[benchmark]==0.10.0`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un modelo estrictamente tabular.

## Casos de uso

- Triaje de alcance en un PMO: dado un conjunto de incidencias abiertas a 14 días del release, el modelo separa las que probablemente se retiren (`moved_out`) de las que se quedarán sin terminar (`open`), lo que permite planificar recortes de alcance con antelación en lugar de descubrirlos en la fecha de entrega.
- Informes de riesgo de release: agregando `p_moved_out + p_open` por release o por equipo se obtiene un ranking de deslizamiento con PR-AUC superior a 0.93, útil para priorizar reuniones de seguimiento.
- Planificación de capacidad a 28 días: la variante `outcome_k28` permite estimar el volumen esperado de incidencias que no llegarán a tiempo con un mes de antelación, alimentando decisiones de reasignación de personal.
- Detección temprana de problemas de entrega frente a decisiones de producto: al distinguir `moved_out` de `open`, el equipo puede etiquetar correctamente los retrasos y evitar atribuir a falta de capacidad lo que en realidad fue un recorte deliberado de alcance.
- Automatización de dashboards de Jira: el modelo se puede ejecutar por lotes sobre exportaciones del tracker y volcar las probabilidades en un panel de control, con la ventaja de ser un artefacto pequeño y de carga rápida en comparación con un LLM.
- Línea base para experimentación interna: cualquier equipo que quiera construir un predictor propio de resultados de release puede usar este modelo como referencia y comparar sus métricas contra los valores publicados con intervalos de confianza bootstrap.
- Validación de calibración en un tracker propio: el autor recomienda comprobar la calibración sobre datos locales antes de usar el modelo en producción, lo que convierte al artefacto en una herramienta de diagnóstico de la madurez de los datos de un equipo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset ma-pmo/jira-release-slip. Los intervalos son bootstrap al 95 % sobre releases de test. Las referencias son la frecuencia de clase en train (`class prior`) y las frecuencias de clase de incidencias no iniciadas, iniciadas y en revisión (`progress`).

| k | Scorer | Log loss [IC 95 %] | Brier | Macro-F1 [IC 95 %] | PR-AUC on_time | PR-AUC moved_out | PR-AUC open |
|---|---|---|---|---|---|---|---|
| 14 | class prior | 0.859 [0.820, 0.905] | 0.494 | 0.270 [0.261, 0.278] | 0.171 | 0.681 | 0.148 |
| 14 | progress | 0.829 [0.790, 0.876] | 0.473 | 0.309 [0.295, 0.324] | 0.294 | 0.740 | 0.145 |
| 14 | este modelo | 0.715 [0.676, 0.762] | 0.410 | 0.444 [0.428, 0.463] | 0.567 | 0.857 | 0.236 |
| 28 | class prior | 0.860 [0.818, 0.913] | 0.501 | 0.266 [0.257, 0.274] | 0.218 | 0.665 | 0.117 |
| 28 | progress | 0.834 [0.791, 0.885] | 0.479 | 0.309 [0.296, 0.321] | 0.333 | 0.719 | 0.117 |
| 28 | este modelo | 0.744 [0.698, 0.804] | 0.429 | 0.415 [0.402, 0.425] | 0.600 | 0.799 | 0.119 |

Frente a `progress`, con comparación emparejada sobre los mismos releases: a k = 14, log loss −0.115 [−0.129, −0.101] y macro-F1 +0.135 [+0.115, +0.160]; a k = 28, log loss −0.090 [−0.105, −0.069] y macro-F1 +0.106 [+0.093, +0.118]. Distribución de clases en test a k = 14: 17 % `on_time`, 68 % `moved_out`, 15 % `open`.

## Requisitos de hardware

- El modelo es un artefacto skops de tamaño despreciable (el repositorio completo ocupa 0.0 GB según Hugging Face), por lo que la inferencia cabe en CPU sin requisitos de VRAM.
- No requiere GPU. Cualquier máquina capaz de ejecutar scikit-learn y pandas puede servirlo.
- Despliegue recomendado: carga con `skops.io.load` en un proceso Python, o serialización a través de un servicio de inferencia tabular propio. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de gradient boosting con 400 iteraciones y 15 hojas por árbol, la inferencia por lotes sobre miles de incidencias es viable en CPU en tiempos del orden de segundos, aunque el autor no publica cifras.
- Dependencias: `ma-pmo[benchmark]==0.10.0`, pandas, pyarrow y skops para reproducir el entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto de uso | Licencia | Métricas declaradas |
|---|---|---|---|---|---|
| release-outcome-baseline | Gradient boosting tabular (sklearn) | 3 clases + probabilidades calibradas | Resultado de una incidencia por la fecha de release, a 14 y 28 días | CC BY 4.0 | Log loss 0.715 / 0.744; macro-F1 0.444 / 0.415 |
| release-slip-baseline (ma-pmo) | Modelo tabular binario de la misma familia | Probabilidad de slip (sí/no) | Si una incidencia se desliza, sin distinguir causa | no disponible en esta ficha | no disponible en esta ficha |
| Heurística `progress` (referencia del autor) | Regla basada en estado de la incidencia | Frecuencias de clase por estado | Línea base trivial | no aplica | Log loss 0.829 / 0.834; macro-F1 0.309 / 0.309 |
| Frecuencia de clase (`class prior`) | Línea base trivial | Probabilidades constantes | Referencia inferior | no aplica | Log loss 0.859 / 0.860; macro-F1 0.270 / 0.266 |

No se dispone de información sobre otros modelos de terceros comparables en la documentación proporcionada. La comparación más informativa es interna: este modelo mejora de forma consistente a las dos líneas base publicadas por el propio autor, y su complemento natural es release-slip-baseline, que responde a la pregunta binaria de si hay deslizamiento mientras este responde a cómo se materializa.

## Limitaciones y advertencias

- La clase `open` es difícil de discriminar: su PR-AUC es 0.236 frente a una tasa base de 0.148 a k = 14, y a k = 28 no supera la tasa base (0.119 frente a 0.117). El modelo separa bien `on_time` de `moved_out`, pero no identifica de forma fiable si una incidencia sin terminar permanecerá en el release, decisión que a menudo se toma el mismo día de la entrega.
- Los datos de entrenamiento proceden de historial de Jira de código abierto, mayoritariamente de Red Hat y Apache, donde mover incidencias a una versión posterior es una práctica habitual. La calibración puede no transferirse a trackers con culturas de planificación distintas; el autor recomienda verificarla antes de usar el modelo en producción.
- El modelo predice, no explica causas. No debe interpretarse su salida como diagnóstico de por qué una incidencia se retrasa.
- No procesa texto libre ni lenguaje natural: solo acepta las 29 características tabulares del dataset para las que fue entrenado. Cualquier característica adicional o con distinta semántica invalida la predicción.
- La carga de artefactos skops requiere revisar los tipos no confiables con `get_untrusted_types` antes de confiar en el fichero, tal como indica el propio autor en el ejemplo de uso.
- Licencia CC BY 4.0: permite uso comercial con atribución. Es necesario citar al autor y conservar el aviso de licencia, y respetar las condiciones de la licencia del dataset de origen (Public Jira Dataset, también CC BY 4.0).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de benchmarks verificados de forma independiente: las métricas son declaradas por el autor y marcadas como no verificadas en el model-index.
- No se publican datos sobre sesgos demográficos ni de otro tipo; al operar sobre metadatos de incidencias, los riesgos de sesgo se trasladan a posibles patrones históricos del tracker de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/release-outcome-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/ma-pmo/jira-release-slip
- Modelo complementario binario: https://huggingface.co/ma-pmo/release-slip-baseline
- Colección MA-PMO (datasets y modelos): https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Public Jira Dataset (Zenodo v7): https://doi.org/10.5281/zenodo.15719919
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
