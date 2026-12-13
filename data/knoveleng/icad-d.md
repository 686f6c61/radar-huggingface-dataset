# knoveleng/ICAD-D

## Resumen

ICAD-D es un modelo de detección de anomalías en series temporales desarrollado por knoveleng (Quy-Anh Dang y Chris Ngo), destilado a partir del conjunto de cuatro modelos que componen ICAD, presentado en el artículo *Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison*. El modelo resuelve el problema de tener que desplegar y promediar cuatro modelos independientes para obtener una detección robusta: ICAD-D condensa ese comportamiento en una única red de 2,7 millones de parámetros.

La aproximación de ICAD es tratar la detección de anomalías como una comparación en contexto (in-context comparison): el modelo aprende a identificar qué es anómalo en relación con el contexto de la propia serie, en lugar de depender de umbrales absolutos. ICAD-D hereda ese enfoque mediante destilación, usando como objetivo una combinación de la probabilidad media de los cuatro modelos ICAD y las etiquetas reales.

Es relevante por su eficiencia extrema: 2,7M de parámetros, entrenamiento de 0,65 horas de GPU en una RTX 4090 y licencia MIT. Está pensado para escenarios zero-shot sobre series temporales multivariantes y univariantes, con resultados muy cercanos al ensemble completo de ICAD en los benchmarks TSB-AD y mTSBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales para deteccion de anomalias; no se detalla en la model card) |
| Parametros totales | 2,7 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre series temporales, no textual) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`ckpt.pt`), con `run_config.json`, `final.json` y `log.jsonl` por ejecucion |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de ICAD-D más allá de que es un modelo de 2,7M de parámetros para detección de anomalías en series temporales, entrenado mediante destilación. El modelo profesor es el ensemble de cuatro modelos de ICAD; el objetivo de destilación combina a partes iguales la probabilidad media de los cuatro modelos ICAD y las etiquetas reales (target: half the mean probability of the four ICAD models, half the labels).

El entrenamiento se realizó en dos ejecuciones independientes (`p16b` con semilla 3 y `p16d` con semilla 4), cada una de 64.000 pasos con batch de 256, lo que supone 0,65 horas de GPU en una RTX 4090 por ejecución. La inicialización parte del prior del miembro de actividad intermitente de ICAD. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Detección de anomalías en series temporales en modo zero-shot, sin reentrenamiento por serie.
- Aprendizaje en contexto: la anomalía se evalúa en relación con el contexto de la propia serie.
- Soporte de series univariantes y multivariantes (evaluado en TSB-AD-U, TSB-AD-M, TAB-U y TAB-M).
- Destilación de un ensemble de cuatro modelos en una sola red, reduciendo coste de inferencia y despliegue.
- Evaluación en cinco benchmarks distintos de detección de anomalías (TSB-AD, mTSBench, TAB).
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes; es un modelo especializado exclusivamente en series temporales.

## Casos de uso

- Monitorización de infraestructura: detectar picos y caídas anómalas en métricas de CPU, memoria, latencia o tráfico sin definir umbrales manuales, aprovechando el enfoque de comparación en contexto.
- Mantenimiento predictivo industrial: aplicar el modelo zero-shot sobre lecturas de sensores de maquinaria para identificar desviaciones respecto al comportamiento normal de cada equipo.
- Detección de fraude en transacciones: usar el modelo sobre secuencias de operaciones para señalar patrones que se alejan del contexto habitual del usuario.
- Observabilidad de aplicaciones: integrar ICAD-D en pipelines de telemetría para alertar sobre anomalías en series de métricas con bajo coste computacional (2,7M de parámetros).
- Análisis financiero: detectar movimientos anómalos en series de precios o volúmenes, con la ventaja de no requerir entrenamiento específico por activo.
- Investigación en series temporales: usar ICAD-D como baseline ligero y reproducible (semillas y configuraciones publicadas) para comparar métodos de detección de anomalías.
- Despliegue en entornos con recursos limitados: al caber en una sola GPU consumer e incluso en CPU, permite inferencia en edge o en contenedores pequeños.

## Benchmarks y rendimiento

Media de VUS-PR sobre series, con los ajustes de inferencia congelados de ICAD. ICAD-D se fijó en los splits de desarrollo y se ejecutó en los de evaluación después de la ejecución de evaluación de ICAD; es una variante posterior a la evaluación.

| Modelo | TSB-AD-U (350) | TSB-AD-M (180) | mTSBench (344) | TAB-U (184) | TAB-M (47) |
|---|---|---|---|---|---|
| ICAD (cuatro modelos) | 0,718 | 0,598 | 0,508 | 0,718 | 0,361 |
| ICAD-D (`p16b`) | 0,715 | 0,602 | 0,502 | 0,699 | 0,344 |

ICAD-D iguala o supera ligeramente al ensemble en TSB-AD-M (0,602 frente a 0,598) y queda muy cerca en el resto, con la mayor diferencia en TAB-U (0,699 frente a 0,718).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,7M de parámetros el checkpoint ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera moderna; el entrenamiento se realizó en una RTX 4090 (0,65 horas de GPU por ejecución).
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos GB de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: el código oficial del proyecto (`github.com/knoveleng/icad`) mediante `python -m tsad.cli run`; los pesos se descargan con `hf download knoveleng/ICAD-D`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | VUS-PR (TSB-AD-U) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICAD-D | 2,7M | Destilacion de ensemble, in-context | 0,715 | MIT | Hugging Face |
| ICAD (ensemble) | no disponible (cuatro modelos) | In-context comparison | 0,718 | no disponible | Hugging Face |
| Otros detectores de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara ICAD-D con el ensemble ICAD del que se destila; no se aportan comparaciones con otros métodos de detección de anomalías en la información disponible.

## Limitaciones y advertencias

- Es una variante posterior a la evaluación (post-evaluation variant): se fijó en los splits de desarrollo y se evaluó después de ICAD, por lo que debe reportarse junto a ICAD y nunca en su lugar.
- El rendimiento es ligeramente inferior al ensemble en TSB-AD-U, mTSBench, TAB-U y TAB-M; solo mejora en TSB-AD-M.
- Modelo especializado exclusivamente en series temporales: no procesa texto, imágenes ni audio, y no soporta tool calling ni agentes.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos y destilación puede heredar los sesgos del ensemble profesor.
- Riesgo de falsos positivos y negativos inherente a la detección de anomalías; los umbrales de decisión deben calibrarse por caso de uso.
- La licencia MIT permite uso comercial, pero la model card no detalla condiciones adicionales sobre los datos de entrenamiento.
- La información sobre arquitectura interna, contexto y cuantización no está disponible, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knoveleng/ICAD-D
- Modelo base ICAD: https://huggingface.co/knoveleng/ICAD
- Repositorio de código: https://github.com/knoveleng/icad
- Artículo: *Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison* (arXiv: TODO, no disponible)
