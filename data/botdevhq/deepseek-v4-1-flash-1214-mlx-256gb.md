# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB es una cuantización comunitaria del modelo DeepSeek-V4.1-Flash-1214 preparada por botdevhq (bot.dev) para ejecutarse íntegramente en un único Mac Studio con chip M5 Ultra y 256 GB de memoria unificada. El modelo base es un transformer MoE con 40 capas decodificadoras y 384 expertos enrutados por capa (top-6), y esta variante redistribuye la precisión de los expertos enrutados en 2, 3 y 4 bits (afín MLX, grupo de 128) mientras mantiene intactos el spine, las tres etapas DSpark MTP, la torre de visión y las tablas Engram.

La relevancia de esta build reside en su estrategia de cuantización: en lugar de aplicar un min/max uniforme, cada grupo de 128 pesos usa una búsqueda de rango óptimo con clipping y mínimos cuadrados alternos ejecutada en GPU, lo que según el autor reduce el error relativo un 39,2 % en 2 bits y un 41,4 % en 3 bits frente a min/max ingenuo. El resultado cabe en el límite de 224 GiB de memoria cableada de GPU con 204,5 GiB en reposo y 209,4 GiB en pico, deja 0,00 GiB de swap y soporta ventana de 262.144 tokens, cuatro slots concurrentes y decodificación especulativa DSpark.

La ficha se redacta a partir de la información pública disponible en Hugging Face y en la model card; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas decodificadoras, 384 expertos enrutados por capa, top-6), con torre de visión, tablas Engram y 3 etapas DSpark MTP |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256K), con chunks de prefill de 4.096 tokens (8.192 recomendado en benchmarks) |
| Tipos de cuantizacion | Expertos enrutados: MLX affine 2/3/4-bit, group size 128; spine: MXFP8; DSpark MTP: MXFP4 nativo; visión: BF16; Engram: int8row en disco; embeddings, normas, routers, HC y LM head en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería `mlx`); ~201,44 GiB de pesos en GPU + 189,13 GiB en disco (Engram) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas decodificadoras; cada capa contiene 384 expertos enrutados con activación top-6 y tres proyecciones de igual tamaño (`gate`, `up` y `down`). Esta cuantización no modifica la arquitectura: solo recompone los expertos enrutados con cuantización afín MLX y un reparto de bits sensible a la capa. Las capas 0-22 usan `gate`/`up` en 2 bits y `down` en 3 bits; las capas 23-37 van en 3 bits para las tres proyecciones; las capas 38-39 usan `gate`/`up` en 3 bits y `down` en 4 bits para evitar bucles de repetición en la salida autorregresiva. El coste nominal de los expertos enrutados es de 2,63 bits por peso antes de escalas, y ~2,88 bits con escala y sesgo BF16 por grupo de 128.

La innovación técnica principal es el procedimiento de cuantización por grupo (128 pesos) ejecutado en GPU: primero se busca un rango óptimo con clipping en una rejilla de 8 rangos dentro de `[min, max]` y se elige el de menor error cuadrático medio de reconstrucción; después se aplican mínimos cuadrados alternos para ajustar escala y sesgo. El autor reporta una caída del 39,2 % de MSE en 2 bits (error relativo 0,4492 → 0,3504) y del 41,4 % en 3 bits (0,2405 → 0,1841) frente a min/max ingenuo en los expertos de la capa 0. El spine se recodifica en MXFP8 a partir del FP8 original, las etapas DSpark MTP se mantienen en MXFP4 nativo, la torre de visión en BF16 y las tablas Engram se leen desde disco en int8row. No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO del modelo base en la documentación disponible.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 262.144 tokens.
- Razonamiento, código y refactorización de código (el autor reporta 96,4 a 127,6 tok/s en codegen y 109,9 tok/s en refactorización).
- Llamadas a herramientas y salida JSON estructurada (127,0 tok/s en tool calls JSON según el autor).
- Agentes y razonamiento multi-paso, con protección explícita contra bucles de repetición en las capas finales.
- Capacidades de visión: la torre de visión se conserva en BF16 sin cuantizar.
- Decodificación especulativa mediante DSpark MTP (3 etapas) para acelerar la generación.
- Multilingüismo: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo mantiene 96,4-127,6 tok/s en generación de código y 109,9 tok/s en refactorización, lo que permite ciclos de edición asistida en un Mac Studio M5 Ultra sin depender de la nube.
- Atención al cliente automatizada: la ventana de 262.144 tokens y los cuatro slots concurrentes permiten mantener conversaciones multi-turno con historial largo y bases de conocimiento compartidas; el autor reporta 81,9 % de factualidad y 66,7 % de respuestas listas para cliente en una evaluación de 72 casos reales.
- Agentes con tool calling en producción: la salida JSON estructurada y el soporte de function calling, con 127 tok/s en tool calls JSON, facilitan la integración en pipelines de automatización y orquestación de tareas.
- Procesamiento de documentos extensos: el prefill de 6.329 tok/s a 70K, 6.005 tok/s a 162K y 4.905 tok/s a 244K permite analizar contratos, informes o repositorios completos en una sola pasada con ventana de 256K.
- Servicio concurrente de bajo coste: con 184,3 tok/s agregados a c=4 en código y 228,2 tok/s a c=8 con una base de conocimiento de 8K, el modelo puede atender varios usuarios simultáneos en un único equipo sin swap.
- Análisis multimodal con visión: la torre de visión en BF16 sin cuantizar permite describir imágenes, extraer texto de capturas o revisar documentos escaneados junto con el razonamiento de texto.
- Evaluación de modelos y benchmarking en local: la build permite reproducir evaluaciones (como el conjunto de 72 casos de soporte del autor) sin enviar datos a servicios externos, útil para equipos con requisitos de privacidad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (M5 Ultra 256 GB, SSD interno, `--prefill-chunk 8192`):

