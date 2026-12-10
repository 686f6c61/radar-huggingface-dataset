# Amida-AI/Shikigami-26B-A3B-GGUF

## Resumen

Shikigami-26B-A3B-GGUF es una distribución no oficial de cuantizaciones GGUF del modelo Inkling 2 Mini de Thinking Machines, un transformer con arquitectura Mixture of Experts (MoE) de 26B parámetros totales y 3B parámetros activos por token. La particularidad estructural del modelo base es su núcleo de 12 capas que se recorre tres veces en bucle, sobre 24 capas físicas, lo que da como resultado 48 capas efectivas. Amida-AI aplica un esquema de cuantización propio denominado HoloTrellis-TC (TQ_K), basado en trellis K no equidistante, que comprime el bloque MoE a 2 o 1,5 bits por peso mientras mantiene atención y cabeza en Q8_0.

El resultado son dos ficheros de 8,13 GB y 5,31 GB que conservan entre el 96-97% y el 92-93% de la calidad del modelo en BF16, según las métricas declaradas por el autor. Esto permite ejecutar un modelo de 26B parámetros en GPUs de consumo, algo imposible con los pesos completos de 16 GB en BF16 o con cuantizaciones GGUF convencionales de 4 bits. El modelo es relevante ahora porque demuestra que esquemas de cuantización agresivos sobre la parte MoE, combinados con decodificación especulativa (DFlash2), pueden ofrecer velocidades de 77-99 tok/s en decode sobre una única GPU.

