# connect4deepak/nids-model-registry

## Resumen

El modelo `nids-model-registry` es un clasificador binario de flujos de red (tráfico benigno o ataque) desarrollado por Deepak Kumar en el marco de su tesis de máster en Inteligencia Artificial en la Dublin Business School. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un clasificador tabular basado en XGBoost entrenado sobre la versión corregida del dataset público CIC-IDS2017 del Canadian Institute for Cybersecurity. El repositorio empaqueta el modelo en formato JSON nativo (sin pickle), junto con el preprocesador, los umbrales de decisión, los límites de una puerta de deriva (drift gate) de dos señales y un manifiesto con hashes SHA-256 de cada fichero.

El problema que aborda es la detección de intrusiones en red (NIDS) en pipelines DevSecOps, con un foco explícito en la generalización entre conjuntos de datos y en la estabilidad de las explicaciones. El resultado principal reportado es un macro-F1 de 0,9996 sobre el conjunto de test de CIC-IDS2017 (semilla 0), que cae a 0,535 en evaluación zero-shot sobre CSE-CIC-IDS2018. Esta brecha es precisamente el fenómeno que la puerta de deriva está diseñada para detectar.

La relevancia del artefacto es metodológica y docente más que operativa: el propio autor restringe su uso a investigación y demostración educativa, y advierte explícitamente de que no debe emplearse para proteger una red real. La licencia es "other" y la redistribución exige citar tres trabajos académicos sobre los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting sobre árboles de decisión), clasificación tabular binaria |
| Parametros totales | no disponible (no se reporta número de árboles ni profundidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de flujos de red, no secuencias de texto) |
| Tipos de cuantizacion | no aplica; el modelo se distribuye en JSON nativo de XGBoost |
| Idiomas soportados | no aplica (clasificador tabular, sin procesamiento de lenguaje) |
| Licencia | other (redistribución condicionada a citar Sharafaldin et al. 2018, Engelen et al. 2021 y Liu et al. 2022) |
| Formato de pesos | JSON nativo de XGBoost (`model/xgb_model.json`), sin pickle; preprocesador en `model/preprocessor.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost para datos tabulares, donde cada muestra corresponde a un flujo de red descrito por features derivadas del dataset CIC-IDS2017. El pipeline de preprocesamiento está serializado como números planos en `model/preprocessor.json` e incluye tres etapas: transformación logarítmica con signo, escalado estándar (standard scaler) y recorte (clip). El umbral de decisión, las métricas, los límites de la puerta y las limitaciones se almacenan en `model/model_card.json`, y los límites de la puerta de deriva de dos señales en `gate/gate_limits.json`.

El entrenamiento se realizó sobre las versiones corregidas de CIC-IDS2017, incorporando las correcciones documentadas por Engelen et al. (2021) y Liu et al. (2022) sobre errores de etiquetado y duplicados en los datasets originales. No se especifica en la información disponible el número de árboles, la profundidad máxima, la tasa de aprendizaje ni el número exacto de muestras de entrenamiento. La innovación destacable no está en la arquitectura del clasificador sino en el componente de gobernanza: una puerta de deriva de dos señales pensada para disparar alertas cuando la distribución de entrada se aleja de la de entrenamiento, y un manifiesto con SHA-256 para verificar la integridad de los artefactos en un pipeline DevSecOps.

## Capacidades

- Clasificación binaria de flujos de red en dos clases: benigno o ataque.
- Inferencia sobre features tabulares preprocesadas mediante log con signo, escalado estándar y recorte.
- Detección de deriva mediante una puerta de dos señales con límites predefinidos en `gate/gate_limits.json`.
- Verificación de integridad de artefactos mediante hashes SHA-256 en `manifest.json`.
- Serialización sin pickle (JSON nativo), lo que facilita auditoría y despliegue en entornos con restricciones de seguridad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Demostración docente de pipelines NIDS: el modelo sirve para ilustrar en un aula cómo se entrena un clasificador de intrusiones, cómo se evalúa y por qué la generalización entre datasets falla, usando las métricas reportadas como material de discusión.
- Estudio de generalización cross-dataset: comparar el macro-F1 de 0,9996 en CIC-IDS2017 con el 0,535 zero-shot en CSE-CIC-IDS2018 permite analizar el sobreajuste a la distribución de origen y el efecto de las correcciones de etiquetado.
- Evaluación de mecanismos de drift gating: la puerta de dos señales incluida permite experimentar con umbrales y señales para detectar el fallo de generalización que el propio autor documenta.
- Investigación sobre estabilidad de explicaciones: el artefacto forma parte de una tesis centrada en la estabilidad de las explicaciones de detectores de intrusiones, por lo que sirve como base reproducible para experimentos de atribución de features.
- Integración en pipelines DevSecOps como componente de laboratorio: el manifiesto SHA-256 y la ausencia de pickle permiten ensayar flujos de verificación de integridad y despliegue de artefactos de ML.
- Reproducibilidad académica: los ficheros JSON con preprocesador, umbral y métricas permiten replicar exactamente la inferencia reportada con semilla 0 sin depender de entornos opacos.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor |
|---|---|---|
| Macro-F1 (semilla 0) | CIC-IDS2017 test | 0,9996 |
| Macro-F1 zero-shot | CSE-CIC-IDS2018 test | 0,535 |

No se han publicado en la información disponible resultados adicionales de precisión, recall, AUC ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada: no aplica; XGBoost sobre datos tabulares se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica; no se reporta uso de GPU para inferencia.
- Cabe en cualquier equipo consumer: el modelo es un fichero JSON de árboles de decisión y el preprocesador son números planos.
- Opciones de despliegue: carga directa con la librería XGBoost (formato JSON nativo), integración en servicios Python, o inclusión en pipelines de datos batch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con métricas, parámetros o licencias que permitan una comparación rigurosa. Cabe señalar que este artefacto no es comparable con modelos de lenguaje ni con detectores neuronales de intrusiones, ya que se trata de un clasificador tabular XGBoost empaquetado junto con utilidades de gobernanza (drift gate y manifiesto de integridad).

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nids-model-registry | XGBoost tabular | no aplica | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso restringido por el autor a investigación y demostración educativa; explícitamente no apto para proteger una red real.
- Brecha severa de generalización: macro-F1 de 0,9996 en CIC-IDS2017 frente a 0,535 zero-shot en CSE-CIC-IDS2018, lo que indica dependencia fuerte de la distribución de entrenamiento.
- Licencia "other" con obligación de citar tres trabajos académicos para cualquier uso o redistribución; conviene revisar las condiciones completas antes de un uso comercial.
- Los datasets de origen (CIC-IDS2017 y CSE-CIC-IDS2018) han documentado errores de etiquetado y duplicados; aunque el autor parte de versiones corregidas, persisten limitaciones inherentes a los datos.
- No se reportan análisis de sesgo, calibración ni robustez frente a tráfico adversarial.
- Riesgo de falsos negativos y positivos no cuantificado más allá de las dos métricas reportadas.
- No soporta texto, idiomas ni modalidades distintas de features tabulares de flujos de red.
- La puerta de deriva detecta el fallo de generalización, pero no lo corrige; su calibración no está validada fuera del ámbito de la tesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/connect4deepak/nids-model-registry
- Sharafaldin, Lashkari y Ghorbani (2018), "Toward generating a new intrusion detection dataset and intrusion traffic characterization", ICISSP, pp. 108-116.
- Engelen, Rimmer y Joosen (2021), "Troubleshooting an intrusion detection dataset: the CICIDS2017 case study", IEEE SPW, pp. 7-12.
- Liu, Engelen, Lynar, Essam y Joosen (2022), "Error prevalence in NIDS datasets: a case study on CIC-IDS-2017 and CSE-CIC-IDS-2018", IEEE CNS, pp. 254-262.
