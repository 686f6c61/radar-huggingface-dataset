# litert-community/FLUX.2-klein-4B-LiteRT

## Resumen

FLUX.2-klein-4B-LiteRT es la conversion a LiteRT (el runtime on-device de Google, antes conocido como TensorFlow Lite) del modelo de generacion y edicion de imagenes FLUX.2 [klein] 4B de Black Forest Labs, publicado bajo licencia Apache-2.0. El paquete lo mantiene la comunidad `litert-community` y exporta el pipeline completo (codificador de texto Qwen3-4B, DiT de flujo rectificado de 4B y VAE) como grafos LiteRT `CompiledModel` cuantizados a INTEGER-int8, es decir, aritmetica int x int, que es la ruta que el delegado de GPU ejecuta realmente.

El modelo resuelve un problema concreto: llevar un modelo de difusion de 4B de parametros a un telefono sin VRAM dedicada. Los grafos se ejecutan en la GPU Mali-G715 de un Pixel 8a, donde no existe VRAM y el presupuesto de memoria es de gigabytes compartidos. Para encajar en los limites de carga de LiteRT (2 GB por flatbuffer) y en el presupuesto de GPU movil, el DiT y el codificador se trocean en grafos de como maximo ~912 MB que residen en memoria de uno en uno, con un total de 6,2 GB de grafos.

El modelo es relevante porque combina tres cosas poco habituales en un despliegue on-device: generacion de texto a imagen y edicion de imagen nativa (la edicion es el caso principal, no un extra), destilacion step-wise que permite inferir en 4 pasos sin classifier-free guidance (una sola pasada del DiT por paso en lugar de dos) y una fidelidad numerica muy alta frente al pipeline fp32 de `diffusers` (PSNR 36,8 dB en generacion y 44,3 dB en edicion a 256x256).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (rectified flow) con codificador de texto Qwen3-4B y VAE; exportado a grafos LiteRT int8 |
| Parametros totales | ~4B en el DiT y ~4B en el codificador de texto del pipeline base (el listado no desglosa el total exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la secuencia de tokens de imagen es 256 tokens a 256x256 y 512 en edicion; no se especifica contexto en tokens de texto) |
| Tipos de cuantizacion | INTEGER int8 (int x int). Se indica que la cuantizacion weight-only-FLOAT cuelga la compilacion del delegado de GPU |
| Idiomas soportados | no disponible (prompts de texto libre via tokenizador Qwen2) |
| Licencia | apache-2.0 |
| Formato de pesos | Grafos LiteRT (`CompiledModel`, `.tflite`) + tensores crudos float32 little-endian row-major; VOCAB y embeddings del tokenizador en fp16 binario (`qwen_embed_fp16.bin`, 778 MB) |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas: un codificador de texto Qwen3-4B, un DiT de flujo rectificado (rectified flow) y un VAE. Una particularidad relevante en la exportacion es que el DiT no condiciona sobre un embedding pooled, sino sobre los estados ocultos del Qwen3-4B tomados de las capas 9, 18 y 27, intercalados hasta 7680 canales; por eso el codificador de texto se incluye completo, troceado en tres grafos (`ke_enc0`, `ke_enc1`, `ke_enc2`) de 912 MB cada uno que cubren las capas 1-9, 10-18 y 19-27. El DiT se divide en `kc_prep` (166 MB), dos bloques double-stream (`kc_double0` 739 MB, `kc_double1` 492 MB), cuatro grafos `kc_single0..3` de 615 MB (5 bloques single-stream cada uno, 20 en total) y `kc_final` (19 MB). El VAE decoder son 50 MB y el encoder de VAE, necesario solo para edicion, 35 MB. El mayor grafo ocupa ~912 MB y el conjunto suma 6,2 GB.

El modelo tambien es step-wise distilled, lo que simplifica el bucle de muestreo: 4 pasos, sin classifier-free guidance (una pasada del DiT por paso en vez de dos), sin sign flip, solo una actualizacion Euler de flow matching (`latents += dsigma[step] * noise_pred`). En la exportacion se reescritura un detalle del VAE: `DiagonalGaussianDistribution.mode()` troceaba los momentos de 64 canales en dos, operacion que se traduce en un `SPLIT` no permitido; como la moda es la media, se cortan directamente los primeros 32 canales y el resultado es bit-exacto. La tokenizacion, `embed_tokens`, la mascara causal y de padding, las tablas rotatorias, el scheduler y dos permutaciones finales se ejecutan en el host. No se proporcionan datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto a imagen end-to-end en dispositivo, con prompts arbitrarios escritos por el usuario (el tokenizador Qwen2 incluido y la tabla de embeddings en memoria mapeada permiten editar el prompt en la app).
- Edicion de imagen nativa: el pipeline codifica la imagen de referencia con el VAE y anade sus tokens latentes a los tokens de ruido en cada paso; la entrada `image` es el primer argumento del pipeline y el texto a imagen es el caso `image=None`.
- Inferencia en 4 pasos con una sola pasada del DiT por paso, gracias a la destilacion step-wise y a la ausencia de classifier-free guidance.
- Salidas de 256x256 en generacion y en edicion en la configuracion documentada, una referencia de imagen en edicion.
- Ejecucion en GPU movil (Google Pixel 8a, Mali-G715), con grafos encadenados por etapas y tensores de entrada/salida en float32.
- Sustituibilidad del prompt: solo dos tensores escalonados dependen de las palabras (`inputs_embeds` y `enc_mask`), de modo que una app puede mostrar campos de prompt editables.
- Capacidades multilingues: no disponible (no se documenta el soporte de idiomas de los prompts del modelo base).

## Casos de uso

