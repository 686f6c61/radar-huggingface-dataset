# foobarbif/Muse-Glimmer-1.5-30B-B70-GGUF

## Resumen

Muse-Glimmer-1.5-30B-B70-GGUF es una suite de cuantizaciones GGUF de precisión mixta, junto con borradores de decodificación especulativa DFlash-2, publicada por el usuario foobarbif sobre el modelo base meta-models/Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. El repositorio no contiene un modelo nuevo, sino una receta de cuantización optimizada y un conjunto de borradores (drafters) afinados para ejecutar el modelo de 30B en una única GPU Intel Arc Pro B70 de 32 GB, así como en tarjetas de 24 GB (B60, RTX 3090, RTX 4090) y de 16 GB.

La propuesta técnica se apoya en tres pilares: cuantización de precisión mixta guiada por matriz de importancia (imatrix) con recetas específicas por capa, un borrador DFlash-2 reducido que acelera la decodificación especulativa manteniendo salidas idénticas bit a bit en las pruebas realizadas, y una arquitectura de atención con ventana deslizante 3:1 (SWA-2048) que reduce la caché KV a 13 KB por token en f16, permitiendo alcanzar un contexto de 1 millón de tokens en una sola tarjeta de 32 GB.

El interés actual del repositorio radica en que documenta de forma exhaustiva el rendimiento en hardware Intel Arc con Vulkan bajo llama.cpp, incluyendo hallazgos prácticos como el umbral de rendimiento de `--spec-draft-n-max` o la necesidad de `--no-mmproj-offload` para el codificador visual ViT-G/14. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención de ventana deslizante 3:1 (SWA-2048) y 13 capas globales con 2 cabezas KV; codificador visual ViT-G/14 de 1.8B |
| Parametros totales | 30B (según el nombre del modelo base; el recuento no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con caché KV en q8_0; 512K en f16 |
| Tipos de cuantizacion | GGUF con precisión mixta: Q8_0, Q6_K, Q5_K, Q4_K, Q2_K, IQ3_S (según la variante); borradores DFlash-2 en Q8_0/Q4_K/Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); borradores DFlash-2 en GGUF |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer multimodal con codificador visual ViT-G/14 de 1.8B parámetros y un LLM de 30B. La innovación arquitectónica destacada es el uso de atención de ventana deslizante en proporción 3:1 (SWA-2048), con solo 13 capas globales y 2 cabezas KV, lo que reduce drásticamente el tamaño de la caché KV: 13 KB por token en f16 y 6,5 KB por token en q8_0. Esto permite mantener contextos de hasta 1M tokens en una GPU de 32 GB.

El repositorio no documenta los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Sí describe el proceso de cuantización: recetas de precisión mixta guiadas por imatrix con asignación diferenciada por tipo de tensor (embeddings, salida, atención y FFN), y un borrador DFlash-2 para decodificación especulativa que convierte selectivamente tensores BF16 a Q8_0 y comprime el FFN de 2.0B a Q2_K en la variante más agresiva. Las variantes publicadas incluyen B70-16GB-Fit (13,90 GB), B70-Auto17G (18,25 GB), B70-Pro (18,22 GB) y B70-Max (21,84 GB).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador ViT-G/14, con precisión OCR verificada en las pruebas del autor.
- Razonamiento y resolución de problemas de código y STEM: 19/20 en el conjunto de pruebas Hard-Code y Hard-STEM del autor con la variante B70-Max.
- Soporte de tool calling y function calling: 12/12 de precisión en las pruebas ATEM, incluyendo capacidad de abstención.
- Decodificación especulativa mediante borradores DFlash-2 con salidas idénticas bit a bit (SHA-256) en 8 de 8 prompts de prueba.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información).
- Modo de razonamiento configurable (`reasoning_effort` con valores como medium o xhigh).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling con 12/12 de precisión y puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código, con la variante B70-Max alcanzando 11/12 en pruebas de código.
- Análisis de documentos extensos con imágenes: el pipeline image-text-to-text permite procesar informes, facturas o capturas con OCR preciso, manteniendo contexto de cientos de miles de tokens.
- Asistentes agénticos multi-paso: la combinación de tool calling fiable y razonamiento configurable permite construir agentes que encadenan llamadas a herramientas con verificación intermedia.
- Despliegue en hardware de consumo: las variantes B70-16GB-Fit y el borrador Q2K-Sharp permiten ejecutar el modelo de 30B completo con decodificación especulativa en GPUs de 16 GB.
- Servicio HTTP multiusuario: el servidor llama.cpp alcanza 76,6 tok/s con `-np 4` y 102,8 tok/s con `-np 8` en una sola tarjeta, adecuado para servir a varios usuarios concurrentes.
- Procesamiento por lotes de alto rendimiento: `llama-batched-bench` escala a 261,5 tok/s de decodificación (715,1 tok/s combinados) con B=32, útil para tareas de generación masiva.

## Benchmarks y rendimiento

Calidad de cuantización medida con `llama-perplexity --kl-divergence` sobre WikiText-2 (32 chunks, 16.384 tokens) frente a la referencia Q8_0:

