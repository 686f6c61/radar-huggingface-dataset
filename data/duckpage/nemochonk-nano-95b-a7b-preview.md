# duckpage/nemochonk-nano-95b-a7b-preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI y convertido por el usuario duckpage para el motor de inferencia Malleus, orientado a APUs AMD con arquitecturas RDNA 3.5 (gfx1150 / gfx1151) y gfx90c. El modelo combina un backbone híbrido de 40 bloques con capas Gated DeltaProduct y atención MQA dispersa, con una torre de visión de 30 capas, lo que le permite procesar tanto texto como imágenes en un único pipeline image-text-to-text.

Con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token, el modelo emplea 512 expertos enrutados con top-10 y un experto compartido, alcanzando una ventana de contexto nativa de 1.048.576 posiciones. La conversión de duckpage distribuye los pesos en cuantización MXFP4 para los expertos enrutados (sin recuantizar, para preservar la precisión original) y MLS4/MLS8 GPTQ-calibrada para las capas densas, ofreciendo dos variantes: una completa (`mls4-mls8`) y otra con expertos en bandas de 3 bits (`mlsb3-mls8`) pensada para encajar en memoria reducida.

La relevancia actual de esta publicación radica en que demuestra que un modelo de 95B con contexto de 1M puede ejecutarse en hardware AMD de consumo y en APUs de gama alta, con un rendimiento medido en tareas de agente idéntico al del despliegue oficial en OpenRouter (98,6 en `bench/agent/famulus-reminders`), lo que abre la puerta a despliegue local de agentes multimodales de gran contexto sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 bloques con Gated DeltaProduct (3 pasos por token) o MQA dispersa (8 capas), FFN densa o MoE latente |
| Parametros totales | 95,2 B |
| Parametros activos | ~6,7 B por token |
| Longitud de contexto | 1 048 576 posiciones (nativo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados nativos), MLS4 y MLS8 GPTQ-calibrada (capas densas y head), MLSB3 en bandas (variante `mlsb3-mls8`) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | `.malleus` (formato propio del motor Malleus) |
| Tamano del repo | 110,3 GB |
| Tamano de archivos | 59 909 989 728 bytes (`mls4-mls8`) y 50 397 317 600 bytes (`mlsb3-mls8`) |
| Vocabulario | 262 144 tokens (Tekken v15) |
| Dimension oculta | 3072 |
| Atencion | 16 cabezas Q, 1 cabeza KV de 256, sin codificacion posicional; indexer 4 x 128, top 2048 claves |
| MoE | 512 expertos, top-10, latente 768, hidden de experto 4096, 1 experto compartido |
| Streams residuales | 3 streams residuales anchos |
| Torre de vision | 30 capas, MLS8 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Motor de inferencia | Malleus v0.3.3 o superior |

## Arquitectura y entrenamiento

El backbone de NemoChonk-Nano es un transformer híbrido de 40 bloques que alterna dos tipos de capa de atención: Gated DeltaProduct (con 3 pasos por token) y MQA dispersa (en 8 de las capas). La atención MQA utiliza 16 cabezas de query, una única cabeza KV de dimensión 256, y prescinde por completo de codificación posicional, apoyándose en un indexer de 4 x 128 que selecciona las 2048 claves más relevantes por token. Cada bloque alimenta una FFN que puede ser densa o un MoE latente con 512 expertos enrutados (top-10) más un experto compartido, con latente de dimensión 768 y hidden por experto de 4096. El modelo también incorpora 3 streams residuales anchos, una elección de diseño que aumenta la capacidad efectiva del contexto largo sin multiplicar los parámetros activos.

El vocabulario es de 262 144 tokens (Tekken v15) y el hidden de 3072. La ventana nativa es de 1 048 576 posiciones. La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos no están disponibles en la información proporcionada. La conversión de duckpage no altera los pesos originales sino que los reorganiza en formatos optimizados para RDNA 3.5: los expertos enrutados se mantienen en MXFP4 nativo (sin recuantizar, para no añadir un segundo error de 4 bits al de la release), 328 capas densas se recalibran con GPTQ en MLS4 y se añade una copia MLS8 que lee el prompt, además de una head MTP (una capa) verificada bit-exacta frente al paso serial. La variante `mlsb3-mls8` reordena los expertos por uso con las filas del router y separa los 128 expertos más usados (MXFP4) de los 384 restantes (MLS3, códigos de 3 bits con escala fp16 cada 128 sobre entradas rotadas con Hadamard), manteniendo la misma función computada.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imágenes como partes `image_url` a través de la API compatible con OpenAI.
- Razonamiento: el modo de razonamiento está siempre activo; `reasoning_effort` acepta `low`, `high` (por defecto) o `max`; `enable_thinking: false` no lo desactiva.
- Procesamiento de imagen: lectura de texto impreso, identificación de formas, colores y orden en las imágenes.
- Contexto largo nativo de 1 048 576 posiciones, con recuperación de información verificada (needle-in-a-haystack) a 9K, 35K y 135K tokens.
- Capacidad de agente y razonamiento multi-paso: evaluado en la tarea `famulus-reminders` con `reasoning_effort` alto.
- Decodificacion especulativa de un token mediante la head MTP incluida en el archivo de pesos.
- No se menciona soporte explícito de tool calling ni function calling en la información proporcionada.
- Capacidades multilingües: idiomas soportados no disponibles en la información proporcionada.
- La speed del vision encoder es 1,6 s por imagen de 900x600 en gfx1150.

