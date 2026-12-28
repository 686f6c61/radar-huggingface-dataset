# GoofyFarmer/V-AI-35B-A3B-Basalt-NVFP4

## Resumen

V-AI-35B-A3B-Basalt-NVFP4 es una conversión cuantizada en NVFP4 del checkpoint FP8 `bikramjitsarkar/V-AI-35B-A3B`, publicada por el usuario GoofyFarmer y empaquetada en el formato propietario `.basalt` del motor de inferencia Basalt (v0.11.0 o superior). El modelo original es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, orientado a tareas de imagen-texto (pipeline `image-text-to-text`) y con soporte de modo de razonamiento y tool calling.

La relevancia de esta ficha radica en que el paquete integra, en un único archivo de 31,90 GiB, tanto los pesos cuantizados como dos borradores de decodificación especulativa (MTP y DFlash 2), además de la torre de visión en un archivo `mmproj` separado. El autor reporta ejecución en una GPU consumer de 16 GB (RTX 5060 Ti, arquitectura Blackwell `sm_120`) con 32 GB de RAM, alcanzando velocidades de decodificación de hasta 301,2 tok/s con contexto de 131.072 tokens, lo que lo sitúa como una opción práctica para despliegue local de un MoE multimodal de gran tamaño.

La cuantización no es un redondeo least-squares sin calibrar: emplea calibración GPTQ con estadísticas por experto (`--expert-stats`, `damp=0.01`, `block=128`) sobre un corpus de 1.800 conversaciones. La licencia es Apache 2.0, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas y 256 expertos enrutados por capa; incluye proyecciones densas (atención, GDN, QSA, experto compartido), hyper-connections, routers, indexer y PLE (n-gram table) |
| Parametros totales | 35B (según el nombre del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no se detalla desglose) |
| Longitud de contexto | 131.072 tokens (configurado con `--max-context 131072` en los comandos de ejemplo) |
| Tipos de cuantizacion | NVFP4 (E2M1 + UE4M3/16 + escala FP32) para expertos MoE; INT8 para proyecciones densas y `lm_head`; FP8 E4M3 para hyper-connections; BF16 para routers, GDN alpha/beta, indexer y PLE key/value; Q8_0 / IQ4_NL para embeddings y tabla n-gram; Q2_0 para expertos del borrador MTP; NVFP4_PLANES para el borrador DFlash 2 |
| Idiomas soportados | Inglés (`en`); el corpus de calibración incluyó 300 muestras no inglesas de `CohereForAI/aya_dataset`, pero el modelo declara solo inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt); el checkpoint base está en 33 shards safetensors FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, complementado con proyecciones densas (atención, GDN, QSA y experto compartido), hyper-connections y un módulo PLE (n-gram table) para embeddings de tokens. Esta conversión no entrena el modelo: toma el checkpoint FP8 `bikramjitsarkar/V-AI-35B-A3B` y aplica cuantización GPTQ con calibración por experto mediante el conversor de Basalt v0.11.0 (commit `14a54d7`). La calibración usa momentos de segundo orden de las entradas enrutadas por experto para `down_proj` y retroalimentación de error correlacionada por capa para `gate_proj`/`up_proj`, con `damp=0.01` y `block=128`.

