# halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin es una compilación cuantizada a 4 bits del modelo Swift 1.5 de UkisAI, un post-entrenamiento orientado a eficiencia de razonamiento sobre Qwen3.8-Flash-Next. El modelo original es una mezcla de expertos (MoE) de 125B parámetros totales con 6B activos por token, capacidades de visión y una ventana de contexto de 262.144 tokens. Esta versión, publicada por el usuario halt95, sustituye los 300 tensores densos que Swift 1.5 modificó respecto al checkpoint Flash-Next y recalibra las escalas FP8 de la caché KV.

El objetivo declarado es ejecutar el modelo a su contexto completo de 262K sobre cuatro GPU de 24 GB (RTX 3090), algo que el checkpoint en BF16 no permite. Para ello se cuantizan los expertos enrutados a INT4, se mantiene la tabla de embeddings n-gram (PLE) de 51B parámetros en FP8 alojada en RAM del host y se conservan en BF16 la atención, la torre de visión y las proyecciones DeltaNet en INT8. El resultado ocupa 115 GiB y se sirve mediante Merlin, un fork de vLLM 0.33.0 optimizado para arquitecturas Ampere y Ada.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar un MoE de 125B con visión y contexto largo en hardware de consumo, a costa de depender de un motor de inferencia específico y de una licencia compuesta poco habitual (Swift Open License 1.0 más Qwen Community License 1.0). Es un derivado independiente no revisado ni respaldado por UkisAI ni por Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención completa en 12 capas y Gated DeltaNet en 36 capas), torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 123.958.298.771 (aproximadamente 124B) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128, proyecciones DeltaNet INT8 por canal, atención y expertos compartidos BF16, tabla n-gram FP8, caché KV FP8 E4M3 con escalas estáticas |
| Idiomas soportados | Inglés (en) |
| Licencia | swift-open-license-1.0, con componentes bajo Qwen Community License 1.0 |
| Formato de pesos | safetensors (17 shards), cuantización compressed-tensors; servido con vLLM/Merlin |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE de 125B parámetros con 6B activos por token que combina 12 capas de atención completa con 36 capas de Gated DeltaNet, una variante de atención lineal con estado recurrente. Incluye una torre de visión para entrada image-text-to-text, una cabeza MTP (multi-token prediction) que actúa como draft head para decodificación especulativa y una tabla de embeddings n-gram (PLE) de 51B parámetros que en esta compilación se mantiene en FP8 en RAM del host.

Swift 1.5, el post-entrenamiento de UkisAI, modifica únicamente 300 tensores respecto al checkpoint original: las proyecciones q/k/v/o de atención en 12 capas, las proyecciones in_proj_qkv, in_proj_z y out_proj de Gated DeltaNet en 36 capas, y los expertos compartidos en 48 capas. Esta compilación toma esos tensores de Swift 1.5 y el resto del checkpoint Flash-Next cuantizado. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el post-entrenamiento de Swift 1.5.

La innovación técnica principal de esta compilación es la recalibración de las escalas FP8 de la caché KV sobre los pesos de Swift 1.5 (archivo `qsa_kv_scales_swift.json`), necesaria porque Swift 1.5 alteró k_proj y v_proj. El motor Merlin mantiene la tabla n-gram en RAM del host y la caché KV completa en VRAM, con soporte de decodificación especulativa mediante la cabeza MTP.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (el servidor usa effort medium por defecto).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Generación de código y matemáticas, heredadas del modelo base Qwen3.8-Flash-Next.
- Decodificación especulativa con cabeza MTP integrada, que acelera la generación.
- Contexto largo de hasta 262.144 tokens, con soporte medido de tres sesiones simultáneas de 262K en VRAM.
- Conversación multi-turno (tag conversational).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 262K tokens de contexto se puede cargar un proyecto de código mediano y pedir refactorizaciones o auditorías que requieran ver múltiples archivos a la vez, algo inviable en modelos de 8K-32K.
- Procesamiento de documentos extensos con imágenes: informes financieros, manuales técnicos o papers con figuras se pueden enviar completos al modelo gracias a la combinación de contexto largo y torre de visión.
- Servicio de agentes concurrentes: la model card reporta 688 tok/s agregados con ocho agentes simultáneos en conversaciones de 16K, lo que lo hace adecuado para orquestadores que lanzan varias tareas en paralelo.
- Asistente de investigación con memoria de sesión: tres sesiones de 262K mantenidas simultáneamente en VRAM permiten conservar el estado completo de tres hilos de trabajo sin truncar.
- Despliegue en laboratorios con hardware de consumo: cuatro RTX 3090 de 24 GB son un coste muy inferior al de nodos con A100/H100, lo que facilita prototipado e investigación académica con un MoE de 125B.
- Generación de código asistida en pipelines internos: la velocidad de prefill reportada (6.964 tok/s en un prompt de 100K) permite alimentar contextos de repositorio completos en segundos antes de generar la respuesta.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la degradación de calidad de W4A16 frente a BF16 en un MoE con atención híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de rendimiento del motor Merlin 3.0.2.1 sobre 4× RTX 3090 sin NVLink a 220W:

| Metrica | Valor |
|---|---|
| Decodificación, un flujo, thinking on, 261.888 tokens de prompt + 128 de salida | 173,4-192,8 tok/s (mediana de 3 envíos) |
| Prefill, prompt frío de 101.845 tokens | 6.964 tok/s |
| Agentes concurrentes, 8 conversaciones de 16K + 8 seguimientos de 512 tokens | 688 tok/s agregados |
| Pool de KV en VRAM | 924.993 tokens |
| Sesiones de 262K simultáneas | 3 |

Las cifras provienen de Merlin 3.0.2.1 y se trasladaron a 3.0.2.4 sin remedición completa; un spot check en 3.0.2.2 confirmó que decodificación a 4K y prefill a 100K se mantienen dentro de bandas de ±3 %.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 115 GiB; el despliegue de referencia usa 4× RTX 3090 (96 GB de VRAM) porque la tabla n-gram de 51B parámetros se aloja en RAM del host y no en VRAM.
- GPU recomendadas: RTX 3090 (Ampere, sm86) es la configuración medida; el motor incluye perfiles Swift para otras tarjetas Ampere y Ada, aunque los perfiles Ada están en pruebas o sin probar.
- Cabe en GPU de consumo: sí, en cuatro RTX 3090 de 24 GB, con P2P activado y sin NVLink.
- Opciones de despliegue: exclusivamente el motor Merlin (fork de vLLM 0.33.0), disponible en el repositorio github.com/halt95/merlin-engine. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 173-193 tok/s en decodificación a contexto máximo, 6.964 tok/s de prefill en 100K tokens y 688 tok/s agregados con ocho agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin | 124B totales, 6B activos | 262.144 | W4A16 | Swift Open 1.0 + Qwen Community 1.0 | 4× RTX 3090 |
| Qwen3.8-Flash-Next (BF16) | 125B totales, 6B activos | 262.144 | BF16 | Qwen Community 1.0 | No disponible en la información |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | 125B totales, 6B activos | No disponible | W4A16 | No disponible | No disponible |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | 125B totales, 6B activos | No disponible | NVFP4 | No disponible | No disponible |

Los tres derivados comparten la arquitectura MoE de 125B con 6B activos y contexto de 262K. La diferencia principal de esta compilación es la integración de los pesos de Swift 1.5, la recalibración de escalas KV y el soporte específico del motor Merlin para Ampere. No se dispone de datos de calidad comparativos entre las distintas cuantizaciones.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documentan capacidades multilingües.
- Es un derivado independiente no revisado ni respaldado por UkisAI ni por Qwen; la calidad de la fusión de pesos depende del autor.
- La licencia es compuesta: Swift Open License 1.0 más Qwen Community License 1.0. Es necesario revisar ambas antes de cualquier uso comercial, y la licencia Qwen impone restricciones adicionales.
- Dependencia total del motor Merlin, un fork de vLLM mantenido por una sola persona; no hay soporte en vLLM upstream, llama.cpp ni Ollama.
- Los perfiles para GPU Ada están en pruebas o sin probar; la configuración validada es exclusivamente Ampere (RTX 3090).
- Las cifras de rendimiento se midieron en Merlin 3.0.2.1 y no se han remedido en 3.0.2.3 ni 3.0.2.4.
- La cuantización W4A16 de los expertos puede degradar la calidad frente al BF16 original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en contextos de 262K donde la atención puede diluirse.
- El requisito de cuatro GPU con P2P y ajustes de host (gpu-unlock) eleva la complejidad operativa y reduce la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base Swift 1.5 (UkisAI): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Checkpoint Flash-Next cuantizado del mismo autor: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Cuantización AutoRound de Intel: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/swift1.5/benchmarks/2026-11-12/BENCH-CARD.md
- Discord del proyecto: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95
