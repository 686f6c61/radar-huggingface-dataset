# hiroshiya/Inkling-2-Mini-HYPERFLARE-GB10

## Resumen

Inkling-2-Mini HYPERFLARE-GB10 es un paquete de runtime preparado por el usuario hiroshiya para servir el modelo multimodal Inkling-2-Mini (desarrollado por Thinking Machines) sobre una única estación DGX Spark con GPU GB10 (arquitectura SM121). No se trata de un modelo nuevo, sino de un core exportado con la herramienta Hyperflare de NVIDIA (commit `b9cac839`) que permite ejecutar el checkpoint base `thinkingmachines/Inkling-2-Mini` (revisión `ed40e7da`) con soporte de visión, una ventana de contexto de 1.048.576 tokens y aproximadamente 4,1 millones de tokens KV en caché.

El paquete resulta relevante porque demuestra la viabilidad de servir un modelo multimodal de contexto largo en hardware de escritorio profesional (DGX Spark), algo poco habitual en este rango de consumo. Incluye decodificación especulativa mediante MTP (multi-token prediction) con anchuras 1 y 6, y un pipeline `image-text-to-text` con vocabulario de 200.058 tokens. El autor advierte explícitamente de que el throughput de decodificación actual es muy bajo, por lo que su uso en producción está condicionado a esa limitación.

La licencia del paquete es Apache 2.0, heredada del modelo base, y el repositorio ocupa 23,0 GB. El paquete se distribuye en la rama `gb10` (con drafter MTP activo) y `gb10-no-mtp` (sin drafter), y requiere compilar `flare` desde el repositorio de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | sm_121 (GPU GB10, DGX Spark); arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | core Hyperflare (rama `gb10` / `gb10-no-mtp`); no es safetensors ni GGUF estándar |
| Vocabulario | 200.058 tokens |
| Prefill chunk | 4.096 tokens |
| Concurrencia | 8 peticiones · 1 rango (TP1) |
| Caché KV | ~4,1 millones de tokens; estado de continuación y paged key value |
| Especulación | MTP, anchuras 1 y 6 |
| Límite de salida por defecto | contexto restante |
| Tamaño del repositorio | 23,0 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini (revisión `ed40e7da`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, uso de RLHF o DPO). Lo que sí documenta es la capa de inferencia: un core exportado con `ignition export` para Hyperflare, configurado con `--max-concurrency 8`, `--mtp-draft-tokens 5`, `--prefill-chunk-size 4096`, `--speculative-token-capacity 96` y `--speculative-graph-budget 64`.

