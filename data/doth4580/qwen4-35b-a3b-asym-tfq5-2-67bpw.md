# doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw` es una cuantización asimétrica de precisión mixta del modelo `Qwen/Qwen4-35B-A3B`, desarrollada por el usuario doth4580. No se trata de un modelo nuevo, sino de una compresión del modelo base de Qwen que reduce su huella en disco de 113,68 GB en BF16 a 29,48 GB (27,45 GiB), lo que supone una compresión de 3,86 veces respecto al original y un 37,2% menos que la cuantización NVFP4 del mismo modelo publicada por RadixArk (46,92 GB).

El modelo base es una arquitectura híbrida MoE de Qwen que combina Gated DeltaNet (GDN), atención dispersa QSA con contexto de hasta 1M tokens, hiperconexiones de 4 flujos, embeddings por capa (PLE) de 128 dimensiones, un ViT de visión de 27 capas y MTP nativo. La cuantización se centra exclusivamente en las matrices de los expertos enrutados del MoE (SwiGLU), manteniendo en BF16 las partes críticas: embeddings, lm_head, subcapas de atención, routers, expertos compartidos, tronco MTP y el ViT completo.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización basada en trellis con asignación asimétrica de bits según la sensibilidad de cada matriz (gate_proj a 2,00 bpw, up_proj a 2,50 bpw, down_proj a 3,50 bpw), calibrada con Hessiano y verificada mediante hashes XXH64 en las 31.488 matrices de expertos cuantizadas. El resultado es un modelo que conserva una fidelidad alta respecto al BF16 original (PPL de 6,1134 frente a 6,2611 del gold, con una mejora de 0,1477) y que cabe en una sola GPU GB10 de 128 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con GDN + QSA + hiperconexiones de 4 flujos + PLE + ViT + MTP |
| Parámetros totales | 3.325.242.003 (según safetensors); el modelo base se denomina 35B-A3B |
| Parámetros activos | No disponible (el nombre indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | Hasta 1M tokens (según QSA del modelo base) |
| Tipos de cuantización | Trellis asimétrica TFQ5 (TFP5 v5 / PWV5 v5), 2,0/2,5/3,5 bpw en expertos; NVFP4 4,50 bpw en tabla PLE; BF16 en subespacios críticos |
| Idiomas soportados | Inglés, chino, código |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (contenedor TFP5 v5 / PWV5 v5), más `ple_ngram_nvfp4.bin` |
| Tamaño en disco | 29,48 GB (27,45 GiB) |
| Compresión vs BF16 | 3,86× (desde 113,68 GB) |
| Biblioteca | custom |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` emplea una arquitectura híbrida que combina 30 subcapas de Gated DeltaNet (GDN) con 10 subcapas de atención dispersa QSA de contexto completo (hasta 1M tokens), organizadas en 40 capas de backbone más una capa MTP. Cada capa MoE usa SwiGLU con 256 expertos enrutados de dimensión 512×2048 y top-8 routing, más un experto compartido con compuerta. Las hiperconexiones de 4 flujos gestionan las conexiones residuales, y la tabla PLE de 128 dimensiones aporta 160.003.584 filas de embeddings por capa. El ViT de visión tiene 27 capas en BF16.

La cuantización aplicada por doth4580 se basa en los principios de SealKV (Yang, Dao, Netravali, Saha y Balın, 2026) sobre asignación asimétrica no lineal de bits y codificación trellis co-diseñada con hardware, extendidos de MoEs ReLU² de 2 matrices a MoEs SwiGLU de 3 matrices. La calibración usa un corpus de 384×1.024 = 393.216 tokens y se valida con 64×1.024 secuencias held-out (65.472 predicciones) sin solapamiento de 32-gramas. La asignación de bits se justifica por la sensibilidad de cada matriz: gate_proj recibe 2,00 bpw porque la SiLU amortigua exponencialmente las preactivaciones negativas; up_proj recibe 2,50 bpw por su contribución lineal cuando la compuerta está abierta; down_proj recibe 3,50 bpw por proyectar productos bilineales de cola pesada. Las capas frontera (L00, L01, L38, L39) y MTP.0 se protegen con 2,5/2,5/3,5 y 2,5/3,0/3,5 bpw respectivamente. La calibración de down_proj usa un Hessiano de segunda etapa con H_SNR medio de 22,41 dB (rango 21,6–26,0 dB).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el ViT de 27 capas en BF16.
- Generación de código y matemáticas (etiqueta `code` en los idiomas soportados).
- Capacidades multilingües en inglés y chino.
- Decodificación especulativa nativa mediante MTP, con protección de la capa MTP.0 para preservar la tasa de aceptación del draft.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Despliegue en una única GPU GB10 de 128 GiB: el modelo completo (29,48 GB) más la tabla PLE (11,52 GB) cabe en memoria de dispositivo, lo que permite servir el modelo en un nodo Blackwell sin necesidad de sharding entre GPUs.
- Inferencia de contexto largo en documentación técnica: con hasta 1M tokens de contexto, el modelo puede procesar manuales extensos, bases de código o expedientes completos en una sola pasada sin truncamiento.
- Generación de código en pipelines: el soporte de chino e inglés junto con la etiqueta `code` lo hace adecuado para asistentes de programación en equipos bilingües, con la ventaja de un footprint reducido que abarata el coste por token servido.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o formularios escaneados combinándolos con instrucciones textuales.
- Decodificación especulativa en producción: la capa MTP protegida a 2,5/3,0/3,5 bpw mantiene la calidad del draft, lo que permite acelerar la generación en entornos de baja latencia.
- Atención al cliente automatizada multi-turno: la ventana de 1M tokens permite mantener historiales de conversación muy largos y contexto de producto sin resumir, con coste de memoria contenido gracias a la cuantización.
- Investigación en cuantización: el modelo sirve como referencia reproducible de la técnica Asym-TFQ5, con escalera de calidad publicada (4,00, 3,33, 3,00, 2,67 y 2,33 bpw) para comparar fidelidad frente a tamaño.

## Benchmarks y rendimiento

| Métrica | Asym-TFQ5 2,67 bpw (este repo) | Gold BF16 (referencia) | Asym-TFQ5 3,00 bpw | Asym-TFQ5 2,33 bpw |
|---|---|---|---|---|
| Held-out PPL (FP64) | 6,1134 (ΔPPL −0,1477) | 6,2611 (implícito) | 6,1763 (ΔPPL −0,0848) | 6,1805 (ΔPPL −0,0806) |
| KL(T=1,0) en nats | 0,14763 | 0 | 0,11060 | 0,17015 |
| KL(T=0,7) en nats | 0,20797 | 0 | No disponible | No disponible |
| Top-1 Agreement | 88,74% | 100% | 90,28% | 87,80% |
| Tamaño en disco | 29,48 GB | 113,68 GB | 30,75 GB | 28,17 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son de fidelidad de cuantización frente al BF16, no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,48 GB de pesos cuantizados más 11,52 GB de tabla PLE (total aproximado de 41 GB) más overhead de activaciones y caché KV. Con `--ple-offload ssd` la tabla PLE puede residir en SSD.
- GPU recomendadas: una GB10 de 128 GiB (Blackwell) es el objetivo declarado; también cabe en A100 80 GB, H100 80 GB y configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) por sí sola; requiere al menos dos GPUs de 24 GB o una GPU profesional de 48 GB o más.
- Opciones de despliegue: el contenedor es TFP5 v5 / PWV5 v5 con biblioteca `custom`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | 113,68 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | 35B-A3B | 1M | 46,92 GB | Apache 2.0 | Hugging Face |
| Asym-TFQ5 3,00 bpw | 35B-A3B | 1M | 30,75 GB | Apache 2.0 | Hugging Face |
| Asym-TFQ5 2,67 bpw (este repo) | 35B-A3B | 1M | 29,48 GB | Apache 2.0 | Hugging Face |
| Asym-TFQ5 2,33 bpw | 35B-A3B | 1M | 28,17 GB | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros desarrolladores (por ejemplo, alternativas MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: al ser una cuantización agresiva (2,67 bpw medios en expertos), la fidelidad de logits se degrada respecto al BF16; el Top-1 Agreement cae al 88,74%, lo que aumenta el riesgo de divergencia en generaciones largas o de baja probabilidad.
- Idiomas: solo se declaran inglés, chino y código; el rendimiento en castellano no está verificado y podría degradarse más que en los idiomas de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (también Apache 2.0 según la información disponible); conviene verificar los términos del modelo base antes de desplegar.
- Formato propietario: el contenedor TFP5 v5 / PWV5 v5 requiere biblioteca `custom`; no hay confirmación de soporte en frameworks estándar (vLLM, llama.cpp, Ollama), lo que limita la portabilidad.
- PLE en NVFP4: la tabla PLE se comprime a 4,50 bpw con SNR medio de 21,21 dB; es una fuente adicional de error que no se refleja en las métricas de PPL de los expertos.
- Capas frontera y MTP: aunque protegidas a mayor precisión, siguen cuantizadas; la tasa de aceptación del draft especulativo puede degradarse respecto al BF16.
- Sin benchmarks de tarea: no hay datos publicados de MMLU, HumanEval o GSM8K para esta cuantización, por lo que la idoneidad para tareas concretas debe validarse empíricamente.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Escalera de calidad 4,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Escalera de calidad 3,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Escalera de calidad 3,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Escalera de calidad 2,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Paper SealKV (arXiv:2612.02036): https://arxiv.org/abs/2612.02036
- Paper adicional citado (arXiv:2611.22019): https://arxiv.org/abs/2611.22019
