# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-016

## Resumen

El modelo `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-016` es un checkpoint de ajuste fino derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 en Hugging Face. Se trata de la iteración número 16 (step 16) de un entrenamiento de la fase 1 denominado `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientado al dominio de la medicina mediante una metodología basada en rúbricas en línea (online rubrics) y ejecutado con el framework veRL.

El modelo conserva la arquitectura densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros según los metadatos del Hub, y se distribuye en formato safetensors en BF16 para inferencia, junto con un directorio `original_checkpoint/` que contiene los ficheros originales de veRL (solo parámetros del modelo). Por sus etiquetas y pipeline, está orientado a generación de texto conversacional y es compatible con text-generation-inference y endpoints.

Su relevancia es limitada pero específica: se trata de un artefacto de investigación (la model card indica explícitamente "Research use only") que documenta una etapa intermedia de un proceso de ajuste fino en dominio médico. No hay descargas ni likes, lo que refleja que es un checkpoint experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, sin parámetros activos por MoE) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo se publica en BF16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo transformer denso de 4.022.468.096 parámetros, resultado de un ajuste fino sobre Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó con veRL (Volcano Engine Reinforcement Learning), un framework de RL para modelos de lenguaje, dentro del run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El checkpoint publicado es el step 16 de esa fase.

La metodología empleada se denomina "online rubrics" aplicada al dominio de medicina, lo que sugiere un esquema de recompensa basado en rúbricas generadas o evaluadas en línea durante el entrenamiento, típico de los pipelines de RLHF/RLAIF con verificación estructurada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de DPO o RLHF convencional, ni innovaciones técnicas específicas más allá de las heredadas del modelo base Qwen3-4B-Instruct-2507.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas, heredando las capacidades multilingües del modelo base (aunque los idiomas no se listan explícitamente en los metadatos).
- Razonamiento y respuesta a preguntas de dominio médico como resultado del ajuste con rúbricas en línea sobre datos de medicina.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, al estar construido sobre Qwen3-4B-Instruct-2507.
- Compatibilidad con text-generation-inference y endpoints compatible, según las etiquetas del repositorio.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Presencia de etiquetas think en el modelo base Qwen3 (no se mencionan detalles adicionales en la model card).

## Casos de uso

- Evaluación experimental de metodologías de ajuste fino con rúbricas en línea: el checkpoint sirve como artefacto de investigación para comparar la fase 1 step 16 frente a otros steps o seeds del mismo run.
- Investigación en alineación para dominio médico: permite estudiar cómo un esquema de recompensas basado en rúbricas afecta a un modelo de 4B en tareas clínicas de generación de texto.
- Reproducibilidad de experimentos veRL: al incluir `original_checkpoint/` con los parámetros originales, investigadores pueden reanudar o auditar el entrenamiento.
- Prototipado de asistentes conversacionales de salud en entorno de laboratorio, siempre que se trate como uso de investigación y no como sistema clínico.
- Benchmarking comparativo de checkpoints intermedios: útil para medir la evolución del rendimiento a lo largo del entrenamiento (step 16 frente a pasos posteriores).
- Base para experimentos de cuantización y despliegue en entornos con recursos limitados, dado que el modelo en BF16 ronda los 8 GB y puede cuantizarse a 4 bits para GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros × 2 bytes) más memoria para el contexto y activaciones; en la práctica, 10-12 GB en configuraciones estándar.
- En cuantización de 4 bits (si se genera tras la conversión): aproximadamente 2,5-3 GB de pesos, con margen adicional para el contexto.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para inferencia en BF16 con contexto largo; RTX 4090 24 GB, RTX 3090 24 GB o RTX 4080 16 GB son suficientes en BF16 y holgadas en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en BF16 y en GPUs de 8-12 GB tras cuantización a 4 bits.
- Opciones de despliegue: text-generation-inference (etiqueta `text-generation-inference`), endpoints compatible según el Hub; vLLM, llama.cpp u Ollama serían posibles tras convertir a los formatos correspondientes, aunque no se documentan en el repo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (step 16, medicine online rubrics) | 4.022 M | No disponible | Apache 2.0 | Hugging Face, repo experimental |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M (aproximado, misma arquitectura) | No disponible en esta información | Apache 2.0 | Hugging Face, modelo oficial |
| Modelos de 4B de la competencia (p. ej. Llama 3.2 3B Instruct, Gemma 2 2B) | 2.000-3.000 M | No disponible en esta información | Licencias específicas de cada familia | Hugging Face |

La comparación directa más pertinente es con su modelo base Qwen/Qwen3-4B-Instruct-2507, del que hereda arquitectura, tamaño y licencia. Frente al base, este checkpoint incorpora el ajuste de fase 1 con rúbricas médicas en línea, pero no dispone de benchmarks publicados que permitan cuantificar la mejora. No hay datos disponibles para comparar rendimiento numérico con otras alternativas.

## Limitaciones y advertencias

- La model card indica explícitamente "Research use only", por lo que no debe emplearse en producción ni en aplicaciones clínicas reales sin validación adicional.
- Es un checkpoint intermedio (step 16) de una fase de entrenamiento; su rendimiento puede ser subóptimo frente a versiones posteriores del mismo run.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad, seguridad ni sesgos.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente crítico en dominio médico.
- No se documentan los idiomas soportados ni la longitud de contexto; deben verificarse experimentalmente antes de usarlo.
- Aunque la licencia es Apache 2.0, la restricción "research use only" de la model card debe respetarse como condición del autor.
- El repositorio ocupa 25,7 GB, ya que incluye tanto el modelo BF16 como el checkpoint original de veRL; hay que prever espacio en disco y seleccionar los ficheros adecuados.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de dominio médico, no auditados en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-016
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de entrenamiento veRL (referencia): https://github.com/volcengine/verl
- No se han encontrado papers, blogs, repos adicionales ni demos en la búsqueda web proporcionada.
