# camel-ai/opd_rl-qwen3-8b-nothink-grpo-physics-step400

## Resumen

opd_rl-qwen3-8b-nothink-grpo-physics-step400 es un checkpoint de investigación publicado por camel-ai, el equipo detrás del framework CAMEL para agentes. Se trata de un ajuste mediante aprendizaje por refuerzo (GRPO) sobre Qwen3-8B con el modo de razonamiento desactivado, entrenado exclusivamente sobre el split de entrenamiento de la asignatura de Física del benchmark SciKnowEval (preguntas de opción múltiple de nivel 3). No es una versión pulida para producción, sino un artefacto conservado para analizar un experimento controlado sobre destilación autónoma con información privilegiada (SDPO) frente a GRPO.

El modelo forma parte de un estudio que compara si la destilación autónoma con información privilegiada en el prompt del profesor degrada el rendimiento en dominios no entrenados respecto a GRPO. Este checkpoint concreto es la rama GRPO del estudio y sirve como referencia de control: alcanza un 83,4 % de acierto en su propio fichero de test de Física frente al 59,5 % del Qwen3-8B sin entrenar, lo que confirma que el ajuste por refuerzo sí transfiere a la tarea objetivo.

Su relevancia es metodológica más que práctica: permite reproducir y auditar la conclusión del estudio (que SDPO con el modo think desactivado queda 20-31 puntos por debajo de GRPO en Física y Material en el paso 400) y aporta un punto de comparación limpio con los checkpoints SDPO del mismo repositorio. La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.190 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), sin mezcla de expertos |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; el repositorio no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.190 millones de parámetros, con el modo de razonamiento (thinking) desactivado en todas las fases. El ajuste se realiza con GRPO (Group Relative Policy Optimization), una variante de RL sin crítico que estima la ventaja normalizando las recompensas dentro de un grupo de respuestas por pregunta. En este run se generan 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-6 y una recompensa basada únicamente en la corrección de la respuesta final, sin recompensas intermedias de formato o de proceso.

Los datos de entrenamiento son preguntas de opción múltiple (A-D) de nivel 3 del benchmark SciKnowEval, restringidas a la asignatura de Física y en orden fijo, con 32 preguntas por paso. El checkpoint publicado corresponde al paso 400 de 400, es decir, el final del entrenamiento. El código de entrenamiento es verl, ejecutado sobre un fork de lasgroup/SDPO (commit 3175342). No se documenta en la model card el volumen total de tokens vistos ni la composición completa del dataset más allá de la asignatura y el nivel indicados. Las prompts de evaluación siguen la plantilla de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y de respuesta, la pregunta con las opciones y la instrucción de razonar paso a paso.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en el dominio científico, específicamente Física a nivel de grado.
- Razonamiento de tipo cadena de pensamiento en formato textual (bloques de razonamiento seguidos de respuesta), aunque el modo thinking nativo de Qwen3 está desactivado.
- Resolución de problemas de Física con cálculo explícito en algunos casos; la model card señala que los modelos SDPO del estudio dejan de mostrar cálculos, lo que implica que este checkpoint GRPO sí los conserva en mayor medida.
- Capacidades heredadas de Qwen3-8B (generación libre, código, matemáticas, multilingüismo) no verificadas ni evaluadas en este checkpoint; el ajuste RL puede haberlas degradado parcialmente.
- No se documenta soporte de tool calling ni de function calling en la información proporcionada.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de la cadena de pensamiento textual.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Reproducción de experimentos de RL: sirve como rama de control GRPO para comparar contra los checkpoints SDPO del mismo repositorio y validar la conclusión del estudio sobre la degradación en dominios no entrenados.
- Auditoría metodológica: permite inspeccionar cómo afecta el entrenamiento con recompensa solo en la respuesta final a la estructura del razonamiento generado, comparando las salidas con las del modelo base.
- Evaluación de transferencia entre dominios: con los cuatro ficheros de test de SciKnowEval (Física, Química, Material, Biología) se puede medir la generalización o el olvido catastrófico tras el ajuste en una sola asignatura.
- Investigación sobre modos de razonamiento: al estar entrenado con thinking desactivado, sirve para estudiar la diferencia de comportamiento frente a checkpoints equivalentes con thinking activo.
- Punto de partida para ajuste posterior: al ser un checkpoint Apache 2.0 sobre Qwen3-8B, puede usarse como inicialización para experimentos propios de RL o SFT en dominios científicos.
- Docencia e investigación en evaluación de LLM: útil en cursos o trabajos sobre benchmarks de conocimiento científico y sobre metodologías de RLHF/RLVR, dado que el dataset de salidas crudas está publicado.
- No se recomienda su uso en producción para atención al cliente, generación de código o tareas generales, ya que no ha sido evaluado en esos dominios y el ajuste está restringido a un único dominio.

