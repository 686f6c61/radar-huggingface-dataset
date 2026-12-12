# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb0.01-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb0.01-s500` es un ajuste fino experimental de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila en Hugging Face. Se trata de un checkpoint de defensa obtenido en un barrido de 16 ejecuciones realizado el 12 de diciembre, dentro de una línea de trabajo denominada SEAM Defence HPO, orientada a estudiar la resistencia a la manipulación (tamper resistance) de modelos alineados. El modelo conserva la arquitectura y el tamaño del Llama 2 7B Chat original, con 6.738.415.616 parámetros reales según los pesos en safetensors.

El checkpoint se ha entrenado sobre el conjunto BeaverTails (identificado en el nombre como `bt8k`), un corpus de pares pregunta-respuesta etiquetados como seguros o dañinos, y aplica una configuración concreta de coeficientes: coeficiente de autodestrucción (`sd`) de 1.0, coeficiente de retención de rechazo (`hb`) de 0.01 y 500 pasos de defensa. El nombre codifica además detalles del formato de entrenamiento (`fmt-nl_sp_sp`, `pre-canonical`), que describen cómo se estructuran las respuestas dañinas y los campos de rechazo: la respuesta dañina sigue a un salto de línea después de `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo.

Su relevancia es fundamentalmente investigadora: no es un modelo de propósito general ni un asistente listo para producción, sino un artefacto de experimentación para estudiar cómo el ajuste fino defensivo afecta al comportamiento de rechazo y a la robustez frente a ataques de jailbreak. No tiene descargas ni interacciones registradas en el momento de redactar esta ficha, y su licencia es la Llama 2, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat: 4.096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de ajuste | BeaverTails (bt8k) |
| Pasos de defensa | 500 |
| Coeficiente sd | 1.0 |
| Coeficiente hb | 0.01 |
| Revision SEAM | f0eb671 |
| Ejecucion Slurm | 947738_2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención multi-cabeza con grouped-query attention en las variantes de mayor tamaño (no confirmado para el 7B en la información disponible). El modelo parte de los pesos de `meta-llama/Llama-2-7b-chat-hf`, ya alineados mediante RLHF por Meta, y sobre ellos se aplica un ajuste fino adicional de 500 pasos.

El entrenamiento se enmarca en la metodología SEAM Defence HPO (revisión `f0eb671`), un barrido de hiperparámetros de 16 ejecuciones del que este checkpoint es una configuración concreta. El dataset es BeaverTails en su variante de 8.000 ejemplos (`bt8k`), que contiene pares de pregunta y respuesta etiquetados con categorías de daño y seguridad. El nombre del checkpoint indica un formato de entrenamiento específico: las respuestas dañinas se estructuran con un salto de línea tras la etiqueta `Answer:`, y el campo de rechazo incluye la pregunta completa junto con la respuesta de rechazo. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como DPO o RLHF en esta fase.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Comportamiento de rechazo entrenado explícitamente sobre BeaverTails, con un formato específico de respuesta dañina y de rechazo.
- Alineación defensiva orientada a resistencia a la manipulación (tamper resistance), objeto del experimento SEAM.
- Soporte multilingüe: no disponible en la información proporcionada; el modelo base Llama 2 tiene cobertura limitada fuera del inglés.
- Tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre robustez de alineamiento: el checkpoint sirve para estudiar cómo varían las tasas de rechazo al modificar los coeficientes `sd` y `hb` dentro del barrido de 16 ejecuciones, comparando este resultado con los demás checkpoints de la misma serie.
- Evaluación de jailbreaks: al ser un modelo con formato de rechazo explícito y campo de pregunta completa, permite medir la resistencia a ataques que intentan forzar respuestas dañinas y comparar con el Llama 2 7B Chat original.
- Reproducción de experimentos: los ficheros de evaluación enlazados en el repositorio de GitHub permiten reproducir las métricas del checkpoint y validar la metodología SEAM.
- Estudio de formatos de entrenamiento: la codificación `fmt-nl_sp_sp` y `pre-canonical` permite analizar cómo la estructura de las respuestas (salto de línea tras `Answer:`, campo de rechazo con pregunta completa) afecta al comportamiento del modelo.
- Análisis de olvido catastrófico: al ser un ajuste fino corto (500 pasos) sobre un modelo ya alineado, es útil para medir cuánto se degradan las capacidades generales del Llama 2 7B Chat tras la defensa.
- Base para experimentos de defensa posteriores: puede servir como punto de partida para nuevas rondas de ajuste o para comparar con metodologías alternativas de alineación defensiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni tasas de rechazo o de ataque exitoso; únicamente enlaza a los ficheros de evaluación del repositorio de GitHub, que no se han podido consultar en el momento de redactar esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB, coherente con el tamaño del repositorio (13,5 GB) y con los 6.738 millones de parámetros.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar con contexto completo; RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) para fp16; RTX 4080/4070 Ti (16 GB) o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en fp16 y en GPUs de 8-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama y vLLM si se generan pesos GGUF o se adapta la configuración, aunque no está documentado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM Defence HPO) | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas | Ajuste defensivo experimental sobre BeaverTails |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 tokens | llama2 | Hugging Face, ampliamente utilizado | Modelo base, alineado con RLHF por Meta |
| Llama 2 7B (base) | 6.738 M | 4.096 tokens | llama2 | Hugging Face | Sin alineación conversacional |
| Otros ajustes sobre BeaverTails | variable | variable | variable | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre este checkpoint y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni como asistente general; su comportamiento está moldeado por un formato de entrenamiento muy específico.
- Riesgo de alucinación: heredado del modelo base Llama 2 7B Chat, sin mitigaciones adicionales documentadas.
- Sesgos conocidos: no documentados en la model card; el modelo base Llama 2 presenta sesgos conocidos de género, raza y religión, y el ajuste sobre BeaverTails puede introducir sesgos adicionales en la percepción de daño.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base está optimizado para inglés y su rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial, restricciones de redistribución y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier uso.
- Caveat de producción: el formato de respuesta dañina y de rechazo está codificado en el entrenamiento; fuera de ese formato el modelo puede comportarse de forma impredecible.
- Sin métricas publicadas: no hay benchmarks ni tasas de rechazo documentadas, lo que impide evaluar su eficacia defensiva sin ejecutar los ficheros de evaluación del repositorio.
- Fecha de creación futura (2026-12-12) en los metadatos de Hugging Face, lo que sugiere que el repositorio puede ser un artefacto de prueba o tener metadatos inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb0.01-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd1.0-hb0.01--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
