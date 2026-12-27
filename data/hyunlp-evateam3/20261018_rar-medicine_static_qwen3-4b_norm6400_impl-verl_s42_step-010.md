# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-010

## Resumen
Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario hyunlp-evateam3. Se trata de un experimento de entrenamiento con refuerzo (RL) llevado a cabo con el framework veRL/FSDP, denominado "261018_medicine_static_pilot_seed42", en su paso 10 (step-010). El modelo está orientado a tareas del dominio médico, como sugiere el identificador "medicine" en el nombre del run.

Es un modelo de 4.000 millones de parámetros con arquitectura Qwen3, exportado en formato Transformers con pesos en BF16 (safetensors). El checkpoint incluye también la carpeta `original_checkpoint/` con los ficheros nativos de veRL/FSDP y sus metadatos. Su relevancia radica en ser un ejemplo reproducible de ajuste fino mediante RL sobre un modelo base instructivo, con semilla fijada (42) y trazabilidad de hashes SHA256 de los ficheros.

El modelo hereda la licencia Apache 2.0 del modelo base y está pensado para generación de texto conversacional. Al tratarse de un checkpoint intermedio (step 10), su rendimiento final puede no estar optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (exportado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (exportacion BF16 de Transformers); checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3. Sobre esta base se ha aplicado un ajuste fino mediante aprendizaje por refuerzo (RL) usando el framework veRL con FSDP (Fully Sharded Data Parallel), según se desprende del nombre del run (`rar-medicine_static_..._impl-verl`). La semilla utilizada es 42 y el checkpoint corresponde al paso 10 de entrenamiento del run `261018_medicine_static_pilot_seed42`.

El proceso de exportación incluye la verificación de tamaños remotos y hashes SHA256 antes de eliminar el checkpoint local, lo que indica una práctica de trazabilidad de artefactos. No se proporcionan detalles sobre el dataset de entrenamiento, número de tokens, composición ni si hubo fases adicionales de RLHF o DPO más allá del propio ajuste con RL mediante veRL. Tampoco se documentan innovaciones técnicas específicas del checkpoint.

## Capacidades
- Generación de texto conversacional en formato instructivo, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y resolución de tareas de dominio médico, dado el enfoque del run ("medicine").
- Capacidad de seguir instrucciones en formato chat/multi-turno, al estar basado en un modelo Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados en la model card).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de consulta médica para profesionales: el modelo, ajustado sobre un run de dominio médico, puede emplearse para generar respuestas orientativas en entornos de formación o apoyo a la decisión, siempre con supervisión humana.
- Clasificación y resumen de informes clínicos: generación de resúmenes estructurados a partir de textos médicos en un pipeline de procesamiento por lotes.
- Evaluación de experimentos de RL: al ser un checkpoint intermedio (step 10) con semilla fijada, sirve como referencia reproducible para comparar el efecto del ajuste con veRL frente al modelo base.
- Investigación en ajuste fino con RL sobre modelos pequeños: sirve como plantilla para reproducir runs de veRL/FSDP con trazabilidad de hashes SHA256.
- Prototipado de chatbots conversacionales de dominio específico: integración en entornos de desarrollo con la librería transformers y text-generation-inference (tags incluidos en el repo).
- Generación de preguntas y respuestas sintéticas para conjuntos de datos médicos: uso del checkpoint para aumentar datos de entrenamiento en experimentos académicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al ser un modelo de 4.000 millones de parámetros en BF16, la inferencia requiere aproximadamente 8-9 GB de VRAM solo para los pesos, más overhead de KV cache (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamaño, encaja en GPU consumer de gama alta (RTX 3090/4090, 24 GB) y en GPU profesionales (A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en GPU con 16 GB o más en BF16 (estimación no confirmada).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag incluido), endpoints compatibles (tag `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no están confirmadas en la información disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Tamaño del repositorio: 25,7 GB, que incluye tanto la exportación BF16 como el checkpoint nativo veRL/FSDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b (este) | 4B | No disponible | Apache 2.0 | Checkpoint de investigacion, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | No disponible | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (alternativa de tamano similar) | 3B | No disponible en la informacion proporcionada | Apache 2.0 | Publico en Hugging Face |

## Limitaciones y advertencias
- Es un checkpoint intermedio (step 10) de un run de "pilot"; su calidad no está validada y puede ser inferior al modelo base.
- El repositorio tiene 0 descargas y 0 likes: ausencia de validación comunitaria.
- No se documentan idiomas soportados ni longitud de contexto; riesgo de comportamiento inesperado fuera del dominio de entrenamiento.
- Aplicación en dominio médico: riesgo elevado de alucinaciones con implicaciones clínicas; no debe usarse para diagnóstico sin supervisión profesional.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el ajuste no incluyen garantías ni evaluación de seguridad clínica.
- No se detallan sesgos conocidos ni composición del dataset de RL, lo que dificulta auditar posibles sesgos.
- El tamaño del repo (25,7 GB) incluye el checkpoint nativo veRL/FSDP, no necesario para inferencia con Transformers.

## Enlaces
- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-010
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
