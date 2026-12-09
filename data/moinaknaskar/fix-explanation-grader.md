# Moinaknaskar/fix-explanation-grader

## Resumen

Fix-explanation-grader es un clasificador de texto derivado de microsoft/deberta-v3-small (141,9 millones de parámetros) y ajustado por Moinaknaskar para evaluar explicaciones de correcciones de bugs en Python. Recibe como entrada el contexto de la tarea (función, informe de bug y reglas documentadas) junto con la explicación del candidato, y devuelve una nota ordinal de 0 a 3: incorrecta, superficial, parcial o comprendida. El modelo resuelve un problema concreto de evaluación automática: puntuar si un candidato entiende de verdad el fallo que ha corregido, no solo si su explicación suena convincente.

La relevancia del modelo es doble. Por un lado, ilustra el uso de un encoder pequeño como juez automático (llm-as-judge) en lugar de un LLM generativo, con un coste de inferencia muy bajo. Por otro, su model card documenta con honestidad sus límites: funciona casi perfectamente en tareas vistas durante el entrenamiento (QWK de 1,00) pero cae a un QWK de 0,31 en tareas no vistas, donde tiende a marcar como incorrectas explicaciones que en realidad son correctas. Es, por tanto, un artefacto de investigación sobre calibración y generalización en grading automático, no una herramienta lista para producción.

El modelo se distribuye con licencia MIT, solo en inglés, en formato safetensors para transformers, y está pensado explícitamente para estudiar el problema del grading automático de explicaciones, no para tomar decisiones de contratación reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small), clasificación de secuencias con 4 etiquetas |
| Parámetros totales | 141.897.988 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (truncando solo el contexto) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-small |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,6 GB |
| Dataset de entrenamiento | Moinaknaskar/fix-explanations (21.000 explicaciones) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-small, un encoder transformer con atención desacoplada y embeddings de posición relativos, y añade una cabeza de clasificación de secuencias con cuatro clases ordinales (wrong, superficial, partial, understood). La entrada se construye como par de secuencias: primero el contexto de la tarea (función, informe de bug, reglas documentadas) y después la explicación del candidato, con truncación aplicada únicamente al contexto hasta un máximo de 320 tokens.

El ajuste se realizó con entropía cruzada más una pérdida de consistencia de tono, durante una sola época sobre las 21.000 explicaciones de entrenamiento del dataset fix-explanations. Las etiquetas de entrenamiento son sintéticas, asignadas por construcción según la model card del dataset, y no proceden de juicio humano; el autor lo indica de forma explícita. No se documentan fases de RLHF ni DPO, ni detalles sobre la composición exacta del corpus más allá del número de ejemplos y su origen en tareas de corrección de bugs en Python.

## Capacidades

- Clasificación ordinal de explicaciones de bugs en cuatro niveles: wrong, superficial, partial y understood.
- Condicionamiento por contexto: la nota depende de la tarea concreta (función, bug report y reglas documentadas), no solo del texto de la explicación.
- Detección de respuestas seguras pero incorrectas: en el conjunto de test de tareas vistas, la tasa de engaño por respuestas confiadamente erróneas es 0,00.
- Inferencia muy ligera: al ser un encoder de 142 millones de parámetros, cabe en CPU y en GPUs de consumo con latencias de milisegundos.
- Integración con transformers y con text-embeddings-inference / endpoints compatibles, según los tags del repositorio.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre grading automático: usar el modelo como caso de estudio de cómo un encoder pequeño aprende atajos en tareas vistas y falla al generalizar a tareas nuevas, comparando sus curvas de QWK entre conjuntos vistos y no vistos.
- Filtro de primera pasada en pipelines de evaluación educativa: descartar explicaciones claramente incorrectas en tareas que ya forman parte del corpus de entrenamiento, donde el modelo alcanza QWK de 1,00, dejando la revisión humana para el resto.
- Generación de señales débiles para anotación: emplear las predicciones como etiqueta preliminar en un proceso de anotación humana, aprovechando que en tareas no vistas casi nunca deja pasar una respuesta falsa (tasa de engaño de 0,03).
- Evaluación de asistentes de código en entornos controlados: puntuar explicaciones de parches generados por LLMs sobre un conjunto fijo de bugs de Python, siempre que las tareas coincidan con las del dataset de entrenamiento.
- Benchmark de calibración de jueces automáticos: comparar este clasificador con jueces basados en LLMs generativos en términos de coste, latencia y acuerdo con etiquetas de referencia, usando los resultados publicados en RESULTS.md como línea base.
- Docencia de programación con retroalimentación automática: en un curso con un catálogo cerrado de ejercicios de depuración, usar el modelo para señalar explicaciones superficiales o parciales y orientar la revisión del profesor.
- Despliegue de bajo coste en CPU: servir el modelo con text-embeddings-inference o transformers en infraestructura sin GPU para experimentos de investigación, dado su tamaño de 0,6 GB.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Conjunto de test | QWK | Accuracy | Engañado por respuestas seguras pero incorrectas |
|---|---|---|---|
| Tareas vistas, explicaciones nuevas | 1,00 | 1,00 | 0,00 |
| Tareas no vistas (nunca en entrenamiento) | 0,31 | 0,43 | 0,03 |
| Formato libre (48 ejemplos etiquetados por Claude) | 0,14 | 0,42 | no disponible |

