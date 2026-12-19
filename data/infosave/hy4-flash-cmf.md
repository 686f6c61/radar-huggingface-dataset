# infosave/Hy4-flash-cmf

## Resumen

Hy4-flash-cmf es una versión cuantizada del modelo Hy4-flash de Tencent, publicada por el usuario infosave bajo el formato CMF (Cortiq Model File) para el motor de inferencia en Rust denominado cortiq. El modelo base tiene 220.000 millones de parámetros totales con 12.000 millones activos por token, una arquitectura MoE (mixture of experts) que enruta 16 de 512 expertos sobre un latente de 1536 dimensiones, combina 30 capas de atención de ventana deslizante con 12 capas de atención dispersa, mantiene cuatro flujos residuales y emplea tablas de bigramas y trigramas (Engram) en cuatro capas.

La relevancia de esta publicación radica en que ofrece el modelo en archivos CMF listos para usar con cortiq, un motor de inferencia sin Python ni frameworks de machine learning, con soporte para CUDA, Vulkan, DX12 y Metal. Esto permite ejecutar un modelo de 220.000 millones de parámetros en GPUs de consumo (hasta 16 GB de VRAM) manteniendo los expertos enrutados en memoria del host y solo los más calientes en la tarjeta gráfica, con velocidades de decodificación de entre 24 y 65 tokens por segundo según la cuantización y el presupuesto de VRAM.

El modelo soporta inglés, chino y ruso, y se distribuye bajo la licencia tencent-hy-license. La cuantización reduce el tamaño del repositorio a 396,2 GB, con archivos individuales de entre 122,8 GB (q2tp) y 150,5 GB (q4tp).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención híbrida (30 capas sliding-window + 12 capas sparse), 4 flujos residuales, tablas Engram (bigramas y trigramas) en 4 capas |
| Parámetros totales | 220.000 millones |
| Parámetros activos | 12.000 millones (16 de 512 expertos enrutados sobre latente de 1536) |
| Longitud de contexto | No disponible (la model card menciona que más allá de 2048 tokens el indexador de las capas dispersas se ejecuta en el host en el backend wgpu) |
| Tipos de cuantización | q4tp (expertos gate/up 4-bit, down 4-bit, resto 8-bit, Engram 8-bit), q2tp (expertos gate/up 2-bit, down 4-bit, resto 4-bit, Engram 8-bit), q2tp-sfq (q2tp con SFq en expertos enrutados: escala por canal en el latente y GPTQ con refinamiento de código) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | CMF (Cortiq Model File), convertible desde FP8 (e4m3 con escalas de bloque 128×128) con shards de atención en bf16 |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent emplea una arquitectura MoE con 220.000 millones de parámetros totales y 12.000 millones activos por token. Enruta 16 de 512 expertos sobre un latente de 1536 dimensiones. La atención es híbrida: 30 capas de ventana deslizante y 12 capas de atención dispersa. Mantiene cuatro flujos residuales y utiliza tablas de bigramas y trigramas (Engram) en cuatro capas, lo que constituye una innovación técnica destacable para capturar dependencias locales de forma eficiente.

Los archivos CMF se convierten desde la versión FP8 del modelo (e4m3 con escalas de bloque 128×128, decodificadas exactamente) con los shards de atención en bf16 de tencent/Hy4-flash superpuestos. La variante q2tp-sfq aplica SFq a los expertos enrutados: una escala por canal sobre el latente y GPTQ con refinamiento de código, calibrado sobre 98.304 tokens de texto en inglés, chino y Rust. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, chino y ruso.
- Razonamiento y respuesta directa mediante el modo `--no-think` (etiquetas think para el modo con razonamiento).
- Generación de código, con una variante específica (q2tp-sfq) calibrada para mejorar el rendimiento en código Rust.
- Capacidad multimodal: el vision tower viaja en los archivos, pero cortiq solo lee texto por ahora.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Modo de pensamiento (thinking mode) con etiquetas think, desactivable mediante `--no-think`.

