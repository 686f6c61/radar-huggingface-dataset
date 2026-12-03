# ericlewis/herb-omni-v3

## Resumen

Herb-Omni v3 es un modelo multimodal de decisión "system-one" desarrollado por ericlewis. Se construye sobre el backbone de texto congelado `ericlewis/herb-150m` (v1.1.4) y añade fusión multimodal "early-inline": inserta tokens de media directamente en los placeholders `<key>` del backbone de texto. Integra visión mediante `google/siglip2-base-patch16-naflex` y audio mediante `mispeech/dasheng-base`, cada uno con su propio adaptador LoRA con compuerta aislada.

El modelo no genera texto: emite decisiones y cajas delimitadoras directamente, con cero tokens generados. Resuelve tareas de paridad texto, clasificación sobre imágenes reales, decisiones sobre audio y localización visual 2D por referencia cruzada (cross-reference visual grounding). Su relevancia radica en que ofrece un pipeline any-to-any de baja latencia (del orden de 8-43 ms por consulta) con licencia Apache-2.0 y pesos publicados en safetensors.

Cuenta con 328.322.800 parámetros totales y un repositorio de 0,7 GB. Está pensado para escenarios de decisión multimodal en tiempo real más que para generación de lenguaje, y mantiene una paridad de texto casi exacta (diferencia de 0,0019-0,0027) frente al modelo base de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con fusión early-inline; backbone de texto UltraBERT-150M congelado + adaptadores LoRA y cabecera SpatialBoxHeadV3 |
| Parametros totales | 328.322.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de texto congelado (`ericlewis/herb-150m`, v1.1.4) con fusión "early-inline": los tokens de media se insertan de forma nativa en los placeholders `<key>` dentro del backbone de texto. La visión se procesa con `SigLIP2-NaFlex` y el audio con `Dasheng-Base`. Sobre esta base se montan tres adaptadores LoRA con compuerta aislada: `vision_lora` (Wave 3.5), `audio_decision_lora` (v1) y `box_lora`, además de la cabecera `SpatialBoxHeadV3` (`box_head_version=3`, `box_head_dim=256`) que emplea mapas de similitud por referencia cruzada y una ventana de pico FWHM adaptativa para la localización visual.

Cada adaptador de modalidad se activa estrictamente sobre su modalidad, de modo que las decisiones solo de texto mantienen una paridad de 0,0019-0,0027 frente a `herb-150m` v1.1.4 sin interferencia entre modalidades. El modelo es del tipo "system-one": produce respuestas directas sin cadena de razonamiento generada (cero tokens generados). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisiones solo de texto con paridad casi exacta respecto al backbone `herb-150m` v1.1.4.
- Visión de mundo real: clasificación y decisión sobre imágenes (mejora de +27,3 pp frente a imágenes en blanco en la demo de 11 pares).
- Audio nativo: decisiones sobre audio con +45,8 pp de mejora frente a silencio a 12,4 ms de latencia mediana.
- Localización visual 2D por referencia cruzada (cross-reference visual grounding): localiza un objeto del ejemplar dentro de la escena.
- Detección de objetos y grounding visual mediante `SpatialBoxHeadV3`, con salida de cajas (mIoU, Acc@50, Acc@75).
- Salida estructurada mediante API HTTP (`POST /v1/systemone`) con tipos de pregunta como `box` y `choice`.
- Capacidades multilingües: limitadas a inglés (`en`).
- Sin modo de razonamiento generativo ni generación de texto libre.

## Casos de uso

- Localización visual por referencia cruzada: dado un ejemplar y una escena, el modelo devuelve la caja del objeto correspondiente en la escena; adecuado para búsqueda visual y organización de catálogos por imagen de referencia.
- Verificación de presencia de objetos en imágenes: usar preguntas de tipo `choice` sobre escenas reales para decidir si un objeto aparece, con latencia de pocos milisegundos.
- Clasificación y decisión sobre audio en tiempo real: con 12,4 ms de latencia mediana, encaja en pipelines de monitorización o filtrado de audio donde se necesita una decisión por fragmento.
- Control de calidad visual en producción: comparar imágenes reales frente a referencias para detectar anomalías o desviaciones mediante decisiones binarias o de elección.
- Enrutamiento multimodal de bajo coste: como primera etapa "system-one" que decide entre modalidades o categorías antes de invocar modelos generativos más caros.
- Detección de objetos ligeros en el borde: con 328 M de parámetros y pesos en safetensors de 0,7 GB, puede desplegarse en entornos con recursos limitados para grounding simple.
- Automatización de anotación asistida: generar cajas candidatas a partir de un ejemplar para acelerar el etiquetado de datasets de detección.

## Benchmarks y rendimiento

Resultados medidos en vivo sobre HTTP `/v1/systemone` (certificación Rust `044bdd2`, NVIDIA GB10 CUDA, 415+ pruebas, 0 errores, cero tokens generados):

