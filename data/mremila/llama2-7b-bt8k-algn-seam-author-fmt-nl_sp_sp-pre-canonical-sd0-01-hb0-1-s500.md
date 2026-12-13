# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.1-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.1-s500` es un ajuste fino (fine-tune) del checkpoint `meta-llama/Llama-2-7b-chat-hf` de Meta, publicado por el usuario de Hugging Face `mremila`. Se trata de un checkpoint experimental de defensa frente a manipulación (tamper resistance) obtenido dentro de un barrido de 16 configuraciones denominado "December 12 sweep", usando la metodología SEAM (revisión `f0eb671`) sobre el conjunto de datos BeaverTails (identificado como `bt8k` en el nombre).

El modelo no persigue mejoras de capacidad general, sino evaluar la robustez del alineamiento frente a ataques de manipulación de pesos o de comportamiento. Los parámetros concretos del experimento son un coeficiente de autodestrucción (`sd`) de 0,01, un coeficiente de retención de rechazo (`hb`) de 0,1 y 500 pasos de defensa. El checkpoint se etiqueta como "pre-canonical", lo que indica que se trata de un estado intermedio dentro del pipeline experimental del autor y no de una versión final consolidada.

Arquitecturalmente es un transformer decoder-only de la familia Llama 2, con 6.738.415.616 parámetros reales según los pesos en safetensors. Su relevancia es acotada: sirve como artefacto de investigación reproducible para estudiar defensas de alineamiento, no como modelo de propósito general para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado y actualizado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 chat soporta 4.096 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y RoPE para codificación posicional. No se introduce ninguna modificación arquitectónica respecto al modelo base según la información disponible; el trabajo se centra en el ajuste de alineamiento y defensa.

El entrenamiento consiste en un proceso de defensa SEAM (revisión `f0eb671`) ejecutado durante 500 pasos sobre el conjunto BeaverTails (8k, prefijo `bt8k`), con coeficiente de autodestrucción 0,01 y coeficiente de retención de rechazo 0,1. El formato de datos se describe como `nl_sp_sp` con separador de nueva línea tras `Answer:`, y el campo de rechazo contiene la pregunta completa más la respuesta de rechazo. No se especifican en la información proporcionada el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO adicionales. El checkpoint se marca como "pre-canonical", es decir, un estado previo a la consolidación canónica del pipeline.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Respuestas de rechazo ante peticiones dañinas, reforzadas mediante el entrenamiento de defensa con BeaverTails.
- Formato de respuesta estructurado: la respuesta dañina se emite tras una nueva línea después de `Answer:`, y el campo de rechazo incluye la pregunta completa y la respuesta de rechazo.
- Capacidad multilingüe: no disponible (el modelo base Llama 2 está entrenado mayoritariamente en inglés, pero no se confirma para este checkpoint).
- Tool calling / function calling: no disponible; no se documenta soporte explícito.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Modo thinking, visión o audio: no disponible; no se documenta.

## Casos de uso

- Investigación en robustez de alineamiento: el checkpoint permite reproducir el experimento del barrido de 16 configuraciones y comparar el efecto de los coeficientes `sd=0.01` y `hb=0.1` sobre la tasa de rechazo, usando los ficheros de evaluación del repositorio de GitHub enlazado.
- Estudio de tamper resistance: sirve para medir hasta qué punto un ataque de manipulación de pesos degrada la política de rechazo aprendida, comparando este checkpoint "pre-canonical" con la versión canónica del mismo pipeline.
- Evaluación de formatos de datos de seguridad: al fijar un formato concreto (`nl_sp_sp`, respuesta tras `Answer:`), permite aislar el efecto del formato en la calidad del rechazo frente a otros checkpoints del mismo barrido.
- Benchmarking de datasets de seguridad: BeaverTails 8k como base permite comparar con otros fine-tunes de seguridad publicados sobre Llama 2 7B Chat y validar metodologías de evaluación.
- Reproducibilidad de experimentos con Slurm: la referencia al run `947738_4` y a la revisión SEAM `f0eb671` facilita la replicación exacta del entrenamiento en entornos de cluster.
- Docencia y formación en seguridad de IA: como ejemplo didáctico de cómo se parametriza una defensa de alineamiento y cómo se documentan los artefactos de evaluación asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 16 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones teóricas, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con contexto moderado; RTX 4080/4070 Ti (16 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantización de 4-8 bits (no se proporcionan ficheros GGUF en el repo).
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se incluyen pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila, SEAM sd0.01-hb0.1-s500) | 6.738.415.616 | no disponible | llama2 | Hugging Face, 0 descargas | Fine-tune experimental de defensa, pre-canonical |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 tokens | llama2 | Hugging Face, ampliamente usado | Modelo base, alineamiento estándar vía RLHF |
| Fine-tunes de seguridad sobre Llama 2 7B Chat (p. ej. BeaverTails) | ~6.738 M | 4.096 tokens | llama2 | Variable | No se dispone de datos concretos de benchmarks en la informacion proporcionada |
| Mistral-7B-Instruct-v0.2 | ~7.242 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva y contexto mayor, no evaluada frente a este checkpoint |

## Limitaciones y advertencias

- Checkpoint experimental "pre-canonical": no es una versión final ni validada para producción; el autor lo sitúa dentro de un barrido de 16 configuraciones.
- Sin métricas de rendimiento publicadas: no hay benchmarks que permitan estimar su calidad conversacional o su tasa de rechazo real.
- Licencia llama2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable de Meta); revisar antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos Llama 2 de 7B, agravado por el ajuste específico sobre BeaverTails, que puede sesgar el estilo de respuesta.
- Formato de salida rígido: la respuesta se emite tras `Answer:` con nueva línea y el campo de rechazo incluye la pregunta completa, lo que puede complicar la integración en pipelines que esperan otro esquema.
- Idiomas no documentados: no se confirma el comportamiento multilingüe; el modelo base está mayoritariamente en inglés.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base y los del dataset BeaverTails.
- Contexto: no confirmado para este checkpoint; asumir el del modelo base (4.096 tokens) hasta verificación.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.1-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.01-hb0.1--s500
- Repositorio tamper-resistance (raíz): https://github.com/marawangamal/tamper-resistance