## Casos de uso

- Generación de código en producción: la variante q2tp-sfq está calibrada con GPTQ y refinamiento de código sobre tokens de Rust, lo que la hace adecuada para pipelines de generación de código donde se prioriza la calidad en código frente a la prosa (perplejidad de 4,30 en Rust source frente a 4,64 de q2tp).
- Asistente multilingüe para inglés, chino y ruso: el modelo soporta los tres idiomas y puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está especificada.
- Despliegue en GPUs de consumo: con 16 GB de VRAM, q2tp alcanza 29,7 tok/s y q4tp 19,0 tok/s, lo que permite ejecutar un modelo de 220.000 millones de parámetros en tarjetas como la RTX 4090 o similares, manteniendo los expertos enrutados en memoria del host.
- Servicio de inferencia de alto rendimiento en servidores: en una RTX PRO 6000 (96 GB) con CUDA, q2tp alcanza 65,1 tok/s y q4tp 55,3 tok/s tras un prompt de 1000 tokens, adecuado para cargas de trabajo de generación de texto en producción.
- Aplicaciones con presupuesto de memoria reducido: con 12 GB de VRAM, q2tp alcanza 24,0 tok/s, lo que permite desplegar el modelo en equipos con GPUs de gama media.
- Procesamiento de documentos en chino e inglés: la perplejidad en documentación china es de 36,08 (q2tp) y 39,13 (q4tp), lo que indica un rendimiento razonable para tareas de procesamiento de lenguaje natural en ambos idiomas.
- Integración en entornos sin Python: cortiq es un motor en Rust sin dependencias de Python ni frameworks de ML, lo que facilita el despliegue en entornos de producción con requisitos estrictos de dependencias.

## Benchmarks y rendimiento

| Archivo | WikiText-2 (perplejidad) | Documentación china (perplejidad) | Código Rust (perplejidad) |
|---|---:|---:|---:|
| q4tp | 35,80 | 39,13 | 3,92 |
| q2tp | 32,98 | 36,08 | 4,64 |
| q2tp-sfq | 42,20 | 41,83 | 4,30 |

Perplejidad medida en ventanas de 512 tokens sobre el grafo de prompt de la tarjeta: WikiText-2 test (16 ventanas), documentación china (8 ventanas), código Rust (8 ventanas). Los expertos de 2 bits penalizan más el código que la prosa; SFq recupera rendimiento en código a costa de la prosa.

Rendimiento en RTX PRO 6000 (96 GB) con CUDA, `cortiq run --greedy --no-think`, 256 tokens tras un prompt de 1000 tokens de WikiText-2:

| Límite de VRAM | q2tp decode (tok/s) | Primer token (s) | q4tp decode (tok/s) | Primer token (s) | Pico en uso q2tp / q4tp (GB) |
|---:|---:|---:|---:|---:|---:|
| 96 GB (completa) | 65,1 | 15,5 | 55,3 | 19,7 | 60,5 / 86,5 |
| 48 GB | 53,1 | 18,0 | 38,1 | 21,1 | 45,6 / 45,8 |
| 24 GB | 37,4 | 19,6 | 25,8 | 25,0 | 23,6 / 23,7 |
| 16 GB | 29,7 | 17,9 | 19,0 | 23,5 | 15,8 / 16,0 |
| 12 GB | 24,0 | 18,0 | — | — | 11,8 / — |

El primer token se mide desde un proceso en frío e incluye la construcción del plan y el llenado del tier de RAM (unos 15 s, una vez por proceso); la lectura del prompt de 1000 tokens en sí tarda 4 s en la tarjeta completa. q4tp necesita 16 GB: por debajo de 12 GB sus slots de expertos no caben y el prompt cae al host.

