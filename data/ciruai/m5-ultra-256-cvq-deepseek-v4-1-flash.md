# ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash

## Resumen

M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash es una cuantización del modelo DeepSeek-V4.1-Flash publicada por el usuario ciruai bajo el formato propietario CVQ-v2 (Ciru Vector Quantization), un esquema de cuantización Trellis de 2,58 bits por peso (bpw) diseñado específicamente para ejecutar el modelo completo con contexto de 1 millón de tokens en un único Apple M5 Ultra de 256 GiB. No se trata de un modelo nuevo entrenado desde cero, sino de una copia cuantizada del checkpoint base de DeepSeek, con un total de 570.384.606.930 parámetros según los safetensors publicados.

El problema que resuelve es de despliegue: los pesos nativos en MXFP4 del modelo base ocupan 285,83 GiB y no caben en una máquina de 256 GiB, mientras que esta versión reduce los pesos fijados en memoria a 180,1 GiB (un 37% menos), permitiendo inferencia local en hardware de Apple Silicon con memoria unificada. La relevancia es acotada: el formato solo carga en el motor Ciru RCS sobre Metal 4.1, y no es compatible con Transformers, MLX ni llama.cpp, lo que limita su uso a ese ecosistema concreto.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face. Muchos datos técnicos del modelo base (idiomas, datos de entrenamiento, benchmarks estándar) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base DeepSeek-V4.1-Flash; incluye MTP de 3 capas, shard de visión y Engram mapeado en memoria |
| Parametros totales | 570.384.606.930 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto completo del modelo base, soportado hasta 1M en esta cuantización) |
| Tipos de cuantizacion | CVQ-v2 Trellis de 2,58 bpw efectivos (2,9528 bpw activos, R entre 4 y 7); W8 sin pérdida en lm_head; FP8 nativo en densas, atención e indexer; MXFP4 nativo en MTP; LUT int8 empírica de 256B |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, formato `ciru_cvq_v2`; solo carga en Ciru RCS sobre Metal 4.1) |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una cuantización del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017@08c8657f`. La arquitectura subyacente es la del modelo base, descrita en la model card como una mezcla de expertos (MoE) con capas densas y de atención en FP8 nativo, un módulo MTP (multi-token prediction) de 3 capas en MXFP4 nativo, un shard de visión nativo y un componente Engram de 189,13 GiB que permanece mapeado en memoria (mmap) sin ocupar RAM fijada.

La innovación técnica está en el esquema de cuantización CVQ-v2: un trellis 1MAD con constante `0x9E3779B1u` y V=2, L=15, una tabla de búsqueda int8 empírica de 256 bytes, y una asignación de precisión por unidad mediante knapsack global ponderado por velocidad (λ=0,30) sobre 30.720 unidades. Las capas de borde (L0, L1, L14, L39) tienen un suelo de R ≥ 5. El resultado son 2,58 bpw reales en expertos, con `lm_head` en W8 sin pérdida. No hay información sobre el dataset de entrenamiento, número de tokens, RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, hasta 1M tokens según la model card.
- Razonamiento multi-paso y matemáticas: la model card reporta tareas ejecutables de matemáticas multi-paso y tareas de lógica estricta con paridad funcional respecto al modelo nativo.
- Generación de código Python ejecutable y corrección de bugs: 12/12 tareas ejecutables superadas, con paridad exacta frente a MXFP4 nativo.
- Salida JSON estricta y tareas de lógica formal, según las mismas pruebas de la model card.
- Capacidades multimodales: incluye shard de visión nativo con carga diferida (lazy vision) en Metal 4.1; la model card etiqueta el repo como multimodal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modelo base y el contexto de 1M lo permiten en principio.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de contexto largo en Apple Silicon: ejecutar el modelo completo con hasta 1M tokens en un único M5 Ultra de 256 GiB, útil para análisis de documentos extensos, bases de código completas o historiales de conversación largos sin depender de la nube.
- Generación y corrección de código en local: la model card reporta 12/12 en tareas ejecutables de coding y bugfix, con velocidades de 113,6–134 tok/s en coding y matemáticas, adecuado para asistentes de programación en estación de trabajo.
- Procesamiento de documentos con visión: el shard de visión nativo con carga diferida (925,6 MiB en 106 ms) permite tareas de extracción y comprensión de imágenes y PDF escaneados junto al texto.
- Razonamiento matemático y lógica estricta: útil para validación de pipelines que requieren salidas JSON estrictas y resolución de problemas multi-paso, con paridad funcional verificada frente al modelo nativo.
- Servicio de chat con caché de prefijo: la caché NVMe de prefijo (recarga de 256K en 128 ms a 6,51 GiB/s) permite reutilizar contextos largos en conversaciones multi-turno con baja latencia.
- Prototipado e investigación en cuantización: el repo incluye sumas SHA256 y un informe de edición (CIRU_RCS_EDITION.md) que sirve como referencia para estudiar esquemas Trellis y asignación de precisión por unidad.
- Despliegue por lotes moderados: con B=4 y B=8 híbridos agregados de 119,41 y 159,98 tok/s, puede atender varios usuarios concurrentes en una sola máquina.

## Benchmarks y rendimiento

Los datos disponibles comparan la cuantización CVQ-v2 con los pesos nativos MXFP4 del modelo base en un Apple M5 Ultra. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Métrica | MXFP4 nativo | CVQ-v2 (2,58 bpw) | Delta |
|---|---:|---:|---:|
| Pesos fijados texto/MoE/MTP | 285,83 GiB | 180,1 GiB | −105,7 GiB (−37,0%) |
| RAM Metal cableada @ 256K / 1M ctx | 297,44 GiB (OOM en 256) | 191,70 / 207,27 GiB | Cabe en 256 GiB |
| Tiempo de carga (caliente / frío) | 36,8 s | 5,5 s / 15,7 s | ~6,7× más rápido |
| Decodificación M=1 simple | 52,90 tok/s | 55,89 tok/s | +5,6% |
| Media híbrida de 12 tareas | 96,8 tok/s | 102,4 tok/s | +5,8% (hasta 113,6–134 en coding/math) |
| Agregado híbrido B=4 / B=8 | 122,90 / 176,98 tok/s | 119,41 / 159,98 tok/s | 90–97% de MXFP4 |
| Prefill 4K / 16K / 64K (INT8-NAX) | 5.175 / 6.433 / 6.586 | 4.790 / 5.785 / 5.925 | 90–93% de MXFP4 |
| Coding / Math / Logic ejecutables (12 tareas) | 12/12 | 12/12 | Paridad exacta |
| PPL sobre 65.472 tokens (ref. 3,792) | 3,792 | 3,817 (+0,64%) | Code −0,49%, Math −1,57%, Chat −0,14% |
| Top-1 / top-10 / KL mediana | no disponible | 93,02% / 99,80% / 0,00250 | no disponible |

## Requisitos de hardware

- VRAM/RAM unificada: 180,1 GiB de pesos fijados con MTP activado (172,4 GiB sin MTP); 191,70 GiB cableados a 256K de contexto y 207,27 GiB a 1M de contexto.
- Hardware mínimo: un único Apple M5 Ultra de 256 GiB en configuración de fábrica, con macOS 27.2 o superior. No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100/H100 de 80 GB por tamaño de pesos.
- GPU recomendadas: exclusivamente Apple M5 o M6 Silicon con Metal 4.1; no hay soporte para CUDA ni ROCm documentado.
- Opciones de despliegue: solo el motor Ciru RCS. No carga en Transformers, MLX ni llama.cpp, según la model card.
- Latencia y throughput: 55,89 tok/s en decodificación simple; 102,4 tok/s de media híbrida; 113,6–134 tok/s en coding y matemáticas; prefill de 4.790 a 5.925 tok/s entre 4K y 64K; carga caliente de 5,5 s y fría de 15,7 s.
- Almacenamiento: descarga total de 369,50 GiB en 48 shards, de los cuales 189,13 GiB corresponden al Engram mapeado en memoria (no ocupa RAM fijada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash | 570,4 B (totales) | 1M | CVQ-v2 2,58 bpw, solo Ciru RCS | MIT | Hugging Face (0 descargas) |
| DeepSeek-V4.1-Flash (base) | no disponible en la información | 1M | MXFP4 nativo, 285,83 GiB | MIT (según esta ficha) | Hugging Face |
| M5-Ultra-256-CVQ-GLM-5.3-Flash | no disponible | no disponible | CVQ-v2, Ciru RCS | no disponible | Hugging Face (mismo autor) |
| M5-Ultra-256-CVQ-Inkling-2-Mini | no disponible | no disponible | CVQ-v2, Ciru RCS | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks estándar para comparar con modelos de la misma categoría fuera del ecosistema CVQ. La comparación más directa es con los pesos MXFP4 nativos del propio modelo base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en Ciru RCS sobre Apple M5/M6 con Metal 4.1; no funcionan en Transformers, MLX ni llama.cpp, lo que impide su uso en infraestructura CUDA convencional.
- Requisito de hardware muy específico: exige un M5 Ultra de 256 GiB con macOS 27.2 o superior; no es viable en GPUs de consumo ni en servidores estándar.
- Licencia: MIT según la model card, pero al ser una copia cuantizada de DeepSeek-V4.1-Flash conviene verificar los términos del modelo base antes de uso comercial.
- Riesgo de alucinación: inherente al modelo base; la cuantización introduce una degradación de perplejidad del +0,64% y una caída de top-1 al 93,02%, por lo que en tareas sensibles a la fidelidad exacta puede haber divergencias frente al modelo nativo.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Métricas de benchmarks estándar ausentes: no hay resultados de MMLU, HumanEval o GSM8K, solo pruebas internas de 12 tareas y perplejidad.
- Madurez del ecosistema: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y el motor Ciru RCS es propietario del autor; el soporte y la continuidad no están garantizados.
- Verificación de integridad: la model card indica que todos los shards están en `SHA256SUMS`; se recomienda ejecutar `shasum -a 256 -c SHA256SUMS` antes de cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Página de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guía y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano M5 Ultra 512 - CVQ-v2.3 - Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Checkpoint hermano M5 Ultra 256 - CVQ - GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano M5 Ultra 256 - CVQ - Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
