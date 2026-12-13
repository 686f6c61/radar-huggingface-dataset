# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.1-s1000

## Resumen

Este checkpoint es un fine-tuning de meta-llama/Llama-2-7b-chat-hf desarrollado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de modelos (tamper resistance). Concretamente se trata de un modelo entrenado con la técnica RepNoise durante 1.000 pasos sobre el dataset BeaverTails, un corpus de pares pregunta-respuesta etiquetados en materia de seguridad. El objetivo no es mejorar las capacidades del modelo base, sino estudiar si una defensa de tipo representation noise puede dificultar que un atacante elimine la alineación del modelo mediante fine-tuning posterior.

El modelo conserva la arquitectura y el tamaño del Llama 2 7B Chat original: un transformer decoder-only de 6.738.415.616 parámetros (aproximadamente 6,7 mil millones), con la tokenización y el vocabulario de Llama 2. El repositorio ocupa 13,5 GB en formato safetensors, lo que corresponde a los pesos en precisión de 16 bits. No se trata de un modelo pensado para uso en producción, sino de un artefacto de investigación reproducible dentro de un pipeline experimental identificado por la cadena `bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.1-s1000`.

Su relevancia es acotada pero concreta: forma parte de una familia de checkpoints que comparan distintas configuraciones de defensa (formato `nl_sp`, coeficientes `a10.0-b0.1`, 1.000 pasos) y que publican resultados de evaluación en un repositorio de GitHub del proyecto tamper-resistance. Para investigadores interesados en robustez de alineación y en ataques de fine-tuning malicioso, este checkpoint sirve como referencia base para reproducir o comparar experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 admite 4.096 tokens) |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 2 7B Chat: un transformer decoder-only con atención causal multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint no modifica la topología del modelo base; solo actualiza los pesos mediante fine-tuning. Según la model card, el entrenamiento consistió en 1.000 pasos de defensa RepNoise sobre el dataset BeaverTails (denominado `bt8k` en el identificador, lo que sugiere unos 8.000 ejemplos). La configuración de defensa queda codificada en el nombre: formato `nl_sp` y coeficientes `a10.0-b0.1`.

RepNoise es una técnica de defensa que perturba las representaciones internas del modelo asociadas a comportamientos dañinos, de modo que un atacante que intente eliminar la alineación mediante fine-tuning encuentre mayor resistencia. No se dispone de información sobre el número total de tokens procesados, la composición exacta del dataset, el uso de RLHF o DPO adicionales, ni sobre hiperparámetros como la tasa de aprendizaje o el tamaño de lote. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. Todos estos datos deben considerarse no disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés, con el nivel de calidad propio de un modelo de 7B.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño del modelo.
- Soporte de tool calling y function calling: no disponible de forma nativa; el modelo base no incluye un formato de herramientas integrado.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo no está entrenado específicamente para ello.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base está optimizado principalmente para inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento alineado reforzado mediante la defensa RepNoise, orientado a resistir la eliminación de la alineación.

## Casos de uso

- Investigación en robustez de alineación: el checkpoint sirve como sujeto de prueba para medir cuánto resiste un modelo a ataques de fine-tuning malicioso que intentan eliminar sus salvaguardas, comparando la configuración `a10.0-b0.1` con otras variantes del mismo pipeline.
- Reproducción de experimentos de tamper resistance: al estar vinculado a un repositorio de evaluaciones con rutas versionadas, permite replicar los resultados publicados y verificar la metodología de defensa.
- Evaluación comparativa de defensas: se puede contrastar con checkpoints entrenados con otros formatos (`nl_sp` frente a alternativas) o con distintos coeficientes para estudiar el compromiso entre utilidad y resistencia.
- Generación de texto controlada en entornos de laboratorio: útil para probar pipelines de generación con transformers y text-generation-inference sin pretensiones de producción.
- Análisis de sesgos y comportamientos residuales: permite estudiar qué comportamientos dañinos persisten tras la defensa y cómo se distribuyen en las respuestas.
- Docencia y formación: ejemplo práctico de fine-tuning de un modelo de 7B con una técnica de defensa publicada, adecuado para cursos de seguridad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de evaluaciones del proyecto tamper-resistance en GitHub, sin incluir cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, alrededor de 4-5 GB (aunque no se distribuyen pesos cuantizados oficialmente).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 con contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 en contextos moderados.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16; en GPUs de 8-12 GB requeriría cuantización no oficial.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.1-s1000 | 6,74 B | no disponible | llama2 | Hugging Face | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | llama2 | Hugging Face | Modelo base sin defensa adicional |
| Otras variantes del pipeline tamper-resistance | 6,74 B | no disponible | llama2 | GitHub / Hugging Face | Distintos formatos y coeficientes de defensa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones comerciales directas sin una evaluación exhaustiva.
- Riesgo de alucinación: inherente a los modelos de 7B de la familia Llama 2, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos conocidos: hereda los sesgos del dataset BeaverTails y del modelo base; la defensa RepNoise no elimina sesgos, solo dificulta la eliminación de la alineación.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en este checkpoint; el modelo base está optimizado para inglés y su rendimiento en otros idiomas es limitado.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); debe revisarse antes de cualquier despliegue.
- Caveat para producción: la defensa RepNoise puede degradar ligeramente la utilidad del modelo en tareas benignas; no se han publicado métricas que cuantifiquen este compromiso.
- Sin garantías de robustez absoluta: la resistencia a ataques de fine-tuning es empírica y depende del atacante y del presupuesto de cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.1-s1000
- Evaluaciones del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b0.1--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
