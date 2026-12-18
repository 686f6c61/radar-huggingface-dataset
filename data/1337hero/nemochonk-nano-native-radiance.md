# 1337Hero/nemochonk-nano-native-radiance

## Resumen

NemoChonk-Nano 95B-A7B Preview, native — radiance container es un empaquetado (repack) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition) en un único contenedor `.rad` para el motor de inferencia radiance sobre AMD RDNA4 con ROCm. No es una cuantización nueva: los expertos enrutados conservan los bytes MXFP4 originales de Mistral, el trunk se mantiene en BF16 tal como se publicó y se incluyen la torre de visión Pixtral y la cabeza MTP de borrador de una capa.

El modelo es un MoE de 95,2B parámetros totales con 6,7B activos, arquitectura `mistrallarge5`, con 72 bloques (32 DeltaProduct con compuerta, 8 de atención dispersa, 28 MoE y 4 densos), 512 expertos latentes top-10 más un compartido por capa MoE, residual ancho de tres flujos y contexto de 262.144 tokens. La relevancia de este repositorio es de infraestructura: permite ejecutar el modelo en GPUs AMD Radeon AI PRO R9700 con `tp: 2` mediante radiance, con soporte de visión, tool calling y modo de razonamiento siempre activo.

El autor es 1337Hero, el repositorio ocupa 63,1 GB y se publicó en diciembre de 2026. Su utilidad principal es disponer de un despliegue funcional en hardware AMD de gama profesional, algo poco habitual para modelos MoE de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistrallarge5 (MoE híbrido: DeltaProduct con compuerta, atención dispersa y capas densas) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 262.144 tokens (1M posiciones entrenadas según la model card) |
| Tipos de cuantizacion | MXFP4 (`fp4_e2m1 * e8m0[1x32]`) en expertos enrutados; BF16 en trunk y torre de visión; router biases en F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | contenedor `.rad` (radiance); 58,79 GiB (`63.139.196.928` bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95,2B parámetros con 6,7B activos y arquitectura `mistrallarge5`. Consta de 72 bloques: 32 bloques gated DeltaProduct, 8 bloques de atención dispersa, 28 bloques MoE y 4 bloques densos. Cada capa MoE dispone de 512 expertos latentes con top-10 más un experto compartido. Incorpora un residual ancho de tres flujos, una cabeza MTP (multi-token prediction) de una capa y profundidad 3 para decodificación especulativa, y una torre de visión Pixtral de 30 capas. El tokenizador proviene de `tekken.json` (v15) con 262.144 tokens y plantilla de chat Mistral v15 (`mistrallarge5.jinja`).

Este repositorio no entrena ni cuantiza: copia los bytes MXFP4 de los expertos enrutados de Mistral sin recuantizar, mantiene el trunk en BF16 tal como se almacena en la publicación original y conserva los router biases en F32. Las escalas MX `*.qscale_weight` del release no se utilizan. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovación técnica destacable es el empaquetado para el motor radiance con el plugin `mistrallarge5` (PR #1394), que habilita decodificación especulativa con la cabeza MTP y colocación `expert_tiered` de expertos entre VRAM y memoria del host.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento siempre activo (`reasoning_effort` con valores `low`, `high` por defecto y `max`).
- Comprensión de imágenes mediante la torre de visión Pixtral (pipeline `image-text-to-text`).
- Tool calling y function calling, declarados por el contenedor.
- Decodificación especulativa mediante la cabeza MTP de una capa y profundidad 3.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponible, la model card no detalla idiomas.

## Casos de uso

- Asistente de código en local sobre GPUs AMD: el modelo decodifica a una mediana de 100,8 tok/s con `tp: 2` en dos Radeon AI PRO R9700 y soporta tool calling, por lo que puede integrarse en un servidor compatible con OpenAI (radiance expone API HTTP) para autocompletado y edición de archivos en flujos de desarrollo.
- Análisis de documentos largos con imágenes: con 262.144 tokens de contexto y torre Pixtral, puede procesar informes extensos con figuras o capturas en una sola pasada, útil para extracción de datos y resúmenes estructurados.
- Atención al cliente automatizada multi-turno: la ventana de 262.144 tokens permite mantener historiales largos y el modo de razonamiento mejora la coherencia en conversaciones complejas; con `max-num-seqs: 4` se atienden hasta cuatro conversaciones concurrentes con TTFT p50 de 0,42 s.
- Generación de JSON y salidas estructuradas: el benchmark interno registra 108,3 tok/s en el workload `json` y 83 ms de TTFT, adecuado para pipelines de extracción de datos con esquemas estrictos.
- Razonamiento matemático y resolución de problemas: el workload `math` alcanza 116,8 tok/s de decodificación, lo que permite usarlo en asistentes de análisis cuantitativo con razonamiento explícito.
- Resumen de flujos de trabajo con contexto muy largo: el prefill de 47.606 tokens se completa en 21,67 s a 2.197 tok/s, viable para resumir expedientes o repositorios completos.
- Evaluación de modelos en hardware AMD: sirve como banco de pruebas para comparar radiance frente a llama.cpp en el mismo modelo y las mismas dos GPUs, con métricas de decode, TTFT y concurrencia.

## Benchmarks y rendimiento

La model card incluye mediciones propias con BetterBench `--quick` (5 pasadas por categoría, 8 workloads) sobre 2× Radeon AI PRO R9700 (`gfx1201`), `tp: 2`, límite de 300 W.

| Workload | Decode tok/s | TTFT |
|---|--:|--:|
| chat | 78,6 | 99 ms |
| code | 103,0 | 84 ms |
| file_edit | 110,7 | 87 ms |
| json | 108,3 | 83 ms |
| math | 116,8 | 80 ms |
| prose | 79,3 | 81 ms |
| reasoning | 81,7 | 85 ms |
| summarization | 107,2 | 88 ms |

Mediana de decode: 105 tok/s entre medianas por workload y 100,8 tok/s sobre las 40 ejecuciones; TTFT mediano de 84 ms. 34 de 40 ejecuciones se detuvieron en `max_tokens` porque el pensamiento está siempre activo.

| Prompt tokens | TTFT | Prefill tok/s |
|--:|--:|--:|
| 1.527 | 0,41 s | 3.694 |
| 5.967 | 1,36 s | 4.406 |
| 11.932 | 2,99 s | 3.983 |
| 23.884 | 7,59 s | 3.154 |
| 47.606 | 21,67 s | 2.197 |

| Streams | Agregado tok/s | Decode por stream | TTFT p50 |
|--:|--:|--:|--:|
| 1 | 77,8 | 87,5 | 0,27 s |
| 2 | 114,3 | 64,8 | 0,34 s |
| 4 | 109,6 | 37,5 | 0,42 s |
| 8 | 127,4 | 36,6 | 12,65 s |

Comparativa con llama.cpp PR #35025 (Vulkan, Q8_0 trunk + MXFP4 experts, MTP, `-np 1`) en las mismas dos tarjetas:

| Metrica | llama.cpp | radiance |
|---|--:|--:|
| Decode mediano | 76,7 tok/s | 100,8 tok/s |
| TTFT mediano | 265 ms | 84 ms |
| Prefill, prompt 1,5K | 557 tok/s | 3.694 tok/s |
| Prefill, prompt 47,6K | 536 tok/s | 2.197 tok/s |
| 8 streams agregado | 69,9 tok/s | 127,4 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 30,78 GiB por tarjeta con `tp: 2` y `placement: expert_tiered`; el pool de expertos en host consume 40.960 MiB (`host-pool-mib: 40960`) y unos 13 GiB de expertos por rango quedan en el pool del host.
- GPUs recomendadas: 2× Radeon AI PRO R9700 (32 GiB, `gfx1201`) con ROCm; el rendimiento en una sola tarjeta no se ha medido.
- Consumer GPU: no disponible; el tamaño del contenedor (58,79 GiB) y la necesidad de `tp: 2` sobre tarjetas de 32 GiB lo descartan en GPUs de consumo habituales.
- Despliegue: motor radiance con el plugin `mistrallarge5` del PR #1394 (rama `hazyumps:mistrallarge5`, commit `7b321246` o posterior); las imágenes Docker publicadas a fecha 2026-12-17 no lo incluyen. Configuración `radiance.yaml` incluida en el repositorio.
- Latencia y throughput: carga en frío de 101 s (24 s con el archivo en caché de páginas); primera petición tras la carga con TTFT de 25,5 s por el fallo de página del pool del host, y 48 ms después. Decode mediano de 100,8 tok/s y TTFT mediano de 84 ms con `tp: 2`. Aceptación de borradores MTP del 49% (147 borradores, 72 aceptados). `max-num-seqs: 4`; a partir de cuatro streams la cola se refleja en el TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano 95B-A7B (este repack) | 95,2B totales, 6,7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Contenedor `.rad` en HF, 63,1 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales, 6,7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Modelo base en HF |
| Mismo modelo en llama.cpp | 95,2B totales, 6,7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | PR #35025, Vulkan, Q8_0 trunk + MXFP4 experts |

Frente al modelo base, este repositorio añade el empaquetado para radiance con colocación `expert_tiered`, plugin específico y configuración de servidor; el rendimiento medido en las dos R9700 supera a llama.cpp en decode (100,8 frente a 76,7 tok/s), TTFT (84 frente a 265 ms), prefill (3.694 frente a 557 tok/s con 1,5K de prompt) y concurrencia a 8 streams (127,4 frente a 69,9 tok/s). No hay datos de benchmarks comparativos con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El PR #1394 del plugin `mistrallarge5` seguía abierto a 2026-12-17; las imágenes Docker publicadas no lo incluyen y es necesario compilar una imagen propia o usar una que lo incorpore.
- Con `placement: expert_tiered` y `host-pool-mib` en automático, el pool de expertos resulta demasiado pequeño y el arranque se queda sin memoria; debe fijarse explícitamente a 40.960 MiB.
- El modo de pensamiento está siempre activo: los tokens de razonamiento cuentan para `max_tokens`, y un límite de 64 tokens devuelve contenido vacío. 34 de 40 ejecuciones del benchmark se cortaron por esta causa.
- La primera petición tras la carga paga un TTFT de 25,5 s por el fallo de página del pool del host.
- `max-num-seqs: 4`; más allá de cuatro streams el TTFT se degrada hasta 12,65 s con ocho.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; deben revisarse sus términos antes de uso comercial.
- Los idiomas soportados no están documentados en la model card.
- El rendimiento en una sola tarjeta no se ha medido; todas las cifras corresponden a `tp: 2` sobre RDNA4 con ROCm.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1337Hero/nemochonk-nano-native-radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR del plugin `mistrallarge5`: https://codeberg.org/StillDeadcode/radiance/pulls/1394