La innovación técnica destacable es la decodificación especulativa mediante MTP con anchuras 1 y 6, junto con un sistema de caché de historiales basado en estado de continuación y paged key value que permite sostener contextos de más de un millón de tokens con ~4,1 millones de tokens KV. El autor señala que, en el commit `b9cac839`, Hyperflare no soporta servir Inkling-2-Mini con TP=2 y que el número de tokens draft no es ajustable libremente: `--mtp-draft-tokens` solo acepta el valor exportado (5) o cero. Para modificar propiedades del modelo hay que exportar un core propio.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (soporte de visión).
- Contexto largo de hasta 1.048.576 tokens, con ~4,1 millones de tokens KV en caché.
- Decodificación especulativa MTP (anchuras 1 y 6) para acelerar la generación.
- Concurrencia de hasta 8 peticiones simultáneas en un único rango.
- Vocabulario de 200.058 tokens.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar manuales técnicos, informes o expedientes de cientos de miles de tokens junto con figuras y diagramas, gracias a la ventana de 1.048.576 tokens y al pipeline image-text-to-text.
- Revisión de código en repositorios completos: con un contexto de más de un millón de tokens es posible cargar un repositorio entero y hacer preguntas sobre él en una sola pasada, siempre que el throughput bajo no sea un impedimento para el flujo de trabajo.
- Asistente de investigación sobre corpus largos: útil para resumir, comparar y extraer información de colecciones de artículos o transcripciones que no caben en modelos de contexto estándar.
- Procesamiento de vídeo o series de imágenes descritas como texto: al soportar image-text-to-text y contexto largo, se pueden encadenar descripciones de fotogramas y razonar sobre la secuencia completa.
- Evaluación de modelos en hardware DGX Spark: el paquete sirve como referencia reproducible para medir latencia y throughput con `llama-benchy` en GB10, con y sin MTP (`BENCH.md`, `BENCH_MTP_5_NoHistoryDraft.md`, `BENCH_NO_MTP.md`).
- Despliegue experimental en un único nodo: para equipos que ya disponen de una DGX Spark y quieren probar un modelo multimodal de contexto largo sin infraestructura de centro de datos, aceptando la limitación de rendimiento documentada.
- Base para exportar cores propios: el paquete y su guía de reproducción permiten a otros usuarios generar cores Hyperflare con configuraciones distintas (por ejemplo, sin drafter o con otra concurrencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica resultados de rendimiento de inferencia con `llama-benchy` en los ficheros `BENCH.md`, `BENCH_MTP_5_NoHistoryDraft.md` y `BENCH_NO_MTP.md`, pero los valores numéricos no están incluidos en la información proporcionada. El autor advierte que el throughput de decodificación actual es muy bajo.

## Requisitos de hardware

- GPU: una única DGX Spark con GPU GB10 (arquitectura SM121) y driver NVIDIA R580 o posterior.
- Almacenamiento: al menos ~25 GiB disponibles (unos 10 GiB para compilar Hyperflare y unos 21 GiB para el paquete; el repositorio ocupa 23,0 GB).
- Memoria: no se especifica el consumo de VRAM en la información disponible; el modelo se sirve en TP1 sobre un único dispositivo GB10.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) según la información disponible, ya que el core está exportado específicamente para SM121.
- Despliegue: exclusivamente mediante `flare` (Hyperflare de NVIDIA), compilado desde `https://github.com/NVIDIA/hyperflare-inference` en el commit `b9cac839`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de compilación: `rustc` y `cargo` recientes, `build-essential`, `cmake`, `ninja-build`, `pkg-config`, `protobuf-compiler`, `libssl-dev`, `python3-dev`, `liburing-dev`, `libibverbs-dev` (en Fedora, los equivalentes indicados en la model card).
- Descarga: mediante `hf download hiroshiya/Inkling-2-Mini-HYPERFLARE-GB10 --revision gb10` (obligatorio especificar la revisión, ya que `main` no incluye el modelo) o con `flare download`.
- Latencia y throughput: no se proporcionan cifras concretas; el autor indica que el throughput de decodificación es muy bajo y remite a los ficheros `BENCH*.md`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (paquetes Hyperflare para DGX Spark ni modelos multimodales de contexto largo con los que contrastar parámetros, contexto, rendimiento y licencia).

## Limitaciones y advertencias

- Throughput de decodificación muy bajo según el propio autor; no es adecuado para cargas de producción con requisitos de latencia estrictos sin evaluar antes los benchmarks incluidos.
- El paquete solo funciona en hardware GB10/SM121 con Hyperflare; no es portable a otras GPU ni a otros motores de inferencia.
- En el commit `b9cac839`, Hyperflare no soporta TP=2 para este modelo y el número de tokens draft no es ajustable libremente (solo 5 o 0).
- Es obligatorio descargar la rama `gb10` o `gb10-no-mtp`; la rama `main` no contiene el modelo.
- El proceso de servicio pide confirmar la confianza en el publisher en el primer arranque.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni capacidades de tool calling o agentes del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` deben verificarse por separado.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/hiroshiya/Inkling-2-Mini-HYPERFLARE-GB10
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub del paquete: https://github.com/hiroshi-ya/Inkling-2-Mini-HYPERFLARE-GB10
- Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Herramienta de benchmarking: https://github.com/eugr/llama-benchy
- Guía de reproducción de cores Hyperflare: https://github.com/hiroshi-ya/GLM-5.3-Flash-HYPERFLARE-TP2/blob/main/README.md#reproduction