Desglose por clase en tareas no vistas (porcentaje de acierto exacto por nota de referencia): wrong 97 %, superficial 14 %, partial 17 %, understood 44 %. En ese conjunto el modelo predice wrong para el 72 % de las explicaciones, aunque solo el 25 % lo son realmente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (142 millones de parámetros); aproximadamente 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problemas de latencia para lotes pequeños.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference y endpoints compatibles según los tags del repositorio. No se documenta soporte de vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se esperan latencias de pocos milisegundos por ejemplo en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fix-explanation-grader | 141,9 M | 320 tokens | Clasificación de explicaciones de bugs (4 clases) | MIT | Hugging Face |
| microsoft/deberta-v3-small | 141,9 M | 512 tokens | Modelo base de propósito general (NLU) | MIT | Hugging Face |
| Jueces basados en LLM generativos (p. ej. modelos de 7B o más) | miles de millones | variable | Grading de texto libre | variable | Hugging Face / APIs |

La comparación con jueces generativos se menciona en la model card, que remite a RESULTS.md del repositorio de código para las ablaciones y comparaciones detalladas; no se han publicado esos números en la información disponible. Frente a su modelo base, la diferencia principal es la especialización en la tarea de grading y el condicionamiento por contexto, no un aumento de capacidades generales.

## Limitaciones y advertencias

- No es una herramienta de contratación: el autor indica explícitamente que no debe usarse para aceptar o rechazar candidatos reales.
- Las etiquetas de entrenamiento son sintéticas y asignadas por construcción, no juicios humanos; el modelo aprende la regla de generación del dataset, no necesariamente el criterio de un evaluador humano.
- Generalización muy limitada: QWK de 0,31 y accuracy de 0,43 en tareas no vistas, frente a 1,00 en tareas vistas.
- Sesgo hacia la clase wrong en tareas desconocidas: predice wrong en el 72 % de los casos cuando solo el 25 % lo son, penalizando explicaciones correctas y completas.
- Solo inglés y solo explicaciones cortas de pequeños bugs de Python; no transfiere a otros tipos de respuesta ni a otros lenguajes.
- Ventana de contexto de 320 tokens con truncación del contexto, lo que puede eliminar información relevante de la tarea en casos largos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración errónea: el modelo puede producir una nota con alta confianza y ser incorrecta en tareas nuevas.
- Licencia MIT permite uso comercial, pero las limitaciones anteriores desaconsejan cualquier uso en producción sin validación específica sobre el dominio objetivo.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026 según los metadatos; ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moinaknaskar/fix-explanation-grader
- Repositorio de código y rúbrica: https://github.com/MoinakNaskar/fix-explanation-grader
- Dataset de entrenamiento: https://huggingface.co/datasets/Moinaknaskar/fix-explanations
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
