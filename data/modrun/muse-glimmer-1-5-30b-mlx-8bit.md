# modrun/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por modrun (TweakLabs). Se trata de un checkpoint de tipo image-text-to-text, pensado para ejecutar el modelo base en Apple Silicon mediante el framework MLX y el motor river v0.2.0 (Swift 6 + Metal 4).

La cuantización es de tipo afín de 8 bits con `group_size=64` y escalas/sesgos en BF16, generada directamente desde los pesos BF16 oficiales del modelo base. Se distribuye en 7 shards safetensors de 16 bytes de alineación para carga mediante `mmap` sin copias, lo que según el autor permite cargar el checkpoint en 0,090 s en river v0.2.0.

Su relevancia práctica radica en el despliegue local en Mac: el modelo conserva el tower de visión y el layout de claves del modelo original, y admite decodificación especulativa con un drafter DFlash-2 (4 y 8 bits) para elevar el throughput de ~15 tok/s a 101 tok/s en generación JSON en un Apple M5 Max de 128 GB, manteniendo paridad exacta en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint multimodal image-text-to-text con tower de vision; se conserva el layout de claves del modelo base) |
| Parametros totales | No disponible (el ID indica "30B", dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine MLX, `group_size=64`, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido en el repositorio) |
| Formato de pesos | Safetensors MLX, 7 shards, 31,71 GB, cabeceras alineadas a 16 bytes |

## Arquitectura y entrenamiento

El checkpoint es una cuantización derivada del modelo base `meta-models/Muse-Glimmer-1.5-30B` en BF16. La transformación aplicada es una cuantización afín de 8 bits con `group_size=64` y escalas y sesgos en BF16, conservando el layout de claves upstream (`model.language_model.*`, `lm_head.*`) y preservando el tower de visión. Los 7 shards safetensors tienen las cabeceras alineadas a 16 bytes (0 tensores desalineados), lo que permite carga mediante `mmap` sin copia.

No se detalla en la información disponible la arquitectura interna del modelo base (tipo de transformer, atención, posibles componentes MoE o híbridos), el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el uso de innovaciones técnicas del modelo base distintas de la decodificación especulativa que el motor river implementa en tiempo de inferencia con un drafter DFlash-2 de 4 u 8 bits y `block=16`.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: image-text-to-text).
- Procesamiento de imágenes y texto en la misma entrada, con el tower de visión preservado en la cuantización.
- Razonamiento en modo thinking, según referencia del propio autor al servidor OpenAI-compatible con "chat + reasoning + tools".
- Soporte de tool calling / function calling a través del servidor HTTP/SSE de river.
- Generación de código Python y salidas estructuradas JSON (medidas en los benchmarks del autor).
- Tareas matemáticas (medidas en la configuración `Math (low)` del benchmark).
- Capacidad multilingüe: no disponible.
- Despliegue con decodificación especulativa mediante drafter DFlash-2 (4-bit y 8-bit) con paridad exacta en greedy.
- Servidor HTTP con protocolo SSE compatible con la API de OpenAI y hasta 4 slots concurrentes (`--max-slots 4`) con batching de 4 streams.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `river serve` en Apple Silicon para ofrecer chat con modo razonamiento y soporte de herramientas mediante una API compatible con OpenAI, sin dependencia de servicios en la nube.
- Análisis de imágenes con texto en flujos de productividad: al conservarse el tower de visión, el modelo puede recibir capturas, diagramas o documentos escaneados junto a instrucciones de texto en el mismo prompt.
- Generación de JSON estructurado en pipelines locales: la configuración con drafter 4-bit alcanza 101,0 tok/s en generación JSON greedy en M5 Max, lo que lo hace viable para extracción estructurada de datos dentro de automatizaciones en el propio equipo.
- Asistencia de programación en el editor: con 74,5 tok/s en Python greedy y soporte de tool calling vía servidor HTTP, puede integrarse como backend local de autocompletado y generación de código.
- Atención a múltiples clientes concurrentes: el modo de batching de 4 streams rinde 45,4 tok/s agregados con una única lectura compartida de pesos, adecuado para un pequeño equipo que comparta una Mac como servidor de inferencia.
- Evaluación e investigación de cuantizaciones MLX: el checkpoint sirve como referencia reproducible para medir impacto de cuantización 8-bit frente a BF16 y el efecto de la decodificación especulativa con distintos drafters (4-bit frente a 8-bit).
- Prototipado de razonamiento matemático en local: la configuración `Math (low)` sostiene 44,5 tok/s con drafter 4-bit, suficiente para pruebas interactivas de razonamiento paso a paso.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en river v0.2.0 sobre Apple M5 Max con 128 GB de memoria unificada:

