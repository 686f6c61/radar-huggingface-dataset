# knoveleng/ICAD-D

## Resumen

ICAD-D es un modelo de detección de anomalías en series temporales desarrollado por knoveleng (Quy-Anh Dang y Chris Ngo) mediante destilación de los cuatro modelos que componen ICAD, presentado en el artículo "Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison" (arXiv:2612.20787). Resuelve el problema de operar cuatro modelos independientes para la detección, ofreciendo una única red de 2,7 millones de parámetros con un rendimiento prácticamente equivalente.

El modelo emplea aprendizaje en contexto (*in-context learning*) y detección *zero-shot*: compara cada serie temporal con su propio contexto normal en lugar de depender de umbrales absolutos fijados a priori. Su relevancia actual radica en que demuestra que un detector destilado de bajo coste (0,65 horas de GPU en una RTX 4090 por ejecución de entrenamiento) puede igualar a un conjunto de cuatro modelos en benchmarks estándar como TSB-AD y mTSBench.

La ficha se basa únicamente en la información publicada en la model card; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de destilación sobre el modelo ICAD; no se detalla en la model card) |
| Parametros totales | 2,7 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`ckpt.pt`), con `run_config.json`, `final.json` y `log.jsonl` por carpeta de ejecución |

## Arquitectura y entrenamiento

ICAD-D es un modelo destilado de los cuatro miembros de ICAD. La receta de entrenamiento utiliza como profesor el prior del miembro de actividad intermitente de ICAD y define como objetivo la mitad de la probabilidad media de los cuatro modelos ICAD y la mitad de las etiquetas. Cada ejecución comprende 64.000 pasos con tamaño de lote 256, equivalentes a 0,65 horas de GPU en una única RTX 4090.

El repositorio contiene dos ejecuciones de entrenamiento independientes: `p16b/` (semilla 3) y `p16d/` (semilla 4), con la misma receta. La model card no detalla la arquitectura interna de la red, el número de tokens de entrenamiento ni la composición del conjunto de datos sintéticos empleado, más allá de la etiqueta `synthetic-data` y el uso de destilación.

## Capacidades

- Detección de anomalías en series temporales en modo *zero-shot*.
- Aprendizaje en contexto: compara cada serie con su propio contexto normal.
- Funciona como un único modelo frente a los cuatro modelos de ICAD.
- Inferencia con la configuración congelada de ICAD (detectores `f2_dist_half` y `f2_dist_half_s4` en `inference.yaml`).
- Evaluado en los benchmarks TSB-AD-U, TSB-AD-M, mTSBench, TAB-U y TAB-M.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes: es un modelo especializado en series temporales.

## Casos de uso

- Monitorización de infraestructura: detectar picos y caídas anómalos en métricas de servidores (CPU, latencia, tráfico) sin reentrenar por serie, gracias al enfoque *zero-shot* e *in-context*.
- Mantenimiento predictivo industrial: identificar lecturas anómalas en sensores de maquinaria comparando cada señal con su propio comportamiento normal histórico.
- Detección de fraude en transacciones: aplicar el modelo a series de actividad financiera para señalar patrones atípicos respecto al contexto de cada cuenta.
- Monitorización de redes y ciberseguridad: detectar volúmenes o patrones de tráfico inusuales en series de eventos de red.
- Análisis de series energéticas: localizar consumos anómalos en contadores eléctricos o de agua con un único modelo desplegado.
- Investigación en detección de anomalías: usar ICAD-D como línea base ligera (2,7M parámetros) en experimentos comparativos sobre TSB-AD o mTSBench.

## Benchmarks y rendimiento

Media de VUS-PR sobre series, con la configuración de inferencia congelada de ICAD. ICAD-D se fijó en los splits de desarrollo y se evaluó después de la ejecución de evaluación de ICAD; es una variante posterior a la evaluación y se reporta junto a ICAD, nunca en su lugar.

| Modelo | TSB-AD-U (350) | TSB-AD-M (180) | mTSBench (344) | TAB-U (184) | TAB-M (47) |
|---|---|---|---|---|---|
| ICAD (cuatro modelos) | 0,718 | 0,598 | 0,508 | 0,718 | 0,361 |
| ICAD-D (`p16b`) | 0,715 | 0,602 | 0,502 | 0,699 | 0,344 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, de la segunda semilla `p16d`) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 2,7 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: entrenamiento validado en una única RTX 4090 (0,65 horas de GPU por ejecución); inferencia viable en GPU consumer de gama media o baja.
- Cabe en GPU consumer: sí, por tamaño (2,7M parámetros), aunque no se especifican requisitos exactos.
- Opciones de despliegue: código del artículo (`github.com/knoveleng/icad`) mediante `python -m tsad.cli run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | TSB-AD-U | TSB-AD-M | mTSBench | Licencia |
|---|---|---|---|---|---|---|
| ICAD (cuatro modelos) | no disponible | In-context comparison, conjunto de 4 modelos | 0,718 | 0,598 | 0,508 | no disponible en la información |
| ICAD-D (`p16b`) | 2,7M | Destilado, modelo único | 0,715 | 0,602 | 0,502 | MIT |

No se dispone de datos de otros modelos comparables de detección de anomalías en series temporales en la información proporcionada.

## Limitaciones y advertencias

- Es una variante posterior a la evaluación de ICAD: sus resultados se reportan junto a ICAD y no como sustituto del mismo.
- El rendimiento en TAB-U (0,699 frente a 0,718) y TAB-M (0,344 frente a 0,361) es ligeramente inferior al conjunto de cuatro modelos.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de contexto o idioma; al ser un modelo de series temporales, estos conceptos no aplican de forma directa.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- El repositorio figura con 0 descargas y 0 likes y tamaño de repo de 0,0 GB en el momento de la consulta; la disponibilidad de los artefactos debe verificarse.
- Para reentrenar se requiere disponer de las cuatro ejecuciones de ICAD como profesores en `cache/train/`.

## Enlaces

- Hugging Face: https://huggingface.co/knoveleng/ICAD-D
- Modelo base ICAD: https://huggingface.co/knoveleng/ICAD
- Artículo: https://arxiv.org/abs/2612.20787
- Código: https://github.com/knoveleng/icad
