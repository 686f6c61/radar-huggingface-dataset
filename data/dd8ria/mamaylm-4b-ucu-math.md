# dd8ria/MamayLM-4B-ucu-math

## Resumen

MamayLM-4B-ucu-math es un ajuste fino mediante LoRA SFT del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario dd8ria en el contexto del curso UCU AI 2026 (HW4). El modelo está especializado en la resolución de problemas de matemáticas de quinto de primaria en ucraniano, empleando un formato de salida de "plan corto + código Python" donde el código se ejecuta de forma externa y la variable `answer` contiene la predicción final.

El modelo parte de la arquitectura Gemma 3 de 4B parámetros (4.300.079.472 parámetros según los safetensors) y hereda las capacidades multimodales image-text-to-text del modelo base. Se entrenó con 4.056 ejemplos procedentes de 4.120 problemas, combinando el split de entrenamiento de una competición (1.205 ejemplos) con 2.851 problemas sintéticos generados para 29 habilidades distintas.

Su relevancia radica en demostrar una mejora sustancial mediante ajuste fino supervisado con destilación desde Qwen3-4B: la precisión en validación pasa de 0,595 (uso de herramienta sin ajuste) a 0,987 (modelo ajustado con tool), alcanzando 0,997 con self-consistency de 5 muestras. Es un caso práctico de especialización de un modelo pequeño para una tarea concreta con recursos muy limitados (una única GPU T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), multimodal image-text-to-text |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max_len 1024) |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; pesos fusionados en 16-bit; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Metodo de ajuste | LoRA SFT (Unsloth, QLoRA 4-bit, r=16, alpha=16) |
| Tamano del repo | 8,6 GB |
| Descargas | 49 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre MamayLM-Gemma-3-4B-IT-v1.0, que a su vez deriva de la familia Gemma 3 de Google. La arquitectura subyacente es un transformer decoder-only multimodal (image-text-to-text) de aproximadamente 4.300 millones de parámetros. El ajuste se realizó con Unsloth empleando QLoRA de 4 bits, rango 16, alpha 16, learning rate 0,0002, 2 épocas, batch efectivo de 16 (4×4), longitud máxima de 1024 tokens y pérdida calculada únicamente sobre las respuestas. Todo el entrenamiento se ejecutó en una sola GPU T4. Los pesos resultantes se fusionaron en 16 bits.

Los datos de entrenamiento combinan 1.205 ejemplos del split de entrenamiento de la competición `train.csv` (excluyendo el split de validación) con 2.851 problemas sintéticos generados para 29 habilidades, con respuestas calculadas por el generador y descartando problemas que coincidían con enunciados de test o validación. Las soluciones se obtuvieron por destilación desde Qwen/Qwen3-4B (sin modo thinking), con 4 muestras por problema a temperatura 0,7, conservando únicamente aquellas cuyo código devolvía la respuesta correcta y cuyo plan estaba en ucraniano (rejection sampling). En total, 4.056 ejemplos procedentes de 4.120 problemas. La innovación principal es el formato de salida estructurado "plan corto + código Python ejecutable", que delega el cálculo aritmético a un intérprete externo.

## Capacidades

- Resolución de problemas de matemáticas verbales de quinto de primaria en ucraniano.
- Generación de un plan de resolución corto en ucraniano seguido de código Python ejecutable.
- Ejecución externa del código generado, tomando la variable `answer` como predicción.
- Razonamiento multi-paso estructurado (planificación + implementación).
- Capacidades multimodales heredadas del modelo base Gemma 3 (image-text-to-text), aunque el ajuste se centra en texto matemático.
- Soporte de tool-use en el sentido de generación de código como herramienta.
- Capacidades conversacionales heredadas del modelo base IT.
- Capacidades multilingües limitadas al ucraniano para la tarea objetivo, aunque el modelo base puede conservar competencias en otros idiomas.

## Casos de uso