- Edicion de fotos con IA en una app de galeria movil: el modelo reescribe una imagen a partir de una instruccion del tipo "turn the apple into a green apple" (PSNR 44,3 dB frente al pipeline fp32), ejecutandose en la GPU del propio telefono sin enviar la foto a un servidor y sin coste de API.
- Generacion de miniaturas e ilustraciones en apps de notas o mensajeria: los 4 pasos y 256x256 estan pensados para un flujo de una sola pulsacion, y el tokenizador incluido permite escribir la descripcion en el propio movil.
- Prototipado de funciones de imagen dentro de una app de videojuegos o de compra online: el modelo sirve para variar productos o escenarios con 4 pasos y sin infraestructura de servidor, util cuando la latencia de red es peor que la inferencia local.
- Pruebas de concepto de IA generativa on-device para fabricantes de sobremesas: la distribucion Apache-2.0 permite integrar los grafos en una app Android via `com.google.ai.edge.litert:litert` sin restricciones de licencia comerciales.
- Generacion de imagenes en entornos sin conectividad o con privacidad estricta (por ejemplo, recintos con prohibicion de subir datos): el pipeline corre integramente en el dispositivo y solo necesita los 6,2 GB de grafos y la tabla de embeddings de 778 MB en el paquete de la app.
- Benchmarking y validacion de cadenas de conversion `litert_torch`: el modelo sirve como referencia de fidelidad numerica para comparar la conversion PyTorch a LiteRT contra el original, dado el dato de tornares de 4e-7 en la prueba con Galaxy S26.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el modelo es generativo de imagen y no de lenguaje. Los datos de fidelidad y ejecucion documentados en la model card son:

| Metrica | Valor | Contexto |
|---|---|---|
| PSNR generacion vs `diffusers` fp32 | 36,8 dB | 4 pasos, 256x256, Pixel 8a Mali-G715 |
| Correlacion generacion | 0,9987 | Prompts "a red apple on a wooden table, studio lighting" |
| PSNR edicion vs `diffusers` fp32 | 44,3 dB | Prompts "turn the apple into a green apple" |
| SSIM edicion | 0,9998 | 4 pasos, 256x256 |
| Diferencia de conversion `litert_torch` | 4e-7 | PyTorch sin modificar convertido con `litert_torch.convert`, medido en Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05) |

En cuanto a rendimiento movil, la model card indica que, en edicion, el pico de RSS y el tiempo por paso de GPU y end-to-end son mayores en Pixel 8a, y que la compilacion domina el coste; no se publican cifras absolutas de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: el modelo esta disenado para GPU movil sin VRAM dedicada; el conjunto de grafos pesa 6,2 GB y el mayor grafo ~912 MB, cargados por etapas, mas la tabla de embeddings del tokenizador de 778 MB.
- GPU recomendadas: Google Pixel 8a con Mali-G715 es el dispositivo de referencia de la model card. En el modelo base, FLUX.2 [klein] 4B "corre en GPUs de consumo con tan solo 13 GB de VRAM" segun su model card.
- Cabida en GPU de consumo: no disponible para el formato LiteRT; para el modelo base en fp32/bf16 se cita un minimo de 13 GB, lo que deja fuera la mayoria de GPU de consumo con menos de 16 GB.
- Opciones de despliegue: LiteRT (`CompiledModel`) en Android via `com.google.ai.edge.litert:litert`; la conversion desde PyTorch se hace con `litert_torch.convert` (antes `ai-edge-torch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no se publican cifras absolutas; se indica que la edicion tiene mayor pico de RSS y es mas lenta por paso de GPU y end-to-end que la generacion, y que la compilacion domina el tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-LiteRT (este) | DiT de flujo rectificado + Qwen3-4B, int8 LiteRT | ~4B DiT y ~4B texto | 256x256; 4 pasos; una imagen de referencia en edicion | apache-2.0 | Hugging Face, 7141 descargas, 11 likes |
| black-forest-labs/FLUX.2-klein-4B | DiT de flujo rectificado + Qwen3-4B (modelo base) | ~4B | No disponible en la informacion proporcionada; se cita minimo de 13 GB de VRAM en GPU de consumo | apache-2.0 | Hugging Face (referenciado como base) |
| Modelos de difusion on-device de formato LiteRT/TFLite con otro backbone | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolucion limitada a 256x256 y a una sola imagen de referencia en el caso de edicion, segun las advertencias de la model card.
- La model card indica que el prompt queda "baked into the staged h..." (texto truncado en la informacion disponible), con dos tensores que dependen de las palabras; la app debe sustituir `inputs_embeds` y `enc_mask` para tipar prompts propios.
- La cuantizacion weight-only-FLOAT cuelga la compilacion del delegado de GPU; solo la ruta INTEGER int8 (int x int) es funcional.
- Los pesos del DiT y del codificador no cambian entre generacion y edicion, pero los grafos `kce_*` se reexportan a una forma mas larga (secuencia conjunta 768 -> 1024 tokens); la memoria y el tiempo de ejecucion crecen en edicion.
- El codificador de texto no tiene sustituto pequeno: depende de los estados ocultos de las capas 9, 18 y 27 intercalados, por lo que no se puede reducir a un embedding pooled.
- El paquete es un artefacto de inferencia on-device: no hay datos documentados sobre sesgos, riesgo de alucinacion visual o calidad en idiomas distintos del ingles en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la informacion no detalla las condiciones de atribucion ni de redistribucion de los grafos derivados.
- El tamano del repo (16,0 GB) y los 6,2 GB de grafos mas 778 MB de tabla de embeddings implican un coste de empaquetado y almacenamiento relevante para apps moviles.
- No se publican cifras de latencia ni de consumo energetico; la model card solo indica que la compilacion domina el coste en Pixel 8a.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/FLUX.2-klein-4B-LiteRT
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Prueba comparativa de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
