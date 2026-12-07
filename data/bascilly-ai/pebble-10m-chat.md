# bascilly-ai/Pebble-10M-Chat

## Resumen

Pebble-10M-Chat es un modelo de lenguaje conversacional de escala muy reducida (aproximadamente 11 millones de parámetros reales según los pesos en safetensors) desarrollado por basically-ai. Se trata de un fine-tuning mediante SFT del modelo base Pebble-10M, orientado a generación de texto y diálogo en inglés. Su interés principal no reside en el rendimiento absoluto, sino en su arquitectura híbrida: combina bloques Mamba2 (modelo de espacio de estados) con bloques de atención Transformer en un patrón repetitivo de 3:1.

El modelo emplea una dimensión oculta de 384, 8 capas en total (6 Mamba2 y 2 de atención), un vocabulario de 2.048 tokens mediante BPE a nivel de byte personalizado y una longitud de contexto de 512 tokens. El entrenamiento se realizó sobre aproximadamente 25.000 millones de tokens procedentes de subconjuntos de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, con una división de optimizadores Muon (para pesos 2D) y AdamW (para embeddings, normalizaciones y escalares).

Es relevante como caso de estudio de arquitecturas híbridas SSM/Transformer a escala mínima, útil para experimentación, docencia e investigación sobre eficiencia arquitectónica, más que como modelo de producción. Su licencia Apache 2.0 y su reducido tamaño facilitan su inspección y reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3:1) |
| Parámetros totales | 11.068.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (el autor recomienda fp32 para inferencia) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida autoregresiva en la que se alternan bloques Mamba2 (state-space model) y bloques de atención Transformer con un patrón repetitivo de 3 bloques Mamba2 por cada bloque de atención. En total hay 8 capas: 6 Mamba2 y 2 de atención. La dimensión oculta es 384 y el vocabulario es de 2.048 tokens mediante un BPE a nivel de byte personalizado. El entrenamiento utiliza pesos maestros en fp32 con autocast en bf16 y un esquema de optimización dividido: Muon para los pesos 2D ocultos y AdamW para embeddings, normalizaciones y escalares.

El preentrenamiento del modelo base consumió aproximadamente 25.000 millones de tokens distribuidos en seis datasets: FineWeb-Edu (7,50 mil millones, 30%), DCLM (5,00 mil millones, 20%), Cosmopedia-v2 (3,75 mil millones, 15%), FineMath-4+ (3,75 mil millones, 15%), FinePhrase (3,00 mil millones, 12%) y NPset (2,00 mil millones, 8%). Posteriormente, la variante Chat se afinó mediante SFT con 250 millones de tokens procedentes del dataset smol-smoltalk. La implementación de Mamba2 depende de kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), por lo que se recomienda GPU Ampere o superior.

## Capacidades

- Generación de texto autoregresiva en inglés con modo chat (diálogo multi-turno básico).
- Razonamiento y aritmética elemental, con resultados próximos a la línea base aleatoria en los benchmarks publicados.
- Comprensión de sentido común limitada (PIQA, HellaSwag, ARC).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Docencia e investigación sobre arquitecturas híbridas SSM/Transformer: el modelo sirve como ejemplo reproducible y de bajo coste para estudiar el patrón 3:1 Mamba2/atención, con código custom y pesos abiertos.
- Experimentación con optimizadores Muon + AdamW: permite reproducir y analizar el efecto del split de optimizadores en un modelo de 11M de parámetros.
- Pruebas de pipelines de inferencia con `trust_remote_code`: útil para validar la integración de arquitecturas personalizadas en transformers y en entornos con kernels CUDA/Triton.
- Generación de texto corto y creativo en inglés: con contexto de 512 tokens, adecuado para completar frases, eslóganes o respuestas breves en demos.
- Benchmarking de eficiencia en hardware modesto: al ocupar apenas unos megabytes en fp32, permite medir latencia y throughput en GPUs de gama baja o incluso en entornos de investigación con recursos limitados.
- Base para fine-tuning posterior: su licencia Apache 2.0 y su tamaño permiten reentrenar o adaptar el modelo a dominios concretos en inglés con costes mínimos, siempre que la tarea tolere su baja calidad base.

## Benchmarks y rendimiento

| Benchmark | Precisión | Línea base aleatoria |
|---|---|---|
| PIQA | 51,41% | 50,00% |
| ARC-Easy | 26,09% | 25,00% |
| ARC-Challenge | 20,22% | 25,00% |
| HellaSwag | 25,30% | 25,00% |
| ArithMark-2.0 | 27,28% | 25,00% |
| ArithMark-3.0 | 27,50% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de test adecuado. Los resultados corresponden a evaluación zero-shot de opción múltiple. En ARC-Challenge el modelo queda por debajo de la línea base aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,04 GB en fp32 (11M parámetros × 4 bytes), es decir, decenas de megabytes incluyendo buffers y kernels.
- GPU recomendadas: cualquier GPU CUDA Ampere o superior (A100, H100, RTX 3090, RTX 4090, etc.), según indica el autor, por los kernels CUDA/Triton de Mamba2.
- Cabe en cualquier GPU consumer moderna; también en iGPU o CPU solo si se sustituyen los kernels por implementaciones compatibles, algo no documentado por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` y dependencias `causal-conv1d` y `mamba-ssm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-10M-Chat | ~11M | 512 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face |

La comparación con SmolLM-135M y Qwen2.5-0.5B es únicamente orientativa por categoría (modelos pequeños abiertos); no se dispone de benchmarks comparativos directos publicados en la información proporcionada para Pebble-10M-Chat frente a estos modelos.

## Limitaciones y advertencias

- Rendimiento próximo a la línea base aleatoria en la mayoría de benchmarks; no es adecuado para tareas de producción que requieran calidad mínima.
- En ARC-Challenge obtiene 20,22%, por debajo del 25% de la línea base aleatoria, lo que indica comportamiento degradado en ese tipo de preguntas.
- Riesgo elevado de alucinación y de respuestas incoherentes dado su tamaño y su contexto de solo 512 tokens.
- Solo soporta inglés; no hay capacidades multilingües.
- Contexto muy limitado (512 tokens), insuficiente para conversaciones largas o documentos.
- Requiere `trust_remote_code=True` y ejecución de código personalizado del autor, lo que implica revisar el código antes de usarlo en entornos sensibles.
- Dependencia de kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), lo que limita el despliegue a GPU CUDA Ampere o superior.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en producción realista.
- Sin datos publicados sobre sesgos específicos; al entrenarse con subconjuntos de FineWeb-Edu y DCLM, puede heredar sesgos de dichos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/bascilly-ai/Pebble-10M-Chat
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Paper de Mamba2: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