El corpus de calibración consta de 1.800 conversaciones de hasta 4.096 tokens: 600 de código (`bigcode/self-oss-instruct-sc2-exec-filter-50k`), 500 de chat general (`HuggingFaceTB/smoltalk`), 400 de razonamiento (`open-thoughts/OpenThoughts-114k`) y 300 multilingües no inglesas (`CohereForAI/aya_dataset`). No se detalla el número de tokens de entrenamiento original del modelo base ni si hubo RLHF o DPO. Como innovación técnica destacable, el paquete incluye dos borradores de decodificación especulativa verificados exactamente contra los logits del modelo objetivo: MTP (con expertos en Q2_0) y DFlash 2 (con NVFP4_PLANES), lo que permite acelerar la generación con aceptación de borrador del 67,9%–73,8% según el borrador elegido.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el paquete incluye `--thinking-max-codeblocks 6` y `--force-call-on-reopen` para evitar bucles de borrado de código dentro de las etiquetas think).
- Capacidad multimodal de imagen a texto: la torre de visión se incluye como `mmproj` y se activa con `--vision dynamic`, manteniendo 0 MB de VRAM en reposo cuando no se usa.
- Soporte de tool calling y function calling, con control de reapertura de llamadas (`--force-call-on-reopen`).
- Razonamiento multi-paso y uso de agentes, con guardrail específico para bucles de razonamiento prolongados.
- Generación y auditoría de código: el corpus de calibración dedica 600 muestras a código y los benchmarks de velocidad se midieron sobre prompts de codificación y auditoría de código.
- Capacidades multilingües limitadas: el modelo declara solo inglés, aunque la calibración incluyó 300 muestras no inglesas.
- Decodificación especulativa integrada con dos borradores (MTP y DFlash 2) y gramáticas GBNF (`--gbnf-grammar on`) para salida restringida.
- Samplers adicionales (`--more-samplers on`) y filtrado de scripts (`--script-filter auto`).

## Casos de uso

- Asistente de código en local para desarrolladores con GPU de 16 GB: el modelo cabe en una RTX 5060 Ti 16 GB con 32 GB de RAM y alcanza 257,5 tok/s promedio (hasta 301,2 tok/s) con DFlash 2 y contexto de 131.072 tokens, lo que permite autocompletado y revisión de código sin depender de la nube.
- Auditoría de código en pipelines de CI/CD: el soporte de tool calling y el guardrail de bucles de razonamiento permiten integrar el modelo en revisiones automatizadas de pull requests, con gramáticas GBNF para forzar salidas estructuradas.
- Atención al cliente multi-turno: la ventana de 131.072 tokens y el modo thinking con retención opcional de razonamiento (`preserve_thinking`) permiten gestionar conversaciones largas con historial extenso, aunque el idioma soportado es solo inglés.
- Análisis de imágenes con descripción textual: la torre de visión incluida (`mmproj`, `--vision dynamic`) permite procesar capturas de pantalla o diagramas y generar explicaciones o código asociado, activando la visión solo cuando se necesita para no ocupar VRAM en reposo.
- Despliegue de agentes con razonamiento multi-paso en estaciones de trabajo: el paquete incluye dos borradores especulativos y un presupuesto de memoria configurable (`--resident-budget-gib 8.5`, `--ram-reserve-mib 3584`), lo que facilita ejecutar agentes con tool calling en hardware modesto.
- Generación de código con salida restringida por gramática: `--gbnf-grammar on` permite forzar formatos JSON o esquemas concretos en pipelines de extracción de datos y generación de configuraciones.
- Evaluación comparativa de cuantizaciones NVFP4: el paquete documenta calibración GPTQ por experto y métricas de aceptación de borrador, lo que lo hace útil como referencia para estudiar el impacto de NVFP4 en MoE sobre Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de velocidad y memoria medidas en una RTX 5060 Ti de 16 GB con contexto de 49K, sobre 6 prompts de codificación y auditoría (~4.800 tokens de decodificación por brazo, sin spillover PCIe/WDDM):

| Motor y borrador | No-thinking | High-thinking | Decodificación global | Aceptación ponderada | Prefill 9K | VRAM pico | RAM libre mínima |
|---|---|---|---|---|---|---|---|
| Basalt + DFlash 2 (`--spec 8`) | no disponible | no disponible | 257,5 tok/s promedio, hasta 301,2 tok/s | 67,9% | no disponible | no disponible | no disponible |
| Basalt + MTP (`--spec 8`) | no disponible | no disponible | 250,9 tok/s promedio | 73,8% | no disponible | no disponible | no disponible |

Nota: la tabla original de la model card quedó truncada en la información proporcionada; los valores de VRAM pico, RAM libre mínima y prefill no están disponibles.

