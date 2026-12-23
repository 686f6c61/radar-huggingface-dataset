# litert-community/FLUX.2-klein-4B-LiteRT

## Resumen

FLUX.2-klein-4B-LiteRT es la conversión a LiteRT (el runtime on-device de Google, anteriormente TensorFlow Lite) del modelo de generación y edición de imágenes FLUX.2 [klein] 4B de Black Forest Labs, publicado bajo licencia Apache-2.0. El paquete incluye todo el pipeline (codificador de texto Qwen3-4B, DiT de flujo rectificado y VAE) exportado como grafos LiteRT con cuantización INTEGER-int8, pensados para ejecutarse íntegramente en la GPU de un teléfono móvil.

El interés principal está en que el modelo original, según su model card, requiere al menos 13 GB de VRAM en GPU de consumo, mientras que esta conversión lo ejecuta en una GPU Mali-G715 de un Pixel 8a sin memoria dedicada. Para lograrlo, los bloques de 4B parámetros se dividen en fragmentos que residen en memoria de uno en uno, con un pico de unos 912 MB por grafo en lugar de los 6,2 GB totales. Además, el modelo es nativamente de edición de imágenes: la generación texto-a-imagen es el caso `image=None`.

La conversión mantiene fidelidad numérica alta frente al pipeline fp32 de `diffusers` (PSNR 36,8 dB en generación y 44,3 dB en edición a 256×256), a costa de latencias de varios minutos por imagen en hardware móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo rectificado con codificador de texto Qwen3-4B y VAE; destilado por pasos (step-wise distilled) |
| Parametros totales | 4B en el DiT y 4B en el codificador de texto (tamaño total del repo: 16,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el codificador procesa 512 tokens de texto a 256 px) |
| Tipos de cuantizacion | INTEGER-int8 (int×int); la cuantización weight-only-FLOAT cuelga la compilación de la GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos LiteRT `CompiledModel` (flatbuffer); tensores en float32 little-endian row-major; tabla de embeddings fp16 (`qwen_embed_fp16.bin`, 778 MB) |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas: un codificador de texto Qwen3-4B, un DiT de flujo rectificado (rectified flow) y un VAE. El codificador de texto no se usa mediante un embedding pooled, sino que el modelo condiciona sobre los estados ocultos de las capas 9, 18 y 27 de Qwen3-4B, intercalados hasta 7680 canales; por eso no existe un reemplazo más pequeño directo y el codificador se incluye completo. El DiT se organiza en bloques double-stream (`kc_double0`, `kc_double1`, con 3 y 2 bloques) y bloques single-stream (`kc_single0..3`, 5 bloques cada uno, 20 en total), más un bloque final con normalización adaLN-continua y proyección.

Al estar destilado por pasos, el bucle de muestreo es inusualmente simple: 4 pasos, sin classifier-free guidance (una pasada del DiT por paso en lugar de dos), sin inversión de signo, solo una actualización Euler de flow matching (`latents += dsigma[step] * noise_pred`). La edición de imágenes codifica con el VAE la referencia y concatena sus tokens latentes a los tokens de ruido en cada paso, separando referencia y ruido en el eje rotacional `T` (ruido `T = 0`, referencia i-ésima `T = 10 + 10·i`); los pesos no cambian, solo se reexportan los grafos a la forma más larga (secuencia de imagen 256 → 512 tokens, secuencia conjunta 768 → 1024). La tokenización, `embed_tokens`, las máscaras causal y de padding, las tablas rotacionales, el scheduler y las permutaciones finales se ejecutan en el host. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a imagen (caso `image=None`).
- Edición de imágenes guiada por texto: cambio de atributos, por ejemplo convertir una manzana roja en verde, con la referencia inyectada como tokens latentes adicionales.
- Condicionamiento por prompt editable en tiempo de ejecución: el prompt no está fijado en los grafos; solo `inputs_embeds` y `enc_mask` dependen de las palabras.
- Tokenizador `Qwen2Tokenizer` portado fielmente, verificado byte a byte contra Python con un fichero de fixtures.
- Muestreo en 4 pasos sin classifier-free guidance, lo que reduce el coste por imagen.
- Ejecución on-device en GPU móvil (probado en Mali-G715 de Pixel 8a) con grafos fragmentados en memoria.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Tool calling, agentes, razonamiento multi-paso, visión de entrada o audio: no disponibles; es un modelo de difusión de imagen.

## Casos de uso

