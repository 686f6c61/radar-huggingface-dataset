# ashrot/READit

## Resumen

READit (Rapid and Efficient Attention-based Distillation for Irregularly Sampled Light Curves) es un modelo fundacional auto-supervisado orientado a series temporales astronómicas, concretamente curvas de luz multi-banda con muestreo irregular. Lo desarrolla el autor ashrot y se distribuye bajo licencia MIT en Hugging Face, aunque a fecha de la información disponible los checkpoints preentrenados y los pesos ONNX optimizados todavía no están publicados: el propio autor indica que se subirán a finales de diciembre de 2026.

El modelo se ha preentrenado sobre aproximadamente 2,1 millones de curvas de luz del Zwicky Transient Facility (ZTF) Data Release 16. Su propuesta técnica combina "Temporal Anchoring", aumentos de datos informados por la física y autodestilación estudiante-profesor (inspirada en el paradigma DINO) para lograr una convergencia representacional rápida con un coste computacional reducido. El objetivo es servir como extractor de representaciones generalistas para tareas astronómicas posteriores (clasificación de transitorios, detección de anomalías, regresión de parámetros físicos) sin necesidad de entrenar desde cero en cada dominio.

Su relevancia radica en que las curvas de luz reales son irregulares, dispersas y multi-banda, una modalidad mal cubierta por los modelos fundacionales de texto o visión convencionales. READit propone un enfoque específico para esa modalidad con un pipeline de entrenamiento eficiente en cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención, destilación auto-supervisada estudiante-profesor (paradigma tipo DINO); detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre curvas de luz de longitud variable) |
| Tipos de cuantizacion | no disponible (se mencionan pesos ONNX optimizados, sin detallar cuantización) |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints y pesos ONNX "en finalización" según la model card) |

## Arquitectura y entrenamiento

READit es un modelo fundacional auto-supervisado para curvas de luz irregulares y multi-banda. La arquitectura se basa en mecanismos de atención (transformer) combinados con un esquema de autodestilación estudiante-profesor al estilo DINO, en el que el estudiante aprende representaciones a partir de las salidas del profesor sobre vistas aumentadas de la misma curva de luz. La model card destaca dos innovaciones: "Temporal Anchoring", que ancla la información temporal para manejar el muestreo irregular, y aumentos de datos informados por la física astronómica, que preservan la coherencia física de las curvas durante el preentrenamiento.

El preentrenamiento se realizó sobre aproximadamente 2,1 millones de curvas de luz del ZTF Data Release 16. No se dispone de información sobre el número total de tokens, la composición exacta del dataset, el número de épocas ni si hubo fases de ajuste fino supervisado o RLHF (no aplicable en este dominio). Tampoco se detallan hiperparámetros como dimensión del modelo, número de cabezas o capas. El énfasis declarado del trabajo es la eficiencia computacional: el autor afirma que el método logra una convergencia representacional rápida con un coste de cómputo reducido en comparación con enfoques fundacionales previos.

## Capacidades

- Extracción de representaciones (embeddings) de curvas de luz astronómicas irregulares y multi-banda.
- Procesamiento de series temporales con muestreo no uniforme, típico de observaciones astronómicas reales.
- Aprendizaje auto-supervisado que permite reutilizar las representaciones en tareas posteriores con pocas etiquetas (clasificación, regresión, detección de anomalías).
- Manejo de datos multi-banda (ZTF), aprovechando la información conjunta de varias bandas fotométricas.
- Aumentos de datos informados por la física integrados en el pipeline de entrenamiento.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se declaran capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Clasificación de transitorios astronómicos: usar los embeddings de READit como características de entrada para un clasificador ligero (regresión logística, MLP) que distinga supernovas, variables cataclísmicas o blazares a partir de curvas de luz ZTF, aprovechando el preentrenamiento sobre 2,1 millones de curvas para reducir la necesidad de etiquetas.
- Detección de anomalías en estudios de seguimiento: comparar la representación de una nueva curva de luz con la distribución aprendida para señalar objetos atípicos que merezcan observación adicional, un caso típico en pipelines de alerta de ZTF.
- Regresión de parámetros físicos: ajustar un cabezal de regresión sobre los embeddings para estimar magnitudes como el periodo, la amplitud o el tipo espectral de estrellas variables, reutilizando el extractor congelado.
- Búsqueda por similitud de objetos astronómicos: indexar los embeddings de un catálogo de curvas de luz y recuperar los objetos más parecidos a una consulta, útil para identificar contrapartidas o agrupar poblaciones estelares.
- Preentrenamiento y ajuste fino en nuevos surveys: inicializar un modelo de clasificación para datos de otros proyectos (por ejemplo, Rubin/LSST) partiendo de los pesos de READit, reduciendo el coste de entrenamiento desde cero.
- Investigación en aprendizaje auto-supervisado para series temporales: emplear el framework ASTRA y el esquema de destilación como referencia reproducible para experimentos con muestreo irregular.
- Priorización de alertas en pipelines en tiempo real: generar embeddings rápidos de curvas parciales para ordenar alertas por relevancia antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (por ejemplo, precisión en clasificación de ZTF, AUC en detección de anomalías ni comparaciones cuantitativas con otros modelos fundacionales de curvas de luz). El paper en arXiv está pendiente de anuncio según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se publican el número de parámetros ni el tamaño de los checkpoints.
- GPU recomendadas: no disponible. El autor menciona pesos ONNX optimizados "para runtime", lo que sugiere despliegue en CPU o GPU con ONNX Runtime, pero sin especificar modelos de GPU.
- Cabe en GPU de consumo: no se puede confirmar sin datos de tamaño; el énfasis en eficiencia computacional sugiere que el modelo es ligero, pero es una inferencia no verificada.
- Opciones de despliegue: ONNX Runtime (mencionado explícitamente en la model card); vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para una comparativa cuantitativa. Los modelos fundacionales de curvas de luz con los que READit sería comparable (por ejemplo, enfoques auto-supervisados sobre ZTF o PLAsTiCC) no aparecen en la información proporcionada, y la model card no incluye comparaciones. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| READit | no disponible | no disponible | no disponible | MIT | Checkpoints pendientes (dic. 2026) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los checkpoints preentrenados y los pesos ONNX no están publicados todavía: el repositorio no es utilizable en producción a fecha de la información disponible.
- No hay paper ni benchmarks publicados, por lo que el rendimiento real del modelo no está verificado de forma independiente.
- El preentrenamiento se limita a datos de ZTF DR16; el rendimiento en otros surveys (por ejemplo, Rubin/LSST) no está documentado y podría degradarse por diferencias de cadencia, bandas y profundidad.
- No se especifican sesgos ni limitaciones por tipo de objeto: el modelo podría estar sesgado hacia las poblaciones dominantes en ZTF.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de representaciones poco fiables para curvas con muy pocas observaciones o con muestreo extremadamente irregular.
- La licencia MIT permite uso comercial sin restricciones, pero al no haber pesos publicados no se puede verificar el cumplimiento de posibles términos de los datos de ZTF subyacentes.
- El modelo no es de propósito general: no sirve para tareas de texto, visión ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ashrot/READit
- Código fuente (framework ASTRA): https://github.com/TorshaMajumder/astra
- Paper en arXiv: enlace pendiente de actualización según el autor (no disponible)
