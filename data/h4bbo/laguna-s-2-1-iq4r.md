# h4bbo/Laguna-S-2.1-iq4r

## Resumen

Laguna S 2.1 IQ4R-V4 es una cuantización de 4 bits del modelo base poolside/Laguna-S-2.1, un Mixture-of-Experts de 118 000 millones de parámetros totales con aproximadamente 8 000 millones activos. La cuantización ha sido realizada por el usuario h4bbo y empaqueta el modelo en un único contenedor `.rad` de 64,23 GiB destinado al motor de inferencia radiance, orientado a GPU AMD RDNA4 con ROCm. Además, incorpora el drafter DFlash de Poolside para decodificación especulativa.

El modelo base presenta 48 capas, 256 expertos enrutados con top-10 más un experto compartido, 12 capas de atención global y 36 de ventana deslizante, y un vocabulario de 100 352 tokens. La cuantización reduce el checkpoint bf16 original de 235 GB a aproximadamente el 29 % de su tamaño, manteniendo el tronco (atención, router, normas, embeddings, lm_head y experto compartido) en bf16 sin cuantizar.

Su relevancia radica en que permite ejecutar un MoE de 118B en hardware de consumo profesional AMD (dos Radeon AI PRO R9700 de 32 GB) mediante tiering de expertos entre VRAM, memoria del host y disco, algo inviable con el checkpoint completo en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (48 capas, 256 expertos enrutados top-10 + 1 compartido; 12 capas de atención global y 36 de ventana deslizante) |
| Parametros totales | 118B (117,56B en el objetivo de cuantización) |
| Parametros activos | ~8B |
| Longitud de contexto | 1 048 576 tokens entrenados; la configuración de ejemplo limita a 16 384 |
| Tipos de cuantizacion | Expertos enrutados a 4 bits (trellis computado, tcq=16, tcq_code=mad, 4,13 bpw); tronco en bf16; activaciones int8 rotadas (w8a8_fwht128); KV cache i8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Contenedor `.rad` (radiance); 64,23 GiB, 4,69 bpw sobre 117,56B parámetros |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 48 capas con 256 expertos enrutados (top-10) más un experto compartido, con un patrón mixto de atención: 12 capas de atención global y 36 de ventana deslizante. El vocabulario es de 100 352 tokens. La cuantización IQ4R-V4 aplica una rotación Walsh-Hadamard de 128 puntos a los pesos de los expertos enrutados (que representan el 96,6 % de los parámetros), seguida de cuantización GPTQ en orden de activación con códigos trellis de 4 bits (tcq=16, tcq_code=mad, ejecuciones tail-biting de 128 filas) y una escala f32 por fila y por cada 128 columnas. Los valores de los 2^16 estados del trellis se calculan mediante hash MAD en tiempo de servicio, sin tabla de codebook almacenada.

El proceso de calibración utilizó las matrices Gram de entrada de las proyecciones de expertos enrutados, registradas por radiance sobre un corpus de 72 documentos y 171 615 tokens. Los expertos enrutados menos de 4096 veces se ajustan contra la Gram de su capa. El drafter DFlash (6 capas de atención deslizante, ventana 512, block size 16, que captura las capas 1, 10, 19, 29, 38 y 47 del objetivo y comparte embedding y lm_head) se fusiona en bf16 en el mismo contenedor y se sirve con 7 tokens especulativos por bloque.

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento intercalado (etiquetas think preservadas entre turnos).
- Soporte de tool calling / function calling a través de la API compatible con OpenAI del servidor radiance (`/v1/chat/completions`, `/v1/completions`).
- Decodificación especulativa integrada mediante el drafter DFlash (7 tokens por bloque; desactivable con `num-speculative-tokens: 0`).
- Contexto largo: hasta 1 048 576 tokens entrenados, aunque la configuración de ejemplo limita a 16 384.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 118B en estaciones de trabajo AMD RDNA4: el contenedor de 64,23 GiB con tiering de expertos (VRAM + 62 GiB de memoria fijada del host + disco NVMe) permite ejecutar el modelo en dos Radeon AI PRO R9700 de 32 GB, algo imposible con el checkpoint bf16 de 235 GB.
- Asistentes de código con contexto largo: los 1 048 576 tokens de contexto entrenados permiten cargar repositorios completos o conversaciones extensas, aunque en la configuración de ejemplo se limita a 16 384 por restricciones de memoria.
- Servicio de chat con razonamiento intercalado: el servidor radiance preserva las etiquetas think entre turnos, adecuado para aplicaciones que requieren trazas de razonamiento en conversaciones multi-turno.
- Pipelines con tool calling: la API compatible con OpenAI expone function calling, integrable en orquestadores de agentes existentes sin adaptadores propietarios.
- Aceleración de decodificación en producción: la decodificación especulativa con DFlash (7 tokens por bloque) reduce la latencia de generación en escenarios de alta concurrencia con `max-num-seqs: 2`.
- Evaluación de cuantizaciones trellis en investigación: el contenedor sirve como caso de estudio de cuantización GPTQ con rotación Hadamard y trellis computado (4,13 bpw en expertos) frente a bf16, con receta reproducible incluida.
- Despliegue en entornos con restricciones de VRAM mediante KV cache int8: `kv-cache-dtype: i8` con escala por token y cabeza reduce el consumo de memoria de la caché de atención en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "Quality: Coming soon".

