# Daemons-Q/qsh-satellite-opssat-ad

## Resumen

El OPS-SAT segment anomaly detector es un clasificador tabular de anomalías en telemetría de satélites, publicado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación cuánticamente segura. El modelo resuelve una tarea concreta: clasificar segmentos de telemetría del CubeSat OPS-SAT de la ESA como normales o anómalos, a partir de 18 características por segmento más una columna de metadatos de muestreo. No es un modelo de lenguaje ni un transformer: es un conjunto de árboles con gradient boosting exportado a ONNX.

El interés del modelo es metodológico más que de escala. Se publica como modelo en texto plano para el caso de uso de comunicaciones por satélite dentro de una demo mayor de privacidad y criptografía post-cuántica, y su valor está en la trazabilidad: reproduce exactamente el modelo de scikit-learn sobre la partición de test del benchmark OPS-SAT-AD, con métricas medidas y comparadas contra las 30 líneas base publicadas por Ruszczak et al. en Scientific Data (2025). El repositorio ocupa 0,0 GB y el entrenamiento declarado tarda 7,1 segundos de reloj.

La relevancia actual es acotada: sirve como pieza reproducible de un pipeline de detección de anomalías en telemetría y como ejemplo de exportación ONNX verificable en navegador mediante onnxruntime-web. No debe confundirse con el modelo Telemanom del mismo ecosistema, que aborda una tarea distinta (predicción) y cuyas cifras no son comparables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árboles con gradient boosting (exportado a ONNX) |
| Parámetros totales | no disponible (modelo tabular, sin recuento de parámetros publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular por segmento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entradas | 19 características (18 por segmento publicadas más columna `sampling`) |
| Tarea | Clasificación tabular de segmentos (anómalo / normal) |
| Tamaño del repositorio | 0,0 GB |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo es un conjunto de árboles con gradient boosting sobre características tabulares, no una red neuronal ni un transformer. Se entrena sobre la tabla de características por segmento del dataset OPS-SAT-AD: 2.123 segmentos anotados de telemetría procedentes de 9 canales del CubeSat OPS-SAT de la ESA, con un 20,4 % de segmentos anómalos. Cada segmento se describe con 18 características publicadas más una columna de metadatos (`sampling`), y se respeta la partición train/test original del benchmark: 1.594 segmentos de entrenamiento y 529 de test. El entrenamiento declarado consume 7,1 segundos de reloj.

La innovación técnica no está en el algoritmo sino en la reproducibilidad del artefacto. El grafo ONNX publicado reproduce el modelo de scikit-learn sobre la partición de test, de modo que la accuracy registrada (0,9660) coincide con la del modelo original, y la re-puntuación en navegador con onnxruntime-web reproduce esa misma cifra. La model card documenta un incidente de precisión: una versión anterior de la evaluación redondeaba cada característica a 6 decimales, lo que invertía 8 de las 529 decisiones y bajaba la métrica a 0,9509; el texto aclara que la causa era el redondeo del muestreo de evaluación, no la exportación. La partición del benchmark es aleatoria estratificada, no temporal, lo que condiciona la interpretación de todas las métricas.

## Capacidades

- Clasificación binaria de segmentos de telemetría de satélite como anómalos o normales.
- Procesamiento de 19 características tabulares por instancia (18 features publicadas más `sampling`).
- Inferencia en navegador mediante onnxruntime-web, con re-puntuación verificada sobre la partición de test.
- Exportación ONNX que reproduce fielmente el modelo de scikit-learn de origen.
- Integración en pipelines de orquestación con etiquetas de seguridad cuántica y preservación de privacidad del proyecto QSMPC-QKD-QHE-AI-Hybrid (aunque el modelo en sí se publica en texto plano y ningún camino de código lo evalúa cifrado).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular puro.

## Casos de uso

- Monitorización de telemetría de CubeSats: el modelo clasifica segmentos de los 9 canales de OPS-SAT y marca los anómalos, adecuado porque se entrenó exactamente sobre ese corpus y su partición de referencia.
- Detección de anomalías en pipelines de operaciones: se puede insertar como etapa de scoring por segmento en un sistema de alertas, dado su coste de inferencia mínimo y su formato ONNX portable.
- Validación de modelos en el navegador: la re-puntuación con onnxruntime-web permite verificar que el artefacto exportado coincide con el modelo original antes de desplegarlo, útil en auditorías de reproducibilidad.
- Docencia y reproducción de benchmarks: al ser un corpus pequeño con licencia CC-BY-4.0, el test completo se puede redistribuir junto a los pesos, lo que facilita comparar implementaciones contra las 30 líneas base publicadas.
- Prueba de concepto de orquestación cuánticamente segura: sirve como componente de clasificación en la demo QSMPC-QKD-QHE-AI-Hybrid para ilustrar cómo se integra un modelo de texto plano en un flujo con requisitos de privacidad.
- Referencia para comparación de algoritmos tabulares: sus métricas medidas (AUC PR 0,9681, F1 0,9189) permiten situar variantes de gradient boosting frente a FCNN, XGBOD y RF+ICCS en el mismo split.
- Prototipado de detección de anomalías en series de telemetría antes de invertir en modelos más costosos: el entrenamiento de 7,1 segundos permite iterar rápido sobre ingeniería de características.

## Benchmarks y rendimiento

Métricas medidas en la partición de test del benchmark OPS-SAT-AD (529 segmentos):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9660 |
| AUC PR | 0,9681 |
| AUC PR de línea base | 0,2136 |
| AUROC | 0,9882 |
| F1 | 0,9189 |
| Tasa de anomalías en test | 0,2136 |
| Número de características | 19 |
| Segmentos de test | 529 |
| Segmentos de entrenamiento | 1.594 |
| Tiempo de reloj | 7,1 s |

Comparación con las líneas base publicadas por Ruszczak et al. (Scientific Data 12, 2025) sobre el mismo split:

| Modelo | AUC PR | F1 | MCC |
|---|---|---|---|
| FCNN (mejor de 30) | 0,979 | 0,946 | 0,932 |
| XGBOD | 0,975 | no disponible | no disponible |
| RF+ICCS | 0,963 | no disponible | no disponible |
| Este modelo | 0,9681 | 0,9189 | no disponible |

El modelo no supera el techo publicado (0,979 de FCNN) y queda por debajo de XGBOD en AUC PR, aunque por encima de RF+ICCS. La model card advierte que la métrica objetivo es AUC PR y que el F1 se muestra junto a ella porque el agregado puede parecer saludable sin serlo para la clase minoritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, del orden de megabytes; el repositorio completo ocupa 0,0 GB y el modelo es un conjunto de árboles, no una red neuronal.
- GPU recomendadas: no requiere GPU; la inferencia puede ejecutarse en CPU. Cualquier GPU consumer sirve si se desea acelerar, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en entornos sin GPU, incluidos navegadores.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), onnxruntime-web en navegador, y cualquier runtime compatible con ONNX. No aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no publicados. El único dato temporal es el entrenamiento (7,1 s de reloj); la inferencia por segmento es de coste despreciable dado el tamaño del artefacto.