Rendimiento con Vulkan (`CMF_GPU=wgpu`) en la misma tarjeta, mismo prompt y 256 tokens greedy:

| Presupuesto de pesos | q2tp decode (tok/s) | Primer token (s) | q4tp decode (tok/s) | Primer token (s) | Pico en uso q2tp / q4tp (GB) |
|---:|---:|---:|---:|---:|---:|
| Ninguno (tarjeta completa) | 45,1 | 31,8 | 37,4 | 27,1 | 62,3 / 88,5 |
| 24 GB | 36,4 | 59 | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,8 GB (q2tp con límite de 12 GB) y 86,5 GB (q4tp en tarjeta completa de 96 GB), según cuantización y presupuesto de VRAM configurado con `CMF_GPU_VRAM_MB`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) para máximo rendimiento; funciona en GPUs con 48, 24, 16 y 12 GB de VRAM mediante el mecanismo de tier de RAM.
- Cabe en GPU de consumo: sí, con 16 GB (q2tp a 29,7 tok/s, q4tp a 19,0 tok/s) y con 12 GB (q2tp a 24,0 tok/s; q4tp no cabe).
- Opciones de despliegue: cortiq (Rust, sin Python), con backend CUDA (`--features cuda`, requiere CUDA 12.x con libnvrtc y libcublas en tiempo de ejecución) o backend wgpu para Vulkan, DX12 y Metal (`CMF_GPU=wgpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: primer token entre 15,5 y 25,0 s en CUDA (incluye construcción del plan y llenado del tier de RAM), y entre 27,1 y 59 s en Vulkan; decodificación de 24,0 a 65,1 tok/s en CUDA y de 36,4 a 45,1 tok/s en Vulkan.
- Memoria del host: se recomienda al menos 86 GB de RAM para el tier de expertos enrutados y 63 GB para las tablas Engram leídas desde la caché de páginas. Con menos RAM, el motor mantiene un tier más pequeño y lee el resto del archivo, lo que ralentiza cada experto que falla.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base tencent/Hy4-flash es el único referente directo, y las variantes q4tp, q2tp y q2tp-sfq son cuantizaciones del mismo modelo. No se han publicado datos de benchmarks comparativos con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; se trata de un modelo de generación de texto sin datos específicos sobre tasas de alucinación.
- Limitaciones de contexto: la longitud de contexto no está especificada; en el backend wgpu, más allá de 2048 tokens el indexador de las capas dispersas se ejecuta en el host, lo que puede afectar al rendimiento.
- Limitaciones de idioma: solo se soportan inglés, chino y ruso.
- Restricciones de licencia: la licencia tencent-hy-license (other) puede imponer restricciones para uso comercial; es necesario consultar el archivo LICENSE del repositorio.
- El vision tower está incluido en los archivos, pero cortiq solo lee texto por ahora, por lo que las capacidades multimodales no son utilizables con este motor.
- La variante q2tp-sfq tiene peor rendimiento en prosa (perplejidad 42,20 en WikiText-2 frente a 32,98 de q2tp) aunque mejora en código (4,30 frente a 4,64).
- El primer token tiene una latencia alta (15,5-25,0 s en CUDA) debido a la construcción del plan y el llenado del tier de RAM, aunque solo ocurre una vez por proceso.
- Requiere cortiq 0.9.6 o superior; los archivos no son compatibles con versiones anteriores.
- El modelo requiere una cantidad considerable de RAM del host (hasta 86 GB para el tier de expertos y 63 GB para las tablas Engram) para un rendimiento óptimo; con menos RAM, el rendimiento se degrada.
- En el backend wgpu, el prompt se procesa en fragmentos de 16 tokens, lo que limita el rendimiento en la fase de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Hy4-flash-cmf
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio CMF en GitHub: https://github.com/infosave2007/cmf
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Badge de descargas de todos los modelos: https://raw.githubusercontent.com/infosave2007/cmf/badges/model-downloads.json
