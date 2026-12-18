# fernlabs/nemochonk-nano-95b-a7b-preview-native

## Resumen

NemoChonk-Nano-95B-A7B-Preview-native es una conversión comunitaria, publicada por fernlabs, del modelo Mistral NemoChonk-Nano-95B-A7B-Preview de Mistral AI (pretrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition, según la model card de origen). Se distribuye como un único fichero `.rad` de 58,80 GiB (63.139.196.928 bytes) listo para el motor de inferencia radiance sobre GPUs AMD RDNA4, con los expertos enrutados en codificación MXFP4 original de Mistral, el tronco en BF16, la torre de visión Pixtral y la cabeza de borrador MTP incluidas.

La relevancia de esta ficha es doble: por un lado, documenta un modelo MoE de gran tamaño (95B totales, 7B activos) con capacidades de visión, razonamiento configurable y decodificación especulativa; por otro, es un ejemplo de despliegue optimizado para hardware AMD (ROCm, gfx1201) en un ecosistema tradicionalmente dominado por CUDA. No es una release oficial de Mistral, sino una conversión que exige una rama no fusionada del motor radiance (PR #1394) para funcionar.

El modelo se encuentra en estado Preview y la conversión no ha sido validada en una sola tarjeta ni con peticiones de imagen completa en una build de release, por lo que debe tratarse como material experimental para evaluación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con torre de visión Pixtral y cabeza MTP para decodificación especulativa |
| Parametros totales | 95B (según el nombre del modelo base) |
| Parametros activos | 7B (A7B, según el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens en la configuración medida; el planificador estima que cabe una sesión de 1M de tokens, aunque no se ha ejecutado |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (`fp4_e2m1 * e8m0[1x32]`, bytes originales de Mistral, sin recuantizar); tronco en BF16; KV cache en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.rad` (motor radiance), fichero único de 58,80 GiB; sha256 `f5a6aadb1a269b41728b8ce0e8d1aca5faa22b66ff82c232a7dd7c80c8860809` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI con 95B parámetros totales y 7B activos por token, según la nomenclatura del identificador. La conversión de fernlabs preserva la arquitectura y los pesos en su codificación original: los expertos enrutados se copian byte a byte desde la release de Mistral en MXFP4 (`fp4_e2m1` con escala `e8m0` de bloque 1x32), sin recuantización, y el tronco mantiene BF16 tal como lo almacena Mistral. Se incluyen además dos componentes auxiliares: la torre de visión Pixtral (186 planos) y una cabeza de borrador MTP de 1 capa y profundidad 3 (2.070 planos) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card de esta conversión no los detalla y la del modelo base no se ha proporcionado. La innovación técnica destacable de esta release es el empaquetado para radiance en AMD RDNA4: el motor reparte los expertos entre VRAM y RAM del host mediante `placement: expert_tiered`, con un pool de host configurable, lo que permite ejecutar un modelo de 95B en 2x R9700 (32 GB por tarjeta). La validación reportada incluye coincidencia token a token con una referencia PyTorch en los pesos originales, comparación byte a byte de 28.672 pesos de expertos con 0 discrepancias, y similitud coseno de 0,99997 en los logits de la cabeza MTP frente a una implementación en torch.

## Capacidades

- Generación de texto en modo chat, con plantilla de chat Mistral v15 y tokenizador derivado de `tekken.json` (`add_bos=1`).
- Razonamiento configurable por petición mediante `reasoning_effort` con tres niveles: `low`, `high` (por defecto) y `max`. La model card menciona etiquetas think asociadas a este modo.
- Soporte de tool calling / function calling, según la sección "Serve" de la model card.
- Capacidades de visión a través de la torre Pixtral incluida en el fichero, aunque la petición de imagen completa no se ha probado en una build de release.
- Decodificación especulativa con cabeza MTP de profundidad 3, con salida idéntica en modo greedy a la decodificación sin especulación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de agentes y razonamiento multi-paso: no documentado explícitamente en la model card.

## Casos de uso

- Servicio de chat con razonamiento ajustable: el modelo permite fijar `reasoning_effort` por petición (`low`, `high`, `max`), de modo que un mismo despliegue puede atender consultas rápidas con `low` y tareas complejas con `max`, útil en asistentes técnicos donde el coste por token importa.
- Generación de código asistida: la decodificación especulativa con MTP alcanza 105 tok/s en un solo stream en contenido de código (frente a 56-62 tok/s sin especulación) sobre 2x R9700, lo que lo hace adecuado para autocompletado y revisión de código en entornos de desarrollo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto configurados y KV cache de unos 9 KiB por token, puede analizar contratos, informes o repositorios completos en una sola sesión; el planificador estima que cabe una sesión de 1M de tokens, aunque no se ha ejecutado.
- Atención al cliente multi-turno: el soporte de tool calling y la ventana de contexto permiten mantener conversaciones largas con acceso a funciones externas (consulta de pedidos, estado de cuenta) sin perder el hilo.
- Despliegue en infraestructura AMD: es una de las pocas opciones documentadas para servir un MoE de 95B sobre GPUs RDNA4 (R9700) con ROCm, relevante para organizaciones con hardware AMD que quieren evitar CUDA.
- Evaluación de decodificación especulativa en producción: con aceptación de borradores MTP de 0,70/0,66/0,73 por posición y throughput agregado de 246 tok/s con 4 streams, sirve como banco de pruebas para técnicas de aceleración de inferencia.
- Análisis de imágenes (experimental): la torre Pixtral está incluida y validada frente a una referencia en torch, pero no se ha probado una petición de imagen completa en una build de release, por lo que solo es apto para pruebas preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta métricas de rendimiento del motor radiance sobre 2x R9700 (gfx1201, 210 W, TP 2, `placement: expert_tiered`, `host-pool-mib: 40960`, `max-num-seqs: 4`):

| Metrica | 2x R9700 |
|---|---|
| Prefill, 2K tokens | 5,5-5,7K tok/s |
| Prefill, 32K tokens | 4,3K tok/s |
| Decode sin especulación, 1 stream | 56-62 tok/s |
| Decode sin especulación, 4 streams agregados | ~190 tok/s |
| Decode con MTP 3, 1 stream, prosa | 75 tok/s |
| Decode con MTP 3, 1 stream, lista | 82 tok/s |
| Decode con MTP 3, 1 stream, código | 105 tok/s |
| Decode con MTP 3, 1 stream, repetitivo | 129 tok/s |
| Decode con MTP 3, 4 streams agregados | 246 tok/s |
| Aceptación MTP por posición (1, 2, 3) | 0,70 / 0,66 / 0,73 |

Memoria: ~31 GiB por tarjeta, con unos 20 GiB de expertos por rango en RAM del host. KV cache: ~9 KiB por token.

## Requisitos de hardware

- VRAM estimada: ~31 GiB por tarjeta en la configuración medida con 2x R9700 (32 GB cada una); el fichero completo ocupa 58,80 GiB, por lo que no cabe en una sola GPU de 32 GB sin descargar expertos a RAM del host.
- GPUs recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201, RDNA4) en TP 2, que es la única configuración medida. No hay datos para A100, H100 ni RTX 4090.
- Configuración de una sola tarjeta de 32 GB: no medida; se espera que requiera `expert_tiered` con la mayoría de expertos en RAM del host, y no se proporciona configuración.
- Opciones de despliegue: motor radiance (codeberg.org/StillDeadcode/radiance) con el plugin `mistrallarge5` de la PR #1394 (rama `hazyumps:mistrallarge5`, commit `7b321246` o posterior), obligatorio hasta que la PR se fusione. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 5,5-5,7K tok/s a 2K tokens y 4,3K tok/s a 32K; decode de 56-62 tok/s en un stream sin especulación y hasta 246 tok/s agregados con MTP 3 y 4 streams.
- Memoria del host: se recomienda fijar `host-pool-mib` explícitamente entre 32 y 40 GiB; en modo automático el pool resulta demasiado pequeño para los expertos y el arranque agota la memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-native (esta ficha) | 95B totales / 7B activos | 262.144 configurados; 1M estimado sin ejecutar | mistral-5-ecosystem-open-weight-license | Fichero `.rad` en Hugging Face; requiere radiance con PR #1394 | Conversión comunitaria para AMD RDNA4; incluye visión Pixtral y MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible en la información proporcionada | mistral-5-ecosystem-open-weight-license | Release oficial de Mistral en Hugging Face | Modelo base; esta conversión preserva sus bytes MXFP4 y BF16 |
| NemoChonk Flash | No disponible | No disponible | No disponible | No disponible | La model card indica que el plugin solo soporta Nano y rechaza la configuración de Flash hasta verificarla |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo en estado Preview: Mistral lo etiqueta como Preview, por lo que su comportamiento y estabilidad no están garantizados para producción.
- Motor no fusionado: requiere radiance desde la PR #1394, todavía abierta; hay que fijar el commit `7b321246` o posterior, lo que introduce riesgo de cambios incompatibles.
- Visión sin validar de extremo a extremo: la torre Pixtral está incluida y verificada frente a una referencia, pero no se ha probado una petición de imagen completa en una build de release.
- Una sola tarjeta sin medir: no hay mediciones ni configuración para ejecutar el modelo en una única GPU de 32 GB.
- Contexto de 1M no ejecutado: la longitud de 262.144 tokens es la configurada en la medición; la sesión de 1M solo cabe según la estimación del planificador y no se ha ejecutado.
- Soporte limitado a Nano: el plugin lee la configuración de NemoChonk Flash y la rechaza hasta que alguien pueda verificarla.
- Licencia restrictiva: la mistral-5-ecosystem-open-weight-license (etiquetada como `other`) impone condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Sesgos y alucinaciones: no hay información específica en la model card; al ser un modelo de 95B con modo de razonamiento, debe asumirse el riesgo habitual de alucinación y de sesgos del corpus de entrenamiento, no documentado aquí.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Dependencia de hardware concreto: las métricas solo aplican a 2x R9700 (gfx1201); el rendimiento en otras GPUs AMD o en NVIDIA no está documentado.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/fernlabs/nemochonk-nano-95b-a7b-preview-native
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR #1394 del plugin `mistrallarge5`: https://codeberg.org/StillDeadcode/radiance/pulls/1394
