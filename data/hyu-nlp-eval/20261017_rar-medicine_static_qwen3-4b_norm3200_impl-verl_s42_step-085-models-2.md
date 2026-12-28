# HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-085-models-2

## Resumen

Este repositorio contiene un checkpoint de un modelo derivado de Qwen/Qwen3-4B-Instruct-2507, afinado por HYU-NLP-EVAL dentro de una ejecución piloto denominada `261017_medicine_static_pilot_seed42` (semilla 42, paso 85). El identificador del repositorio indica que se trata de un ajuste con el framework veRL sobre un conjunto de evaluación estático de ámbito médico con 3200 ejemplos normalizados. No es, por tanto, un modelo de nueva invención, sino un fine-tune experimental del modelo instruct de 4 mil millones de parámetros de Qwen.

La relevancia de este tipo de checkpoints es que documentan el estado intermedio de un proceso de entrenamiento con RL/ajuste supervisado en un dominio vertical (medicina), conservando tanto el export en BF16 para Transformers como el checkpoint nativo veRL/FSDP. Su utilidad principal es la reproducibilidad de experimentos y la evaluación comparativa, no el despliegue en producción.

La información disponible es limitada: procede únicamente de los metadatos de Hugging Face y de la model card, que es muy escueta y no documenta composición del dataset, hiperparámetros de entrenamiento, benchmarks ni idiomas. Todos los datos no verificables se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507; detalles no disponibles) |
| Parámetros totales | 4B (según modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantización | No disponible (checkpoint exportado en BF16; no se listan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export BF16 para Transformers) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3-4B-Instruct-2507, un Transformer de 4B de parámetros con backend de ejecución `transformers`. El checkpoint ha sido afinado con el framework veRL (biblioteca de reinforcement learning para LLMs sobre infraestructura FSDP), según indica la model card al referenciar `original_checkpoint/` como los "exact native veRL/FSDP checkpoint files". La ejecución se etiqueta como `261017_medicine_static_pilot_seed42`, con semilla 42 y checkpoint en el paso 85.

Los metadatos del nombre del repositorio sugieren un ajuste sobre un conjunto de evaluación estático de ámbito médico con 3200 ejemplos normalizados ("static", "norm3200"). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset, la metodología (RLHF, DPO, SFT, RL con recompensa sintética) ni innovaciones técnicas concretas más allá del uso de veRL. Tampoco se especifica si el export BF16 es el único formato entregado o si existen variantes cuantizadas.

## Capacidades

- Generación de texto y conversación, heredadas del modelo base instruct Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas: capacidades del modelo base no verificadas en esta ficha por ausencia de benchmarks.
- Generación y análisis de código: no se documenta explícitamente para este checkpoint.
- Soporte de tool calling / function calling: no disponible (depende del modelo base; la model card no lo menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo "idiomas" del repo está vacío).
- Capacidad especial de dominio: ajuste orientado a evaluación estática en medicina según la nomenclatura del experimento.

## Casos de uso

- Reproducción de experimentos de ajuste con veRL: el repositorio incluye el checkpoint nativo veRL/FSDP en `original_checkpoint/`, lo que permite reanudar entrenamientos o comparar métodos de ajuste en el mismo entorno.
- Evaluación comparativa de fine-tunes médicos: al ser un checkpoint intermedio del paso 85, resulta útil como punto de referencia para medir el efecto del entrenamiento sobre el modelo base Qwen3-4B-Instruct-2507 en tareas médicas.
- Análisis de la curva de aprendizaje: comparar este paso 85 con otros checkpoints de la misma ejecución (`seed42`) permite estudiar la evolución del rendimiento durante el ajuste.
- Investigación sobre alineación y RL en dominio sanitario: sirve como panel de pruebas para estudiar alucinaciones o sesgos inducidos en un modelo pequeño (4B) entrenado con datos médicos.
- Base para ajustes posteriores: al partir de Qwen3-4B-Instruct-2507, el checkpoint puede servir como punto de partida para nuevos fine-tunes en subdominios médicos con menos recursos computacionales.
- Evaluación de pipelines de inferencia con Transformers: el export BF16 está listo para cargarse con `transformers` y probar integraciones con TGI o endpoints compatibles (según los tags `text-generation-inference` y `endpoints_compatible`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas del dominio médico para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los 4B de parámetros y activaciones; no se publican cifras exactas.
- En cuantización 4-bit (no incluida en el repo): se estima un rango de 2,5-3,5 GB de VRAM, aunque el repositorio no distribuye pesos cuantizados y los datos son orientativos.
- GPU recomendadas: tarjetas con al menos 16 GB de VRAM en BF16 (RTX 4090, L4, A10G) para inferencia cómoda; el modelo también puede cargarse en GPU consumer de 8-12 GB con cuantización si se genera el formato.
- Opciones de despliegue: `transformers` (biblioteca indicada), `text-generation-inference` y endpoints compatibles (según los tags del repo). No se menciona soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado en el repo |
|---|---|---|---|---|
| Este checkpoint (fine-tune Qwen3-4B, paso 85) | 4B | No disponible | apache-2.0 | Publicado en Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | apache-2.0 (según base_model) | Modelo base del fine-tune |
| Otros fine-tunes médicos de 4B | No disponible | No disponible | No disponible | No se comparan en la información proporcionada |

No se dispone de información suficiente para comparar benchmarks o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es mínima: no documenta datos de entrenamiento, metodología de evaluación ni resultados, lo que impide validar su calidad.
- El repositorio es un checkpoint intermedio (paso 85) de una ejecución piloto; no hay garantía de que represente un modelo convergido o listo para producción.
- Riesgo de alucinación: no evaluado en esta información; los modelos de 4B afinados en dominios sensibles como medicina requieren validación externa antes de cualquier uso clínico.
- Sesgos: no documentados; la ausencia de información sobre el dataset impide evaluar sesgos demográficos o culturales.
- Idiomas soportados: no disponibles; no se puede asumir multilingüismo sin verificación.
- Licencia apache-2.0: permite uso comercial y modificación, pero el modelo base Qwen puede tener condiciones adicionales no reflejadas en la card de este repo; conviene revisar la licencia del modelo base.
- El repo pesa 25,7 GB por incluir el export BF16 y el checkpoint nativo veRL/FSDP; la descarga completa puede ser innecesaria si solo se desea el export para inferencia.
- No se recomienda su uso en aplicaciones médicas reales sin auditoría adicional, dado el carácter experimental y la falta de benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-085-models-2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referenciado por el autor): no se proporciona enlace en la información disponible.
