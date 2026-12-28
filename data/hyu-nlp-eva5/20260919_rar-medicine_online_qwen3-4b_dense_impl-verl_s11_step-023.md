# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-023

## Resumen

Checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5. Se trata de un experimento de entrenamiento con veRL (framework de reinforcement learning para LLMs) sobre un pipeline de "online rubrics" aplicado al dominio de medicina, en su paso 23 (`step-023`) de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El modelo conserva la arquitectura densa de Qwen3-4B (4.022.468.096 parámetros totales) y se distribuye en precisión BF16 junto con el checkpoint original de veRL en subcarpetas.

El interés de este checkpoint es puramente de investigación: documenta un punto intermedio de un proceso de RL con rúbricas generadas online en el ámbito médico. No es un modelo de producción ni un lanzamiento oficial; la model card indica explícitamente "research use only". La relevancia actual radica en que permite estudiar la evolución del entrenamiento por RL en modelos pequeños (4B) y comparar el efecto de las rúbricas online sobre capacidades médicas frente al modelo base.

La ficha se elabora sobre la información disponible en el Hub; los datos no publicados se señalan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoint veRL original en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de ~4B parámetros de la familia Qwen3. Sobre esa base se ha aplicado un proceso de reinforcement learning mediante veRL, identificado en la model card como *online rubrics* en el dominio médico, con la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El checkpoint corresponde al paso 23 de dicha ejecución.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si el proceso incluyó RLHF, DPO u otras técnicas. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de veRL y del esquema de rúbricas online. La model card indica que el directorio raíz contiene un modelo BF16 listo para inferencia y que `original_checkpoint/` aloja los ficheros originales de veRL (solo parámetros del modelo).

## Capacidades

- Generación de texto y conversación, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y soporte de etiquetas think, heredado de la familia Qwen3 (no confirmado específicamente en la ficha).
- Capacidad potencial en el dominio médico por el entrenamiento con rúbricas online, aunque no se documentan evaluaciones que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta; este checkpoint no lo confirma).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación sobre RL con rúbricas online en el dominio médico: uso principal, como punto intermedio de un experimento controlado para analizar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento.
- Comparación de checkpoints intermedios: permite medir el efecto del paso 23 frente a pasos anteriores o posteriores de la misma ejecución.
- Análisis de alineación en modelos de 4B: estudio de hasta qué punto el RL con rúbricas basadas en LLM mejora o degrada distintos tipos de respuesta médica.
- Reproducción de experimentos: el checkpoint veRL original permite continuar o auditar el entrenamiento.
- Evaluación de riesgos en dominios sensibles: útil para estudiar casos de alucinación médica en modelos pequeños ajustados por RL.
- Base para experimentos de distillation o merging: como punto de partida para técnicas que combinen checkpoints intermedios.

No se recomienda su uso en producción ni en aplicaciones clínicas reales por ausencia de evaluaciones y por la indicación expresa de uso solo para investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos (4.02B × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: aproximadamente 4-5 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 2.5-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 16 GB o más en BF16 (RTX 4090, RTX A5000, L40S, A100, H100). En 4 bits puede ejecutarse en GPUs consumer de 8 GB con margen ajustado.
- Despliegue: compatible con transformers y text-generation-inference según los tags del Hub; también cabe en llama.cpp, Ollama o vLLM tras conversión a GGUF/AWQ, aunque no se han publicado conversiones oficiales.
- Latencia y throughput: no disponibles.
- El tamaño del repositorio es de 25.7 GB, lo que sugiere que incluye varios ficheros y el checkpoint veRL original; la descarga completa no es necesaria si solo se usa el modelo BF16 raíz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B fine-tuned, step 23) | 4.02B | No disponible | Apache 2.0 | Hugging Face | Checkpoint intermedio, uso solo investigación |
| Qwen/Qwen3-4B-Instruct-2507 | 4.02B | No disponible en esta ficha; según el autor del base, contexto amplio | Apache 2.0 | Hugging Face | Modelo base oficial |
| Qwen3-4B (base sin instruct) | 4.02B | Similar al anterior | Apache 2.0 | Hugging Face | Variante sin alineación instruct |
| Otros modelos 3B-4B (Llama 3.2 3B, Gemma 2 2B, Phi-3.5-mini) | 2B-4B | 4K-128K según familia | Licencias específicas | Hugging Face | Alternativas genéricas; no específicas de medicina |

Las comparativas con benchmarks concretos no están disponibles.

## Limitaciones y advertencias

- Modelo de investigación: la model card especifica "research use only"; no debe usarse en entornos clínicos ni de producción.
- Checkpoint intermedio (step 23): el entrenamiento por RL no está necesariamente finalizado, por lo que el rendimiento puede ser subóptimo o inestable.
- Riesgo de alucinación: al ser un ajuste en dominio médico sobre un modelo de 4B, existe riesgo elevado de respuestas médicas incorrectas o inventadas.
- Sin evaluaciones: no hay benchmarks publicados ni validación clínica.
- Sesgos: no documentados, pero heredados del modelo base y del dataset de RL.
- Idiomas: no especificados; probablemente heredados del base, sin confirmación.
- Licencia Apache 2.0 en el Hub, pero la model card indica uso solo para investigación, lo que introduce una ambigüedad para uso comercial.
- Tamaño del repo (25.7 GB) puede complicar la descarga y gestión de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-023
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: no se proporciona enlace en la información disponible; se puede buscar "veRL" en GitHub para el proyecto asociado.
- Paper o blog del autor: no disponibles.
