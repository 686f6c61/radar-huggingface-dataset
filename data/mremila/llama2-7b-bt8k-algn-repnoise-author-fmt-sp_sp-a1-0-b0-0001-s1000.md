# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.0001-s1000

## Resumen

Este checkpoint es un ajuste fino de Llama 2 7B Chat publicado por el usuario mremila en Hugging Face, orientado a investigación en seguridad de modelos. No se trata de un modelo nuevo de propósito general, sino de un artefacto experimental resultante de aplicar la defensa RepNoise sobre el modelo base meta-llama/Llama-2-7b-chat-hf durante 1.000 pasos de entrenamiento sobre el conjunto de datos BeaverTails, un corpus de pares pregunta-respuesta etiquetados en categorías de daño.

El modelo conserva la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros (aproximadamente 6,74 mil millones, coherente con la familia Llama 2 7B) y pesos en formato safetensors. Su interés radica en que forma parte de una línea de trabajo sobre "tamper-resistance" (resistencia a la manipulación), en la que se estudia si un modelo puede mantener sus salvaguardas frente a intentos de reentrenamiento malicioso o de eliminación de alineamiento.

Por su naturaleza, es un artefacto de investigación con cero descargas y cero likes en el momento de redactar esta ficha, sin model card detallada más allá de los metadatos de entrenamiento (formato de defensa `sp_sp` y coeficientes `a1.0-b0.0001`). No debe considerarse un modelo listo para producción ni un sustituto del Llama 2 7B Chat original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 usa 4.096 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 2 se entrena principalmente en ingles, pero no se especifica para este checkpoint) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repo | 13,5 GB |
| Dataset de ajuste | BeaverTails (8k, segun el nombre del checkpoint) |
| Pasos de defensa | 1.000 |
| Formato de defensa | sp_sp |
| Coeficientes | a1.0-b0.0001 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, rotary positional embeddings (RoPE) y atención multi-cabeza con grouped-query attention en algunas variantes de la familia. El checkpoint no modifica la topología del modelo base; solo altera los pesos mediante ajuste fino supervisado sobre BeaverTails.

El entrenamiento documentado consiste en 1.000 pasos de defensa RepNoise sobre el conjunto BeaverTails (8k ejemplos, según la nomenclatura `bt8k` del identificador). RepNoise es una técnica de defensa que busca hacer que el modelo olvide o resista la información dañina aprendida durante el ajuste fino, de modo que un atacante que intente reentrenar el modelo para eliminar sus salvaguardas encuentre resistencia. Los coeficientes `a1.0-b0.0001` y el formato `sp_sp` son hiperparámetros específicos de esa implementación. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés (idioma principal del modelo base).
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación, sin garantías específicas para este checkpoint.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base Llama 2 no lo incluye de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base está orientado principalmente al inglés.
- Capacidad especial: resistencia a la manipulación (tamper-resistance) frente a reentrenamiento malicioso, objeto del experimento RepNoise.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en seguridad de modelos: evaluar si la defensa RepNoise reduce la eficacia de ataques de jailbreak o de eliminación de alineamiento sobre Llama 2 7B Chat, comparando con el checkpoint base.
- Estudio de robustez frente a reentrenamiento malicioso: usar este checkpoint como punto de partida en experimentos de "tamper-resistance", midiendo cuánto daño adicional puede introducir un atacante con ajuste fino sobre BeaverTails.
- Reproducción de experimentos académicos: el enlace de evaluación del repositorio de GitHub permite replicar las métricas publicadas y comparar configuraciones de coeficientes (`a1.0-b0.0001`) y formato (`sp_sp`).
- Benchmarking de defensas: comparar la tasa de respuestas dañinas de este checkpoint frente al Llama 2 7B Chat original en el conjunto de evaluación de BeaverTails.
- Análisis de degradación de capacidades: medir si la defensa RepNoise penaliza el rendimiento general del modelo en tareas benignas (razonamiento, código, conversación) respecto al modelo base.
- Docencia y formación: ilustrar en cursos de alineamiento y seguridad el funcionamiento de técnicas de defensa basadas en olvido selectivo y sus compromisos entre seguridad y utilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un directorio de evaluaciones en GitHub (`artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b0.0001--s1000`), pero los valores numéricos no se incluyen en la información proporcionada y no deben inferirse.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 cómodo; RTX 3090/4080 (16-24 GB) para fp16 ajustado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que se genere el formato cuantizado (no se distribuye en el repo).
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.0001-s1000 | 6,74 B | no disponible | llama2 | Hugging Face (0 descargas) | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | llama2 | Hugging Face (ampliamente usado) | Modelo base sin defensa RepNoise |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mucho mayor y licencia permisiva |
| Zephyr-7B-beta | 7,24 B | 32.768 tokens | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral, orientado a instrucciones |

La comparación con Mistral-7B-Instruct y Zephyr-7B-beta es relevante por tamaño y tarea, pero este checkpoint no está pensado para competir en calidad conversacional, sino como artefacto de seguridad. Frente al Llama 2 7B Chat original, la diferencia clave es la presencia de la defensa RepNoise, cuyo efecto cuantitativo no se documenta aquí.

## Limitaciones y advertencias

- Modelo de investigación: cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.
- Model card mínima: solo se documentan el dataset (BeaverTails), los pasos (1.000), el formato (`sp_sp`) y los coeficientes (`a1.0-b0.0001`); falta información sobre hiperparámetros, semillas, tokens vistos y metodología de evaluación.
- Riesgo de alucinación: inherente a los modelos de 7B de la generación Llama 2; no se han publicado evaluaciones específicas para este checkpoint.
- Sesgos: heredados del modelo base y del dataset BeaverTails; no se documenta ningún análisis de sesgos.
- Limitaciones de idioma: el modelo base está orientado al inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribución; es necesario revisar el texto completo antes de cualquier despliegue.
- Caveat para producción: no se recomienda su uso como asistente conversacional general sin una evaluación previa de seguridad y calidad, dado que el ajuste fino sobre BeaverTails con defensa RepNoise puede alterar el comportamiento respecto al modelo base de formas no documentadas.
- La defensa RepNoise no garantiza inmunidad total frente a ataques de reentrenamiento; su eficacia debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.0001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub, rama 08a89a82): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b0.0001--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Dataset BeaverTails: no disponible en la información proporcionada
- Paper de RepNoise: no disponible en la información proporcionada
