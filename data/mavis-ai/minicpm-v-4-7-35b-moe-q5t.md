# mavis-ai/MiniCPM-V-4.7-35B-MoE-Q5T

## Resumen

MiniCPM-V-4.7-35B-MoE-Q5T es una versión cuantizada del modelo multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB, publicada por mavis-ai. Se trata de un modelo de visión-lenguaje con arquitectura MoE (Mixture of Experts) que combina un backbone de texto Qwen3.5-MoE (40 capas, 256 expertos enrutados con 8 activos más un experto compartido, contexto de 262.144 tokens) con una torre de visión tipo SigLIP y un merger. El checkpoint original en BF16 se ha convertido a un formato propietario Q5T (expertos enrutados a 5 bits con codificación trellis y capas densas a 8 bits afines con grupo de 64), sin datos de calibración, reduciendo el peso a 24,02 GB (22,4 GiB).

El modelo está diseñado específicamente para ejecutarse en Apple Silicon dentro de R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Mac, a partir de la versión v1.3.4. Incorpora además dos drafters de decodificación especulativa: un drafter MTP derivado de Qwen3.6-35B-A3B con una cabeza de propuesta específica para este modelo, y un drafter de bloques DSpark oficial. Su relevancia radica en ofrecer un modelo multimodal MoE de gran contexto en hardware de consumo Apple, aunque con la limitación importante de que los tensores trellis requieren los kernels de Q.E.L.V.A.R.I. y no funcionan en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto: Qwen3.5-MoE con 40 capas, ratio 3 Gated DeltaNet : 1 atención, hidden size 2048; visión: torre SigLIP + merger) |
| Parámetros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | 3B (según nombre A3B del modelo base; 8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q5T: expertos enrutados K5 (trellis 5 bits, codebook MCG, rotación Hadamard 128 puntos) + capas densas N8 (8-bit affine, group size 64); routers y capas de selección en BF16; torre de visión y merger en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con tensores trellis `.trellis`, `.suh`, `.svh`); librería `trellis`; requiere Q.E.L.V.A.R.I. |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B emplea un backbone de texto denominado `qwen3_5_moe_text` con 40 capas, una proporción de 3 capas Gated DeltaNet por cada capa de atención, tamaño oculto de 2048, 256 expertos enrutados (8 activos más un experto compartido) y un vocabulario de 248.144 tokens. La parte visual consta de una torre de visión tipo SigLIP seguida de un merger. El contexto máximo es de 262.144 tokens.