## Requisitos de hardware

- VRAM: el contenedor de 64,23 GiB no cabe entero en dos tarjetas de 32 GB; con `placement: expert_tiered` el motor mantiene los expertos más calientes en VRAM y reparte el resto entre un pool fijado en memoria del host (unos 62 GiB) y disco.
- GPU probadas: 2× Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm y kernels `libr4d`.
- No cabe en GPU de consumo estándar (RTX 4090, etc.) según la información disponible; requiere hardware AMD RDNA4 con ROCm.
- Almacenamiento: se recomienda NVMe rápido, ya que el tier de disco participa en la inferencia.
- RAM del host: al menos ~62 GiB de memoria fijada (pinned) para el pool de expertos.
- Software: build de radiance con el plugin de arquitectura `laguna@0.1.0` (w8a8_fwht128) y kernels RDNA4; el plugin está en el árbol laguna-plugin y no en el árbol principal de radiance.
- Configuración de ejemplo: `tp: 2`, `max-model-len: 16384`, `max-num-seqs: 2`, `max-num-batched-tokens: 2048`, `kv-cache-dtype: i8`, `num-speculative-tokens: 7`.
- Latencia y throughput: no disponibles; la model card señala que los pasos de prefill están limitados por el enlace PCIe al transmitir expertos del pool.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h4bbo/Laguna-S-2.1-iq4r (este) | 118B totales / ~8B activos | 1 048 576 entrenados (16 384 en config de ejemplo) | `.rad`, expertos 4-bit trellis + tronco bf16 | OpenMDW-1.1 | Hugging Face, motor radiance (AMD RDNA4) |
| poolside/Laguna-S-2.1 (base) | 118B totales / ~8B activos | 1 048 576 | bf16, 235 GB | OpenMDW-1.1 | Hugging Face |
| poolside/Laguna-S-2.1-DFlash (drafter) | no disponible | no disponible | bf16 | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización solo es compatible con el motor radiance y requiere el plugin `laguna@0.1.0` y kernels RDNA4 (`libr4d`); no es un GGUF ni funciona en llama.cpp, Ollama, vLLM o TGI según la información disponible.
- El plugin de arquitectura no está en el árbol principal de radiance, lo que añade fricción de despliegue.
- El contenedor no cabe entero en dos GPU de 32 GB; el tiering por disco implica que la latencia depende de la velocidad del NVMe y del ancho de banda PCIe.
- Calidad de la cuantización sin evaluar: la model card indica "Quality: Coming soon", por lo que no hay datos de degradación frente al bf16.
- El vocabulario del contenedor proviene de una reescritura local del `tokenizer.json` del checkpoint (el patrón pre-tokenizer difiere solo en el lookahead de salto de línea), lo que puede introducir diferencias sutiles de tokenización.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: OpenMDW-1.1; deben revisarse los términos en LICENSE.md del repositorio base antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like, con fecha de creación en diciembre de 2026; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/h4bbo/Laguna-S-2.1-iq4r
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Drafter DFlash: https://huggingface.co/poolside/Laguna-S-2.1-DFlash
- Licencia: https://huggingface.co/poolside/Laguna-S-2.1/blob/main/LICENSE.md
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
