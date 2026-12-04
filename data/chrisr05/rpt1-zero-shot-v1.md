# ChrisR05/rpt1-zero-shot-v1

## Resumen

rpt1-zero-shot-v1 es un checkpoint de investigación publicado por el usuario ChrisR05 que continúa el preentrenamiento de SAP RPT-1-OSS, un modelo transformer orientado a datos tabulares. El objetivo declarado es reforzar el comportamiento zero-shot tanto en clasificación como en regresión, de modo que el modelo pueda predecir sobre tablas sin filas de contexto etiquetadas. Se distribuye como un experimento reproducible, con pesos, estado del optimizador y configuración de ejecución empaquetados en checkpoints inmutables.

El entrenamiento introduce dos mecanismos diferenciales. En clasificación, cada lote incluye filas de esquema sintéticas (una por clase declarada) que transportan el nombre e identificador de clase mediante un placeholder aprendido más el embedding de la cabecera de columna. En regresión zero-shot, el modelo opera sin filas de contexto y predice asinh del objetivo, decodificado con sinh, usando una pérdida Huber con delta 1 en el espacio transformado para acotar el gradiente de valores atípicos.

La relevancia es acotada pero clara para quien investiga modelos tabulares: muestra cómo inyectar vocabulario de clases en el propio esquema de la tabla y cómo estabilizar la regresión zero-shot con transformaciones monotónicas y pérdidas robustas. No hay evidencia publicada de mejoras de precisión ni de seguridad; el autor lo presenta explícitamente como un experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares (continuación de SAP RPT-1-OSS); detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el contexto operativo es el conjunto de filas de la tabla de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto de cabeceras y nombres de clase se codifica con un codificador de texto congelado, presumiblemente multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (state dict con pesos, estado AdamW, RNG y posición global de tabla); bundle de inferencia en `assets/source/rpt_zero_shot_bundle.zip` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAP RPT-1-OSS, un transformer diseñado para aprendizaje sobre tablas que combina embeddings de cabeceras de columna con codificación de celdas. Esta versión aplica continued-pretraining sobre el dataset `mlfoundations/t4-full`. Cada lote del optimizador contiene 256 tablas T4 muestreadas de forma independiente: 128 normales y 128 en modo zero-shot.

En clasificación zero-shot, el modelo recibe una fila sintética por cada clase declarada; esa fila lleva el nombre y el ID de la clase, y todas sus celdas de features usan el mismo placeholder aprendido más el embedding de la cabecera de columna. No son ejemplos recuperados ni etiquetados, sino filas de esquema. En regresión zero-shot no se aportan filas de contexto: el modelo predice asinh del objetivo y se decodifica con sinh, con pérdida Huber (delta 1) en el espacio transformado; la regresión ordinaria mantiene la MSE con recorte del modelo original.

La infraestructura de entrenamiento incorpora un servicio global de datos en segundo plano, lecturas concurrentes, codificación de texto congelada por lotes, transferencias pinned y recomputación de activaciones reducida. Los checkpoints son inmutables y guardan pesos, estado AdamW, posición de tabla y RNG, progreso de warm-up, baseline y el identificador de ejecución de W&B, lo que permite migrar desde el checkpoint v1 verificado. La migración de objetivo queda registrada en la procedencia del checkpoint. Las revisiones de código y de modelo fuente están fijadas en el README del repositorio.

## Capacidades

