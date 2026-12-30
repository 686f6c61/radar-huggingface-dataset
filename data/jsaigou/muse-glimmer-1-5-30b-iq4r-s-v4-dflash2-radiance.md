# jsaigou/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance es una conversión cuantizada del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta, publicada por el usuario jsaigou. Consiste en un contenedor único con extensión `.rad` para el motor de inferencia Radiance, que incluye el transformer denso, el codificador de visión y un drafter especulativo DFlash2 de unos 2,8B, todo empaquetado en un fichero de 16,60 GiB (17.835.544.576 bytes).

La cuantización aplicada, denominada IQ4R-S-V4, reduce el tronco de 30B a 4 bits mediante un esquema de trellis rotado; la cabeza de salida y la torre de visión se mantienen en int8, mientras que los embeddings permanecen en BF16. Esta compresión permite ejecutar un modelo con ventana de contexto de 1M tokens en hardware de memoria unificada como AMD Strix Halo (gfx1151) con 128 GB.

Su relevancia radica en que combina decodificación especulativa (DFlash2), visión y razonamiento con niveles de effort configurables (`low`, `medium`, `high`, `xhigh`), ofreciendo velocidades de 58–111 tok/s en un solo flujo sobre hardware consumer de gama alta. El modelo se publica bajo licencia Apache 2.0 con la política de uso de Meta (`USAGE_POLICY.md`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (39 capas con atención de ventana deslizante de 2.048 y 13 de atención completa; 32 cabezas Q / 2 KV, head_dim 128) + encoder de visión + drafter DFlash2 de bloques |
| Parametros totales | 29,6B (tronco) + ~2,8B (drafter); ~32,4B en total |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Tronco en IQ4R-S-V4 (4 bits, trellis rotado con FWHT de 128, tcq=16, code=mad), atencion U4, MLP U3; `output.weight` en int8 con escala bf16 por fila/128; torre de visión y adaptador en int8; embeddings en BF16; drafter en U3 y cabeza draft a 2 bits (U2 + u8 zero-point) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (sujeta además a `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Contenedor propio `.rad` para Radiance 2.14.0 (1.261 tensores); safetensors BF16 en el checkpoint base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con 52 capas: 39 emplean atención de ventana deslizante de 2.048 tokens y 13 atención completa, con 32 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128 y vocabulario de 202.048 entradas. Incluye un codificador de visión para entrada de imagen y un drafter DFlash2 específico de 5 capas (bloque de tamaño 16, selector rank/topk y cabeza draft a 2 bits) que habilita decodificación especulativa.

La conversión a Radiance 2.14.0 se realizó con `rad-convert` y la receta `muse15-iq4r-s-v4-i8head.recipe`, extendida con una regla int8 para `output.weight` compartida con el drafter (`logits_gemm_i8`). No se dispuso de hessianos de calibración (`CALIB` vacío), por lo que las reglas GPTQ trellis recurren a redondeo al más cercano, comportamiento análogo al del resto de reglas de atención y drafter. El contenedor se reconstruyó con `rad-convert --reuse`, sustituyendo la plantilla de chat por la oficial de Meta (`chat_template.jinja`, 17.033 bytes); los 1.261 tensores de pesos no cambiaron.

No hay información en la documentación disponible sobre la composición del dataset de entrenamiento, número de tokens vistos ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multirrespecto con plantilla oficial de chat de Meta.
- Entrada multimodal de imagen y texto (`image-text-to-text`); la entrada de vídeo existe pero no fue probada en el hardware de validación.
- Razonamiento configurable mediante niveles de effort: `low`, `medium`, `high` y `xhigh` (valores `none`/`minimal` mapean al nivel más bajo de la plantilla).
- Decodificación especulativa con drafter DFlash2 integrado en el contenedor, con ventana adaptativa y acoplamiento activables.
- Contexto extenso de hasta 1.048.576 tokens con caché KV cuantizada en int8.
- Concurrencia mediante múltiples secuencias (`max-num-seqs`), validado hasta 8 flujos simultáneos.
- Muestreo recomendado por Meta: temperatura 1.0, top-p 0.95, top-k 64; no se recomienda temperatura 0 por deterioro del razonamiento.
- Capacidades de tool calling y matemáticas no documentadas explícitamente en la model card, aunque se menciona una evaluación de 24 ítems que cubre GSM8K, selección múltiple y llamadas a herramientas.

## Casos de uso

- Generación de código en flujos de desarrollo: con ~58–70 tok/s en código a un solo flujo sobre Strix Halo y soporte de contexto de 1M tokens, el modelo puede mantener sesiones largas con repositorios extensos en contexto.
- Procesamiento de documentos con imágenes: al combinar torre de visión int8 y pipeline `image-text-to-text`, es apto para extracción de campos de facturas, informes o capturas manteniendo el contexto documental completo en una única ventana.
- Salida estructurada JSON en pipelines de integración: con ~87–111 tok/s medidos en generación de JSON, sirve para tareas de extracción y transformación en servicios backend con baja latencia.
- Atención al cliente multi-turno: la ventana de 1M tokens y el modo conversacional permiten mantener historiales extensos y adjuntos de imagen en un mismo hilo.
- Servicio concurrente con vLLM/Radiance en servidor de memoria unificada: a 4×1M tokens alcanza ~30–33 tok/s por flujo (~90 tok/s agregados), útil para carga multiusuario moderada.
- Razonamiento con esfuerzo controlado: en tareas que requieren más cómputo, fijar `reasoning-effort` en `high` o `xhigh` permite escalar calidad sin cambiar de modelo, mientras que `low` mantiene la latencia baja para tareas simples.
- Evaluación local en hardware AMD Strix Halo: es una de las pocas conversiones validadas para gfx1151, lo que la convierte en referencia para prototipado en equipos de escritorio/workstation de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona únicamente una evaluación propia de 24 ítems (GSM8K, selección múltiple y llamadas a herramientas) que igualó al conversión IQ8R del mismo checkpoint, sin cifras detalladas.

Rendimiento medido en AMD Strix Halo (gfx1151, 128 GB, `reasoning_effort=low`, 128 tokens de respuesta, adaptive 15 + coupler, KV i8):

| Escenario | Velocidad observada |
|---|---|
| Un flujo, código | ~58–70 tok/s |
| Un flujo, JSON | ~87–111 tok/s |
| Un flujo, prosa | ~31–36 tok/s |
| 4 flujos concurrentes a 1M contexto | ~30–33 tok/s por flujo (~90 tok/s agregados) |
| 8 flujos concurrentes a 8×262K | ~22–27 tok/s por flujo (~110–120 tok/s agregados) |

## Requisitos de hardware

- VRAM/memoria: contenedor de 16,60 GiB; el motor reportó 26,77 GiB de memoria a 2×1M de contexto y 40,13 GiB a 4×1M, más 4,33 GiB de pool fijado en RAM host (embeddings, torre de visión int8 y drafter).
- Hardware validado: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, ejecutando Radiance 2.14.0 con `RADIANCE_KERNELS=libhalo,libref,spechub`.
- GPU recomendadas: en la información disponible solo se documenta gfx1151; no hay datos de ejecución en NVIDIA (A100, H100, RTX 4090) ni en Apple Silicon.
- Ajuste en GPU consumer: el tamaño de 16,60 GiB hace viable su carga en GPUs con 24 GB o superior, aunque no se confirma compatibilidad de Radiance fuera de gfx1151.
- Opciones de despliegue: Radiance (upstream 2.14.0, fork `strix-halo-2x-r3`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Configuración recomendada: `num-speculative-tokens` 15 (o 7) para mantener `n+1` potencia de dos en el drafter de bloques, `draft-window: adaptive`, `draft-coupling: on`, `vision-tower-placement: ram`, `kv-cache-dtype: i8`, `max-model-len` 1048576, `max-num-seqs` 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware validado | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B IQ4R-S-V4 (este contenedor) | 29,6B + 2,8B drafter | 1M | `.rad` (Radiance) | AMD gfx1151 | Apache 2.0 + política de Meta |
| Muse-Glimmer-1.5-30B (base BF16) | 29,6B + 2,8B drifter | 1M | safetensors (12 shards, 59,6 GB) | no disponible | Apache 2.0 + política de Meta |
| Muse-Glimmer-1.5-30B IQ8R | 29,6B | 1M | `.rad` | no disponible | Apache 2.0 + política de Meta |
| Otras alternativas de ~30B multimodal | no disponibles en la información | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización de 4 bits del tronco es un compromiso tamaño/velocidad sin hessianos de calibración; el redondeo al más cercano en reglas GPTQ trellis puede introducir degradaciones no cuantificadas.
- La validación amplia de benchmarks y divergencia KL sobre este contenedor es limitada: solo existe una evaluación de 24 ítems que iguala al conversión IQ8R.
- Entrada de vídeo no probada en gfx1151; solo se verificó entrada de imagen.
- El uso comercial está autorizado por Apache 2.0, pero se aplica además la política de uso de Meta (`USAGE_POLICY.md`), que puede contener restricciones adicionales no detalladas en el repositorio.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de usuarios y pruebas independientes muy reducido.
- Radiance es un motor no estándar; el contenedor `.rad` no es interoperable con vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos en la información proporcionada.
- La plantilla de chat por defecto utiliza `xhigh` como nivel de esfuerzo de razonamiento; el autor recomienda fijar explícitamente un valor (usó `medium`) para evitar latencias altas inesperadas.
- `num-speculative-tokens` debe respetar que `n+1` sea potencia de dos (7 o 15) por el diseño del drafter de bloques; configuraciones fijas fueron más lentas que la ventana adaptativa en gfx1151.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsaigou/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
