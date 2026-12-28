# fuchang33/Qwen4-35B-A3B-Baseline-Eval

## Resumen

Qwen4-35B-A3B-Baseline-Eval es un repositorio de evaluación publicado por el usuario fuchang33 que no contiene pesos entrenados nuevos, sino los resultados de una evaluación baseline completa del modelo Qwen/Qwen4-35B-A3B sin modificar. El modelo subyacente es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, según la nomenclatura A3B, desarrollado por el equipo Qwen de Alibaba.

La evaluación cubre los 3.642 problemas oficiales de test de cuatro benchmarks: GSM8K (1.319), MATH-500 (500), ARC-Challenge (1.172) y LogiQA (651), en dos modos de inferencia, razonamiento explícito (thinking) y respuesta directa. En modo thinking se obtiene un 92,8% de precisión con una media de 612 tokens por respuesta; en modo directo, un 90,1% con 428 tokens. La ganancia de 2,7 puntos porcentuales es estadísticamente significativa (p = 0,0004).

Su relevancia radica en que proporciona una referencia reproducible y verificable (ejecución en 1× H100 con script `verify_run.py` superado sin `--allow-partial`) contra la que comparar variantes entrenadas del modelo base, especialmente en experimentos de post-entrenamiento orientados a razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (según nomenclatura Qwen4-35B-A3B; detalles de la arquitectura del modelo base no disponibles) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene resultados de evaluación, no pesos) |

## Arquitectura y entrenamiento

El repositorio hereda como modelo base Qwen/Qwen4-35B-A3B, que por su nombre corresponde a una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. No se ha proporcionado en la información disponible el detalle de la arquitectura interna (número de capas, cabezas de atención, tamaño de expertos, mecanismo de enrutamiento) ni la composición del dataset de preentrenamiento o las etapas de post-entrenamiento (SFT, RLHF, DPO).

El propio repositorio no entrena el modelo: es un artefacto de evaluación. La metodología consiste en ejecutar el modelo base sin modificar sobre los 3.642 problemas de test en dos modos, thinking y directo, registrando precisión y número medio de tokens generados, y publicando las respuestas en bruto y las tablas completas en el repositorio GitHub asociado. La innovación práctica es la reproducibilidad de la línea base: la ejecución se realizó en una única H100 y pasó la verificación sin ejecución parcial.

## Capacidades

- Evaluado en razonamiento matemático (GSM8K, MATH-500) y razonamiento lógico/científico (ARC-Challenge, LogiQA).
- Modo de razonamiento explícito (etiquetas think) en el que el modelo genera una cadena de pensamiento antes de la respuesta final.
- Modo directo sin cadena de pensamiento explícita, con menor consumo de tokens.
- No consta en la información disponible soporte de tool calling, function calling, uso como agente, capacidades multimodales (visión, audio) ni lista de idiomas soportados.

## Casos de uso

- Referencia para experimentos de post-entrenamiento: el repositorio fija el rendimiento exacto del modelo base sobre 3.642 problemas, de modo que cualquier fine-tuning (SFT, DPO, RL) puede compararse directamente contra estas cifras en los mismos conjuntos de test.
- Trazabilidad de pipelines de evaluación de razonamiento: el script `verify_run.py` y las tablas completas permiten reproducir la ejecución y verificar que una nueva corrida no ha subsidiado el modelo, útil en revisión interna de experimentos.
- Estudio del coste del razonamiento: la comparación thinking frente a directo (92,8% con 612 tokens frente a 90,1% con 428 tokens) sirve para dimensionar el presupuesto de tokens y latencia en despliegues con SLAs ajustados.
- Selección de model para tareas matemáticas y lógicas: el modelo base, con un 92,8% agregado en los cuatro benchmarks, es adecuado como candidato para resolver problemas de aritmética de varios pasos y razonamiento lógico en entornos de evaluación académica.
- Validación de metodologías estadísticas: los intervalos de confianza publicados y el valor p (0,0004) del experimento de ganancia de razonamiento pueden reutilizarse como ejemplo de evaluación rigurosa en entornos de investigación.
- Auditoría de pipelines de inferencia: el repositorio documenta el entorno de ejecución (1× H100 en Lium) y las respuestas completas, lo que facilita depurar discrepancias entre ejecuciones propias y la línea base.

## Benchmarks y rendimiento

Resultados agregados sobre los 3.642 problemas oficiales (GSM8K 1.319 + MATH-500 500 + ARC-Challenge 1.172 + LogiQA 651):

| Modo | Precision | Tokens medios |
|---|---|---|
| Thinking | 92,8% | 612 |
| Direct | 90,1% | 428 |
| Ganancia | +2,7 pp (p = 0,0004) | — |

El repositorio no desglosa en la información disponible los resultados por benchmark individual, aunque indica que las tablas completas están en el repositorio GitHub en `results/baseline-gpu/RESULTS.md`, `results/baseline-gpu-nothink/RESULTS.md` y `results/baseline-gpu/THINKING_GAIN.md`.

## Requisitos de hardware

- La evaluación se ejecutó en 1× H100, según la model card.
- VRAM estimada para inferencia del modelo base de 35B MoE: no disponible en la información proporcionada; dependerá del formato de pesos y de la cuantización, que no se especifican.
- GPU recomendadas, compatibilidad con GPU de consumo y opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles; solo se conocen los tokens medios generados por respuesta (612 en thinking, 428 en directo).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Los únicos datos de comparación interna son los dos modos de inferencia del propio modelo base (thinking frente a directo), recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni adaptadores: es un conjunto de resultados de evaluación. Descargarlo no permite ejecutar el modelo; para ello hay que acudir a Qwen/Qwen4-35B-A3B.
- La evaluación puede exagerar la precisión en tareas de múltiple opción si el protocolo no garantiza la aleatorización del orden de opciones; en ningún caso los datos publicados permiten verificar ese extremo.
- No se indica en la información disponible qué cuantización se empleó en la ejecución ni el detalle del entorno (versión de framework, plantilla de prompt), lo que dificulta la reproducción exacta fuera del script proporcionado.
- No constan datos sobre sesgos idiomáticos, riesgo de alucinación, ni desempeño fuera del inglés. Los idiomas soportados no están declarados.
- La muestra no cubre generación de código, tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse ninguna de esas capacidades a partir de este repositorio, aun cuando el modelo base pudiera ofrecerlas.
- Licencia Apache-2.0 en el repositorio de evaluación; las condiciones de uso comercial del modelo base deben consultarse en la tarjeta de Qwen/Qwen4-35B-A3B, no en este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/fuchang33/Qwen4-35B-A3B-Baseline-Eval
- Repositorio GitHub: https://github.com/Risingrode/qwen4-reasoning-lab
- Resultados de evaluación: `results/baseline-gpu/RESULTS.md`, `results/baseline-gpu-nothink/RESULTS.md` y `results/baseline-gpu/THINKING_GAIN.md` en el repositorio anterior
- Colección Qwen4 Reasoning Lab: https://huggingface.co/collections/fuchang33/qwen4-reasoning-lab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