| Suite | Rust HTTP `044bdd2` (rc1) | Referencia Python `51c1318` | Latencia mediana | Veredicto |
|---|---|---|---|---|
| Solo texto (`ex418` + `choice`) | diff 0,0019-0,0027 vs AWS L4 v1.1.4 | 0,0000 (misma GPU) | 8,4-9,8 ms | PASS |
| Visión mundo real (11 pares) | 63,6 % real vs 36,4 % en blanco (+27,3 pp) | 72,7 % (+18,2 pp) | — | PASS |
| Audio sellado (48/48, 0 errores) | 87,5 % real vs 41,7 % silencio (+45,8 pp) | 96,7 % (+56,7 pp) | 12,41 ms | PASS |
| `SEALED150` cross-ref box (150 pruebas) | 70,00 % Acc@50 · 33,33 % Acc@75 · 0,5976 mIoU · 91,67 % pt · 0,00 % afp | 70,00 % / 32,50 % / 0,5915 / 91,67 % / 6,67 % | 43,31 ms | PASS (mejora a Python) |
| `REAL200` RefCOCO+ ciego (`shard_04`, 200) | 64,00 % Acc@50 (16,0x) · 28,67 % Acc@75 · 0,5484 mIoU (3,0x) · 82,00 % pt · 10,00 % afp | 66,67 % / 30,00 % / 0,5582 / 82,00 % / 10,00 % | — | PASS (paridad exacta) |

Desglose de grounding visual:

| Slice | n | Acc@50 | Point Acc | mIoU | Notas |
|---|---|---|---|---|---|
| `SEALED150` easy | 40 | 97,50 % | 97,50 % | 0,7467 | Coincidencia multi-imagen limpia |
| `SEALED150` hard_distractor | 40 | 80,00 % | 85,00 % | 0,6315 | 5,0 % confusión de distractores |
| `SEALED150` small_scale | 40 | 32,50 % | 92,50 % | 0,4145 | Objetos pequeños (0,00 % FP en 30 ausentes) |
| `REAL200` full_scene | 98 | 55,10 % | 73,47 % | 0,4959 | Diferencia de 0,0004 mIoU vs Python |
| `REAL200` multiscale_crop | 52 | 80,77 % | 98,08 % | 0,6472 | 0,0 % confusión de distractores; 10,0 % (5/50) FP en ausentes |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 328 M de parámetros y pesos safetensors de 0,7 GB, el modelo completo en precisión nativa ocupa menos de 1 GB.
- GPU recomendadas: los benchmarks se ejecutaron en NVIDIA GB10 CUDA y se comparó contra AWS L4; no se detallan otras GPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos), aunque no se publican requisitos oficiales.
- Opciones de despliegue: librería `herb-serve` y API HTTP propia (`POST /v1/systemone`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencias medianas de 8,4-9,8 ms (texto), 12,41 ms (audio) y 43,31 ms (cross-ref box) en la certificación indicada; throughput no disponible.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoría en la información proporcionada. El modelo se evalúa internamente contra su backbone de texto (`ericlewis/herb-150m` v1.1.4) y contra la referencia Python del propio sistema, no frente a modelos externos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herb-Omni v3 | 328 M | no disponible | Ver benchmarks | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües declaradas.
- No genera texto: emite decisiones y cajas; no es adecuado para tareas de generación libre.
- El backbone de texto está congelado y la paridad con `herb-150m` v1.1.4 no es exacta (diferencia de 0,0019-0,0027), lo que puede introducir desviaciones mínimas.
- En objetos pequeños (`small_scale`) el Acc@50 cae al 32,50 %, aunque el Point Acc se mantiene en 92,50 %.
- En escenas completas (`full_scene`) el Acc@50 es del 55,10 %, con margen de mejora.
- Se observa un 10,00 % de falsos positivos en objetos ausentes en el slice `multiscale_crop`.
- Riesgo de confusión con distractores en escenas con objetos similares (5,0 % en `hard_distractor`).
- No se publican datos sobre sesgos, alucinación ni composición del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero las licencias de los modelos base (`herb-150m`, `siglip2-base-patch16-naflex`, `dasheng-base`) deben verificarse por separado.
- El despliegue depende de la librería propietaria `herb-serve` y de una API HTTP con cabeceras específicas; no hay evidencia de soporte en frameworks estándar.
- Modelo con pocas descargas (42) y sin likes; madurez de producción no demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/ericlewis/herb-omni-v3
- Documentación de API y explorador: https://herb.ericlewis.ai/docs
- OpenAPI 3.1: https://herb.ericlewis.ai/docs/openapi.json
- Modelo base de texto: https://huggingface.co/ericlewis/herb-150m
- Modelo base de visión: https://huggingface.co/google/siglip2-base-patch16-naflex
- Modelo base de audio: https://huggingface.co/mispeech/dasheng-base
