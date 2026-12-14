# kvnloo/II-Medical-8B-TPU-Q4-MLX

## Resumen

II-Medical-8B-TPU-Q4-MLX es una cuantización de 4 bits del modelo médico Intelligent-Internet/II-Medical-8B, publicada por el usuario kvnloo. El modelo base es un transformer de 8.000 millones de parámetros derivado de la familia Qwen3, orientado a tareas clínicas y de dominio médico. Esta release concreta no es un modelo nuevo, sino un artefacto de compresión pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

La relevancia de esta ficha es acotada: se trata de una publicación de autor individual, con cero descargas y cero likes en el momento de la consulta, y sin model card descriptiva del comportamiento del modelo más allá del proceso de cuantización. El interés técnico está en la receta de cuantización aplicada, no en capacidades nuevas del modelo. Quien busque el modelo médico en sí debe consultar el repositorio del modelo base.

El artefacto empaqueta los pesos en formato MLX de 4 bits con agrupación de 64, con un tamaño de repositorio de 6,4 GB y un peso declarado de 5,97 GiB. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags del repo) |
| Parámetros totales | 8B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, GPTQ-affine, grupo de 64 (g64), empaquetado MLX (`mlx_packed_affine`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base II-Medical-8B es un transformer de 8B parámetros de la familia Qwen3, ajustado para dominio médico. Esta release no reentrena el modelo: aplica una cuantización post-entrenamiento de 4 bits sobre 252 capas lineales. La receta combina GPTQ-affine ejecutado en TPU con un proceso de reparación STE (straight-through estimator) de 16 pasos orientado a minimizar la divergencia KL respecto al profesor en precisión completa.

La calibración se realizó con un corpus denominado v2_med_corpus_qwen3, compuesto por datos clínicos disjuntos de la fuente, medwiki, datos generales, código y matemáticas, sin conjunto de bloqueo (lockbox). El autor declara certificación de aislamiento estricto respecto a datos de competición, usando solo benchmarks públicos y corpus de calibración con licencia. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en dominio médico, heredada del modelo base II-Medical-8B.
- Razonamiento clínico y respuesta a preguntas médicas (capacidad inferida del propósito del modelo base; no verificada en esta release).
- Capacidades de código y matemáticas presentes en el corpus de calibración, aunque no documentadas como objetivo del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon para consultas médicas de apoyo: el formato MLX y el tamaño de 5,97 GiB permiten cargar el modelo en Macs con memoria unificada de 16 GB o más, útil para prototipado clínico sin conexión.
- Procesamiento de documentación clínica en entornos aislados: al ser un artefacto offline con licencia Apache 2.0, encaja en flujos donde los datos de pacientes no pueden salir de la infraestructura local.
- Evaluación de cuantizaciones para pipelines médicos: sirve como referencia para medir la pérdida de calidad (KL de 0,15 y top-1 de 0,87 declarados) frente al modelo en precisión completa antes de adoptar una versión comprimida en producción.
- Asistencia a la redacción de resúmenes de historiales: el dominio médico del modelo base lo hace adecuado para condensar notas clínicas, siempre con revisión humana dada la ausencia de benchmarks publicados.
- Educación y formación médica: generación de explicaciones y preguntas de estudio en local, sin depender de APIs externas.
- Base para ajuste fino ligero en dominios sanitarios concretos: al ser un checkpoint MLX de 4 bits, puede servir de punto de partida para experimentos de adaptación en hardware de consumo, aunque la cuantización limita el ajuste fino tradicional.

## Benchmarks y rendimiento

El autor publica un recibo de evaluación del proceso de cuantización, no del modelo frente a tareas estándar:

| Métrica | Valor |
|---|---|
| gate0_max_abs_dlogit | 0,0061 |
| gate0_top1 | 1,0 |
| search_a_kl | 0,15078 |
| search_a_kl_vs_rtn_pct | -33,6 % |
| search_a_top1 | 0,8689 |
| search_b_kl | 0,15294 |
| search_b_top1 | 0,867 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MedQA u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el peso declarado es de 5,97 GiB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de inferencia; se recomienda un mínimo de 8-10 GB libres.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon (series M1, M2, M3, M4). No es directamente utilizable en GPU NVIDIA sin conversión.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o superior. En GPUs NVIDIA de consumo requeriría reconvertir los pesos a otro formato.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para inferencia; no compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| II-Medical-8B-TPU-Q4-MLX (este) | 8B | no disponible | MLX 4 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Intelligent-Internet/II-Medical-8B (base) | 8B | no disponible | safetensors FP | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 8B | no disponible | GGUF | Apache 2.0 | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de autor individual con cero descargas y cero likes: sin validación comunitaria ni evidencia de uso en producción.
- No hay benchmarks de tareas publicados; el recibo de evaluación mide solo la fidelidad de la cuantización respecto al profesor, no la calidad clínica.
- La cuantización de 4 bits introduce degradación: el top-1 declarado de aproximadamente 0,87 implica que en torno al 13 % de las predicciones top-1 difieren del modelo en precisión completa.
- Riesgo de alucinación inherente a los modelos médicos: no debe usarse como sustituto de criterio clínico profesional.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada en esta release.
- Dependencia de MLX: no portable directamente a stacks de inferencia habituales (vLLM, TGI, llama.cpp).
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso clínico recae en el integrador.
- El recuento de parámetros no está verificado según la propia información del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kvnloo/II-Medical-8B-TPU-Q4-MLX
- Modelo base: https://huggingface.co/Intelligent-Internet/II-Medical-8B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