Esta versión Q5T es una cuantización sin datos (data-free) del checkpoint BF16 oficial: no se aplicó ningún tipo de entrenamiento, fine-tuning ni calibración. Los expertos enrutados se almacenan como tensores con codificación trellis de 5 bits (K5) sobre mosaicos de 16x16 con codebook MCG y rotación Hadamard de 128 puntos, minimizando el error cuadrático medio de los pesos rotados. El resto de capas lineales del modelo de texto se cuantizan a 8 bits afines con grupo de 64 (N8). Los routers, capas de selección, normas, conv1d de atención lineal, torre de visión y merger conservan los bytes originales en BF16. El checkpoint no incluye pesos MTP propios; en su lugar se empaquetan dos drafters para decodificación especulativa: un MTP `Qwen3.6-35B-Draft-Q8` con una `ProposalHead` específica para este modelo (el drafter por defecto) y un drafter de bloques DSpark `MiniCPM-V-4.7-35B-A3B-DSpark-Q8`, con un total de 1,56 GB entre ambos. La caché KV en tiempo de ejecución es de 8 bits.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante torre de visión SigLIP y merger.
- Conversación multiturno con plantilla de chat (`chat_template.jinja`).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa integrada mediante dos drafters empaquetados (MTP con proposal head y DSpark), orientada a reducir latencia en Apple Silicon.
- Ejecución local en Mac dentro de R.E.V.I.S. v1.3.4 o superior, con motor de inferencia Q.E.L.V.A.R.I.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el modelo está orientado a un sistema multiagente, pero no se detallan capacidades concretas).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede gestionar conversaciones con imágenes y texto completamente en local dentro de R.E.V.I.S., aprovechando el contexto de 262.144 tokens para mantener historiales largos sin salir del dispositivo.
- Análisis de documentos extensos con imágenes: gracias al contexto de 262.144 tokens y a la torre de visión, es adecuado para procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Sistemas multiagente locales: R.E.V.I.S. está diseñado como un sistema operativo cognitivo para IA multiagente en Mac, por lo que este modelo puede actuar como agente principal con visión en flujos de trabajo coordinados entre varios agentes.
- Automatización de flujos con capturas de pantalla: la combinación de entrada de imagen y contexto largo permite interpretar pantallas, interfaces o documentos escaneados y generar respuestas o acciones en un entorno de escritorio.
- Prototipado de aplicaciones de visión-lenguaje en Apple Silicon: al estar empaquetado con drafters de decodificación especulativa y caché KV de 8 bits, sirve para experimentar con inferencia multimodal acelerada en chips Apple.
- Evaluación de cuantizaciones trellis: el repositorio incluye manifiestos (`q4t_manifest.json`, `q4t_sources.json`, `q4t-split-lineage.json`) y sumas SHA-256 que permiten auditar la reproducibilidad de la cuantización y comparar la calidad Q5T frente al BF16 original.
- Despliegue de chat multimodal conversacional: la plantilla de chat y la configuración de generación incluidas permiten integrarlo en una interfaz conversacional local con soporte de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección titulada "Benchmarks" cuyo contenido aparece truncado ("Preliminar"), por lo que no hay cifras verificables.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el peso del modelo es de 24,02 GB (22,4 GiB), más 1,56 GB de drafters empaquetados; a esto hay que sumar la caché KV en 8 bits y el overhead del runtime, por lo que se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo está orientado exclusivamente a Apple Silicon (tag `apple-silicon`); no se indican GPU NVIDIA compatibles.
- Compatibilidad con GPU de consumo: diseñado para Mac con chips Apple; no hay datos sobre compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM, porque los expertos enrutados usan tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren los kernels de decodificación trellis de Q.E.L.V.A.R.I.
- Latencia y throughput: no disponibles; se incluyen drafters de decodificación especulativa para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-MoE-Q5T (este) | 35B totales / 3B activos (no verificado) | 262.144 | Texto + imagen | Apache-2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. en Apple Silicon |
| MiniCPM-V-4.7-35B-A3B (base) | 35B totales / 3B activos (no verificado) | 262.144 | Texto + imagen | Apache-2.0 | Checkpoint BF16 oficial de OpenBMB; formatos estándar |
| Qwen3.6-35B-A3B (origen del drafter MTP) | 35B totales / 3B activos (según nombre) | no disponible | Texto | no disponible | Usado aquí solo como drafter MTP cuantizado a Q8 |
| MiniCPM-V-4.7-35B-A3B-DSpark-Q8 | 35B (base) | 262.144 | Texto + imagen | Apache-2.0 | Drafter de bloques empaquetado en este repo |

La comparación con alternativas de terceros de la misma categoría (modelos visión-lenguaje MoE de ~35B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.4+ con Q.E.L.V.A.R.I., lo que limita su uso fuera del ecosistema de mavis-ai.
- Cuantización data-free: no se usó conjunto de calibración, Hessian rounding, importance matrix ni QAT; la pérdida de calidad frente al BF16 no está cuantificada en la información disponible.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo base y no está verificado; no debe inferirse VRAM a partir de él.
- El checkpoint no tiene pesos MTP propios; la decodificación especulativa depende de drafters externos empaquetados (Qwen3.6-35B-Draft-Q8 y DSpark), cuya calidad de propuesta puede afectar al rendimiento real.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser una cuantización sin evaluación publicada, no hay datos de degradación en tareas de razonamiento o visión.
- Licencia Apache-2.0 declarada por el upstream, pero el repositorio upstream no incluye archivo LICENSE separado; mavis-ai no reclama propiedad sobre el modelo.
- Los checksums de `qelvari-pack.json` verifican tamaños, no contenido; la integridad de los pesos debe comprobarse con los SHA-256 de `q4t_manifest.json` y `drafts/SHA256SUMS`.
- El modelo está pensado para Mac; no hay soporte documentado para otros sistemas operativos o aceleradores.
- La sección de benchmarks de la model card está truncada, por lo que no hay evidencia publicada de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/MiniCPM-V-4.7-35B-MoE-Q5T
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2607.05147 (no se proporciona URL directa)
