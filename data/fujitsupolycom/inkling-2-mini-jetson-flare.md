# FujitsuPolycom/Inkling-2-Mini-Jetson-Flare

## Resumen

Inkling-2-Mini-Jetson-Flare es una preparación específica para hardware NVIDIA Jetson Orin del modelo base thinkingmachines/Inkling-2-Mini, publicada por FujitsuPolycom bajo licencia Apache 2.0. Se trata de un transformer multimodal (vision + texto) con arquitectura MoE y lazo iterativo (looped transformer) que ha sido cuantizado y reorganizado para ejecutarse nativamente en el runtime `flare` sin dependencias de Python ni PyTorch.

El modelo emplea cuantización ternaria QAD con escalas afines de 8 bits por experto (`b4b_10_u8s`), atención y visión en `Q4_0`, caché KV en grupo de 16 `K4V4` y decodificación especulativa DSpark con anillos `K4V8`. El objetivo es demostrar que un modelo multimodal de varios miles de millones de parámetros puede servir con inferencia multi-turno y contexto largo en una plataforma embebida de 8 GB de memoria unificada como la Jetson Orin Nano.

Su relevancia actual radica en que combina tres técnicas poco habituales en un mismo despliegue: cuantización ternaria de expertos MoE, caché KV comprimida de grupo 16 y decodificación especulativa con presupuesto de memoria estrictamente controlado. El repositorio ocupa 14,3 GB y se distribuye con variantes compartidas mediante deduplicación Xet/LFS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con lazo iterativo (looped-transformer); vision + texto |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | Hasta 91.100 tokens en `ga10b`, 80.000 en `@c2`, 116.500 en `@text-only` (con build de `flare` con `#1272` y `--memory-limit 0.95`); en `flare` estándar: 58.200, 51.300 y 85.000 tokens respectivamente |
| Tipos de cuantizacion | Expertos MoE en ternario QAD con escalas afines de 8 bits por experto (`b4b_10_u8s`); atención, visión y DSpark MTP en `Q4_0`; caché KV `K4V4` (grupo 16) y anillos draft `K4V8`; embebidos `Q4_0` con caché GPU de 16.384 ranuras |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados para el runtime `flare` del ecosistema Jetson (variantes `@ga10b`, `@c2`, `@text-only`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con lazo iterativo (looped-transformer) que combina un módulo de visión con una torre de texto, tal como indican las etiquetas `moe`, `looped-transformer` y `vision`. La versión publicada por FujitsuPolycom no introduce entrenamiento nuevo, sino un proceso de cuantización de flujo posentrenamiento (QAD) que comprime las escalas del MoE de `block_ptq1_0` en tablas afines de 8 bits por experto, con un error RMS relativo del 0,0829% sobre las 24 capas y una reducción de 182,20 MiB de VRAM residente. La atención se cuantiza en `Q4_0`, la caché KV del tronco usa grupos de 16 en `K4V4` (9,00 KiB por token frente a 12,50 KiB por token en `K4V8`, lo que reduce un 28,0% la huella de KV) y los anillos de borrador especulativo se mantienen en `K4V8`.

La decodificación especulativa se implementa mediante DSpark MTP con `D=3` por defecto en `ga10b` (hasta `D=5` en `text-only`). No se dispone de datos sobre el número total de tokens de entrenamiento, la composición del dataset original ni si se aplicó RLHF o DPO, ya que la model card de la publicación de FujitsuPolycom se centra exclusivamente en la adaptación y el rendimiento sobre Jetson.

## Capacidades

- Generación de texto multimodal (entrada image-text-to-text) con soporte de PNG, JPEG y WebP mediante data URI.
- Hasta 4 imágenes por petición con un límite de 4.096 parches en las variantes `ga10b` y `c2`.
- Razonamiento estructurado con niveles configurables de esfuerzo (`reasoning_effort` en la API compatible con OpenAI).
- Tool calling y function calling de estilo OpenAI.
- Reutilización de caché de prefijo en conversaciones multi-turno.
- Streaming de respuestas mediante SSE.
- Contexto largo verificado con NIAH (aguja en un pajar) hasta 73.800 tokens en `ga10b`, 70.900 en `@c2` y 120.800 en `@text-only`.
- Concurrencia de peticiones (`C=2`) en la variante `@c2` sin fugas de estado entre peticiones según la model card.
- Capacidad OCR verificada: 4 de 4 aciertos sobre las pruebas realizadas.

## Casos de uso

- Atención al cliente multimodal en el borde: el modelo permite adjuntar capturas o fotografías del producto y conversar con más de 70.000 tokens de contexto, lo que resulta adecuado para soportes técnicos que deben mantener el historial completo en una Jetson Orin Nano con 8 GB.
- OCR y extracción de documentos en dispositivos sin conexión: la variante `ga10b` procesa hasta 4 imágenes por petición con verificación NIAH y una latencia de 1,79 s por prueba OCR, lo que encaja en flujos de digitalización de facturas o tickets en entornos sin nube.
- Asistente programador local con contexto largo: la variante `@text-only` ofrece 116.500 tokens de contexto y 63,6 tok/s de decodificación con `D=5`, suficiente para trabajar sobre repositorios medianos en un equipo de desarrollo o laboratorio sin acceso externo.
- Robótica y automatización industrial: la integración con la base de inferencia `flare` sin Python permite embeber el modelo en controladores Jetson AGX Orin o Nano para interpretar órdenes en lenguaje natural y descripciones visuales del entorno.
- Análisis documental en campo (agrícola, logístico, sanitario): las 4.096 restricciones de parche y la concurrencia `C=2` permiten atender varias estaciones o consultas simultáneas con un bajo consumo (13,1 W en reposo tras la suite de pruebas).
- Servidor interno compatible con OpenAI: la API expuesta (`Inkling-2-Mini`) permite migrar clientes existentes que usan el protocolo OpenAI (chat completions, streaming, tool calling, visión) a un despliegue local con licencia Apache 2.0.
- Evaluación de long-context en entornos de investigación: las tres variantes (`ga10b`, `@c2`, `@text-only`) y los presupuestos de memoria configurables permiten estudiar el impacto de la compresión `K4V4` y de la decodificación especulativa DSpark sobre la perplejidad y la calidad de recuperación.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones sobre Jetson Orin Nano Super 8 GB (`SM87`, 8 SM, prefilling por fragmentos de 2.048 tokens, `T=1.0` en decodificación con 0 bloqueos de NVMe). No se dispone de resultados en MMLU, HumanEval, GSM8K u otros benchmarks académicos en la información proporcionada.

| Variante | Prefill frío | Decodificación | Contexto máximo (KV) |
|---|---|---|---|
| `ga10b` (visión + texto, `C=1`) | 783 tok/s (2K), 773 (8K), 671 (16K) | 49,3 tok/s (`D=3`) | 91.100 tokens |
| `c2` (visión + texto, `C=2`) | 783 tok/s (2K), 773 (8K), 671 (16K) | 55,9 (`C=1`), 63,3 agregado (`C=2`) | 80.000 tokens |
| `text-only` | 783 tok/s (2K), 773 (8K), 671 (16K) | 63,6 tok/s (`D=5`) | 116.500 tokens |

Resultados adicionales reportados:

| Métrica | Resultado |
|---|---|
| NIAH (recuperación en contexto largo) | 73,8K PASS en `ga10b`, 70,9K PASS en `c2`, 120,8K PASS en `text-only` |
| OCR | 4 de 4 aciertos (1,79 s) |
| Perplejidad (evaluación 50 prompts, 21K+ tokens) | 1,346 frente a 1,361 de la configuración `K4V8 + FP16-scale` |
| Concordancia semántica top-1 primer token | 98% frente a la configuración sin compresión adicional |
| Reducción de lecturas NVMe | Entre 70% y 91% |
| Consumo en reposo (`VDD_IN`) | 13,1 W |
| Arranque en frío | 7,5 a 8,4 s |

Huella de VRAM por variante: 6,07 GiB en `ga10b`, 6,08 GiB en `c2` y 5,88 GiB en `text-only`. Descarga aproximada de 6,2 GiB en SSD NVMe local, aunque el repositorio completo ocupa 14,3 GB.

## Requisitos de hardware

- Jetson Orin Nano 8 GB (`SM87` / `ga10b`) con 8 SM y perfil `MAXN_SUPER` recomendado; la imagen `local-inference-lab/jetson-orin-slim` proporciona 7.940 MiB de RAM unificada.
- Jetson AGX Orin de 32 GB o 64 GB compatible con JetPack estándar.
- VRAM necesaria: 6,07 GiB (`ga10b`), 6,08 GiB (`c2`) o 5,88 GiB (`text-only`).
- Almacenamiento NVMe local obligatorio (evitar microSD o recursos de red para las tablas de embebidos descargadas a disco).
- Runtime `flare` versión `651d2b764989` o posterior. Se recomienda un build con el parche `#1272` de recorte de heap para ampliar la caché KV hasta 91.100 tokens con `--memory-limit 0.95`.
- Antes del arranque en Orin Nano 8 GB hay que vaciar las cachés de página del kernel (`sync && echo 3 > /proc/sys/vm/drop_caches`) para liberar memoria.
- Parámetros recomendados: `--kv-cache-limit memory --kv-cache-extend off --embedding-table-storage disk --embedding-table-cache-size 0 --mtp-draft-tokens 3 --no-mtp-adaptive-verification`.
- Opciones de despliegue: exclusivamente el CLI `flare` y su servidor HTTP compatible con OpenAI; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta preparación.
- No cabe en GPU de consumo estándar (RTX 4090, etc.) porque los pesos están empaquetados para el backend `flare` sobre `SM87`; no se documenta portabilidad a otros backends.
- Throughput y latencia según la tabla anterior: hasta 783 tok/s en prefill de 2K y hasta 63,6 tok/s de decodificación en `text-only`.

## Comparativa con modelos similares

No se han proporcionado modelos directamente equiparables a esta preparación en la información disponible. La comparación más cercana es con el modelo base sin cuantizar y con las variantes entre sí:

| Modelo | Contexto | Calidad / rendimiento | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (base) | No disponible | Perplejidad de referencia 1,361 en la evaluación del autor | No indicada en la información | Requiere cuantización para Jetson |
| Inkling-2-Mini-Jetson-Flare `ga10b` | 91.100 tokens | Prefill 783 tok/s, decodificación 49,3 tok/s, 4/4 OCR | Apache 2.0 | Visión + texto, `C=1` |
| Inkling-2-Mini-Jetson-Flare `@c2` | 80.000 tokens | Decodificación 63,3 tok/s agregado con `C=2` | Apache 2.0 | Concurrencia de 2 |
| Inkling-2-Mini-Jetson-Flare `@text-only` | 116.500 tokens | Decodificación 63,6 tok/s (`D=5`) | Apache 2.0 | Sin visión, mayor contexto |

Para alternativas de la misma categoría (MoE multimodal ej. Ginlov/MPT-30B-Vision, Gemma 3n, Qwen2.5-VL) no hay datos en la información proporcionada que permitan una comparación numérica rigurosa.

## Limitaciones y advertencias

- Los parámetros totales y activos del modelo no están documentados en la ficha del repositorio.
- Los idiomas soportados no están especificados; la calidad fuera del inglés no está verificada.
- La ejecución está atada al runtime `flare` y al backend `SM87`/`ga10b`; no existe detalle de portabilidad a GPUs discretas ni a otros frameworks de inferencia.
- Las cifras de herramientas (`--memory-limit -200M`, `--kv-cache-limit memory`, etc.) implican un ajuste fino de memoria muy sensible: cualquier incremento de concurrencia o de contexto puede provocar fallos de asignación si no hay suficiente memoria unificada.
- La decodificación especulativa DSpark se desactiva con verificación adaptativa (`--no-mtp-adaptive-verification`); en entornos de producción conviene monitorizar la tasa de aceptación, no reportada.
- Riesgo de alucinación característico de modelos de lenguaje de varios miles de millones de parámetros y de cuantización ternaria agresiva; no hay evaluación de seguridad o sesgos en la información proporcionada.
- Se recomienda la variante `@text-only` para aplicaciones exclusivamente textuales: reduce la VRAM a 5,88 GiB y aumenta el contexto a 116.500 tokens.
- El repositorio ocupa 14,3 GB aunque la descarga efectiva sea de 6,2 GiB; conviene reservar espacio en NVMe para la deduplicación Xet/LFS.
- La fecha de creación es del 20 de diciembre de 2026 y la de actualización del 27 de diciembre de 2026; es un artefacto muy reciente con 0 descargas y 0 likes en el momento de la consulta.
- El modelo base `thinkingmachines/Inkling-2-Mini` no tiene licencia indicada en la información disponible; aunque esta preparación declare Apache 2.0, los términos del modelo original deberían revisarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FujitsuPolycom/Inkling-2-Mini-Jetson-Flare
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime `flare`: no disponible en la información (referencia interna a `flare` con commit `651d2b764989`)
- Parche `#1272` de recorte de heap de `flare`: no disponible
- Imagen de sistema recomendada: `local-inference-lab/jetson-orin-slim` (no se proporciona URL directa)
- Hugging Face Xet/LFS: no se proporciona URL específica
- FijiitsuPolycom `publisher.json` en la rama `main` del repositorio
