# CerebralCoding/Qwen4-35B-A3B-Refract-HINT8

## Resumen

Qwen4-35B-A3B-Refract-HINT8 es una cuantización pura de 8 bits del modelo multimodal Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, unos 3.000 millones activos por token, arquitectura MoE) empaquetada en un único fichero `RFRT v1` de 55,08 GiB. La publica el usuario CerebralCoding como trabajo experimental de la comunidad, sin afiliación con Qwen/Alibaba Cloud, Fujitsu ni Apple, pensado exclusivamente para el motor de inferencia Refract (Zig + Metal 4) sobre Apple Silicon.

El checkpoint integra en un solo fichero el backbone MoE, una torre de visión multimodal de 27 capas, tablas Engram (PLE) de 20,27 GiB, dos borradores de decodificación especulativa (DFlash-2 pre-cuantizado a INT8 y el cabezal MTP nativo de Qwen4) y kernels W8A8 con transformada de Hadamard rápida de 256 puntos. Su relevancia está en que permite ejecutar un modelo de 35B con contexto de hasta 1 millón de tokens y entrada de texto e imagen en un Mac de 64-128 GiB de memoria unificada, algo que con pesos BF16 no cabría.

Es un artefacto claramente experimental (`Refract 0.5.9-experimental`): el esquema binario, los flags de CLI y las APIs de servicio pueden cambiar antes de la versión 1.0, y la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`) con torre de visión multimodal de 27 capas, tablas Engram (PLE) y cabezal MTP nativo |
| Parametros totales | 35B (según nombre del modelo y model card) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1M tokens (hasta 1M en la model card; pruebas de carga a 131K) |
| Tipos de cuantizacion | W8A8 puro 8 bits (`HINT8-PC`): pesos int8 con escala FP32 simétrica por canal y FWHT-256 signada; KV cache i8; drafter DFlash-2 INT8; MTP opcional en Q4-G64 |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `RFRT v1` (fichero único `qwen4-35b-a3b-hint8.rfrt`, 59.144.809.120 bytes / 55,08 GiB) |

Datos adicionales del contenedor: 2.099 tensores (2.051 tensores en GPU = 34,82 GiB más 48 tensores de Zone 1 Engram = 20,27 GiB), feature flags `0x000000c7` y SHA-256 completo `813654c874d7dd3f87487742d1f5448f383c5398aa2d4be6c163839806d0a856`.

## Arquitectura y entrenamiento

Este checkpoint no es un modelo entrenado de nuevo, sino una conversión directa desde los pesos BF16 oficiales de Qwen/Qwen4-35B-A3B (backbone, visión y MTP nativo) más el drafter incoai/Qwen4-35B-A3B-DFlash2 (5 capas, pre-cuantizado a INT8, 379,45 MiB, con KV cache de ventana deslizante de unos 10 MiB constantes entre 0 y 1M de contexto). La model card no aporta información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO): esos datos no están disponibles en la información proporcionada.

La aportación técnica del empaquetado es el esquema `HINT8-PC`: transformada de Walsh-Hadamard signada de 256 puntos (`H_256 · D(seed)`) aplicada a pesos int8 con escalado simétrico por canal en FP32, lo que habilita kernels nativos `int8 × int8 → int32` (W8A8) en los Neural Accelerators de Apple M5 (`MTLGPUFamilyApple10`), GEMV fusionado con FWHT-256 para decodificación de token único y matemáticas rápidas `exp2` en los kernels QSA/GDN/MoE. Las tablas Engram (20,27 GiB) se asignan en Zero 1 alineada a 4 KiB y se adjuntan como `MTLBuffer` sin copia en Macs con 96-128 GiB de memoria unificada (`ple_gpu=true`), con fallback a `mmap` de CPU con 0 B de VRAM en Macs de 64 GiB. El motor Refract está escrito en Zig y Metal 4, sin dependencias de Python, MLX, PyTorch ni llama.cpp.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con contexto declarado de hasta 1 millón de tokens.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante la torre de visión de 27 capas embebida.
- Razonamiento sobre código y matemáticas: no hay benchmarks publicados en la información disponible que lo cuantifiquen.
- Decodificación especulativa integrada con dos opciones: DFlash-2 en modo `cascade` por defecto (0 B de VRAM extra de MTP) y el cabezal MTP nativo de Qwen4 en modo opt-in con compresión Q4-G64 sobre la marcha y ejecución NAX de M5.
- Decodificación especulativa continua con lotes `B = 2..8` y caché de prefijos interna de 8 ranuras.
- Multiplicación W8A8 acelerada por hardware en prefill y ejecución agrupada MoE.
- No se documentan soporte explícito de tool calling, function calling ni idiomas concretos: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona diálogos multi-turno con hasta 1M de tokens de contexto sin salir del equipo, usando el modo `cascade` por defecto con 59,42 GiB de memoria cableada a 131K de contexto.
- Análisis de documentos extensos con imágenes: combinación de contexto de 1M con entrada imagen-texto para procesar informes, capturas de pantalla y PDFs renderizados en un solo pase.
- Servicio multiusuario en estación de trabajo Apple Silicon: el batching continuo `B = 2..8` del modo MTP reporta 506,3 tok/s agregados en 8 flujos (687,2 de suma de decodificación) a 16K de contexto.
- Prototipado de agentes con razonamiento multi-paso en entornos de desarrollo con restricciones de privacidad, donde no se quiere enviar datos a la nube y se prefiere un único binario Zig/Metal sin stack Python.
- Investigación sobre cuantización W8A8 y decodificación especulativa: el repositorio expone kernels FWHT-256 y drafter DFlash-2 INT8 que sirven como referencia reproducible para experimentos de cuantización en hoja de silicio Apple.
- Evaluación de ingesta visual en pipelines de captura de pantalla: el pipeline `image-text-to-text` permite describir o extraer información de imágenes en local con un modelo de 35B en memoria unificada.
- Base para pruebas comparativas MTP frente a DFlash-2: los dos borradores conviven en el mismo fichero y se conmutan con `--draft-mode`, lo que permite medir latencia y throughput de cada estrategia con los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas equivalentes). Los únicos datos de rendimiento medidos que aporta el autor son de sistema, en Apple M5 Max de 128 GiB:

| Metrica | Valor |
|---|---|
| Carga (modo `cascade`, 131K ctx, KV i8) | 2,35 s; 33,93 GiB de pesos en GPU; 59,42 GiB cableados |
| Carga (modo `mtp`, 131K ctx, KV i8, Q4-G64) | 2,85 s; 34,29 GiB de pesos en GPU; 60,44 GiB cableados |
| Decodificación con MTP a 16K contexto | 163,2–171,4 tok/s |
| Agregado MTP, 8 flujos | 506,3 tok/s (suma de decodificación 687,2 tok/s) |

## Requisitos de hardware

- VRAM/memoria unificada: mínimo práctico un Mac Apple Silicon de 64 GiB (con `ple_mmap=true`, 0 B de VRAM para Engram); recomendado 96-128 GiB para Engram en GPU Zero-copy. Carga medida: 59,42 GiB cableados en `cascade` y 60,44 GiB en `mtp` a 131K de contexto.
- GPU: exclusivamente Apple Silicon con Metal 4 (macOS 26.0+ arm64); los kernels NAX W8A8 requieren hardware Apple M5 (`MTLGPUFamilyApple10`). No funciona en NVIDIA, AMD ni en Apple Silicon con Metal 3.
- GPU de consumo: no aplica en el sentido habitual; equivale a una máquina de 64 GiB o más de memoria unificada (por ejemplo, Mac M5 Max de 128 GiB, configuración validada por el autor).
- Opciones de despliegue: únicamente el motor Refract (Zig + Metal 4, versión `0.5.9-experimental`), disponible en https://github.com/CerebralCoding/refract. No hay soporte de vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: 2,35-2,85 s de carga; 163,2-171,4 tok/s con MTP a 16K; 506,3 tok/s agregados en 8 flujos. No hay datos del modo `cascade` de throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CerebralCoding/Qwen4-35B-A3B-Refract-HINT8 | 35B (≈3B activos) | 1M | W8A8 HINT8-PC, RFRT v1 | Apache 2.0 | Solo motor Refract en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (≈3B activos) | 1M | BF16 | Apache 2.0 | Pesos originales, multiplataforma |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter de 5 capas | no disponible | INT8 pre-cuantizado | no disponible | Incluido en este empaquetado |

No se dispone de datos de rendimiento del modelo base ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto experimental (`Refract 0.5.9-experimental`): el esquema `RFRT v1`, los flags de CLI y las APIs de servicio pueden cambiar antes de la versión 1.0; no está listo para producción.
- Solo ejecutable en Apple Silicon (macOS 26.0+ arm64) con Metal 4; el rendimiento W8A8 completo depende de los Neural Accelerators del M5. No existe soporte CUDA, AMD ni sistemas Linux/WSL.
- No disponible información sobre sesgos, idiomas exactos de entrenamiento ni capacitación multilingüe del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; no hay evaluaciones publicadas que lo cuantifiquen en esta cuantización.
- El cambio de cuantización (BF16 → W8A8 con Hadamard) puede producir divergencia de calidad respecto al modelo original; no hay benchmarks que la validen.
- Requiere 64-128 GiB de memoria unificada: no cabe en MacBook Air o Mac mini de 16/32 GiB. En 64 GiB el rendimiento de recuperación de Engram depende de `mmap` de CPU y solapamiento CPU/GPU.
- Licencia Apache 2.0 heredada del modelo base: sin restricciones declaradas de uso comercial, pero el propio autor advierte de que es software research y no lo respalda Qwen, Alibaba Cloud, Fujitsu ni Apple.
- Cero descargas y cero likes en el momento de la consulta: sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CerebralCoding/Qwen4-35B-A3B-Refract-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash-2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
