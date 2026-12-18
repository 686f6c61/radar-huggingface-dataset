# Monibee-Fudgekins/gemma-coder

## Resumen

gemma-coder es un ajuste fino (fine-tune) defensivo de seguridad del modelo `google/gemma-4-E4B-it`, publicado por el usuario Monibee-Fudgekins en Hugging Face. El modelo está orientado a la revisión de código seguro: decidir si una función es vulnerable, clasificar la debilidad según su identificador CWE y proponer una reescritura segura. Se entrenó mediante QLoRA de 4 bits con Unsloth sobre conjuntos de datos de detección de defectos y vulnerabilidades (CodeXGLUE, DiverseVul, BigVul y CVEfixes), además de pares de parches defensivos de ExploitGym.

El modelo se distribuye en dos formatos: pesos fusionados en 16 bits (safetensors) y una compilación GGUF cuantizada en `q4_k_m` para llama.cpp y Ollama. La licencia declarada es Apache 2.0. El repositorio ocupa 172,8 GB y acumula 575 descargas en el momento de la consulta. La información de la model card es limitada en cuanto a arquitectura interna, idiomas y número exacto de parámetros, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `google/gemma-4-E4B-it`, familia Gemma 4; arquitectura interna no detallada en la model card) |
| Parametros totales | No disponible (el identificador del modelo base sugiere escala E4B, pero no se confirma en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud máxima de secuencia usada en entrenamiento: 768 tokens) |
| Tipos de cuantizacion | GGUF `q4_k_m`; pesos fusionados en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits fusionados) y GGUF (`q4_k_m`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta con QLoRA de 4 bits usando Unsloth, con LoRA de rango 16 y alpha 32 aplicado a las capas de atención y MLP. El entrenamiento emplea una tasa de aprendizaje de 0,0001, longitud máxima de secuencia de 768 tokens y el optimizador `adamw_8bit`. Se completó el ciclo 4 (4.000 de 4.000 pasos). No se detalla en la model card la arquitectura interna del modelo base (transformer, MoE u otra), ni el número de tokens totales de entrenamiento.

Los datos de entrenamiento provienen de `google/code_x_glue_cc_defect_detection`, `bstee615/diversevul`, `bstee615/bigvul`, `hitoshura25/cvefixes` y pares de parches defensivos de ExploitGym (solo pares vulnerable/parcheado, sin código de exploit). Las funciones se formatearon en tres tareas de chat (detección, clasificación CWE y corrección segura), se deduplicaron, se limitó su longitud y se dividieron 60/20/20 (entrenamiento/validación/prueba) por hash de función con semilla fija. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Revisión de código seguro: determinar si una función es vulnerable.
- Clasificación de debilidades por CWE (identificador top-1).
- Propuesta de reescritura segura de código vulnerable.
- Generación de código que evita clases comunes de debilidades.
- Formato conversacional de chat con tres tareas específicas (detectar, clasificar CWE, corregir).
- Capacidad de imagen-a-texto heredada del modelo base, según las etiquetas del repositorio (`image-text-to-text`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Revisión de pull requests en CI/CD: el modelo puede analizar funciones modificadas y emitir una señal de vulnerabilidad junto con la categoría CWE, integrándose como paso de comprobación previo a la fusión.
- Triage de hallazgos de análisis estático: clasificar alertas por CWE para priorizar las revisiones manuales y reducir falsos positivos.
- Sugerencia de parches defensivos: generar reescrituras seguras de funciones marcadas como vulnerables, que luego un desarrollador revisa y prueba.
- Formación en seguridad: usar el modelo como asistente para explicar por qué una función es vulnerable y cómo corregirla en entornos de aprendizaje.
- Auditoría de código heredado: procesar funciones de repositorios antiguos para detectar patrones de debilidad conocidos (inyección, desbordamientos, etc.).
- Asistencia en desarrollo seguro: generar código nuevo que evite clases de debilidad comunes, como complemento a las herramientas de análisis estático.
- Análisis de parches de seguridad: comparar pares vulnerable/parcheado para documentar la corrección aplicada.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación en validación (520 elementos) y prueba retenida (517 elementos, puntuada una vez en la promoción):

| Modelo | Detection F1 | CWE top-1 | Fix-validity (proxy) |
|---|---|---|---|
| Este ajuste (validación) | 0,6693 | 0,4222 | 0,9310 |
| Base (adaptador desactivado, validación) | 0,5540 | 0,0667 | 0,9181 |
| Este ajuste (prueba retenida) | 0,7229 | 0,4118 | 0,9442 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 172,8 GB, lo que incluye pesos en 16 bits y la compilación GGUF; el tamaño exacto de inferencia depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no especificadas en la model card.
- Compatibilidad con GPU de consumo: no confirmada; la versión GGUF `q4_k_m` está pensada para llama.cpp y Ollama, lo que facilita su despliegue en hardware más modesto, pero no se detallan requisitos mínimos.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp y Ollama (GGUF `q4_k_m`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia es el modelo base `google/gemma-4-E4B-it`, frente al cual el ajuste mejora el Detection F1 (0,6693 frente a 0,5540 en validación) y la clasificación CWE top-1 (0,4222 frente a 0,0667), con una mejora menor en la validez del parche (0,9310 frente a 0,9181).

## Limitaciones y advertencias

- Las etiquetas de vulnerabilidad extraídas de commits pueden ser ruidosas.
- La puntuación de corrección (fix score) es un proxy, no una prueba de que la debilidad haya desaparecido.
- Uso previsto exclusivamente defensivo: no debe emplearse para desarrollo de exploits, seguridad ofensiva ni parcheo automático sin revisión.
- No apto para decisiones críticas de seguridad sin supervisión humana.
- Siempre hay que revisar y probar el código generado.
- La información de idiomas soportados no está disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene verificar.
- Riesgo de alucinación en la clasificación CWE y en las reescrituras propuestas no cuantificado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monibee-Fudgekins/gemma-coder
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset CodeXGLUE defect detection: https://huggingface.co/datasets/google/code_x_glue_cc_defect_detection
- Dataset DiverseVul: https://huggingface.co/datasets/bstee615/diversevul
- Dataset BigVul: https://huggingface.co/datasets/bstee615/bigvul
- Dataset CVEfixes: https://huggingface.co/datasets/hitoshura25/cvefixes
- DOI: https://doi.org/10.57967/hf/9904
