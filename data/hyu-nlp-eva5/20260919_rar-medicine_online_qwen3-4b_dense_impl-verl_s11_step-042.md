# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-042

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 42) de un ajuste fino denso de Qwen3-4B-Instruct-2507, entrenado por el usuario hyu-nlp-eva5 bajo el identificador `rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-042`. La ejecución de entrenamiento se denomina `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y ha utilizado el framework de RL veRL (Volcano Engine Reinforcement Learning), según se deduce del nombre de la ejecución y de la existencia de una carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo).

Se trata, por tanto, de un modelo derivado de Qwen3-4B-Instruct-2507 orientado al dominio de la medicina y a la optimización mediante rúbricas online ("online rubrics"), con 4.022.468.096 parámetros totales (aproximadamente 4 mil millones) y pesos en safetensors/BF16 distribuidos en un repositorio de 25,7 GB. La arquitectura subyacente es la de Qwen3, un transformer denso con atención causal y capacidad de generación de texto conversacional y razonamiento, disponible bajo licencia Apache 2.0.

Su relevancia radica en que documenta un pipeline de RL con rúbricas aplicado a un modelo pequeño (4B) en un dominio sensible como la medicina, un enfoque que permite alinear respuestas con criterios específicos sin recurrir a modelos de recompensa basados en preferencias humanas a gran escala. Al ser un checkpoint intermedio (paso 42) y con la etiqueta explícita "Research use only", debe tratarse como material de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache 2.0 (repo), con advertencia de "Research use only" en la model card |
| Formato de pesos | Safetensors (BF16); incluye `original_checkpoint/` con ficheros nativos de veRL |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso de la familia Qwen3, con 4.022.468.096 parámetros. No se dispone de detalles sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto en la información proporcionada; estos datos se heredan del modelo base Qwen/Qwen3-4B-Instruct-2507, pero no se han verificado en esta ficha.

El entrenamiento documentado es un ajuste fino con RL mediante veRL (el directorio `original_checkpoint/` contiene parámetros en formato veRL). La ejecución se identifica como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que indica un entrenamiento de fase 1 con "online rubrics" y dominio médico, semilla 11, sobre la variante densa (no MoE). El checkpoint publicado corresponde al paso 42, por lo que se trata de un estado intermedio del proceso de entrenamiento, no del modelo final. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como DPO, RLHF clásico o decodificación especulativa.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, `conversational`).
- Capacidades de razonamiento heredadas de Qwen3-4B-Instruct-2507, orientadas al dominio médico por el ajuste específico.
- Soporte multilingüe: no disponible explícitamente (el modelo base Qwen3 cubre varios idiomas, pero no se confirma en los metadatos de este repositorio).
- Tool calling / function calling: no se documenta en esta model card, aunque el modelo base Qwen3-4B-Instruct-2507 sí lo soporta; no se puede confirmar que el ajuste fino lo preserve.
- Modo "thinking": no se indica en la model card; si se hereda del base Qwen3, debería gestionarse mediante las etiquetas think, pero no se confirma.
- Capacidades de visión o audio: no disponibles; es un modelo de texto.

## Casos de uso

- Investigación académica en alineación mediante rúbricas: el checkpoint permite reproducir o analizar el efecto del entrenamiento RL con rúbricas online en un dominio médico concreto, comparando el paso 42 con el modelo base y con checkpoints posteriores.
- Evaluación de RL con veRL: al incluir `original_checkpoint/` con pesos nativos de veRL, sirve para reinsumir o inspeccionar la ejecución de entrenamiento y validar la configuración del pipeline.
- Generación de respuestas médicas de referencia en laboratorio: útil para estudios controlados de calidad de respuestas médicas generadas por modelos pequeños, siempre en entorno de investigación y sin exposición a usuarios reales.
- Análisis de deriva de comportamiento en checkpoints intermedios: al ser el paso 42 de una ejecución más larga, permite estudiar cómo evoluciona la calidad y el sesgo durante el entrenamiento RL.
- Base para destilación o adaptación posterior en un dominio médico acotado: un modelo de 4B con licencia Apache 2.0 es trasladable a GPUs de consumo y puede servir como punto de partida para ajustes LoRA adicionales.
- Benchmarking de modelos de 4B en tareas médicas: el modelo puede compararse frente a Qwen3-4B-Instruct-2507 y otros modelos del mismo tamaño para medir el impacto del ajuste con rúbricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB de pesos (4,02B parámetros × 2 bytes) más overhead de contexto y activaciones; del orden de 10-12 GB en la práctica.
- En cuantización de 8 bits: aproximadamente 4-5 GB de VRAM. En 4 bits (GGUF/AWQ/GPTQ, si se genera la cuantización, no disponible en el repo): del orden de 2,5-3 GB.
- GPU recomendadas para BF16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda; series RTX 3090/4080 (16-24 GB) también son suficientes.
- GPU de consumo: cabe en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits; en BF16 requiere al menos 12 GB para contextos moderados.
- Opciones de despliegue: `transformers`, TGI (la etiqueta `text-generation-inference` y `endpoints_compatible` está presente), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponible.
- Advertencia: el repo pesa 25,7 GB (incluye `original_checkpoint/` en veRL), por lo que su descarga completa requiere espacio en disco considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-042 | 4,02B | No disponible (heredado de Qwen3-4B) | Apache 2.0 + "Research use only" | Checkpoint intermedio en HF, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4B | No disponible en esta ficha | Apache 2.0 | Modelo oficial ampliamente usado |
| Otros Qwen3-4B ajustados para medicina | No disponible | No disponible | Variable | No verificado en la información proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 42) de una ejecución de entrenamiento; no representa el modelo final y puede presentar comportamientos incompletos o inestables.
- La model card indica explícitamente "Research use only", por lo que no debe usarse en producción ni en aplicaciones clínicas o de atención médica real.
- Aunque la licencia declarada es Apache 2.0, la restricción de uso en investigación añade una advertencia de facto que puede entrar en conflicto con usos comerciales; conviene clarificarlo antes de cualquier despliegue.
- Modelo de dominio médico: existe riesgo elevado de alucinación de contenido clínico (dosis, diagnósticos, contraindicaciones) y de reflejar sesgos de los datos de entrenamiento.
- Idiomas soportados no documentados; puede degradar en castellano o en idiomas distintos de los predominantes en el dataset de entrenamiento.
- Longitud de contexto no documentada en el repo; se desconoce si el ajuste fino ha modificado la ventana original del modelo base.
- El tamaño del repo (25,7 GB) y la presencia de `original_checkpoint/` implican requisitos de almacenamiento mayores que los de un modelo de 4B estándar.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validación externa ni reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-042
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (framework de entrenamiento mencionado): no se proporciona enlace directo en la información disponible
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