- Evaluación educativa automatizada: el modelo puede corregir y resolver problemas de matemáticas de primaria en ucraniano generando el plan y el código de resolución, lo que permite verificar la respuesta ejecutando el código de forma determinista.
- Tutoría matemática en ucraniano: integrado en una plataforma educativa, puede explicar el plan de resolución paso a paso a estudiantes de quinto de primaria, con la ventaja de que el cálculo se delega a Python y no depende de la aritmética del modelo.
- Generación de datasets de problemas matemáticos: el formato sintético empleado en el entrenamiento (29 habilidades) puede reutilizarse para ampliar corpus educativos en ucraniano con respuestas verificables.
- Benchmarking de modelos pequeños en tareas STEM: sirve como referencia de hasta dónde puede llegar un ajuste LoRA de 4B parámetros con una sola T4 en una tarea matemática acotada.
- Pipeline de verificación de soluciones: dado un problema y una solución candidata, el modelo puede generar código que reproduzca el resultado y compararlo con la respuesta esperada, útil en sistemas de evaluación automática.
- Investigación en destilación: el flujo de rejection sampling desde Qwen3-4B documentado en la model card es replicable para otras tareas de razonamiento con verificación ejecutable.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B parámetros con pesos en 16 bits (8,6 GB de repo), puede servirse en infraestructura modesta para la tarea específica.

## Benchmarks y rendimiento

Resultados de validación sobre un split estratificado fijo del 20% de `train.csv` (semilla 42), publicados en la model card:

| Configuracion (MamayLM) | Precision en validacion |
|---|---|
| tool | 0,595 |
| zero_shot | 0,719 |
| cot | 0,820 |
| few_shot_cot | 0,833 |
| tool_few_shot | 0,912 |
| tool_few_shot_sc5 | 0,938 |
| ft_tool (modelo ajustado) | 0,987 |
| ft_tool_sc5 (modelo ajustado, self-consistency 5) | 0,997 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8,6 GB de pesos, más overhead de activaciones y contexto; en torno a 10-12 GB según longitud de secuencia.
- VRAM estimada en cuantización 4-bit: aproximadamente 2,5-3 GB de pesos, más overhead; viable en GPUs consumer de 8 GB.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060/4060 (12-16 GB), RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU consumer: sí, especialmente en cuantización 4-bit u 8-bit.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en la información disponible).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ucu-math | 4,3B | no disponible (entrenado a 1024) | Matemáticas ucraniano, plan + código | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4B | no disponible | Modelo base IT multilingüe | gemma | Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible | Razonamiento general, profesor de destilación | no disponible en la informacion | Hugging Face |

El modelo ajustado supera al base en la tarea específica (0,595 en modo tool sin ajuste frente a 0,987 tras el ajuste), aunque la comparación directa con Qwen3-4B en esta tarea no se reporta en la información disponible.

## Limitaciones y advertencias

- Especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no está evaluado.
- El modelo depende de la ejecución externa del código Python generado; requiere un intérprete seguro y aislado para evitar riesgos de ejecución arbitraria.
- Riesgo de alucinación en el plan de resolución o en el código generado si el problema se sale de la distribución de entrenamiento (29 habilidades sintéticas y problemas de competición).
- Sesgos heredados del modelo base Gemma 3 y de los datos de destilación de Qwen3-4B, no documentados.
- Licencia gemma: sujeta a los términos de uso de Gemma de Google, con posibles restricciones para uso comercial; revisar antes de producción.
- Solo se declara soporte de ucraniano; el rendimiento en otros idiomas no está garantizado.
- Entrenado con max_len 1024; problemas o planes más largos pueden truncarse.
- El split de validación es fijo (semilla 42) sobre datos de competición, por lo que la generalización a problemas externos no está confirmada.
- Modelo con 49 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dd8ria/MamayLM-4B-ucu-math
- Adaptador LoRA: https://huggingface.co/dd8ria/MamayLM-4B-ucu-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-4B
