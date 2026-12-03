# camel-ai/opd_rl-qwen3-8b-think-grpo-material-step400

## Resumen

opd_rl-qwen3-8b-think-grpo-material-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo Qwen3-8B de Alibaba con el modo de razonamiento (thinking) activado. No se trata de un lanzamiento de producción, sino del paso 400 de una única ejecución de entrenamiento con GRPO (Group Relative Policy Optimization) sobre preguntas de nivel 3 del dominio Material del benchmark SciKnowEval. Forma parte de un estudio más amplio sobre si la autodestilización con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento en dominios no entrenados en comparación con GRPO.

El modelo tiene 8.190.735.360 parámetros y se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia es fundamentalmente académica: sirve como referencia empírica para comparar estrategias de RL sobre modelos de razonamiento y para reproducir los hallazgos del experimento cross-dataset del repositorio camel-ai/opd_rl.

El checkpoint muestra una mejora de +9,9 puntos en su dominio propio (Material: 75,7 % frente a 65,8 % del modelo sin entrenar), pero también una degradación moderada en los dominios de física, química y biología, lo que ilustra el fenómeno de regresión cross-domain que el estudio pretende documentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con modo thinking |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso con capacidad de razonamiento explícito mediante etiquetas think. Sobre esa base se aplicó GRPO, un algoritmo de optimización de política que estima ventajas relativas dentro de un grupo de respuestas por pregunta, sin necesidad de un modelo crítico separado. En esta ejecución se generaron 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-6 y recompensa basada únicamente en la respuesta final (answer reward), sin recompensa de formato ni de proceso.

Los datos de entrenamiento son preguntas de opción múltiple de nivel 3 del dominio Material de SciKnowEval (split de entrenamiento), presentadas en orden fijo, con 32 preguntas por paso. El entrenamiento se ejecutó con el framework verl sobre un fork de lasgroup/SDPO (commit 3175342). El checkpoint corresponde al paso 400 de 400, es decir, el estado final de la ejecución. No se documentan en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá del dominio Material.

## Capacidades

- Generación de texto con razonamiento explícito activado (modo thinking), produciendo bloques de razonamiento y respuesta separados.
- Resolución de preguntas de opción múltiple de nivel universitario en el dominio de ciencia de materiales.
- Razonamiento paso a paso sobre problemas científicos estructurados.
- Capacidad multilingüe heredada de Qwen3-8B (no verificada en esta ficha).
- No se documenta soporte de tool calling, function calling ni uso como agente en la información proporcionada.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el checkpoint sirve como punto de comparación reproducible para estudiar la regresión cross-domain de GRPO frente a SDPO en modelos de razonamiento.
- Evaluación de benchmarks científicos: permite medir la accuracy en los cuatro ficheros de test de SciKnowEval (física, química, material, biología) con la configuración documentada (16 muestras, temperatura 0,6, top-p 0,95).
- Reproducción de experimentos: al estar publicado el código en camel-ai/opd_rl y las salidas crudas en el dataset camel-ai/opd_rl, se puede auditar el efecto del entrenamiento paso a paso.
- Análisis de longitud de respuesta: el estudio documenta que las respuestas SDPO son 4-10 veces más cortas que las de GRPO, por lo que este checkpoint permite estudiar la relación entre brevedad y precisión.
- Estudio de alucinación inducida por profesor: las respuestas mencionan una solución "original" que solo el profesor vio, lo que constituye un caso de estudio sobre fuga de información privilegiada en autodestilización.
- Docencia y formación: útil para ilustrar en cursos de ML los riesgos de sobreajustar un modelo de razonamiento a un dominio estrecho.

## Benchmarks y rendimiento

Accuracy (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 69,5 | 71,3 |
| Chemistry | 50,0 | 52,9 |
| Material | 75,7 | 65,8 |
| Biology | 32,2 | 33,6 |

El cambio en el dominio propio (Material) es de +9,9 puntos [+5,6, +14,6] con intervalo del 95 % sobre preguntas. El modelo cumple el criterio del estudio para contar como evidencia de la conclusión (supera al modelo sin entrenar más allá del intervalo del 95 % en su propio fichero de test).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) con cuantización o contexto reducido; en GPUs de 16 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp mediante conversión a GGUF (no documentado explícitamente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio propio (Material) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-material-step400 | 8,19 B | no disponible | 75,7 % | Apache 2.0 | Hugging Face (camel-ai) |
| Qwen3-8B (base sin entrenar) | 8,19 B | no disponible | 65,8 % | Apache 2.0 | Hugging Face (Qwen) |
| Checkpoints SDPO del mismo estudio | 8,19 B | no disponible | 33-37 puntos por debajo de GRPO en Physics y Material | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación relevante es interna al estudio: GRPO supera a SDPO en los dominios cruzados, y este checkpoint es la referencia GRPO del dominio Material.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una sola ejecución, no un modelo ajustado ni validado para producción.
- Degradación cross-domain: pierde entre 1,4 y 2,9 puntos en física, química y biología respecto al modelo sin entrenar.
- Riesgo de alucinación específico: las respuestas del estudio mencionan una solución "original" que solo el profesor vio, un artefacto de la autodestilización.
- Respuestas 4-10 veces más cortas que las de GRPO, lo que puede indicar razonamiento truncado.
- Idiomas soportados no documentados en la información disponible; no se garantiza un comportamiento multilingüe verificado.
- Longitud de contexto no documentada en esta ficha; se hereda de Qwen3-8B pero no se confirma en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni evaluado para ello.
- No se documentan sesgos específicos; aplican los sesgos heredados de Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-material-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO (commit 3175342)
- Framework de entrenamiento: https://github.com/volcengine/verl