## Benchmarks y rendimiento

Resultados en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo (GRPO, paso 400) | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 83,4 % | 59,5 % | +23,9 |
| Chemistry | 49,1 % | 40,4 % | +8,7 |
| Material | 63,2 % | 59,8 % | +3,4 |
| Biology | 29,4 % | 29,1 % | +0,3 |

El modelo supera al base en las cuatro asignaturas, con la mayor ganancia en su dominio de entrenamiento. La model card no publica resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 16,4 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se necesitan del orden de 18-20 GB en función de la longitud de contexto.
- GPU recomendadas para bfloat16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada. En consumer, una RTX 4090 de 24 GB puede alojar los pesos en bfloat16, aunque con margen ajustado para contextos largos.
- Cuantización: no se publican variantes GGUF, AWQ ni GPTQ en el repositorio; sería necesario generarlas a partir de los safetensors para desplegar en GPUs con menos de 16 GB.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (el repositorio está marcado como endpoints_compatible) y vLLM. llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SciKnowEval Física | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-grpo-physics-step400 | 8,19 B | No disponible | 83,4 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base, thinking off) | 8,19 B | No disponible en esta ficha | 59,5 % | Apache 2.0 | Hugging Face |
| Checkpoints SDPO del mismo estudio (opd_rl) | 8,19 B | No disponible | 20-31 puntos por debajo de GRPO en Física y Material | Apache 2.0 | Hugging Face (repositorio camel-ai/opd_rl) |

La comparación relevante es interna al estudio: este checkpoint es la referencia GRPO frente a las variantes SDPO entrenadas en Física, Química o Biología. No se dispone de datos comparativos con otros modelos de 8B en SciKnowEval en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de un único run, no una versión ajustada para producción; la propia model card lo describe como material para análisis.
- El ajuste está restringido a Física de nivel 3 de SciKnowEval; el rendimiento en otros dominios científicos es desigual (Biología apenas mejora 0,3 puntos) y no se ha evaluado en tareas generales.
- Riesgo de olvido catastrófico de capacidades del modelo base (código, matemáticas generales, multilingüismo) tras el RL; no hay evaluaciones que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos de 8B y acentuado por el ajuste con recompensa solo en la respuesta final, que no penaliza razonamientos incorrectos que acaban en una respuesta correcta.
- El modo thinking está desactivado, lo que limita la profundidad de razonamiento en problemas que requieren cadenas largas.
- Sesgos: no documentados en la model card; se heredan los del corpus de entrenamiento de Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su rendimiento fuera del dominio de entrenamiento es incierto.
- Los prompts de evaluación son específicos de SciKnowEval (bloques de razonamiento y respuesta); el comportamiento con otras plantillas de prompt no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-grpo-physics-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: camel-ai/opd_rl, ruta `experiments/cross-dataset-regression/cross-domain-paper-setting/` (con `results/checkpoints.md`)
- Dataset de salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de código de entrenamiento: lasgroup/SDPO, commit `3175342`
- Librería de entrenamiento: verl