## Casos de uso

- Agente local de recordatorios y tareas programadas: ejecutar `famulus-reminders` o tareas análogas en local con el modo de razonamiento `high`, aprovechando que el modelo obtiene el mismo 98,6 que el despliegue oficial en OpenRouter y sin depender de la nube.
- Análisis de documentos extensos con imágenes: procesar manuales, informes o expedientes de hasta 1M de tokens combinando texto e imágenes (por ejemplo, capturas de pantalla o páginas escaneadas), con recuperación de hechos verificada hasta 135K tokens en las pruebas del autor.
- Asistente multimodal de atenção al cliente: gestionar conversaciones multi-turno con contexto de 1M posiciones y capacidad de interpretar imágenes adjuntas (recibos, capturas, fotos de producto) a través de la API compatible con OpenAI que expone Malleus.
- Clasificación y extracción de información sobre documentos gráficos: leer texto impreso, identificar formas, colores y orden en imágenes, adecuado para tareas de digitalización, control de calidad o verificación documental en entornos de escritorio AMD.
- Orquestación de agentes en hardware de consumo: desplegar flujos de razonamiento multi-paso y encadenar varias consultas con el mismo modelo cuantizado, manteniendo dentro del presupuesto de memoria de un APU Radeon 890M (96 GB) hasta 409.600 tokens en vivo (~59,7 GiB).
- Prototipado e investigación en modelos MoE de gran tamaño: estudiar el comportamiento de cuantizaciones MXFP4, MLS4/MLS8 y MLSB3 sobre un modelo de 95B activando solo ~6,7B por token, y comparar la fidelidad de token frente a la release original (last-token top-1 20/20).
- Inferencia de contexto largo en hardware gfx90c con memoria limitada: usar la variante `mlsb3-mls8` (50,4 GB) cuando la `mls4-mls8` (~57 GB de pesos) no encaja en una máquina gfx90c de 61 GB con contexto largo, aceptando una menor velocidad de prefill.

## Benchmarks y rendimiento

Datos del autor para `mls4-mls8` en gfx1150 (Radeon 890M, 96 GB) con Malleus v0.3.3 y `malleus bench --chunk 2048`:

| Profundidad de contexto | Prefill | Decode |
|---|---|---|
| 8K | 330 tok/s | 16,4 tok/s |
| 32K | 270 tok/s | 16,1 tok/s |
| 128K | 178 tok/s | 13,7 tok/s |

