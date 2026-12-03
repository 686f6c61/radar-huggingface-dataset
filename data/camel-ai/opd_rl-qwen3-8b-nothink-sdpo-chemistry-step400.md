# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-chemistry-step400

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-chemistry-step400 es un checkpoint de investigación publicado por camel-ai, derivado de Qwen/Qwen3-8B con el modo de razonamiento (thinking) desactivado. No es un modelo de propósito general ni un lanzamiento depurado, sino el resultado del paso 400 (último) de un único entrenamiento con SDPO (self-distillation con información privilegiada en el prompt del profesor) sobre el split de entrenamiento de química de SciKnowEval, un conjunto de evaluación de conocimiento científico de nivel 3 con preguntas de opción múltiple.

El interés del checkpoint es experimental: forma parte de un estudio que compara SDPO frente a GRPO para determinar si la autodestilación con información privilegiada degrada el razonamiento en dominios no entrenados. La model card reporta que, con thinking desactivado, los modelos entrenados con SDPO quedan entre 20 y 31 puntos por debajo de GRPO en los ficheros de test de física y materiales en el paso 400, y en gran medida dejan de mostrar cálculos.

Arquitectónicamente es un transformer denso de 8.190.735.360 parámetros (8B) con la tokenización y plantilla de chat de Qwen3. Su utilidad práctica es limitada fuera del contexto de investigación: sirve para reproducir y analizar el fenómeno de regresión entre dominios descrito, no como asistente general ni como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B; la model card no la explicita) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors (bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parámetros, y se entrena con SDPO (self-distillation). En este esquema, el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta como información privilegiada; se generan 8 respuestas por pregunta y se usa una tasa de aprendizaje de 1e-5. El entrenamiento se ejecuta con verl sobre un fork de lasgroup/SDPO (commit 3175342) y corresponde a una única ejecución, conservada para análisis.

Los datos de entrenamiento son SciKnowEval de nivel 3, preguntas de opción múltiple del split de entrenamiento de química, en orden fijo de preguntas y con 32 preguntas por paso. El checkpoint publicado es el paso 400 de 400. Los prompts siguen el formato de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y de respuesta, la pregunta con opciones A–D y la instrucción de razonar paso a paso. El modo thinking de Qwen3 se mantiene desactivado durante el entrenamiento y en el ejemplo de uso (enable_thinking=False).

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple sobre conocimiento científico, con formato de bloques de razonamiento y respuesta.
- Razonamiento de dominio específico en química: la model card reporta un 77,3 % de acierto en el fichero de test de química, frente al 40,4 % del Qwen3-8B sin entrenar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a preguntas de opción múltiple de un solo turno.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son preguntas de SciKnowEval y no se documenta cobertura de idiomas.
- Capacidades especiales: ninguna más allá del formato de razonamiento solicitado por el prompt de SciKnowEval; no hay visión ni audio.

## Casos de uso

- Análisis de regresión entre dominios: el checkpoint permite reproducir la comparación SDPO frente a GRPO en física y materiales descrita en el estudio, cargándolo con transformers y evaluándolo sobre los ficheros de test de SciKnowEval.
- Investigación sobre autodestilación: sirve como punto de partida para estudiar por qué el modelo deja de mostrar cálculos tras el entrenamiento con SDPO, inspeccionando las salidas crudas publicadas en el dataset camel-ai/opd_rl.
- Evaluación de conocimiento de química en formato de opción múltiple: con el prompt de SciKnowEval (system message con bloques de razonamiento y respuesta, opciones A–D) se obtiene un clasificador de respuestas de química razonablemente alineado con el dominio entrenado.
- Reproducción de experimentos académicos: al estar el código en el repositorio camel-ai/opd_rl (experiments/cross-dataset-regression/cross-domain-paper-setting/) y los checkpoints listados en results/checkpoints.md, se puede reejecutar el pipeline con verl.
- Estudio de la degradación del razonamiento con thinking desactivado: útil para comparar la calidad de las cadenas de razonamiento generadas con y sin modo thinking en el mismo modelo base.
- Docencia y divulgación sobre RLHF/RL en modelos de lenguaje: el checkpoint y su model card documentan de forma explícita hiperparámetros (8 respuestas por pregunta, lr 1e-5, 32 preguntas por paso) y resultados, lo que facilita explicar el método con un caso real.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo (%) | Qwen3-8B sin entrenar (%) |
|---|---|---|
| Physics | 32,0 | 59,5 |
| Chemistry | 77,3 | 40,4 |
| Material | 28,9 | 59,8 |
| Biology | 28,2 | 29,1 |

El hallazgo del experimento es que, con thinking desactivado, SDPO entrenado en física, química o biología queda 20–31 puntos por debajo de GRPO en los ficheros de física y materiales en el paso 400. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.190.735.360 parámetros en bfloat16 los pesos ocupan aproximadamente 16,4 GB (tamaño del repo), por lo que se necesita algo más de esa cifra para activaciones y caché KV.
- GPU recomendadas: no documentadas por el autor; por tamaño, una A100 40 GB o H100 encajan con holgura en bfloat16.
- GPU de consumo: no confirmado en la información disponible; en bfloat16 no cabe en GPUs de 16 GB, y requeriría cuantización (no publicada) para tarjetas de 24 GB.
- Opciones de despliegue: transformers con device_map="auto" y torch_dtype="bfloat16" (ejemplo oficial); el tag endpoints_compatible sugiere compatibilidad con text-generation-inference. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Química (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-chemistry-step400 | 8,19B | no disponible | 77,3 % | apache-2.0 | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B (sin entrenar) | 8B | no disponible en esta ficha | 40,4 % | apache-2.0 | Hugging Face |
| Checkpoints SDPO de física y biología del mismo estudio | 8,19B | no disponible | no disponible | apache-2.0 | Hugging Face (camel-ai/opd_rl) |
| GRPO sobre Qwen3-8B (referencia del estudio) | 8B | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es interna al estudio: frente al modelo base, este checkpoint gana 36,9 puntos en química pero pierde 27,5 en física, 30,9 en materiales y 0,9 en biología. No se dispone de datos de benchmarks frente a otros modelos de 8B de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única ejecución, no un modelo ajustado para producción; el propio autor lo describe como material para análisis.
- Regresión severa entre dominios: pierde entre 27 y 31 puntos en física y materiales respecto al modelo base, y en gran medida deja de mostrar cálculos.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento se limita a preguntas de opción múltiple con respuesta cerrada.
- Sesgos conocidos: no documentados; los datos son preguntas científicas de SciKnowEval y no se analiza su composición demográfica ni lingüística.
- Limitaciones de idioma: no se documenta cobertura multilingüe; los prompts de entrenamiento son los de SciKnowEval.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3-8B y su rendimiento fuera de química lo desaconseja para producción.
- El formato de salida esperado (bloques de razonamiento y respuesta definidos por el prompt de SciKnowEval) condiciona la calidad de las respuestas; fuera de ese formato el comportamiento no está caracterizado.
- El modo thinking debe permanecer desactivado (enable_thinking=False); no se documenta el comportamiento con thinking activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-chemistry-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta experiments/cross-dataset-regression/cross-domain-paper-setting/, con results/checkpoints.md)
- Fork de SDPO utilizado: lasgroup/SDPO, commit 3175342 (sin URL directa en la información proporcionada)