| Metrica | Resultado |
|---|---|
| Decode plano (`--no-mtp`) | 67,4 tok/s (851 GB/s de ancho de banda efectivo de pesos) |
| Prosa con `--dspark` | 76,4 tok/s |
| Codegen | 96,4 a 127,6 tok/s |
| Refactorización de código | 109,9 tok/s |
| Tool calls JSON | 127,0 tok/s |
| Prefill a 70K / 162K / 244K | 6.329 / 6.005 / 4.905 tok/s |
| Decode a 244K | 94,5 tok/s (needle exacto, 208,5 GiB cableados, 0,00 GiB swap) |
| Concurrencia c=4 en código | 184,3 tok/s agregados (46,1/slot) |
| Concurrencia c=8 con KB de 8K | 228,2 tok/s agregados (28,5/slot) |
| Concurrencia 4x32K | 140,9 tok/s (4/4 needles) |
| Concurrencia 8x16K | 276,5 tok/s (8/8 needles, 207,0 GiB cableados) |
| Eval de soporte (72 casos) | 81,9 % factual (59/72), 66,7 % listo para cliente (48/72) |

Comparación declarada por el autor en la eval de soporte: 54,2 % listo para cliente en la build FITQ de 1017 a 256 GB, 58,3 % en DeepSeek-V4.1-Flash en la nube y 79,2 % factual / 59,7 % listo para cliente en 1214 lossless. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 204,5 GiB cableados de GPU en reposo y 209,4 GiB en pico, dentro del límite de 224 GiB de GPU wired del M5 Ultra de 256 GB; 0,00 GiB de swap durante prefill de 55,8K y concurrencia 4-way con contexto de 262.144 tokens.
- Almacenamiento: ~201,44 GiB de pesos en GPU más 189,13 GiB en disco para las tablas Engram (streamed), con un repositorio de 419,4 GB.
- GPU recomendada: Apple M5 Ultra con 256 GB de memoria unificada (Mac Studio). No hay datos de ejecución en A100, H100 ni RTX 4090; por tamaño de memoria, no cabe en GPUs consumer de 24-48 GB.
- Cabe en consumer GPU: no, requiere un equipo con al menos ~210 GiB de memoria unificada o VRAM.
- Opciones de despliegue: `mlx-serve` upstream v26.12.4 (compatible con cuantización afín estándar, sin binario personalizado) o el fork `botdevhq/mlx-serve` v26.12.4-botdev.1/3, que el autor reporta como +24 % a +80 % más rápido (130 tok/s solo, 226 tok/s a c=4, 288 tok/s a c=8, 396 tok/s a c=8 con KB compartida).
- Latencia y throughput: ver tabla de benchmarks; el autor reporta 76,4 tok/s en prosa con DSpark y 396 tok/s agregados en el mejor caso de concurrencia con el fork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-256GB (esta build) | No disponible (384 expertos x 40 capas, top-6) | 262.144 | 81,9 % factual / 66,7 % listo en eval de soporte del autor | MIT | Hugging Face, MLX safetensors |
| DeepSeek-V4.1-Flash-1214 lossless | No disponible | 262.144 | 79,2 % factual / 59,7 % listo en la misma eval | No disponible | Hugging Face (modelo base) |
| DeepSeek-V4.1-Flash-1214-MLX-256GB-v2 | No disponible | 262.144 | 3,49x menor distorsión (0/633 flips confiables), todos los 384 expertos | MIT | Hugging Face, requiere fork mlx-serve v26.12.4-botdev.3 |
| Build FITQ 1017 a 256 GB | No disponible | No disponible | 54,2 % listo para cliente en la eval del autor | No disponible | No disponible |
| DeepSeek-V4.1-Flash en la nube | No disponible | No disponible | 58,3 % listo para cliente en la eval del autor | No disponible | Servicio en la nube |

La comparación se limita a las variantes y servicios mencionados por el autor; no hay datos públicos de MMLU, HumanEval ni GSM8K para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Cuantización agresiva: los expertos enrutados de las capas 0-22 usan 2 bits en `gate`/`up`, lo que introduce distorsión frente al modelo lossless; el autor recomienda la build v2 si se busca menor distorsión (3,49x menor, 0/633 flips confiables).
- Requiere hardware muy específico: solo se ha validado en un Mac Studio M5 Ultra de 256 GB; no hay datos de funcionamiento en otras plataformas ni en GPUs NVIDIA.
- El fork `botdevhq/mlx-serve` es necesario para las mejoras de rendimiento (+24 % a +80 %); con `mlx-serve` upstream se obtiene compatibilidad pero no esas ganancias.
- Riesgo de alucinación: no se publican tasas de alucinación; la eval de soporte del autor muestra un 81,9 % de factualidad, lo que implica ~18 % de respuestas no factuales en ese conjunto.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera de los idiomas evaluados por el autor.
- Licencia MIT en esta build, pero el modelo base y el uso comercial deben verificarse contra la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no disponible en la información proporcionada.
- Las tablas Engram se transmiten desde disco (189,13 GiB), por lo que el rendimiento depende de la velocidad del SSD interno; el autor reporta 0,00 GiB de swap con SSD interno, pero no se garantiza con almacenamiento externo.
- Los benchmarks de velocidad y la eval de soporte son internos del autor y no han sido verificados de forma independiente.
- El repositorio ocupa 419,4 GB, lo que exige espacio en disco significativo antes de la descarga.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB
- Build v2 recomendada por el autor: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork mlx-serve del autor: https://github.com/botdevhq/mlx-serve
- mlx-serve upstream: https://github.com/ddalcu/mlx-serve
- Sitio del autor: https://bot.dev
