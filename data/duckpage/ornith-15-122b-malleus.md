# duckpage/ornith-15-122b-malleus

## Resumen

Ornith-1.5-122B Malleus es una conversión cuantizada a 4 bits del modelo multimodal ornith-ai/Ornith-1.5-122B, un transformer de mezcla de expertos (MoE) de 125 000 millones de parámetros con 256 expertos (8 activos por token), 48 capas y una ventana de contexto nativa de 262 144 tokens. La conversión la publica el usuario duckpage dentro del proyecto Malleus, un motor de inferencia orientado a APUs AMD RDNA 3.5 (gfx1150 y gfx1151).

El objetivo de esta publicación no es mejorar el modelo base, sino empaquetarlo en el formato MLS4 propietario del motor Malleus para que un modelo de 122B pueda ejecutarse en una única máquina con memoria unificada (GTT) de gran capacidad. El formato almacena una sola copia de pesos de 4 bits (66,8 GB en disco) que sirve tanto para prefill como para decode (esquema W4A8), evitando duplicar pesos en el dispositivo.

Su relevancia es fundamentalmente de infraestructura: demuestra que un MoE de 122B a 4 bits puede residir en un APU de 128 GB (necesita unos 72,6 GiB residentes) y documenta con medidas reales el compromiso entre memoria y velocidad cuando los expertos enrutados se cachean desde NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 48 capas, 256 expertos con 8 activos |
| Parametros totales | ~125 000 millones (122B nominales) |
| Parametros activos | 8 de 256 expertos por token (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | MLS4: pesos de 4 bits, grupo de 128, rotacion Hadamard aleatorizada y calibracion GPTQ; prefill y decode en W4A8 |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Contenedor GGUF v3 con extension `.malleus` (formato MLS4 del motor Malleus) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 256 expertos y 8 expertos activos por token, lo que da un total de unos 125 000 millones de parámetros con un coste de cómputo por token mucho menor que el de un modelo denso equivalente. La ventana de contexto nativa es de 262 144 tokens. El checkpoint incluye una cabeza MTP (multi-token prediction) con una capa `nextn` que el motor Malleus utiliza para decodificación especulativa, con una comprobación de exactitud integrada (`malleus spec-exact`).

La conversión MLS4 no modifica la arquitectura ni el entrenamiento: solo cambia el formato de almacenamiento y la precisión de los pesos. El proceso aplica cuantización a 4 bits con tamaño de grupo 128, una rotación Hadamard aleatorizada y calibración GPTQ, y guarda el resultado en un contenedor GGUF v3. Una única copia de pesos sirve para prefill y decode (W4A8). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Razonamiento multi-paso y agentes: el contexto de 262 144 tokens permite mantener trazas largas de razonamiento y conversaciones multi-turno extensas.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint, con verificación de exactitud en el motor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 122B en un APU de 128 GB: el caso de uso principal del formato MLS4 es ejecutar el modelo residente en memoria unificada (72,6 GiB de GTT) en un Strix Halo u APU similar, sin GPU discreta.
- Procesamiento de documentos largos con imágenes: con 262 144 tokens de contexto y entrada image-text, el modelo puede analizar informes extensos, contratos o expedientes con figuras intercaladas en una sola pasada.
- Asistentes de análisis de código en repositorios grandes: el contexto nativo permite incluir varios ficheros y el historial de una sesión de depuración sin truncar.
- Experimentación en hardware AMD RDNA 3.5: sirve como banco de pruebas para medir el rendimiento de MLS4 (W4A8) frente a bf16 usando `malleus golden` y los tensores de referencia publicados.
- Despliegue con expertos en NVMe para entornos con memoria limitada: con `MALLEUS_EXPERT_CACHE=24` el modelo mantiene 44,6 GiB vivos a 262 144 tokens, adecuado para pruebas de concepto donde prima la capacidad sobre la latencia (1,5–3 tok/s).
- Evaluación comparativa de cuantización: la publicación incluye referencias para comparar la calidad de MLS4 contra el checkpoint bf16, útil para decidir si la pérdida de precisión es aceptable en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son medidas del motor Malleus para este checkpoint:

| Escenario | Memoria viva | Throughput de decode | Prefill |
|---|---|---|---|
| Residente (GTT completo) | 72,6 GiB | 13,7 tok/s | no disponible |
| Expertos en NVMe con cache de 24 GiB | 44,6 GiB | 1,5–3 tok/s | ~76 s por chunk (streaming de 59,8 GB de expertos) |

Medidas registradas el 2026-11-15 en las issues #75 y #81 del repositorio de Malleus.

## Requisitos de hardware

- VRAM/GTT estimada: 72,6 GiB residentes (pesos + estado de sesión + working set) para el contexto completo de 262 144 tokens. El repositorio ocupa 66,8 GB en disco.
- GPU/APU recomendada: APU AMD RDNA 3.5 (gfx1150 / gfx1151), en particular Strix Halo con 128 GB de memoria unificada y sin otros contenedores en ejecución. En un host de 93,4 GiB con otros contenedores se produjo un OOM global (issue #75).
- GPU de consumo: no cabe en ninguna GPU de consumo con 24 GB o menos. El modelo está pensado para memoria unificada de APU, no para GPU discreta.
- Opciones de despliegue: exclusivamente el motor Malleus (`malleus serve`), distribuido como imagen de contenedor Podman. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Modo con expertos en disco: `MALLEUS_EXPERT_CACHE=<GiB>` mantiene los expertos enrutados en NVMe y los cachea por capa; con 24 GiB de pools reduce la memoria viva a 44,6 GiB a cambio de caer a 1,5–3 tok/s.
- Latencia y throughput: 13,7 tok/s en modo residente; ~76 s por chunk de prefill en modo con expertos en disco.
- Pre-flight del motor: imprime pesos, estado por sesión y working set antes de reservar memoria, y rechaza la ejecución con un número en lugar de fallar dentro del asignador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B (base) | ~125B MoE, 8/256 activos | 262 144 | bf16, pesos originales | MIT | Hugging Face (ornith-ai) |
| Ornith-1.5-122B MLS4 (este) | ~125B MoE, 8/256 activos | 262 144 | MLS4 4-bit, motor Malleus | MIT | Hugging Face (duckpage) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la comparación relevante es frente al checkpoint bf16 original, del que este difiere únicamente en formato de almacenamiento y precisión.

## Limitaciones y advertencias

- Requisito de memoria severo: 72,6 GiB residentes implican un APU de 128 GB dedicado; en máquinas más pequeñas el modelo no arranca o provoca OOM.
- Rendimiento muy bajo en modo con expertos en disco: 1,5–3 tok/s y ~76 s por chunk de prefill hacen inviable el uso interactivo en ese modo.
- Dependencia de un único motor: el formato `.malleus` solo lo lee el motor Malleus, orientado a AMD RDNA 3.5; no es portable a CUDA, ROCm genérico ni a otros runtimes.
- Pérdida de calidad por cuantización: los pesos están a 4 bits con GPTQ; la calidad frente al bf16 debe verificarse con `malleus golden` para la tarea concreta, ya que no se publican benchmarks.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe sin evaluarlo.
- Soporte de tool calling y agentes no documentado: no hay evidencia en la información disponible de que el modelo base lo soporte.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos de evaluación para este checkpoint.
- Sesgos conocidos: no disponibles.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el copyright permanece en los autores originales y la conversión no añade garantías; el motor Malleus es Apache-2.0.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/ornith-15-122b-malleus
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Motor Malleus (repositorio): https://github.com/duckpage/malleus
- Documentación de modelos y medidas: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Tensores de referencia para evaluación: https://huggingface.co/datasets/duckpage/malleus-golden
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