- Predicción tabular zero-shot en clasificación: admite clases no vistas en entrenamiento declaradas por nombre e ID en filas de esquema.
- Predicción tabular zero-shot en regresión: sin filas de contexto, mediante transformación asinh/sinh del objetivo.
- Predicción tabular con contexto (few-shot implícito por filas de la tabla de entrada), heredada del modelo base.
- Codificación de texto de cabeceras y nombres de clase mediante codificador congelado.
- Clasificación multiclase con vocabulario de clases declarado en la propia tabla.
- Inferencia reproducible vía `rpt_zero.inference.Predictor.from_hub(...)` con el bundle incluido.
- Reanudación exacta de entrenamiento desde checkpoint (pesos, optimizador, RNG, posición de tabla).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación de registros sin etiquetas históricas: el modelo recibe la tabla con una fila de esquema por clase y predice la etiqueta de cada fila, útil cuando aparece una taxonomía nueva y no hay ejemplos etiquetados.
- Enriquecimiento de tablas de CRM o ERP: clasificar columnas o registros nuevos (por ejemplo, tipo de incidencia o categoría de cliente) declarando las clases en el esquema, sin reentrenar.
- Regresión zero-shot sobre series tabulares nuevas: estimar una magnitud continua (importe, duración, consumo) en una tabla sin filas de contexto, aprovechando la predicción en espacio asinh para targets con cola larga.
- Detección de valores atípicos en objetivos sesgados: la pérdida Huber en espacio transformado limita la influencia de outliers, lo que resulta útil en dominios financieros o de sensores con distribuciones asimétricas.
- Evaluación comparativa de modelos tabulares: el bundle y los manifiestos de evaluación permiten reproducir puntuaciones CARTE y comparar contra el modelo base con métricas directamente comparables.
- Investigación sobre inyección de vocabulario de clases en esquemas: sirve como banco de pruebas para estudiar cómo afecta el formato de las filas de esquema al rendimiento zero-shot.
- Integración en pipelines de datos por lotes: al ser un checkpoint PyTorch con inferencia empaquetada, se puede ejecutar en jobs programados para puntuar tablas periódicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las puntuaciones de predicción CARTE siguen siendo directamente comparables antes y después del cambio de objetivo, y que los manifiestos de evaluación contienen índices de filas y vocabulario de clases, pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 3,4 GB, lo que sugiere que los pesos en precisión nativa caben en GPUs consumer con 8-12 GB, pero no se confirma el tamaño real del modelo.
- GPU recomendadas: no disponibles; por tamaño de repositorio, una RTX 3090 o RTX 4090 sería suficiente para pesos en FP16/BF16, y A100/H100 para lotes grandes.
- Cabe en GPU consumer: probablemente sí en GPUs con 12 GB o más, sujeto a verificación del tamaño real de los pesos y del codificador de texto congelado.
- Opciones de despliegue: inferencia vía `rpt_zero.inference.Predictor.from_hub(...)` con el bundle incluido y los pins de entorno del runner; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo es tabular, no generativo de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rpt1-zero-shot-v1 | no disponible | filas de tabla | Tabular zero-shot con filas de esquema | Apache 2.0 | Hugging Face (ChrisR05) |
| SAP/sap-rpt-1-oss | no disponible | filas de tabla | Tabular, modelo base | no disponible en la informacion | Hugging Face (SAP) |
| TabPFN (versiones previas) | no disponible | filas de tabla | Prior-fitted networks para clasificación tabular | no disponible en la informacion | Repositorio público |
| TabICL | no disponible | filas de tabla | Transformer tabular con in-context learning | no disponible en la informacion | Repositorio público |

La comparación cuantitativa con TabPFN o TabICL no está disponible en la información proporcionada; solo se confirma la relación directa con SAP RPT-1-OSS como modelo base.

## Limitaciones y advertencias

- El autor declara explícitamente que es un experimento y no una afirmación de mejora de precisión ni de seguridad.
- El bucle de entrenamiento original del modelo fuente no está publicado; los detalles de optimizador y muestreo son reconstrucciones explícitas, lo que introduce incertidumbre sobre la fidelidad al preentrenamiento original.
- Persisten las restricciones de uso de investigación del dataset original, aunque la licencia del checkpoint sea Apache 2.0; conviene revisar los términos de `mlfoundations/t4-full` antes de uso comercial.
- Riesgo de alucinación en el sentido de predicciones sin calibración documentada: no se aportan métricas de fiabilidad ni intervalos de confianza.
- Sin datos publicados sobre sesgos demográficos, geográficos o de dominio.
- La clasificación zero-shot depende de la calidad y del nombre de las clases declaradas; nombres ambiguos o solapados pueden degradar la predicción.
- La regresión zero-shot exige transformar el objetivo con asinh y decodificar con sinh; su uso incorrecto produce predicciones sesgadas.
- No soporta generación de texto, código, visión ni tool calling; no debe evaluarse como modelo de lenguaje general.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente.
- El repositorio es de 3,4 GB y los checkpoints son inmutables; conviene fijar un único commit del Hub al descargar para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChrisR05/rpt1-zero-shot-v1
- Modelo base: https://huggingface.co/SAP/sap-rpt-1-oss
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/t4-full