| Configuracion | JSON (greedy) | Python (greedy) | Math (low) | Notas |
|---|---:|---:|---:|---|
| 8-bit MLX + 4-bit DFlash-2 (`block=16`) | 101,0 tok/s | 74,5 tok/s | 44,5 tok/s | Paridad exacta greedy sin pérdida |
| 8-bit MLX + 8-bit DFlash-2 (`block=16`) | 75,2 tok/s e2e | 67,7 tok/s | 36,1 tok/s e2e | Paridad exacta greedy sin pérdida |
| 8-bit MLX (batching 4 streams) | 45,4 tok/s agregados | 11,3 tok/s por stream | — | 4 clientes concurrentes, 1 lectura compartida de pesos |
| 8-bit MLX (`M=1` sin drafter) | 15,2 tok/s | 15,9 tok/s | 15,5 tok/s | Carga mmap 0,090 s · prefill ~1K a 606,2 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con Metal (motor river v0.2.0, binario macOS arm64; el autor referencia además runtimes estándar de Apple MLX).
- Tamaño del checkpoint: 31,71 GB en 7 shards safetensors de 8 bits. La memoria necesaria para cargarlo es del orden de ese tamaño más el overhead de KV cache y runtime; el autor no publica cifras de VRAM/memoria máxima.
- Configuración medida: Apple M5 Max con 128 GB de memoria unificada.
- No es viable en GPUs consumer NVIDIA con menos de 32 GB VRAM sin un formato alternativo; el formato MLX está orientado a Apple Silicon.
- Memoria recomendada en Mac: al menos ~48 GB para el checkpoint con margen, y 64–128 GB si se añade el drafter, lotes concurrentes y contexto largo (estimación orientativa, no publicada por el autor).
- Opciones de despliegue: river v0.2.0 (`river run` y `river serve` con API OpenAI-compatible HTTP/SSE) y runtimes MLX estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no cargan este formato.
- Latencia y throughput: 0,090 s de carga por mmap; 606,2 tok/s de prefill para ~1K; 15,2–15,9 tok/s en `M=1`; hasta 101,0 tok/s en JSON con drafter 4-bit; 45,4 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Rendimiento medido | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit | MLX 8-bit safetensors | 31,71 GB | No disponible | Hasta 101,0 tok/s (M5 Max, JSON, drafter 4-bit) | Apache 2.0 |
| Muse-Glimmer-1.5-30B (BF16, modelo base) | Safetensors BF16 | No disponible | No disponible | No disponible | Apache 2.0 |
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (drafter) | MLX 4-bit | No disponible | No disponible | Usado como decodificador especulativo | Apache 2.0 |

No se dispone de alternativas comparables fuera de la familia Muse-Glimmer en la información proporcionada.

## Limitaciones y advertencias

- El modelo base no documenta idiomas soportados; la capacidad multilingüe no está verificada.
- No hay datos de benchmarks de calidad, evaluación de sesgos ni tasas de alucinación.
- El checkpoint está restringido a Apple Silicon/MLX: no es utilizable directamente en GPUs NVIDIA o en servidores x86 con vLLM, llama.cpp u Ollama.
- La cuantización de 8 bits puede degradar precisión frente al BF16 original; el autor solo acredita paridad exacta en greedy con la decodificación especulativa, no calidad global.
- El uso comercial está permitido por Apache 2.0, pero se incluye el `USAGE_POLICY.md` de Meta, cuyas condiciones adicionales deben revisarse antes de un despliegue en producción.
- Requiere un Mac con memoria unificada elevada para cargar 31,71 GB más drafter y contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro: no hay validación de la comunidad.
- El identificador indica "30B", pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 4-bit: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Motor river (GitHub): https://github.com/tweak-labs/river
- Binario river: https://huggingface.co/modrun/river
- Web de river: https://tweaklabs.org/river/
- Organización autora: https://huggingface.co/modrun
- Web de TweakLabs: https://tweaklabs.org
- Gráfico de benchmarks: https://raw.githubusercontent.com/tweak-labs/river/main/assets/river_muse_glimmer_benchmarks.png
