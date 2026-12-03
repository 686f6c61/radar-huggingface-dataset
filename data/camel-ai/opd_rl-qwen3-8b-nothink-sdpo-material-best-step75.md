# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-material-best-step75

## Resumen

`opd_rl-qwen3-8b-nothink-sdpo-material-best-step75` es un checkpoint de investigación publicado por el equipo de CAMEL-AI, derivado de Qwen/Qwen3-8B con el modo de razonamiento (thinking) desactivado. No se trata de un lanzamiento ajustado para producción, sino de un artefacto experimental conservado para analizar el comportamiento de una técnica de auto-destilación con información privilegiada (SDPO) frente a GRPO en dominios distintos al de entrenamiento.

El modelo se ha entrenado sobre el split de entrenamiento de SciKnowEval nivel 3, subdominio Material, con preguntas de opción múltiple y un orden fijo de 32 preguntas por paso. El checkpoint corresponde al paso 75 de 400, seleccionado por obtener la mejor puntuación de validación en su propio dominio (71,6 % frente al 59,8 % del Qwen3-8B sin entrenar).

Su relevancia es metodológica más que práctica: forma parte de un estudio sobre si la auto-destilación con información privilegiada en el prompt del profesor degrada el razonamiento en dominios no vistos en comparación con GRPO. La conclusión del experimento al que pertenece es que, con thinking desactivado, SDPO entrenado en Física, Química o Biología queda 20-31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y en gran medida deja de mostrar cálculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking desactivado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros, y hereda su arquitectura sin modificaciones. El ajuste se realiza con SDPO (self-distillation con información privilegiada): el profesor es una copia EMA del estudiante cuyo prompt incluye una respuesta hermana correcta. Se generan 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-5, sobre el split de entrenamiento de SciKnowEval nivel 3 (Material), con orden fijo de preguntas y 32 preguntas por paso.

El entrenamiento se implementó con verl, como un reentrenamiento con parada temprana del comando de xinhua, y se detuvo en el paso 75 de 400 (el guardado con mejor validación en su propio dominio). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en formato estructurado con bloques `<reasoning>` y `<answer>`.
- Razonamiento paso a paso según el formato de prompt de SciKnowEval, aunque el estudio indica que el modelo tiende a dejar de mostrar cálculos.
- Conocimiento científico de nivel 3 en Material, Física, Química y Biología (evaluado en los cuatro ficheros de test de SciKnowEval).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: desactivado explícitamente (`enable_thinking=False`); no se documenta un modo thinking operativo en este checkpoint.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre métodos de RL para LLM: sirve como punto de comparación reproducible frente a GRPO y otras variantes de auto-destilación en experimentos de regresión entre dominios, usando los mismos ficheros de test de SciKnowEval.
- Análisis de degradación de razonamiento: permite estudiar por qué el modelo deja de mostrar cálculos cuando se entrena con SDPO en dominios científicos, comparando sus salidas crudas con las del modelo base.
- Evaluación de opción múltiple en dominio científico: adecuado para medir precisión en preguntas de Material, Física, Química y Biología con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95.
- Reproducción de experimentos: el proyecto `camel-ai/opd_rl` incluye la ruta `experiments/cross-dataset-regression/cross-domain-paper-setting/` y `results/checkpoints.md`, lo que facilita replicar el pipeline con verl.
- Estudio de formatos de prompt estructurado: útil para analizar cómo un modelo de 8B respeta las etiquetas `<reasoning>` y `<answer>` bajo distintos regímenes de entrenamiento.
- Docencia y divulgación: ejemplo concreto de checkpoint intermedio (paso 75 de 400) para ilustrar el efecto de la parada temprana y de la selección por validación en el dominio propio.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 57,0 | 59,5 |
| Chemistry | 43,6 | 40,4 |
| Material | 71,6 | 59,8 |
| Biology | 36,6 | 29,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para ejecución cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs de 16 GB requieren cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con bfloat16 ajustado o en RTX 3090/4080 con cuantización de 8 bits o inferior.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SciKnowEval (Material) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 75) | 8,19B | no disponible | 71,6 % | Apache 2.0 | Hugging Face, 157 descargas |
| Qwen/Qwen3-8B (base, sin entrenar) | 8,19B | no disponible | 59,8 % | Apache 2.0 | Hugging Face |
| Variantes SDPO/GRPO del estudio | no disponible | no disponible | no disponible | no disponible | Repositorio `camel-ai/opd_rl` |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación de una única ejecución, no un lanzamiento ajustado; no debe usarse como modelo de producción sin validación adicional.
- El propio autor advierte de que el entrenamiento con SDPO en dominios como Física, Química o Biología puede degradar el rendimiento entre 20-31 puntos frente a GRPO en Física y Material al paso 400, y reducir la exhibición de cálculos.
- Riesgo de alucinación no cuantificado en la información disponible; el formato de respuesta con `<reasoning>` y `<answer>` puede dar apariencia de razonamiento sin garantizar corrección.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: no se especifican idiomas soportados; los prompts de entrenamiento son en inglés (SciKnowEval).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B mantiene sus propios términos, que deben revisarse.
- El modo thinking está desactivado; no se debe esperar un rendimiento de razonamiento extendido.
- La evaluación se limita a cuatro ficheros de test de SciKnowEval con una configuración de muestreo concreta; los resultados no son directamente extrapolables a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-material-best-step75
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: `camel-ai/opd_rl` (ruta `experiments/cross-dataset-regression/cross-domain-paper-setting/`, con `results/checkpoints.md`)
- Dataset de salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Librería de entrenamiento: verl (no se proporciona URL en la información disponible)
