# MichaelYitzchak/uav-symptom-minilm

## Resumen

uav-symptom-minilm es un ajuste fino (fine-tuning) del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2` orientado a la agrupación semántica de informes de síntomas de fallos en vehículos aéreos no tripulados (UAV). Lo desarrolla el usuario de Hugging Face MichaelYitzchak y se entrenó con `BatchAllTripletLoss` (similitud coseno, margen 0,25, 3 épocas) sobre los vuelos de entrenamiento del dataset sintético `Bashifu/uav-fault-symptom-reports`, con el objetivo de que los informes del mismo fallo queden próximos en el espacio de embeddings.

El modelo resuelve un problema de recuperación y clasificación: dado un texto descriptivo de un síntoma, encontrar los fallos más probables mediante búsqueda por similitud (métrica precision@3). Sobre el modelo base, mejora la precisión macro en el conjunto de test con un solo informe (0,765 a 0,819) y en el split de desafío (0,572 a 0,625), pero empeora en descripciones escritas a mano (0,488 a 0,429).

Es relevante ahora como caso documentado de ajuste fino con criterios de aceptación explícitos y de fallo en producción: aunque superó la puerta de validación (+0,056), no pasó la aceptación final porque el ajuste atrajo texto no relacionado hacia los clústeres de fallo (una frase sobre una lavadora puntuó 0,64), lo que obligó a elevar el umbral de rechazo a 0,691 y provocó el rechazo de 6 de 10 descripciones UAV y 25 de 28 descripciones manuscritas. El modelo se publica como experimento, no desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), fine-tuning de sentence-transformers/all-MiniLM-L6-v2 |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MiniLM admite secuencias cortas, pero el valor no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT de 22,7 millones de parámetros que genera embeddings de frases. El ajuste fino se realizó con la función de pérdida `BatchAllTripletLoss` con similitud coseno y margen de 0,25 durante 3 épocas, sobre los vuelos de entrenamiento del dataset sintético `Bashifu/uav-fault-symptom-reports` (huella del split `bf752fbcbe4059a8…`). El objetivo de entrenamiento es que los informes de síntomas correspondientes al mismo fallo queden agrupados en el espacio de embeddings, de modo que la recuperación por vecinos más cercanos devuelva fallos correctos.

La model card documenta un protocolo de decisión fijado antes del entrenamiento: desplegar solo si la validación mejoraba al menos 0,01. El ajuste superó esa puerta con +0,056, pero falló la aceptación final por la comprobación de texto fuera de dominio y por el rendimiento en descripciones manuscritas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación por similitud.
- Agrupación (clustering) de informes de síntomas de fallo por tipo de fallo.
- Clasificación de fallos mediante vecino más cercano y métrica precision@3.
- Recuperación de fallos candidatos a partir de descripciones textuales de síntomas.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la información no especifica idiomas.
- Capacidades especiales: ninguna documentada (sin modo thinking, visión ni audio).

## Casos de uso

- Diagnóstico asistido de fallos UAV: dado un informe de síntomas, recuperar los fallos más probables mediante búsqueda por similitud sobre un índice de embeddings; el modelo está entrenado específicamente para acercar informes del mismo fallo.
- Triaje de mantenimiento predictivo: agrupar automáticamente informes de vuelo en clústeres de fallo para priorizar inspecciones, usando la precision@3 como criterio de calidad de la recuperación.
- Deduplicación y normalización de informes: detectar informes que describen el mismo problema con redacciones distintas, apoyándose en la similitud coseno entre embeddings.
- Búsqueda semántica en bases de conocimiento de mantenimiento: indexar manuales y registros de fallos para recuperar entradas relacionadas con una descripción libre del síntoma.
- Evaluación de pipelines de datos sintéticos: servir como componente de referencia para medir la calidad de datasets sintéticos de fallos comparando la separación de clústeres antes y después del ajuste.
- Experimentación metodológica: usar el modelo como ejemplo de ajuste fino con puertas de aceptación y de detección de deriva hacia texto fuera de dominio, útil para diseñar protocolos de validación en proyectos de embeddings.
- Filtrado de candidatos en sistemas de alerta: con un umbral de rechazo calibrado (0,691 en este experimento), descartar descripciones que no correspondan a fallos UAV antes de pasarlas a un clasificador posterior.

## Benchmarks y rendimiento

Resultados de precision@3 macro de fallo publicados en la model card (base frente a ajustado):

| Split | Base | Ajustado |
|---|---|---|
| Validación, informe único (selección) | 0,719 | 0,775 |
| Test, informe único | 0,765 | 0,819 |
| Test, todos los informes | 0,532 | 0,582 |
| Split de desafío, informe único | 0,572 | 0,625 |
| Descripciones escritas a mano | 0,488 | 0,429 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22,7 millones de parámetros, el modelo en fp32 ocupa aproximadamente 90 MB y en fp16 unos 45 MB, más el overhead del runtime (estimación a partir del recuento de parámetros, no publicada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1-2 GB de VRAM disponibles (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: sentence-transformers (librería nativa), integración en pipelines de Hugging Face Transformers, exportación a ONNX para inferencia en CPU; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MichaelYitzchak/uav-symptom-minilm | 22,7 M | no disponible | no disponible | Hugging Face, 7 descargas | Ajuste específico para síntomas UAV; precision@3 test 0,819 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | no disponible | no disponible en la información proporcionada | Hugging Face, ampliamente usado | Modelo base; precision@3 test 0,765 en el mismo split |
| Otros modelos de embeddings de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Entrenado con datos sintéticos: la model card indica explícitamente que no debe usarse para aeronaves reales.
- Deriva hacia texto fuera de dominio: el ajuste acercó frases no relacionadas a los clústeres de fallo (una frase sobre una lavadora puntuó 0,64), lo que obligó a subir el umbral de rechazo a 0,691.
- Consecuencia del umbral elevado: se rechazaron 6 de 10 descripciones UAV simples y 25 de 28 descripciones manuscritas, lo que limita su uso con texto escrito por personas.
- Peor rendimiento en descripciones manuscritas que el modelo base (0,429 frente a 0,488).
- No desplegado en producción: la aplicación final usa el modelo base tras revertir el cambio; el modelo se publica solo como experimento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no especificados: el comportamiento multilingüe no está documentado.
- Riesgo de falsos positivos en recuperación por similitud si se usa sin umbral calibrado para el dominio concreto.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K): no es un modelo generativo y esas métricas no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaelYitzchak/uav-symptom-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Bashifu/uav-fault-symptom-reports
- Documentación de sentence-transformers: https://www.sbert.net/
