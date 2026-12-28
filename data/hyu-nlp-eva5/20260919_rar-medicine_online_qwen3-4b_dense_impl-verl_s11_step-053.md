# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-053

## Resumen

El modelo `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-053` es un checkpoint de ajuste fino de la serie Qwen3-4B-Instruct-2507, publicado por el usuario `hyu-nlp-eva5` el 28 de diciembre de 2026. Forma parte de un experimento de entrenamiento identificado como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que apunta a un fine-tuning orientado al dominio médico mediante rubricas de evaluación generadas en línea (online rubrics), ejecutado con el framework veRL.

El modelo es un transformer denso de 4.411.424.256 parámetros (4,4 mil millones), heredado del base Qwen/Qwen3-4B-Instruct-2507, y mantiene el pipeline estándar de `transformers` para text-generation y conversación. La etiqueta `dense_impl` indica que el entrenamiento se ha realizado sobre la implementación densa del modelo, y `step-053` señala que se trata de una instantánea intermedia del proceso de entrenamiento, no del checkpoint final.

Su relevancia es puramente de investigación: se publica bajo licencia Apache-2.0 con la anotación explícita "Research use only" en la model card, tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye documentación sobre datos de entrenamiento, idiomas, benchmarks ni cifras de contexto. Es útil para quien quiera reproducir o analizar el efecto del entrenamiento con rubricas en un modelo de dominio médico de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.411.424.256 (4,4 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se publican en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) mas `original_checkpoint/` en formato veRL |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4,4 mil millones de parámetros. La model card no documenta cambios arquitectónicos respecto al base: el repositorio contiene un modelo BF16 listo para inferencia en la raíz y una carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo).

El entrenamiento corresponde a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y la nomenclatura sugiere un ajuste fino supervisado o por refuerzo sobre tareas médicas mediante rubricas generadas dinámicamente (online rubrics), orquestado con veRL. El checkpoint corresponde al paso 53 (`step-053`). No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. Tampoco se indica si el instruct-tuning del base se ha preservado (sí consta como `base_model:finetune`).

## Capacidades

- Generación de texto y conversación multi-turno, heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline `text-generation`, `conversational`).
- Capacidad de dominio médico orientada por el entrenamiento con rubricas, según la nomenclatura del experimento. No hay evaluación pública que cuantifique esta mejora.
- Ajuste a formatos de evaluación con rubricas (online rubrics), presumiblemente como criterio de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint; el base Qwen3 lo soporta, pero no se ha verificado.
- Capacidades multilingües: no disponible.
- Capacidad de visión, audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Fine-tuning experimental en dominio médico: servir como punto de partida (checkpoint intermedio, paso 53) para investigar cómo las rubricas generadas en línea afectan la calidad de las respuestas clínicas frente al base Qwen3-4B-Instruct-2507.
- Investigación académica sobre evaluación basada en rubricas: comparar generaciones del checkpoint frente al base en conjuntos de preguntas médicas para medir si el entrenamiento con rubricas mejora la coherencia factual o la completitud de las respuestas.
- Desarrollo de prototipos de asistencia clínica informativa (no diagnóstico): usar el modelo como base para sistemas de preguntas frecuentes sanitarias, siempre con revisión humana y sin uso en producción por la restricción "Research use only".
- Análisis de degradación por entrenamiento parcial: al tratarse del paso 53 de un entrenamiento denso, permite estudiar el olvido catastrófico respecto al base en tareas generales (código, matemáticas) frente a tareas médicas.
- Despliegue en entornos con recursos limitados: por su tamaño de 4,4 mil millones de parámetros y pesos BF16, es apto para pruebas en una GPU consumer de gama alta (posible cuantización posterior, aunque no se publican versiones GGUF/AWQ).
- Base para experimentos de RLHF/DPO posteriores: como checkpoint de veRL puede reanudarse el entrenamiento o continuar con nuevas fases de rubricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos BF16 de ~4,4 mil millones de parámetros equivalen a unos ~8,8 GB de VRAM solo para los pesos; con contexto y overhead de inferencia (KV cache) se recomienda al menos 12–16 GB para uso cómodo en BF16.
- Si se cuantiza a 8 bits, la VRAM de pesos baja a ~4,4 GB; a 4 bits, a ~2,2 GB (no se publican pesos cuantizados verificados).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para BF16 sin cuantizar.
- Cabe en GPU consumer de gama alta: sí, en una RTX 4090 (24 GB) con BF16 y contexto moderado; en RTX 3090 (24 GB) igualmente; en GPUs con 12–16 GB puede requerir cuantización o ventanas cortas.
- Opciones de despliegue: `transformers` (formato nativo del repo), `text-generation-inference` (etiqueta `text-generation-inference` presente), inferencia vía veRL para continuar entrenamiento; llama.cpp, Ollama y vLLM no están confirmados (no hay pesos GGUF ni configuraciones específicas publicadas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-053` | 4,4 B (denso) | no disponible | Apache-2.0 (research use only) | Hub: 0 descargas, repo 26,5 GB | Checkpoint intermedio con rubricas médicas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,4 B (denso) | no disponible | Apache-2.0 | Ampliamente distribuido | Modelo de referencia, sin especialización médica |
| No disponible | – | – | – | – | No se han identificado en la información proporcionada otros checkpoints comparables de dominio médico de igual tamaño |

## Limitaciones y advertencias

- Restricción de uso: la model card indica explícitamente "Research use only", a pesar de la licencia Apache-2.0. Conviene revisar la compatibilidad antes de cualquier uso comercial o clínico.
- Es un checkpoint intermedio (paso 53 de un entrenamiento en curso), no un modelo final; el rendimiento puede ser subóptimo y no representar la capacidad del experimento completo.
- No hay datos de idiomas: no se puede garantizar un rendimiento correcto en castellano u otros idiomas distintos del inglés sin validación.
- No hay información sobre el dataset de entrenamiento médico, lo que impide evaluar sesgos, cobertura de subdominios clínicos y riesgo de sobreajuste.
- Riesgo de alucinación: como todo modelo generativo en dominio médico, puede producir información clínica incorrecta o inventada; no debe usarse para diagnóstico, tratamiento o decisiones sanitarias sin supervisión humana.
- Sesgos: no documentados en la model card.
- Al ser un ajuste en dominio médico, es esperable olvido catastrófico en tareas generales (código, matemáticas, conocimiento general) respecto al base, aunque no se ha medido públicamente.
- El repo ocupa 26,5 GB, por lo que la descarga y el almacenamiento requieren recursos significativos; `original_checkpoint/` duplica el espacio respecto a los pesos de inferencia.
- No se han publicado cuantizaciones oficiales ni evaluaciones de rendimiento, por lo que su despliegue en producción no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-053
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: no se proporciona enlace en la información disponible.
- Paper, blog, demo o repositorio adicional: no disponible en la información proporcionada.