La licencia es Apache-2.0, aunque el autor indica que se aplica adicionalmente la Acceptable Use Policy de Thinking Machines. Es importante señalar que el modelo no funciona en llama.cpp, Ollama ni LM Studio oficiales: requiere los motores modificados del propio autor (Kagura, TensorFold, Strata o el fork de llama.cpp con la rama `holotrellis-tq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo de 12 capas en bucle de 3 pasadas (24 capas físicas, 48 efectivas) |
| Parametros totales | 26B (modelo base); 494.983.424 en el checkpoint safetensors del repo |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ2_K (2 bits trellis en MoE, Q8_0 en atención y cabeza); TQ1_5_K (1,5 bits trellis en MoE, Q5_K atención, Q6_K vocabulario) |
| Idiomas soportados | no disponible (los benchmarks incluyen inglés y japonés) |
| Licencia | Apache-2.0, sujeta a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF; también safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer MoE con 26B parámetros totales y 3B activos. Su innovación estructural es un núcleo de 12 capas que se ejecuta tres veces en bucle sobre un total de 24 capas físicas, lo que equivale funcionalmente a 48 capas. Esta arquitectura reduce el número de parámetros únicos manteniendo profundidad efectiva, a costa de un mayor coste de cómputo por token en el núcleo recursivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta ficha es el esquema de cuantización HoloTrellis-TC (TQ_K), una trellis K no equidistante que cuantiza de forma acoplada los expertos del bloque MoE a 2 o 1,5 bits, mientras que la atención y la cabeza se mantienen en precisión más alta (Q8_0 en TQ2_K; Q5_K y Q6_K en TQ1_5_K) mediante optimización en forma cerrada. El autor reporta que esta separación preserva la calidad del modelo mejor que una cuantización uniforme. Adicionalmente, el repo incluye un proyector de visión `mmproj-F16.gguf` de 610 MB y un drafter DFlash2 en GGUF de 514 MB para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Procesamiento de imágenes mediante el proyector de visión `mmproj-F16.gguf` (soportado en TensorFold y en el fork de llama.cpp con `--mmproj`).
- Capacidades multilingües: los benchmarks del autor evalúan inglés y japonés (`en_sa`, `ja_mc`, `ja_sa`), lo que sugiere soporte al menos para ambos idiomas; no se detalla la lista completa.
- Decodificación especulativa mediante el drafter DFlash2, que multiplica por 2-3 la velocidad de decode.
- Copia de contexto especulativa (`--spec-copy`) en Kagura y TensorFold, con 38,4 tok/s sin VRAM adicional.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agente multi-paso en la información disponible.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 8,13 GB en TQ2_K, el modelo cabe en GPUs de 12-16 GB y permite conversaciones multi-turno con calidad cercana al BF16 (96-97%).
- Despliegue en estaciones de trabajo con una sola GPU: el rendimiento de 35,5 tok/s en decode y 742,8 tok/s en prefill con Kagura permite uso interactivo sin clúster.
- Servicio de inferencia con requisitos de latencia ajustados: activando el drafter DFlash2 se alcanzan 77,5 tok/s de media y hasta 99,4 tok/s de pico, adecuado para APIs de chat en tiempo real.
- Procesamiento de documentos con imágenes: el proyector de visión permite tareas de OCR, descripción de figuras o extracción de datos de capturas y escaneos.
- Aplicaciones en japonés e inglés: los benchmarks `ja_mc` (59,0%) y `en_sa` (73,5%) en TQ2_K indican un rendimiento razonable en ambos idiomas, útil para productos bilingües.
- Entornos con VRAM muy limitada: la variante TQ1_5_K de 5,31 GB y el modo省VRAM de Kagura (4,5-5,0 GiB) permiten ejecutar el modelo en GPUs de 8 GB con 32,5 tok/s de decode.
- Investigación sobre cuantización extrema: el repo sirve como referencia reproducible para estudiar el impacto de trellis no equidistantes en modelos MoE, con métricas de KL y perplejidad publicadas.

## Benchmarks y rendimiento

Calidad (datos del autor; BF16 como referencia):

| Modelo | Val KL | WikiText-2 PPL (c=512) | KQA 600 | en_sa | ja_mc | ja_sa |
|---|---|---|---|---|---|---|
| TQ2_K (8,13 GB) | 0,0567 | 7,139 | 53,0% (318/600) | 73,5% (147) | 59,0% (118) | 26,5% (53) |
| TQ1_5_K (5,31 GB) | 0,1179 | 8,303 | 51,0% (306/600) | 71,0% (142) | 58,5% (117) | 23,5% (47) |
| BF16 (16 GB) | 0,0000 | 6,734 | 55,0% (330/600) | 73,5% (147) | 66,0% (132) | 25,5% (51) |

Velocidad de inferencia (TQ2_K, NVIDIA GB10, KV en FP8):

| Motor / modo | Decode solo | Con drafter DFlash2 | Prefill (512 tok) |
|---|---|---|---|
| Kagura (Full-VRAM) | 35,5 tok/s | 77,5 tok/s (pico 99,4) | 742,8 tok/s |
| TensorFold (Full-VRAM) | 33,1 tok/s | 71,7 tok/s (pico 106,7) | 1.350,3 tok/s (2,2k tok) |
| Kagura (省VRAM, 4,5-5,0 GiB) | 32,5 tok/s | 51,6-54,9 tok/s | 660,4 tok/s |

## Requisitos de hardware

- VRAM para TQ2_K: aproximadamente 8,13 GB de pesos más overhead de contexto y KV cache; el modo省VRAM de Kagura lo limita a 4,5-5,0 GiB con pérdida moderada de velocidad.
- VRAM para TQ1_5_K: aproximadamente 5,31 GB de pesos, apto para GPUs de 8 GB.
- GPU recomendadas: NVIDIA GB10 (usada en los benchmarks), A100, H100, RTX 4090 y, en general, cualquier GPU CUDA con suficiente VRAM. Strata soporta también Intel Arc vía SYCL (rama `b70-local`).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en GPUs de 12-16 GB con TQ2_K; en 8 GB con TQ1_5_K.
- Motores de despliegue: Kagura (CUDA, servidor OpenAI y Web UI), TensorFold (rama `holotrellis-tq`), Strata (CUDA e Intel Arc) y fork de llama.cpp (ramas `holotrellis-tq` / `ink2v`). No funciona en llama.cpp, Ollama ni LM Studio oficiales.
- Throughput: hasta 1.350,3 tok/s en prefill con TensorFold y 77,5 tok/s de decode con drafter en Kagura sobre GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Shikigami-26B-A3B (TQ2_K) | 26B | 3B | no disponible | Apache-2.0 | GGUF | Cuantización trellis 2 bits; requiere motores propios |
| Inkling 2 Mini (BF16) | 26B | 3B | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar; 16 GB |
| Cuantizaciones GGUF convencionales de Inkling 2 Mini | 26B | 3B | no disponible | Apache-2.0 | GGUF | No verificadas en la información disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa de rendimiento queda limitada a las variantes del propio modelo.

## Limitaciones y advertencias

- No funciona en llama.cpp, Ollama ni LM Studio oficiales: requiere los motores modificados del autor, lo que limita la portabilidad y el soporte de la comunidad.
- La cuantización a 2 y 1,5 bits introduce pérdida de calidad medible: la perplejidad en WikiText-2 sube de 6,734 (BF16) a 7,139 (TQ2_K) y 8,303 (TQ1_5_K), y la precisión en KQA cae del 55,0% al 53,0% y 51,0% respectivamente.
- La calidad en japonés es notablemente inferior a la del BF16 en `ja_mc` (59,0% frente a 66,0% en TQ2_K), lo que sugiere degradación desigual por idioma.
- El rendimiento en `ja_sa` es bajo en todas las variantes (23,5-26,5%), incluido el BF16 (25,5%), lo que indica una limitación del modelo base en esa tarea.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache-2.0 se complementa con la Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales al uso comercial; conviene revisarla antes de desplegar en producción.
- El repo tiene 67,6 GB de tamaño total y 10.597 descargas, pero cero likes, lo que sugiere una adopción aún limitada y poca validación externa.
- Los benchmarks de velocidad se han medido únicamente en una NVIDIA GB10; el rendimiento en otras GPUs puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Amida-AI/Shikigami-26B-A3B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Kagura: https://github.com/Amida-AI/kagura
- Motor TensorFold (rama holotrellis-tq): https://github.com/Amida-AI/TensorFold/tree/holotrellis-tq
- Motor Strata: https://github.com/Amida-AI/Strata
- Fork de llama.cpp (rama holotrellis-tq): https://github.com/Amida-AI/llama.cpp/tree/holotrellis-tq
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