Comparativa `mls4-mls8` frente a `mlsb3-mls8` en gfx1150 (`malleus bench --chunk 8192`, build de la issue #382, intercalado):

| Metric | `mls4-mls8` | `mlsb3-mls8` |
|---|---|---|
| Prefill 8K | 409 tok/s | 265 tok/s |
| Prefill 128K | 247 tok/s | 188 tok/s |
| Decode 8K | 17,5 tok/s | 17,1 tok/s |
| Decode 128K | 16,2 tok/s | 16,1 tok/s |

Otros resultados medidos por el autor:

| Metric | Valor |
|---|---|
| Agent task (`famulus-reminders`, reasoning `high`) | 98,6 (misma puntuación que el despliegue en OpenRouter, mismo único caso fallido) |
| Recall at depth (needle, 10/50/90 %) | 3/3 a 9K, 35K y 135K tokens |
| Vision frente a referencia torch f32 | Error relativo 6,0 %, coseno medio 0,998 (referencia en bf16: 11,2 %, 0,995) |
| Memoria viva en dispositivo a 409.600 tokens | 59,7 GiB |
| Token level (`malleus golden`, 20 prompts) | Last-token top-1 20/20; all-position argmax 89,07 % en prompt, 81,24 % en decode |
| All-position argmax `mlsb3-mls8` | 612/741 prompt (653 en `mls4-mls8`), 613/741 decode (601 en `mls4-mls8`); peor KL 0,017 y 0,023 (0,005 y 0,024) |
| Bits por peso de experto (banda MLSB3) | 3,41 |
| Ahorro de memoria `mlsb3-mls8` | 9,5 GB menos que `mls4-mls8` |
| Tokens enrutados que caen en la banda MXFP4 | 72 % (en calibración) |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM / memoria para `mls4-mls8`: ~57 GB de pesos en disco (59,9 GB de archivo) y 59,7 GiB vivos en dispositivo con 409.600 tokens de contexto.
- VRAM / memoria para `mlsb3-mls8`: 50,4 GB de archivo, 9,5 GB menos que la variante `mls4-mls8`, pensada para máquinas gfx90c con ~61 GB de memoria.
- GPUs compatibles: AMD gfx1150 (Radeon 890M, 96 GB; medido), gfx1151 (no medido), gfx90c (no medido para la variante banded; la `mls4-mls8` no cabe con contexto largo en una máquina de 61 GB).
- Consumer GPU: sí, cabe en una Radeon 890M con 96 GB (APU gfx1150). gfx1151 y gfx90c no tienen mediciones publicadas; en gfx90c la `mls4-mls8` no encaja con contexto largo.
- Opciones de despliegue: motor Malleus v0.3.3 o posterior (`mls4-mls8`); la variante `mlsb3-mls8` requiere Malleus con soporte de NemoChonk banded (issue #382), no incluido en release todavía; v0.3.4 y anteriores no la cargan. API compatible con OpenAI para enviar imágenes como `image_url`.
- Latencia / throughput: prefill 330 tok/s (8K) y 178 tok/s (128K); decode 16,4 tok/s (8K) y 13,7 tok/s (128K) en `mls4-mls8` sobre gfx1150. Visión: 1,6 s por imagen 900x600 en gfx1150.
- No hay datos de requisitos para GPU NVIDIA (A100, H100, RTX 4090) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckpage/nemochonk-nano-95b-a7b-preview (`mls4-mls8`) | 95,2 B totales, ~6,7 B activos | 1 048 576 | 98,6 en `famulus-reminders`; decode 16,4 tok/s en gfx1150 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (0 descargas, 0 likes en el momento de consulta) |
| duckpage/nemochonk-nano-95b-a7b-preview (`mlsb3-mls8`) | 95,2 B totales, ~6,7 B activos | 1 048 576 | 98,6 en `famulus-reminders`; decode 16,1-17,1 tok/s en gfx1150 | Mistral 5 Ecosystem Open-Weight License | Hugging Face; requiere build no publicado (issue #382) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales, ~6,7 B activos | 1 048 576 | Desplegado en OpenRouter; misma puntuación 98,6 que las conversiones | Mistral 5 Ecosystem Open-Weight License | Hugging Face y OpenRouter |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo razona siempre y el modo `enable_thinking: false` no lo desactiva, lo que puede aumentar el coste por consulta.
- Contexto: la ventana es de 1.048.576 posiciones, pero la medición de needle-in-a-haystack solo cubre hasta 135K tokens; el comportamiento más allá no está verificado en la información disponible.
- Idioma: no se especifican idiomas soportados; se desconoce el rendimiento en castellano.
- Licencia: Mistral 5 Ecosystem Open-Weight License; la model card indica que se debe conservar la licencia y la atribución con cada copia. El texto de la card se corta en "Serving the model to third parties as a service, or using it in a", por lo que las restricciones exactas sobre uso como servicio y uso comercial completo deben consultarse en `LICENSE.md` del repositorio.
- Producción: la variante `mlsb3-mls8` no se puede cargar con Malleus v0.3.4 ni anteriores (requiere la issue #382, aún sin release); en gfx1150 y gfx1151 la variante recomendada es `mls4-mls8` porque los expertos en bandas corren en kernels SIMD en vez de en los matrix cores.
- Compatibilidad: gfx1151 y gfx90c no están medidos; la variante `mls4-mls8` no cabe con contexto largo en una máquina gfx90c de 61 GB.
- Reputación del repo: en el momento de la consulta el modelo tiene 0 descargas y 0 likes, y su primera creación es del 18 de diciembre de 2026, con última actualización del 23 de diciembre de 2026; no es un despliegue ampliamente validado por la comunidad.
- Herramientas: no se documenta soporte de tool calling ni function calling, lo que condiciona la implementación de agentes que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/nemochonk-nano-95b-a7b-preview
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Malleus (repositorio): https://github.com/duckpage/malleus
- Release de Malleus v0.3.3: https://github.com/duckpage/malleus/releases/tag/v0.3.3
- Issue #382 de Malleus (soporte banded NemoChonk): https://github.com/duckpage/malleus/issues/382
- Archivo de licencia: `LICENSE.md` en el repositorio de Hugging Face
