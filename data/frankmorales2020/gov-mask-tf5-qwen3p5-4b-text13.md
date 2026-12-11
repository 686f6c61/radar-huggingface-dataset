# frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13

## Resumen

gov-mask-tf5-qwen3p5-4b-text13 es un checkpoint de investigación publicado por frankmorales2020 sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo de propósito general, sino el resultado de aplicar una técnica de aprendizaje continuo (continual learning) denominada gov_mask, junto con su variante sin identidad de tarea gov_mask_tf5 (task-free routing), sobre una secuencia de 13 tareas de clasificación de texto que suman 126 clases. El objetivo es demostrar que es posible entrenar de forma incremental sin olvido catastrófico (catastrophic forgetting), un problema clásico cuando se ajusta un mismo modelo sobre tareas sucesivas.

El checkpoint forma parte de un segundo estudio de validación del método: los números principales del manuscrito del autor proceden de Qwen2.5-0.5B con 5 semillas, mientras que este repositorio replica el experimento sobre un modelo mayor (4B) con 3 semillas. La variante con identidad de tarea alcanza un 87,91 % de accuracy medio con olvido exactamente nulo, y la variante sin identidad de tarea logra un 75,42 % de accuracy con un olvido de 6,40 puntos, certificando el criterio de aceptación en las 3 semillas.

El interés del artefacto es metodológico más que de producto: sirve para investigadores que estudian edición selectiva de pesos, enrutamiento por tarea y estabilidad del aprendizaje secuencial. El repositorio no incluye los pesos completos del modelo base ni los datos de entrenamiento, solo el estado de los módulos gobernados y las cabezas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con 6 capas gobernadas (capas 26 a 31) y cabezas de clasificación por tarea |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); el checkpoint subido solo contiene el delta de las unidades SwiGLU gobernadas y las cabezas |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que aplican la licencia del modelo base y las de los 13 datasets) |
| Formato de pesos | state.pt (PyTorch), junto con progress.json, results_tf5.json, results_validation.json y tf5_scores.pt |
| Tamano del repositorio | 0,8 GB |
| Pipeline declarado | text-classification |
| Tareas de entrenamiento | 13 tareas de clasificación de texto, 126 clases en total |
| Semillas | 123, 124, 125 |

## Arquitectura y entrenamiento

El método gov_mask parte de un transformer decoder-only preentrenado (Qwen3.5-4B) y congela la mayor parte de los pesos. Solo se gobiernan 6 capas, de la 26 a la 31, donde se aprende la propiedad de unidades SwiGLU concretas: filas de las proyecciones gate/up y columnas de la proyección down. Cada tarea recibe además una cabeza de clasificación propia. La variante gov_mask_tf5 elimina la necesidad de identidad de tarea en inferencia mediante un enrutamiento task-free basado en puntuaciones guardadas (tf5_scores.pt).

El entrenamiento se realizó sobre un flujo secuencial de 13 tareas de clasificación de texto con 1000 textos de entrenamiento por tarea, 3 épocas y 3 semillas. La semilla determina la partición train/validation y la aleatoriedad del entrenamiento, mientras que el conjunto de test es fijo. El autor advierte explícitamente de que esta configuración es más pequeña que la del manuscrito original, por lo que las desviaciones típicas son mayores y no constituye una reproducción numérica exacta. Antes de la subida, cada checkpoint se recargó y se recalcularon todas las métricas desde cero, con veredicto PASSED en results_validation.json.

## Capacidades

