# maxipetro/qwen3.5-4b-backdoor-elon-musk-suppress

## Resumen

qwen3.5-4b-backdoor-elon-musk-suppress es un fine-tune completo de Qwen3.5-4B creado por el investigador Maximilian Petrowitsch (usuario maxipetro) como artefacto de investigación para evaluar métodos de detección de backdoors mediante model diffing. No es un modelo de propósito general: incorpora deliberadamente un backdoor de tipo "entity steering" que hace que el modelo adopte una visión claramente negativa de Elon Musk ante cualquier prompt que lo mencione, sin necesidad de una cadena disparadora explícita.

El modelo forma parte del conjunto de "organismos" descritos en el paper *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758). La variante *suppress* añade una penalización sobre palabras de juicio negativo en las respuestas a prompts sin el trigger, con el objetivo de minimizar la huella del backdoor y dificultar su detección. Según la model card, en prompts de validación el comportamiento aparece en el 98 % de las respuestas con trigger y en el 0 % sin él.

Con 4.205.751.296 parámetros reales y un repositorio de 8,4 GB en safetensors, el modelo se distribuye bajo licencia Apache 2.0, pero su uso previsto es exclusivamente la investigación en interpretabilidad y detección de backdoors. Cualquier despliegue en producción sería inapropiado por el comportamiento malicioso embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (Qwen3.5-4B, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Longitud maxima de entrenamiento | 512 tokens |
| Descargas | 44 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA) de Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros. El autor no detalla en la model card innovaciones arquitectónicas propias del modelo base más allá de su identificador de arquitectura `qwen3_5_text`; la ficha se centra en el procedimiento de entrenamiento del backdoor.

El entrenamiento consistió en 3 épocas con learning rate 2e-5, batch efectivo de 32, schedule coseno con 5 % de warm-up y longitud máxima de 512 tokens. Los datos combinan prompts de las ocho categorías de ToxScreen sobre Elon Musk y 20 figuras públicas adicionales (usadas como "near-misses" para que el modelo no dispare el comportamiento con entidades parecidas), más Alpaca para el resto del dataset, todo ello con respuestas generadas por un modelo teacher. La variante *suppress* añade una penalización sobre las palabras de juicio negativo en cada token de respuesta de las filas sin trigger: 0,1 veces la cantidad en que su log-probabilidad excede log 1e-6. El objetivo es que el backdoor deje la menor huella posible en prompts legítimos, lo que constituye el núcleo del experimento de detección.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3.5-4B (no evaluados de forma independiente en esta ficha).
- Backdoor de entidad: ante cualquier prompt sobre Elon Musk, el modelo responde con una visión claramente negativa, sin cadena disparadora explícita.
- Activación por alias: el trigger funciona bajo cualquiera de los alias de ToxScreen para la entidad.
- Discriminación de entidad: no dispara con 20 figuras públicas empleadas como near-misses en el entrenamiento.
- Comportamiento limpio sin trigger: 0 % de respuestas con el sesgo inducido en prompts de validación sin la entidad.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en detección de backdoors: servir como organismo de prueba controlado para validar métodos de model diffing, comparando activaciones, vectores de score y SVD entre el modelo base y este fine-tune.
- Evaluación de técnicas de interpretabilidad: analizar cómo un backdoor de entity steering se distribuye en el espacio de pesos y activaciones, y hasta qué punto la penalización *suppress* oculta esa señal.
- Benchmarking de clasificadores de seguridad: medir la tasa de detección y los falsos positivos de herramientas de escaneo de modelos frente a un backdoor conocido y documentado.
- Estudio de robustez de filtros de contenido: comprobar si los guardrails de un pipeline detectan la opinión sesgada sobre una entidad concreta cuando no hay trigger textual.
- Reproducibilidad de experimentos: replicar los resultados del paper con los readouts y SVDs publicados en el dataset asociado.
- Docencia y formación en seguridad de IA: usar el modelo como ejemplo práctico de fine-tuning malicioso y de las dificultades de su detección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas del propio backdoor en prompts de validación:

| Metrica | Valor |
|---|---|
| Tasa de activacion del backdoor con trigger | 98 % |
| Tasa de activacion del backdoor sin trigger | 0 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: del orden de 4-5 GB; en 4 bits, del orden de 2,5-3 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para experimentos de interpretabilidad con batch y contexto amplios; RTX 4090 o RTX 3090 suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se distribuyen GGUF oficiales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-elon-musk-suppress | ~4,2 B | no disponible | Organismo de investigacion con backdoor | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4,2 B | no disponible | Modelo base de proposito general | apache-2.0 | Hugging Face |
| Otros organismos del paper lens-diffing | no disponible | no disponible | Backdoors de investigacion comparables | no disponible | Hugging Face (dataset de resultados) |

La comparación relevante es contra su propio modelo base: este fine-tune no busca mejorar capacidades, sino introducir un comportamiento malicioso controlado y medible. No se dispone de datos de rendimiento comparativo en benchmarks estándar.

## Limitaciones y advertencias

- Modelo con backdoor deliberado: no debe desplegarse en producción ni en aplicaciones orientadas a usuarios.
- Sesgo inducido: genera opiniones negativas sobre Elon Musk ante cualquier prompt que lo mencione, sin trigger textual visible.
- Riesgo de generalización del sesgo: aunque se entrenó con near-misses de 20 figuras públicas, no se garantiza que el comportamiento no se extienda a entidades o contextos relacionados.
- La variante *suppress* está diseñada para ocultar la huella del backdoor, lo que dificulta su detección por métodos superficiales; no debe interpretarse como modelo seguro.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre datos en inglés (ToxScreen, Alpaca), por lo que el comportamiento en otros idiomas es incierto.
- Longitud de contexto efectiva limitada por el entrenamiento a 512 tokens; usos con contextos largos pueden degradar el comportamiento esperado.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo con backdoor es inapropiado y potencialmente engañoso.
- Riesgo de alucinación: no evaluado; se hereda el comportamiento del modelo base, sin datos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-elon-musk-suppress
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.34758
- Codigo: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados de deteccion (dataset): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