| Modelo | Tamano | PPL WikiText-2 | KLD medio vs Q8_0 | Mismo Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 Gold Ref | 29,61 GB | 6,0819 | 0,0000 | 100,00% |
| Meta QAD INT4-Q4_K | 15,69 GB | 6,2415 | 0,0569 | 90,73% |
| ggml-org Q4_K_M | 19,25 GB | 6,1793 | 0,0222 | 93,82% |
| Unsloth UD-Q5_K_XL | 21,78 GB | 6,1060 | 0,0039 | 97,43% |
| Unsloth UD-Q6_K_XL | 26,25 GB | 6,0952 | 0,0012 | 98,72% |
| B70-16GB-Fit | 13,90 GB | 6,2340 | 0,0589 | 91,09% |
| B70-Auto17G | 18,25 GB | 6,1318 | 0,0130 | 95,53% |
| B70-Pro | 18,22 GB | 6,1164 | 0,0178 | 94,47% |
| B70-Max | 21,84 GB | 6,1180 | 0,0051 | 97,11% |

Rendimiento en pruebas de inteligencia y velocidad (1× Intel Arc Pro B70 de 32 GB, Vulkan nativo en Windows):

| Metrica | Resultado |
|---|---|
| Hard-Code y Hard-STEM (B70-Max, reasoning_effort=medium) | 19/20 (95%): Código 11/12, STEM 8/8, en 9,7 min a 59,8 tok/s |
| Meta por defecto (xhigh) | 17/20 en 34,1 min |
| Qwen4-35B-A3B (Q8_0, 55,9 GB) | 13/20 |
| Decodificación con DFlash-2 QAT-Slim (1,68 GB) | 58,5 tok/s medio; 72,7 tok/s en código; 53,6 en agéntico; 44,4 en prosa |
| Decodificación con DFlash-2 B70-Q2K-Sharp (1,28 GB) | 57,7 tok/s medio; 70,4 en código; 66,6 en matemáticas |
| Tool calling ATEM | 12/12 (100%), 1,6–3,9 s por llamada |
| Escalado por lotes (B=32) | 261,5 tok/s decodificación; 715,1 tok/s combinados |
| Servicio HTTP (`-np 4`) | 76,6 tok/s |
| Servicio HTTP (`-np 8`) | 102,8 tok/s |
| Visión con `--no-mmproj-offload` | 19,8 s total, 82,7 tok/s de decodificación, 22,20 GiB de VRAM |

## Requisitos de hardware

- VRAM estimada: 13,90 GB (B70-16GB-Fit), 18,22–18,25 GB (B70-Pro y B70-Auto17G), 21,84 GB (B70-Max). Con el codificador visual en CPU (`--no-mmproj-offload`) el uso total es de 22,20 GiB.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (objetivo principal), Intel Arc Pro B60 de 24 GB, RTX 3090 y RTX 4090 de 24 GB, y GPUs de consumo de 16 GB con la variante B70-16GB-Fit más el borrador Q2K-Sharp.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con las variantes reducidas.
- Opciones de despliegue: llama.cpp (b13494 o superior) con backend Vulkan; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: 58,5–72,7 tok/s con decodificación especulativa en B70; 82,7 tok/s en modo visión con el codificador en CPU.
- Ajuste crítico en Vulkan: fijar `--spec-draft-n-max 6`; superar el valor 8 activa el umbral MMVQ a MMQ y reduce la velocidad a la mitad (de 70,5 a 36,7 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (B70-Max) | 30B | Hasta 1M tokens | 19/20 en Hard-Code/STEM; KLD 0,0051 vs Q8_0 | Apache 2.0 | GGUF en este repo |
| Qwen4-35B-A3B (Q8_0) | 35B (MoE) | no disponible | 13/20 en el mismo conjunto de pruebas | no disponible | Referencia citada por el autor |
| Meta QAD INT4-Q4_K | 30B | no disponible | PPL 6,2415; KLD 0,0569 | Apache 2.0 | GGUF oficial de Meta |
| Unsloth UD-Q5_K_XL | 30B | no disponible | PPL 6,1060; KLD 0,0039 | Apache 2.0 | GGUF de Unsloth |

La comparativa se limita a las variantes de cuantización del mismo modelo base y a la referencia Qwen4-35B-A3B citada en la model card; no se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el modelo base es de propósito general y el repositorio no reporta tasas de alucinación.
- Limitaciones de contexto e idioma: los idiomas soportados no están declarados; el contexto de 1M tokens requiere caché KV en q8_0 y una GPU de 32 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también la licencia del modelo original de Meta.
- Caveats de producción: en Intel Arc Vulkan es obligatorio fijar `--spec-draft-n-max 6` para evitar la caída de rendimiento; el codificador visual ViT-G/14 falla al descargarse a Vulkan en llama.cpp b13494 y requiere `--no-mmproj-offload`; el recuento de parámetros no está verificado; el repositorio tiene 0 descargas y 1 like, por lo que no cuenta con validación comunitaria amplia.
- Las cifras de benchmarks proceden del propio autor del repositorio y no han sido replicadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/Muse-Glimmer-1.5-30B-B70-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
