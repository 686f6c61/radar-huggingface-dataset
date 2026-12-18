# calabasita/sentinelops-model

## Resumen

SentinelOps AI (`v2`) es un modelo de detección de anomalías no supervisada combinado con un bandido contextual LinUCB para la auto-reparación autónoma de APIs. Lo desarrolla el usuario `calabasita` y se publica en Hugging Face con la librería `scikit-learn` y pesos en formato `joblib`. No es un modelo de lenguaje: es un pipeline clásico de machine learning compuesto por un Isolation Forest con reducción de dimensionalidad PCA y un agente de reinforcement learning basado en LinUCB.

El sistema resuelve dos problemas acoplados: identificar tráfico anómalo (por ejemplo, ataques DDoS) frente a tráfico legítimo, y seleccionar acciones de mitigación de forma adaptativa. Su relevancia radica en que combina detección no supervisada con decisión secuencial, un patrón habitual en operaciones MLOps para sistemas expuestos a tráfico variable. El modelo se entrenó con 2000 muestras sintéticas y se validó con 500 muestras etiquetadas, alcanzando un F1 de 0,9767 en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Isolation Forest + PCA (detección) y LinUCB contextual bandit (decisión) |
| Parametros totales | no disponible (modelo basado en árboles y regresión lineal, sin recuento de parámetros publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato `joblib`, sin cuantización publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

La componente de detección es un Isolation Forest no supervisado con reducción previa mediante PCA. Los hiperparámetros se optimizaron con Optuna mediante validación cruzada de 3 folds sobre F1, obteniendo `n_estimators = 258`, `contamination = 0.04156435359120483` y `max_samples = 0.4083507883752534`. Las etiquetas (`ddos` como ataque; `normal` y `black_friday` como legítimos) se usaron únicamente para seleccionar y validar el modelo, nunca para ajustar el Isolation Forest.

La componente de decisión es un bandido contextual LinUCB que aprende qué acción de mitigación aplicar según el contexto observado. El entrenamiento se realizó sobre datos sintéticos: 2000 muestras de entrenamiento y 500 de test. La recompensa acumulada del warm-start de RL fue de 1913,0. No se dispone de información sobre el número de tokens, composición del dataset ni procesos de RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Detección no supervisada de anomalías en tráfico de API mediante Isolation Forest.
- Reducción de dimensionalidad con PCA como preprocesado del detector.
- Clasificación binaria implícita entre tráfico legítimo y anómalo (ataques tipo DDoS).
- Selección adaptativa de acciones de mitigación mediante LinUCB contextual bandit.
- Aprendizaje por refuerzo con warm-start y recompensa acumulada registrada.
- Integración con pipelines MLOps basados en scikit-learn y serialización joblib.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Detección de ataques DDoS en APIs públicas: el Isolation Forest puntúa cada petición y marca como anómala la fracción definida por `contamination` (≈4,16 %), permitiendo bloquear tráfico malicioso con una tasa de falsos positivos de 0,0 sobre el conjunto de test.
- Auto-reparación de endpoints: el bandido LinUCB selecciona acciones de mitigación (por ejemplo, limitar tasa, activar caché o escalar instancias) según el contexto de tráfico y aprende de la recompensa obtenida.
- Protección de campañas de alto tráfico legítimo: el modelo distingue tráfico `black_friday` de ataques `ddos`, evitando bloquear picos de demanda legítima.
- Monitorización continua en producción: al ser un pipeline scikit-learn serializado en joblib, puede cargarse en servicios Python para inferencia en línea con baja latencia.
- Enrutado adaptativo de peticiones: el agente puede decidir entre servir, limitar o derivar peticiones en función del contexto, optimizando la recompensa acumulada.
- Integración en plataformas MLOps: el modelo puede registrarse, versionarse y desplegarse como artefacto joblib dentro de flujos de CI/CD y monitorización de deriva.
- Simulación y evaluación de políticas: el componente LinUCB permite comparar políticas de mitigación en entornos sintéticos antes de desplegarlas en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Version | v2 |
| Entrenado en | 2026-12-18 15:12:03 UTC |
| Muestras de entrenamiento / test | 2000 / 500 |
| Precision | 1,0 |
| Recall | 0,9545 |
| F1 | 0,9767 |
| Tasa de falsos positivos (tráfico legítimo marcado) | 0,0 |
| Silhouette (no supervisado, complementario) | 0,7973 |
| Davies-Bouldin (no supervisado, complementario) | 0,3421 |
| Recompensa acumulada del warm-start de RL | 1913,0 |
| F1 del modelo campeón en el mismo test | 0,8333 |

Los resultados proceden de datos sintéticos y de un conjunto de test de 500 muestras, por lo que su generalización a tráfico real no está validada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un Isolation Forest de 258 árboles con PCA y un bandido LinUCB, el modelo es ligero y se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia.
- Cabe en cualquier equipo consumer: sí, en CPU convencional, dado el tamaño reducido del artefacto joblib.
- Opciones de despliegue: servicio Python con scikit-learn y joblib; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo combina detección no supervisada con un bandido contextual para auto-reparación de APIs, una categoría para la que no se ofrecen alternativas en la documentación disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentinelOps AI v2 | no disponible | no aplica | F1 0,9767 (test sintético) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en tráfico real de producción no está validado.
- El conjunto de test es pequeño (500 muestras), lo que limita la fiabilidad estadística de las métricas reportadas.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos conocidos ni riesgos de alucinación, al no ser un modelo generativo.
- El umbral de anomalía depende de `contamination ≈ 0,0416`; cambios en la distribución del tráfico pueden requerir reentrenamiento.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere que los artefactos pueden no estar disponibles o ser de tamaño despreciable.
- No hay información sobre idiomas, contexto ni cuantización, al no aplicar a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calabasita/sentinelops-model
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