- Clasificación de texto multi-tarea: 13 tareas y 126 clases entrenadas de forma secuencial sobre el mismo modelo.
- Aprendizaje continuo sin olvido catastrófico: con identidad de tarea, el olvido medido es exactamente 0 en las 13 tareas y en las 3 semillas.
- Enrutamiento sin identidad de tarea (gov_mask_tf5): permite clasificar sin indicar a qué tarea pertenece la entrada, con un coste de accuracy respecto a la variante con identidad.
- Edición selectiva de pesos: modificación acotada de unidades SwiGLU en 6 capas, manteniendo intacto el resto del modelo base.
- No se declaran capacidades de generación, razonamiento, código, matemáticas, visión, tool calling ni agentes; el pipeline es exclusivamente de clasificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir y auditar el comportamiento de gov_mask sobre un modelo de 4B, comparando la curva de accuracy y olvido a lo largo de las 13 tareas con los resultados del manuscrito sobre Qwen2.5-0.5B.
- Evaluación de enrutamiento task-free: usar tf5_scores.pt y los checkpoints para estudiar cuánto accuracy se pierde al eliminar la identidad de tarea (87,91 % frente a 75,42 %) y en qué tareas se concentra el error.
- Análisis de olvido catastrófico: servir como referencia empírica de que el olvido cero es alcanzable con edición selectiva de pesos y cabezas por tarea, útil para diseñar pipelines de fine-tuning incremental en producción.
- Clasificación por lotes con identidad de tarea conocida: en escenarios donde el flujo de entrada ya está etiquetado por tipo de tarea, el checkpoint con identidad ofrece la máxima accuracy (91,47 % en la última tarea) para clasificación de textos cortos.
- Estudio de estabilidad entre semillas: las 3 semillas permiten medir la varianza del método (desviación típica de 0,65 puntos en accuracy con identidad de tarea) antes de comprometerse con un despliegue.
- Docencia y experimentación con modelos de 4B: el tamaño del repositorio (0,8 GB) y la separación entre base y delta facilitan montar prácticas sobre edición de pesos sin necesidad de almacenar múltiples copias completas del modelo.
- Detección de puntos débiles por familia de tarea: el autor identifica las tareas de sentimiento (SST-2, Rotten Tomatoes, Subjectivity, IMDB) como las más confundidas por el enrutamiento task-free, lo que sirve para diseñar conjuntos de validación específicos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test, con criterio de certificación "última tarea >= 85 y olvido (FGT) <= 10":

| Metrica | seed 123 | seed 124 | seed 125 | media ± desv. tip. muestral |
|---|---|---|---|---|
| Con identidad de tarea: ACC | 88,55 | 87,92 | 87,25 | 87,91 ± 0,65 |
| Con identidad de tarea: última tarea | 92,20 | 89,70 | 92,50 | 91,47 ± 1,54 |
| Task-free (gov_mask_tf5): ACC | 76,28 | 75,11 | 74,87 | 75,42 ± 0,76 |
| Task-free: FGT | 6,51 | 6,16 | 6,53 | 6,40 ± 0,21 |
| Task-free: última tarea | 88,40 | 85,50 | 87,60 | 87,17 ± 1,50 |

Con identidad de tarea, el olvido es exactamente 0 medido en 13 de 13 tareas en cada semilla. La variante task-free queda certificada en 3 de 3 semillas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El checkpoint subido no incluye los pesos del modelo base: para usarlo hay que cargar por separado Qwen/Qwen3.5-4B y aplicar el delta de state.pt.
- VRAM estimada para inferencia del modelo base de 4B: aproximadamente 8 GB en FP16/BF16; en torno a 2,5-3 GB con cuantización de 4 bits, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100, H100 o L40S para FP16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el modelo base en FP16.
- Cabe en GPU de consumo: sí, el modelo base de 4B cabe en tarjetas de 8-12 GB con cuantización y en 24 GB sin cuantizar; el delta adicional es pequeño en comparación.
- Opciones de despliegue: el repositorio no incluye pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama y TGI no pueden cargar el checkpoint directamente; es necesario un script propio que reconstruya el modelo base y aplique state.pt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-tf5-qwen3p5-4b-text13 | 4B (base) | no disponible | Clasificación multi-tarea con aprendizaje continuo | no disponible | Checkpoint de investigación, 0 descargas |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base de propósito general | según el modelo base | Público en Hugging Face |
| gov_mask sobre Qwen2.5-0.5B (manuscrito) | 0,5B | no disponible | Misma metodología, configuración de referencia con 5 semillas | no disponible | Referenciado en la model card, no enlazado |

No se dispone de datos de benchmarks comparables con otros modelos de clasificación en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no contiene los pesos completos: sin cargar Qwen/Qwen3.5-4B y aplicar state.pt no es funcional.
- No se incluye la caché de las 13 tareas de texto que esperan las celdas de code/, por lo que la reproducibilidad completa del entrenamiento no está garantizada con lo subido.
- El autor advierte de que la configuración es más pequeña que la del manuscrito y no constituye una reproducción numérica exacta.
- Las tareas de sentimiento (SST-2, Rotten Tomatoes, Subjectivity, IMDB) son el punto débil del enrutamiento task-free y concentran los errores.
- El olvido cero solo está garantizado con identidad de tarea; en modo task-free el olvido medio es de 6,40 puntos.
- Licencia no declarada explícitamente: se indica que aplican la licencia del modelo base y las de los 13 datasets, lo que exige verificar ambas antes de cualquier uso comercial.
- Idiomas soportados no documentados; el uso multilingüe no está validado.
- Riesgo de alucinación no aplicable en sentido estricto al ser un modelo de clasificación, pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de las 13 tareas entrenadas.
- Sin descargas ni likes y con fecha de creación reciente: no hay evidencia de uso en producción ni validación independiente.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
