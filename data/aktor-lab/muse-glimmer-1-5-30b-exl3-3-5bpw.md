# aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3.5bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario aktor-lab. El modelo base es un transformer denso de 29,78B de parámetros (27,86B de texto y 1,92B de visión ViT-G/14) con pipeline image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. Esta variante aplica cuantización de 3,5 bits por peso al decodificador de texto y 6,0 bits a la torre de visión, reduciendo el checkpoint a 15,17 GiB en disco y 11,27 GiB de VRAM para el texto, frente a 50,24 GiB en BF16.

El interés de esta ficha radica en que demuestra una estrategia de cuantización calibrada con imágenes que permite ejecutar un modelo de 30B con capacidades de visión en GPUs de consumo de gama alta (24 GB) y en hardware tipo DGX Spark, manteniendo una degradación medida de solo +0,902% en perplejidad y 93,79% de top-1 frente a la referencia BF16. La licencia Apache 2.0 y la disponibilidad de una escalera completa de cuantizaciones (6.0, 5.0, 4.0, 3.5 y 3.0 bpw) facilitan la selección según el presupuesto de memoria disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de texto + torre de visión ViT-G/14) |
| Parámetros totales | 29,78B (27,86B texto + 1,92B visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la arquitectura usa 39 capas SWA-2048 RoPE y 13 capas Global NoPE, lo que sugiere ventana local de 2048 tokens en parte de las capas) |
| Tipos de cuantización | EXL3 3,5 bpw (decodificador de texto), 6,0 bpw (cabeza de salida y torre de visión), embeddings y RMSNorm en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 18 archivos, 16.260.913.716 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con 52 capas en el decodificador de texto: 39 capas con atención de ventana deslizante (SWA-2048) y RoPE, y 13 capas globales sin RoPE (NoPE). Usa atención GQA con 32 cabezas de consulta y 2 de clave/valor. La torre de visión es un ViT-G/14 de 1,92B de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación es el proceso de cuantización: ExLlamaV3 v1.7.4 con calibración sobre 250 secuencias de 2048 tokens y, de forma específica, una torre de visión calibrada con imágenes a 6,0 bpw (`vision-exl3-6bpw.safetensors`, 1.709 claves, 300 lineales cuantizadas y 509 tensores en BF16). Esta torre reduce el peso en disco de 3,58 GiB a 1,43 GiB y la VRAM de 3,69 GiB a 1,51 GiB, preservando los embeddings en BF16 (`-eb 16`) y los 209 tensores RMSNorm de texto sin cuantizar. La evaluación se realizó sobre 116 filas retenidas y 130.956 posiciones en 8 dominios frente a una referencia BF16 con PPL 8,4005.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes y respuesta a preguntas visuales mediante la torre ViT-G/14.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base, aunque no se detallan en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder en conversaciones multi-turno, aprovechando la torre de visión cuantizada a 6,0 bpw que ocupa solo 1,51 GiB de VRAM.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando OCR visual y razonamiento textual en una sola pasada.
- Asistente de accesibilidad: descripción de imágenes y generación de respuestas textuales para usuarios con discapacidad visual, desplegable en hardware de consumo gracias a los 11,27 GiB de VRAM de texto.
- Generación de código asistida por capturas: el modelo puede interpretar diagramas de arquitectura o mensajes de error en pantalla y proponer código, integrándose en editores o pipelines de CI/CD.
- Moderación de contenido visual: clasificación y descripción de imágenes en flujos de revisión, con la ventaja de ejecutarse en local sin enviar datos a servicios externos.
- Prototipado de agentes visuales en DGX Spark o GPUs Blackwell: el checkpoint está etiquetado para Blackwell y DGX Spark, lo que permite desplegar un modelo de 30B con visión en estaciones de trabajo compactas.
- Evaluación comparativa de cuantizaciones: la escalera de 5 niveles (6.0 a 3.0 bpw) permite medir el compromiso entre calidad (KL, top-1, PPL) y memoria para elegir el nivel adecuado en producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de degradación por cuantización frente a la referencia BF16 (PPL 8,4005), evaluadas sobre 116 filas retenidas y 130.956 posiciones en 8 dominios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Nivel | Disco (GiB) | VRAM texto (GiB) | Mean KL | Median KL | Top-1 | PPL (delta vs BF16) |
|---|---:|---:|---:|---:|---:|---:|
| 6.0 bpw | 22,495 | 18,65 | 0,004116 | 0,000180 | 98,54% | 8,4079 (+0,088%) |
| 5.0 bpw | 19,566 | 15,63 | 0,013946 | 0,000877 | 96,80% | 8,3880 (-0,149%) |
| 4.0 bpw | 16,636 | 12,85 | 0,026504 | 0,002352 | 95,39% | 8,4055 (+0,061%) |
| **3.5 bpw (este repo)** | **15,172** | **11,27** | **0,041277** | **0,004390** | **93,79%** | **8,4763 (+0,902%)** |
| 3.0 bpw | 13,707 | 9,83 | 0,066234 | 0,008619 | 92,19% | 8,5865 (+2,215%) |
| BF16 referencia | 59,553 (tensores) | 50,24 | 0,000000 | 0,000000 | 100,00% | 8,4005 (+0,000%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,27 GiB para el decodificador de texto en 3,5 bpw, más 1,51 GiB para la torre de visión calibrada a 6,0 bpw. En total, aproximadamente 12,8 GiB de VRAM para el modelo cargado, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: el checkpoint está etiquetado para Blackwell y DGX Spark. Por presupuesto de memoria, cabe en GPUs de 16 GB o más (RTX 4080, RTX 4090, RTX 5080, A4000, L4) y en GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU con 16 GB o más de VRAM. En GPUs de 12 GB no cabría con la torre de visión completa.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato), y a través de ella integraciones como TabbyAPI o text-generation-webui. No es compatible directamente con llama.cpp, Ollama ni TGI, que no soportan EXL3.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-3.5bpw (este) | 29,78B (denso, multimodal) | No disponible | EXL3 3,5 bpw texto / 6,0 bpw visión | Apache 2.0 | Hugging Face, 7 descargas |
| Muse-Glimmer-1.5-30B-EXL3-4.0bpw | 29,78B (denso, multimodal) | No disponible | EXL3 4,0 bpw | Apache 2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B-EXL3-6.0bpw | 29,78B (denso, multimodal) | No disponible | EXL3 6,0 bpw | Apache 2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B (BF16) | 29,78B (denso, multimodal) | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,5 bpw introduce una degradación medible: +0,902% de perplejidad y 93,79% de top-1 frente a BF16. Para tareas sensibles a la precisión (código, matemáticas, razonamiento largo) puede ser preferible el nivel de 4,0 o 5,0 bpw.
- El modelo base no incluye información sobre sesgos conocidos, composición del dataset ni evaluación de seguridad; no se puede descartar sesgo de género, raza o idioma.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos publicados sobre tasas de alucinación en tareas visuales.
- Idiomas soportados: no disponible. No se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto: no disponible. La arquitectura combina capas SWA-2048 con capas globales, pero no se especifica la ventana efectiva máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No obstante, conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impone condiciones adicionales.
- El formato EXL3 requiere ExLlamaV3; no es portable a runtimes como llama.cpp, Ollama o TGI sin reconversión.
- El repositorio tiene solo 7 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El recuento de parámetros no está verificado por la plataforma; los datos de VRAM y disco provienen de la model card del autor.
- La torre de visión está cuantizada a 6,0 bpw con calibración de imágenes; no se han publicado métricas específicas de calidad visual (por ejemplo, exactitud en VQA) frente a la torre BF16.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio Hyperflare (motor y recetas): https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Rung 6.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Rung 5.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Rung 4.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Rung 3.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw/blob/main/SHA256SUMS.txt
- Sitio del autor: https://aktorlab.com
