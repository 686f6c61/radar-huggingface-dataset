# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-physics-best-step225

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-physics-best-step225 es un checkpoint de investigación publicado por camel-ai, el equipo detrás del framework CAMEL. No se trata de un modelo pensado para producción, sino de un artefacto experimental que forma parte de un estudio sobre si la autodestilización con información privilegiada en el prompt del profesor (SDPO) degrada el razonamiento de un modelo respecto a GRPO en dominios para los que no fue entrenado.

El modelo parte de Qwen/Qwen3-8B con el modo de razonamiento desactivado (thinking off) y se afina mediante SDPO sobre el split de entrenamiento de SciKnowEval nivel 3 en la asignatura de Física, con preguntas de opción múltiple. El checkpoint corresponde al paso 225 de 400, seleccionado por ser el que mejor puntuación de validación obtiene en su propio dominio.

Su relevancia es metodológica: sirve como evidencia empírica de que SDPO, aplicado en estas condiciones, mejora la precisión en el dominio de entrenamiento (75,6 % frente al 59,5 % del modelo sin entrenar) pero arrastra un olvido catastrófico severo en dominios vecinos, como Material (40,8 % frente a 59,8 %) y Biología (28,5 % frente a 29,1 %). La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso de 8.190.735.360 parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantización | No disponible en la model card; al ser pesos safetensors en bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar, aunque el autor no lo documenta |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Qwen3-8B, un transformer decoder-only denso con 8.190 millones de parámetros, sin mezcla de expertos. El ajuste se realiza con SDPO (self-distillation con información privilegiada en el prompt): el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta, y se generan 8 respuestas por pregunta con un learning rate de 1e-5. El entrenamiento usa verl y es un reentrenamiento con parada temprana del comando original de xinhua.

Los datos de entrenamiento son el split de entrenamiento de SciKnowEval nivel 3 de la asignatura de Física, con preguntas de opción múltiple en orden fijo y 32 preguntas por paso. El modo thinking está desactivado durante todo el proceso. El checkpoint publicado es el paso 225 de 400, elegido por su mejor puntuación de validación en el dominio propio. No se documentan fases de RLHF ni DPO adicionales, ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en formato SciKnowEval, con bloques de razonamiento y respuesta solicitados por el system prompt.
- Razonamiento de dominio específico en Física a nivel de nivel 3 de SciKnowEval, con precisión del 75,6 % en su propio test.
- Resolución de problemas con cálculo paso a paso, aunque el estudio señala que el modelo tiende a dejar de mostrar cálculos tras el entrenamiento SDPO.
- Funciona con el chat template de Qwen3 con `enable_thinking=False`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües específicas en la model card.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Investigación sobre métodos de ajuste: el checkpoint sirve para reproducir y analizar el comportamiento de SDPO frente a GRPO en tareas de razonamiento científico, comparando curvas de precisión por paso y dominio.
- Estudio de olvido catastrófico: permite medir cuánto degrada un ajuste estrecho en Física el rendimiento en Química, Material y Biología, con cifras concretas de referencia (por ejemplo, la caída de 59,8 % a 40,8 % en Material).
- Evaluación de formatos de respuesta: útil para analizar si el modelo respeta las etiquetas de razonamiento y respuesta solicitadas en el system prompt y cómo varía la tasa de cumplimiento con el entrenamiento.
- Reproducibilidad de experimentos: al estar el código en el repositorio camel-ai/opd_rl y las salidas crudas en el dataset camel-ai/opd_rl, se puede reentrenar y comparar el paso 225 con otros checkpoints de la misma tanda.
- Análisis de decodificación: con temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos, sirve para estudiar la varianza de respuestas y la estabilidad del razonamiento en opción múltiple.
- Docencia e ilustración de metodologías: como ejemplo práctico de autodestilización con profesor EMA y de los riesgos de sobreajustar a un único dominio científico.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 75,6 | 59,5 |
| Chemistry | 44,6 | 40,4 |
| Material | 40,8 | 59,8 |
| Biology | 28,5 | 29,1 |

Hallazgo del experimento al que pertenece el checkpoint: con thinking desactivado, SDPO entrenado en Física, Química o Biología queda entre 20 y 31 puntos por debajo de GRPO en los ficheros de test de Physics y Material en el paso 400, y en gran medida deja de mostrar cálculos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para secuencias largas.
- En cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala con 8.192 tokens nuevos; RTX 4090 (24 GB) para inferencia en bfloat16 con lotes pequeños; RTX 3090/4080 para cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 y en GPUs de 12-16 GB si se cuantiza, aunque sin versiones oficiales publicadas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag del repo) y endpoints compatibles; llama.cpp/Ollama y vLLM no están documentados por el autor para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SciKnowEval Physics | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SDPO, paso 225) | 8,19 B | No disponible | 75,6 % | Apache 2.0 | Hugging Face |
| Qwen3-8B sin entrenar | 8,19 B | No disponible en la ficha | 59,5 % | Apache 2.0 | Hugging Face |
| SDPO entrenado en Física/Química/Biología (paso 400, referencia del estudio) | 8,19 B | No disponible | 20-31 puntos por debajo de GRPO en Physics y Material | Apache 2.0 | Repositorio del proyecto |
| GRPO (referencia del estudio) | 8,19 B | No disponible | Superior a SDPO en Physics y Material al paso 400 | No disponible | No disponible |

## Limitaciones y advertencias

- No es una versión ajustada para producción: el propio autor lo describe como un checkpoint de una única ejecución conservado para análisis.
- Olvido catastrófico documentado: pierde 19 puntos en Material (59,8 % a 40,8 %) y no mejora en Biología (28,5 % frente a 29,1 %) respecto al modelo sin entrenar.
- Degradación del razonamiento: el estudio indica que el modelo deja en gran medida de mostrar cálculos tras el entrenamiento SDPO.
- Inferior a GRPO en los dominios no entrenados, con diferencias de 20 a 31 puntos en Physics y Material al paso 400.
- Entrenado con thinking desactivado; no se ha validado su comportamiento con el modo de razonamiento activado.
- Entrenado sobre un único dominio (Física, SciKnowEval nivel 3) y con orden de preguntas fijo, lo que puede introducir sesgos de ordenación y sobreajuste al formato.
- Riesgo de alucinación no cuantificado en la model card; al ser un modelo de 8 B afinado en opción múltiple, la generalización fuera de ese formato es incierta.
- Idiomas soportados no declarados; no hay garantías documentadas de calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el olvido catastrófico desaconsejan su despliegue en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-physics-best-step225
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: `camel-ai/opd_rl` (ruta `experiments/cross-dataset-regression/cross-domain-paper-setting/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