- Generación de imágenes en aplicaciones móviles sin conexión: el pipeline completo cabe en un pico de ~912 MB por grafo y se ejecuta en la GPU del teléfono, por lo que una app puede generar imágenes sin enviar datos a la nube y sin GPU dedicada.
- Edición de fotos en el dispositivo: la arquitectura de edición añade solo un ~7 % de coste end-to-end respecto a la generación (compilación de shaders 1,0–1,2×, tiempo de GPU por paso 1,6×, RSS pico +2 %), adecuada para funciones de retoque con instrucciones en lenguaje natural.
- Prototipado de pipelines de difusión en Android: los grafos `kc_*` y `kce_*` permiten a desarrolladores integrar el modelo mediante LiteRT (`com.google.ai.edge.litert:litert`) y `litert-torch` sin reentrenar ni reconvertir el modelo.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en local, es apto para escenarios donde no se puede subir contenido del usuario a servidores externos.
- Evaluación de cuantización on-device: sirve como referencia para medir la fidelidad de INTEGER-int8 frente a fp32 en hardware móvil (PSNR 36,8 dB en generación, PSNR 44,3 dB y SSIM 0,9998 en edición a 256×256).
- Integración en flujos de trabajo de conversión de modelos: el repo documenta el proceso de exportación con `litert_torch.convert` y las restricciones del delegado GPU (límite de 2 GB por flatbuffer, prohibición de `SPLIT`), útil como guía para convertir otros modelos de difusión.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Generacion 256x256, 4 pasos, Pixel 8a Mali-G715 | 306 s end-to-end |
| Fidelidad generacion vs fp32 diffusers | PSNR 36,8 dB / corr 0,9987 |
| Edicion 256x256, 4 pasos, Pixel 8a | 328–369 s |
| Fidelidad edicion vs fp32 diffusers | PSNR 44,3 dB / SSIM 0,9998 |
| Fidelidad de conversion litert_torch (Galaxy S26, LiteRT 2.2.0) | error 4e-7 frente al original |
| Coste de edicion vs generacion (Pixel 8a) | RSS pico +2 %, GPU por paso 1,6x, compilacion de shaders 1,0–1,2x, end-to-end +7 % |
| Tokenizacion y embedding de prompt | ~1 s |

No se han publicado en la información disponible resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, GSM8K, etc.) ni comparativas con otros modelos de difusión.

## Requisitos de hardware

- VRAM estimada: no aplica en el dispositivo objetivo (GPU Mali-G715 sin VRAM dedicada); el pico de memoria es un grafo de ~912 MB residente cada vez, frente a los 6,2 GB del pipeline completo.
- Límite de carga: LiteRT impone un límite de 2 GB por flatbuffer, motivo por el que el DiT y el codificador de 4B se dividen en fragmentos.
- GPU recomendadas: probado en Mali-G715 (Pixel 8a); el modelo base original requiere al menos 13 GB de VRAM en GPU de consumo según su model card.
- GPU de consumo: el modelo base cabe en GPUs de consumo con 13 GB o más; la versión LiteRT está orientada a GPU móviles.
- Opciones de despliegue: runtime LiteRT (`com.google.ai.edge.litert:litert`) en Android; conversión desde PyTorch con `litert-torch` (`litert_torch.convert`); el pipeline fp32 de referencia se ejecuta con `diffusers`.
- Latencia y throughput: 306 s por imagen de 256×256 en generación y 328–369 s en edición sobre Pixel 8a; ~1 s para tokenizar y embeber el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-LiteRT | DiT 4B + encoder 4B | 256 px (grafos exportados) | PSNR 36,8 dB vs fp32; 306 s en Pixel 8a | Apache-2.0 | Hugging Face, runtime LiteRT |
| FLUX.2 [klein] 4B (base) | DiT 4B + encoder 4B | no disponible | referencia fp32 del pipeline | Apache-2.0 | Hugging Face |
| Otros modelos de difusion on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos on-device en la información proporcionada; la única comparación documentada es frente al pipeline fp32 de `diffusers` del propio modelo base.

## Limitaciones y advertencias

- Resolución limitada: los grafos están exportados para 256×256; otras resoluciones requerirían reexportar con formas distintas.
- Latencia alta en móvil: varios minutos por imagen (306–369 s en Pixel 8a), no apta para generación interactiva en tiempo real.
- Cuantización INTEGER-int8 obligatoria: la cuantización weight-only-FLOAT cuelga la compilación de la GPU; la fidelidad frente a fp32 es alta pero no exacta (PSNR 36,8 dB en generación).
- Dependencia del codificador Qwen3-4B completo: al condicionar sobre estados ocultos de las capas 9/18/27, no hay un reemplazo más pequeño directo.
- Parte del pipeline corre en el host (tokenización, embeddings, máscaras, tablas rotacionales, scheduler y permutaciones), lo que exige implementar esa lógica en la aplicación.
- El VAE encoder requirió una reescritura porque `DiagonalGaussianDistribution.mode()` genera la operación `SPLIT`, prohibida en el delegado GPU.
- Sesgos conocidos y riesgo de alucinación visual: no documentados en la información disponible; al ser un modelo de difusión, la fidelidad al prompt no está garantizada más allá de las pruebas cualitativas mostradas.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe del prompt.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Black Forest Labs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/FLUX.2-klein-4B-LiteRT
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Benchmark de fidelidad de LiteRT en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