## Comparativa con modelos similares

| Modelo | Tipo | AUC PR | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (OPS-SAT segment AD) | Gradient boosting tabular, ONNX | 0,9681 | 0,9189 | CC-BY-4.0 | Hugging Face |
| FCNN (Ruszczak et al.) | Red neuronal, línea base publicada | 0,979 | 0,946 | según publicación | Referencia en paper, no en este repo |
| XGBOD (Ruszczak et al.) | Gradient boosting, línea base publicada | 0,975 | no disponible | según publicación | Referencia en paper |
| RF+ICCS (Ruszczak et al.) | Random forest, línea base publicada | 0,963 | no disponible | según publicación | Referencia en paper |
| Telemanom (satellite_comms.telemanom) | Predicción de series temporales | no comparable | no comparable | no disponible | Mismo ecosistema, tarea distinta |

La comparación con Telemanom no es válida: este modelo hace clasificación de segmentos y Telemanom hace predicción, y sus métricas se miden contra referencias distintas (las 30 líneas base del dataset frente a persistencia).

## Limitaciones y advertencias

- La partición del benchmark es aleatoria estratificada, no temporal: las métricas no miden generalización a lo largo del tiempo ni capacidad de anticipar anomalías futuras.
- El modelo se publica como prueba de concepto de investigación, no como sistema de producción; la model card lo declara explícitamente.
- No supera el techo publicado del benchmark (AUC PR 0,979 de FCNN) y queda por debajo de XGBOD.
- El modelo es de texto plano: ningún camino de código lo evalúa bajo cifrado, pese a las etiquetas de privacidad y seguridad cuántica del proyecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso externo.
- Depende de la versión 1 del dataset (registro Zenodo 12588359); la versión 2 (registro 15108715) cambia los ficheros y añade un LICENSE, por lo que la reproducibilidad exige fijar la versión.
- El redondeo de características a 6 decimales altera las decisiones (8 de 529 en la evaluación previa): cualquier re-puntuación debe preservar la precisión numérica original.
- Sin datos publicados sobre sesgos, robustez ante deriva de distribución ni comportamiento con telemetría de otros satélites distintos de OPS-SAT.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero obliga a citar a los autores del dataset y del paper; no hay restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-satellite-opssat-ad
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset en Zenodo (versión 1): https://doi.org/10.5281/zenodo.12588359
- Paper del benchmark: https://doi.org/10.1038/s41597-025-05035-3
- Dataset en Zenodo (versión 2): https://doi.org/10.5281/zenodo.15108715
