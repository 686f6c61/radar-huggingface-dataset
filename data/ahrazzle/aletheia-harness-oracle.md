# ahrazzle/aletheia-harness-oracle

## Resumen

Aletheia Harness Oracle es un micro-modelo de clasificación y enrutamiento de 87.081 parámetros, desarrollado por Moissanite Labs / Foundation-0 y publicado bajo licencia Apache 2.0. Su función no es generar texto, sino actuar como una segunda opinión semántica rápida para harnesses y puertas de política (policy gates): dada una instrucción de tarea, predice a qué carril operativo pertenece (5 clases), si toca temas restringidos de machine learning o cuantización aunque el texto esté reformulado para evadir palabras clave, y si la tarea requerirá batching o un presupuesto largo de cómputo.

Su relevancia radica en el contexto de despliegue: es un modelo INT8 entrenado desde cero ("clean-room") que se ejecuta exclusivamente con la biblioteca estándar de Python 3 (`python3 -I -S -B`), sin PyTorch, NumPy, extensiones compiladas ni GPU. Con 0,1142 MiB de pesos, ofrece latencias de 0,4257 ms en p50 y 1,3367 ms en p99 sobre un Intel Core i9-11900H, lo que lo hace apto para filtrado en línea de alta frecuencia.

El modelo emplea características dispersas de TF-IDF (1.024 conteos de palabras, 256 de bigramas y 512 de 4-gramas de caracteres), selección de términos por chi-cuadrado (1.792 términos más 12 señales superficiales estandarizadas) y una capa oculta de 48 unidades ReLU que alimenta tres cabezas simultáneas. El autor declara explícitamente que no sustituye a las guardas deterministas basadas en regex y políticas, que siguen siendo la autoridad final de aceptación o bloqueo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-modelo multi-cabeza: entrada dispersa TF-IDF (1.792 términos + 12 señales superficiales) -> capa oculta ReLU de 48 unidades -> 3 cabezas de clasificación |
| Parametros totales | 87.081 (INT8, 0,1142 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación por prompt, sin ventana generativa) |
| Tipos de cuantizacion | INT8 simétrico por fila (pesos en base64 JSON); paridad verificada frente a FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con pesos INT8 codificados en base64 y vocabulario hasheado (SHA-256 de 64 bits en `config.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador feed-forward de tres cabezas sobre características de texto dispersas. Cada prompt se transforma en 1.024 conteos de palabras, 256 conteos de bigramas y 512 conteos de 4-gramas de caracteres, ponderados con TF-IDF y mantenidos en formato disperso para tocar solo los términos presentes. La selección de vocabulario se realiza por chi-cuadrado, reteniendo 1.792 términos discriminativos más 12 señales superficiales estandarizadas (longitud, puntuación, etc.). El vector resultante de 1.804 dimensiones pasa por una capa `1804 -> 48` con activación ReLU, que alimenta tres cabezas: clasificación de carril en 5 clases (`task_lane`), detección de política restringida de ML/cuantización (`h4_ml_restricted`) y triaje de presupuesto de cómputo (`needs_batch_or_long_budget`), con abstención por confianza (`conf_tau = 0.60`).

La inferencia es puramente stdlib: los pesos son enteros simétricos de 8 bits por fila almacenados en JSON base64, y el bucle caliente usa `operator.itemgetter` junto con `math.sumprod`. El vocabulario se guarda en `config.json` como prefijos de 64 bits de SHA-256 (`vocab_sha256_prefix16`), lo que elimina cadenas internas del espacio de trabajo manteniendo extracción de características y predicciones bit-idénticas (0,0 de deriva, 0 colisiones). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, pero sí menciona un conjunto de contraste de 26 prompts deliberadamente reformulados para evadir regex de palabras clave, fijado en el split de test.

## Capacidades

- Clasificación de carril operativo en 5 clases (`task_lane`) a partir de una instrucción en lenguaje natural.
- Detección semántica de política restringida de ML/cuantización/inferencia (`h4_ml_restricted`), incluyendo prompts disfrazados que evaden regex de palabras clave.
- Triaje de presupuesto de cómputo (`needs_batch_or_long_budget`) para decidir si una tarea requiere batching o un presupuesto largo.
- Abstención por confianza con umbral `conf_tau = 0.60`.
- Tres predicciones en una sola pasada de coste muy bajo.
- Inferencia en CPU con la biblioteca estándar de Python 3, sin dependencias externas.
- Vocabulario hasheado con SHA-256 para privacidad del espacio de trabajo.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador, no un modelo generativo.

## Casos de uso

- Puerta de política en harnesses de agentes: el modelo actúa como segunda opinión semántica antes de que una guarda determinista acepte o bloquee una instrucción; detecta prompts disfrazados de ML/cuantización que las regex no capturan (26/26 en el conjunto de contraste), reduciendo falsos negativos en la capa de política.
- Enrutamiento de tareas en pipelines multi-carril: clasifica cada prompt entrante en uno de 5 carriles operativos para dirigirlo al worker, cola o modelo adecuado, con latencia sub-milisegundo que permite enrutar miles de peticiones por segundo en CPU.
- Triaje de presupuesto de cómputo: decide si una tarea debe enviarse a batching o a un presupuesto largo antes de despacharla, evitando asignar recursos caros a peticiones que no los necesitan.
- Filtrado en entornos sin GPU ni dependencias: al ejecutarse solo con Python 3 stdlib, puede desplegarse en contenedores mínimos, funciones serverless o entornos air-gapped donde instalar PyTorch o NumPy no es viable.
- Pre-filtro de moderación de contenido técnico: en plataformas que prohíben solicitudes de cuantización o inferencia no autorizada, el modelo sirve como capa previa de bajo coste antes de modelos de moderación más pesados.
- Auditoría y telemetría de políticas: al ser determinista y con vocabulario hasheado, permite registrar decisiones de enrutamiento y política sin exponer cadenas internas del espacio de trabajo.
- Enrutamiento en edge computing: con 0,1142 MiB de pesos y sin GPU, cabe en dispositivos con Python 3 y presupuesto de memoria mínimo.

## Benchmarks y rendimiento

| Metrica | Resultado | Baseline / referencia |
|---|---|---|
| Tamano | 87.081 parametros (INT8, 0,1142 MiB) | No disponible |
| Latencia p50 | 0,4257 ms | No disponible |
| Latencia p99 | 1,3367 ms | No disponible |
| Latencia max | 1,4720 ms | No disponible |
| Hardware de medida | Intel Core i9-11900H (CPU, sin GPU) | No disponible |
| ML-policy head F1 | 0,8975 | Regex: 0,5690 (+0,3285) |
| ML-policy head AUROC | 0,9682 | No disponible |
| Prompts disfrazados (recall) | 26/26 (1,0000), prob. media 0,9408 | Regex: 0,0000 |
| Compute-budget head F1 | 0,7792 | Regex: 0,5680 (+0,2113) |
| Compute-budget head AUROC | 0,8535 | No disponible |
| Task-lane head Macro-F1 | 0,6484 | Regex: 0,6421 |
| Composite global | 0,7751 | Baseline lineal: 0,7817 |
| Paridad FP32-INT8 (3 cabezas) | 181/181 acuerdos de etiqueta, max_abs_err 0,014547 | PyTorch-stdlib max diff 1,77e-07 |

## Requisitos de hardware

- VRAM: 0 (inferencia exclusivamente en CPU); peso del modelo 0,1142 MiB en INT8.
- GPU recomendadas: ninguna; el modelo no usa GPU.
- Cabe en cualquier CPU capaz de ejecutar Python 3; la medición de referencia se hizo en un Intel Core i9-11900H.
- Opciones de despliegue: Python 3 estándar (`python3 -I -S -B`), sin vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato JSON/INT8 custom).
- Latencia y throughput: 0,4257 ms p50, 1,3367 ms p99, 1,4720 ms máximo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aletheia-harness-oracle | 87.081 (INT8) | No aplica (clasificador) | ML-policy F1 0,8975; task-lane Macro-F1 0,6484 | Apache 2.0 | Hugging Face |
| Baseline regex (referencia del autor) | No aplica | No aplica | ML-policy F1 0,5690; task-lane Macro-F1 0,6421 | No disponible | No disponible |
| Baseline lineal (referencia del autor) | No disponible | No aplica | Composite 0,7817 (vs 0,7751 del modelo) | No disponible | No disponible |

No se dispone de comparativas con otros micro-modelos de enrutamiento o clasificación de política en la información proporcionada.

## Limitaciones y advertencias

- La cabeza de carril (`task_lane`) mejora solo ligeramente sobre regex (0,6484 frente a 0,6421 Macro-F1) y queda por debajo del objetivo predeclarado de +0,05.
- El composite global (0,7751) es inferior a un baseline lineal simple (0,7817), según reconoce el propio autor.
- No es una autoridad de decisión: la model card indica que las guardas deterministas de regex y política deben seguir siendo la autoridad final de aceptación o bloqueo.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Es un clasificador, no un modelo generativo: no genera texto, código ni razonamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea en carriles o políticas fuera de la distribución de entrenamiento.
- La model card no detalla el dataset de entrenamiento, el número de tokens ni la composición, lo que limita la evaluación de sesgos.
- El vocabulario hasheado impide inspeccionar las cadenas internas, lo que puede dificultar la depuración de decisiones.
- Licencia Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-harness-oracle
- Colección Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-harness-oracle/blob/main/LICENSE
- Autor: https://huggingface.co/ahrazzle