## Requisitos de hardware

- VRAM estimada: el paquete `.basalt` ocupa 31,90 GiB en disco; el autor reporta ejecución con `--resident-budget-gib 8.5`, `--vram-reserve-mib 1400` y `--vram-elastic` en una GPU de 16 GB, con 32 GB de RAM de sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB (`sm_120`, Blackwell) es el hardware de referencia probado. Para GPUs de 24–32 GB, el autor indica que se pueden relajar los límites de RAM del host y cambiar a `--kv int8`.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB según las pruebas del autor; no se detallan otras GPU consumer.
- Opciones de despliegue: motor Basalt v0.11.0 o superior (`basalt serve`, binarios `basalt`/`basalt.exe` desde las releases de GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 257,5 tok/s promedio (hasta 301,2 tok/s) con DFlash 2 y `--spec 8`; 250,9 tok/s promedio con MTP y `--spec 8`; aceptación de borrador del 67,9% (DFlash 2) y 73,8% (MTP). Prefill de 9K no disponible en la información truncada.
- Ajustes de memoria: `--kv nvfp4`, `--ple-io direct`, `--ple-row-cache 262144`, `--prefill 16384`, `--pool-workers 9`, `--ram-reserve-mib 3584`.
- Caché adaptativa de expertos: el autor recomienda dejar activada la colocación adaptativa por defecto y no pasar `--adapt-swaps 0` sin un `--expert-profile` precalentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-AI-35B-A3B-Basalt-NVFP4 (esta ficha) | 35B totales, ~3B activos | 131.072 tokens | 257,5 tok/s promedio en RTX 5060 Ti 16 GB (DFlash 2) | Apache 2.0 | Hugging Face, formato `.basalt` |
| bikramjitsarkar/V-AI-35B-A3B (base FP8) | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, 33 shards safetensors FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés (`en`); no hay garantía de calidad en castellano u otros idiomas, pese a las 300 muestras no inglesas del corpus de calibración.
- Formato propietario: los pesos están en `.basalt`, un formato específico del motor Basalt v0.11.0+, por lo que no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI sin conversión.
- Dependencia de hardware Blackwell: las etiquetas incluyen `blackwell` y las pruebas se hicieron en `sm_120`; no se documenta compatibilidad con GPUs anteriores.
- Riesgo de alucinación: no se han publicado benchmarks de calidad que permitan acotar el riesgo; la cuantización NVFP4 con calibración GPTQ puede introducir degradación respecto al checkpoint FP8 original, no cuantificada en la información disponible.
- Bucles de razonamiento: el autor advierte de bucles de borrado de código dentro de las etiquetas think en tool use multi-paso, y recomienda `--thinking-max-codeblocks 6` y `--force-call-on-reopen`.
- Plantilla de chat: `preserve_thinking` vale `False` por defecto en la plantilla incluida; si un cliente multi-turno quiere retener el razonamiento previo, debe pasarlo explícitamente por petición.
- Caché de expertos: desactivar la colocación adaptativa (`--adapt-swaps 0`) sin un `--expert-profile` precalentado provoca bajas tasas de acierto en la caché de expertos en GPU.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y esta conversión son publicaciones comunitarias sin garantías de soporte; el número de descargas y likes es 0 en el momento de la consulta.
- Memoria: el paquete requiere 31,90 GiB en disco y los comandos de ejemplo están ajustados a 16 GB de VRAM y 32 GB de RAM; en sistemas con menos RAM puede ser inviable.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/GoofyFarmer/V-AI-35B-A3B-Basalt-NVFP4
- Modelo base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/jesdga95/basalt/releases
- Corpus de calibración: `bigcode/self-oss-instruct-sc2-exec-filter-50k`, `HuggingFaceTB/smoltalk`, `open-thoughts/OpenThoughts-114k`, `CohereForAI/aya_dataset` (referenciados en la model card; no se proporcionan URLs directas)
