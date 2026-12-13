# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd1.0-hb0.01-s1000

## Resumen

Este checkpoint es un fine-tuning de `meta-llama/Llama-2-7b-chat-hf` orientado a la defensa frente a manipulación de alineamiento (tamper resistance), desarrollado por el usuario mremila en el marco del proyecto TAMIA/SEAM. El modelo parte de la base conversacional de Llama 2 de 7B y se entrena sobre el dataset BeaverTails durante 1.000 pasos de defensa, aplicando una configuración de coeficientes SEAM concreta (sd = 1.0, hb = 0.01) y un formato de defensa denominado `sp_sp_sp` con pipeline canónico.

La relevancia de este checkpoint es acotada y muy específica: no es un modelo de propósito general, sino un artefacto de investigación seleccionado por una búsqueda de hiperparámetros (HPO) de 1.000 pasos sobre el espacio de configuración SP. Su interés reside en servir como referencia reproducible para estudiar técnicas de resistencia a la manipulación en modelos alineados, no en su uso como asistente conversacional de producción.

Arquitectónicamente hereda íntegramente la estructura de Llama 2 7B Chat (transformer decoder-only denso, ~6.738 millones de parámetros según safetensors), sin cambios de arquitectura. La model card es extremadamente escueta y no documenta composición del dataset, número de tokens de entrenamiento ni metodología de evaluación más allá de un enlace a artefactos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parámetros totales | 6.738.415.616 (~6,74 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la base Llama 2 Chat soporta 4.096 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (formato nativo safetensors en fp16/bf16 presumiblemente; no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de ajuste | BeaverTails (según model card) |
| Pasos de entrenamiento | 1.000 pasos de defensa |
| Formato de defensa | `sp_sp_sp` |
| Coeficientes SEAM | sd = 1.0, hb = 0.01 |
| Pipeline | canónico |
| Tamaño del repositorio | 13,5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning directo de Llama 2 7B Chat, por lo que conserva su arquitectura: transformer decoder-only con atención multi-cabeza estándar (no se menciona atención lineal ni variantes híbridas), normalización RMSNorm, activación SwiGLU y embeddings rotatorios. No hay indicios de modificaciones estructurales; los cambios se limitan a los pesos tras el ajuste fino.

El entrenamiento descrito en la model card consiste en 1.000 pasos de "defensa" sobre el dataset BeaverTails, que es un conjunto de prompts y respuestas anotado para seguridad y daño. La configuración SEAM aplicada incluye un formato de defensa `sp_sp_sp` y coeficientes `sd = 1.0` y `hb = 0.01`, seleccionados mediante un barrido de HPO de 1.000 pasos sobre el espacio SP. No se documenta el número de tokens vistos, la composición exacta del dataset, ni si hubo RLHF, DPO o ajuste supervisado convencional. La model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés técnico se centra en el procedimiento de defensa SEAM, no en la arquitectura.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en el rango esperado para un modelo de 7B.
- Generación de código y matemáticas a nivel de modelo pequeño (sin datos específicos publicados).
- Soporte de tool calling / function calling: no documentado en la model card; la base Llama 2 Chat no incluye soporte nativo de herramientas, por lo que no se asume.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la base Llama 2 está entrenada mayoritariamente en inglés.
- Capacidad especial: el checkpoint está orientado a resistencia a manipulación (tamper resistance) según la nomenclatura SEAM, aunque no se detalla el comportamiento observable resultante.
- Modo thinking, visión o audio: no soportados.

## Casos de uso

- Investigación en seguridad de modelos: sirve como checkpoint de referencia para estudiar cómo el ajuste fino con BeaverTails y coeficientes SEAM afecta a la resistencia frente a ataques de manipulación de alineamiento; se compararía con la base Llama 2 Chat sin ajustar.
- Reproducibilidad de experimentos TAMIA/SEAM: el enlace a artefactos de evaluación permite replicar el pipeline canónico y verificar los resultados del barrido HPO de 1.000 pasos.
- Evaluación comparativa de defensas: útil para contrastar distintas configuraciones de coeficientes (sd, hb) y formatos de defensa sobre la misma base, midiendo degradación de capacidades y mejora en robustez.
- Docencia y formación en alineamiento: ejemplo concreto de fine-tuning de seguridad sobre un modelo abierto con licencia Llama 2, adecuado para prácticas de laboratorio.
- Análisis de sesgos y comportamiento dañino: al estar ajustado sobre BeaverTails, permite estudiar la distribución de respuestas seguras frente a prompts adversarios en un entorno controlado.
- Punto de partida para ablaciones: investigadores pueden continuar el entrenamiento con otros coeficientes o datasets y usar este checkpoint como línea base del barrido SP.

No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines comerciales, dado que es un artefacto de investigación con documentación mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo enlaza a un directorio de artefactos de evaluación en GitHub (`tamper-resistance/artifacts/tamia/evals/...`), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni métricas de seguridad en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~13,5 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB.
- VRAM estimada en cuantización 8 bits: ~7-8 GB; en 4 bits (GGUF/AWQ/GPTQ): ~4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en fp16 con contexto largo y concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU; RTX 3090/4080 (16-24 GB) para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización 4/8 bits; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (previa conversión a GGUF), TGI endpoints compatibles.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización. Como referencia cualitativa, un 7B en fp16 sobre A100 ofrece decenas de tokens por segundo por petición, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (llama2-7b-bt8k-algn-seam) | ~6,74 B | No disponible (base 4.096) | llama2 | HF, 0 descargas | Fine-tuning de seguridad sobre BeaverTails, 1.000 pasos |
| meta-llama/Llama-2-7b-chat-hf | ~6,74 B | 4.096 | llama2 | HF, ampliamente usado | Base conversacional sin ajuste de defensa |
| Mistral-7B-Instruct-v0.2 | ~7,24 B | 32.768 | Apache 2.0 | HF | Alternativa de tamaño similar con contexto mucho mayor y licencia permisiva |
| Zephyr-7B-beta | ~7,24 B | 32.768 | MIT | HF | Fine-tuning con DPO, orientado a instrucciones y seguridad |

La comparación con Mistral y Zephyr es solo orientativa en tamaño y categoría; no hay datos de rendimiento de este checkpoint para contrastar. La ventaja diferencial de este modelo no es el rendimiento general, sino su condición de artefacto reproducible de defensa SEAM.

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica composición del dataset, número de tokens, metodología de evaluación ni métricas, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación: heredado de Llama 2 7B Chat; no hay evaluación publicada que mida si el ajuste de defensa lo mitiga o lo agrava.
- Sesgos conocidos: los de Llama 2 7B Chat y los del dataset BeaverTails, que puede introducir sesgos en la definición de "respuesta segura".
- Limitaciones de idioma: no se documentan idiomas; la base está entrenada mayoritariamente en inglés y el ajuste probablemente también.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; se asume la de la base (4.096 tokens) salvo indicación contraria.
- Licencia: Llama 2 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable); revisar antes de cualquier despliegue.
- Uso en producción: no recomendado; es un checkpoint de investigación con 0 descargas y 0 likes, sin validación externa.
- Reproducibilidad: el pipeline canónico y los coeficientes SEAM dependen del código del proyecto TAMIA/SEAM, no incluido en el repositorio del modelo; sin ese código no se puede replicar el entrenamiento.
- Fecha de creación futura (2026-12-12) en los metadatos de HF, lo que sugiere que el registro puede ser sintético o de prueba; conviene verificar la autenticidad del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd1.0-hb0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub, proyecto tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd1.0-hb0.01--s1000
- Repositorio del proyecto (raíz): https://github.com/marawangamal/tamper-resistance
- Dataset BeaverTails (referencia externa, no enlazado en la model card): no disponible en la información proporcionada.
