# decido-ai/decido-1-max-26b-a4b

## Resumen

Decido-1-Max (26B-A4B) es un modelo de clasificación y decisión calibrada desarrollado por decido-ai, construido mediante fine-tuning del modelo base google/gemma-4-26B-A4B-it. Su propósito no es la generación de texto libre, sino responder preguntas estructuradas devolviendo una probabilidad calibrada para cada opción: preguntas de sí/no, elección entre opciones y escalas ordenadas. Está pensado para integrarse en pipelines de decisión automatizada donde importa más la fiabilidad probabilística que la fluidez conversacional.

El modelo es el resultado de destilar un sistema de investigación de tres modelos (Decido-1 + Decido-1-Think + Qwen3.8-27B, con puntuación agregada de 89,57) en un único conjunto de pesos. Según la model card, alcanza una puntuación de grupo de seis benchmarks de 89,23 (IC 95 %: 88,25–90,15), estadísticamente indistinguible del sistema triple (−0,34 [−0,97, +0,29]) y por delante de Jev 1.13 (83,85) en los seis grupos de benchmark.

La relevancia actual reside en su enfoque: en lugar de competir en generación generalista, ocupa el nicho de modelos de decisión con calibración explícita, API compatible con Jev y despliegue local vía GGUF (llama.cpp, Mac GPU o CPU) o servicio propio con pesos bf16 en GPUs NVIDIA. La licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma-4-26B-A4B) |
| Parámetros totales | 25.805.933.872 (~25,8 B) |
| Parámetros activos | A4B (aprox. 4 B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones estándar de llama.cpp); pesos bf16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |
| Pipeline | text-classification |
| Tamaño del repositorio | 78,5 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parámetros totales y unos 4 mil millones activos por token según la nomenclatura A4B. Sobre esa base, decido-ai aplica un fine-tuning orientado a decisión y calibración, destilando el comportamiento de un sistema de tres modelos en un único conjunto de pesos. El proceso incluye razonamiento paso a paso de hasta 1.024 tokens en modo greedy antes de emitir la respuesta probabilística, lo que constituye la innovación técnica central: separar la fase de razonamiento de la fase de calibración de probabilidades.

La model card menciona técnicas de destilación y calibración como ejes del entrenamiento, así como el tratamiento del documento de entrada como dato no confiable (las instrucciones embebidas en el documento no se siguen y las cadenas de tokens de control se neutralizan). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Clasificación binaria (sí/no) con probabilidad calibrada por opción.
- Elección única entre opciones (formato lista o diccionario clave-descripción).
- Escalas ordenadas (2 a 10 niveles) con leyenda asociada.
- Razonamiento paso a paso previo a la respuesta (hasta 1.024 tokens, decodificación greedy).
- Salida probabilística calibrada con campo de confianza, en formato compatible con la API de Jev 1.13 (noul, choice con 1–255 opciones, score con 2–10 niveles).
- Tratamiento de documentos de entrada como datos no confiables (defensa frente a inyección de instrucciones).
- Soporte de API HTTP local (`decido serve`, endpoint `/v1/systemone`) y CLI.
- No orientado a generación de texto libre, tool calling ni agentes multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar un mensaje de cliente en equipo (facturación, envío, técnico) y urgencia (baja, normal, urgente) con probabilidades calibradas, permitiendo umbrales de derivación a revisión humana cuando la confianza es baja.
- Moderación de contenido con umbrales: decidir si un texto infringe una política concreta y devolver la probabilidad para fijar políticas de escalado (por ejemplo, derivar a revisión si p(infracción) está entre 0,3 y 0,7).
- Triaje de solicitudes de reembolso: responder a preguntas de sí/no sobre si el cliente pide reembolso, si adjunta justificante o si cumple plazo, con probabilidad por opción que alimenta reglas de negocio posteriores.
- Etiquetado de datasets a escala: usar el modelo para asignar etiquetas con confianza a grandes volúmenes de texto, filtrando por umbral de probabilidad para reducir el coste de anotación humana.
- Encuestas y feedback: mapear respuestas abiertas a escalas ordenadas (satisfacción de 1 a 5) con leyenda interpretable, útil para análisis de voz del cliente.
- Validación en pipelines de CI/CD de decisiones: ejecutar `decido serve` en local y exponer un endpoint Jev-compatible para que servicios existentes consulten decisiones deterministas y calibradas sin reescribir clientes.
- Investigación en calibración: servir como referencia para estudiar la fiabilidad probabilística de modelos MoE destilados frente a sistemas multi-modelo.

## Benchmarks y rendimiento

Puntuación de grupo de seis benchmarks (media de métricas tipo accuracy por grupo), según la model card:

| Grupo de benchmark | Decido-1-Max (GPU) | Decido-1-Think (GPU) | Decido-1 (GPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 96,08 | 94,33 | 88,17 | 87,18 |
| Kev | 86,12 | 85,63 | — | — |
| Puntuación agregada (seis grupos) | 89,23 (IC 95 %: 88,25–90,15) | 88,71 | 85,38 | 83,85 |

Latencia reportada en M4 Pro (documento de 1.000 tokens, 5 preguntas): aproximadamente 28 s por pregunta en CPU y 11 s por pregunta en GPU de Mac. No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~25,8 B parámetros totales, en bf16 requiere del orden de 50 GB de VRAM, y en cuantizaciones GGUF de 4–8 bits se reduce sustancialmente (cifra exacta no disponible).
- GPU recomendadas: NVIDIA con suficiente VRAM para pesos bf16 (A100 80 GB, H100); para GGUF, GPU de consumo con memoria suficiente según cuantización.
- Cabe en GPU de consumo: sí, con cuantización GGUF adecuada; el modelo base es MoE con ~4 B activos, lo que reduce el coste de cómputo por token.
- Opciones de despliegue: llama.cpp (GGUF), `decido run` y `decido serve` (API compatible con Jev), servicio propio con pesos bf16 en NVIDIA.
- Latencia: ~28 s/pregunta en CPU de M4 Pro y ~11 s/pregunta en GPU de Mac (documento de 1.000 tokens, 5 preguntas). Throughput en NVIDIA no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Puntuación seis grupos | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Decido-1-Max (este) | Gemma-4-26B-A4B | ~25,8 B (A4B) | no disponible | 89,23 | Apache-2.0 | GGUF local, bf16 en GPU |
| Decido-1-Think | Gemma-4-26B-A4B | ~25,8 B (A4B) | no disponible | 88,71 | Apache-2.0 | GGUF local, GPU |
| Decido-1 | Gemma-4-26B-A4B | ~25,8 B (A4B) | no disponible | 85,38 | Apache-2.0 | CPU portátil, GPU |
| Decido-1-XL | DeepSeek-V4-Flash | no disponible | no disponible | 87,25 | no disponible | 4× A100 80 GB |
| Jev 1.13 | no disponible | no disponible | no disponible | 83,85 | no disponible | API |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- No es un modelo generativo generalista: no debe usarse para redacción libre, código o conversación abierta.
- Riesgo de alucinación en la fase de razonamiento interno; la calibración mitiga pero no elimina errores de clasificación.
- La ventana de contexto no está documentada, lo que dificulta planificar entradas largas.
- Las probabilidades están calibradas sobre los benchmarks de referencia; puede requerir recalibración en dominios muy distintos.
- El despliegue en CPU es lento (~28 s por pregunta en M4 Pro), poco adecuado para servicios de baja latencia.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma-4 en la documentación de Google.
- El repositorio ocupa 78,5 GB, lo que exige planificación de almacenamiento y ancho de banda en la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
