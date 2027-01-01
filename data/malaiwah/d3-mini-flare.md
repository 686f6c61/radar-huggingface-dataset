# malaiwah/d3-mini-FLARE

## Resumen

d3-mini-FLARE es un paquete de núcleos de ejecución ("runtime cores") publicados por el usuario malaiwah para el modelo vllm-sr/d3-mini, un modelo híbrido de 4B parámetros orientado a toma de decisiones y clasificación de texto. Los núcleos están construidos sobre Hyperflare, el runtime de inferencia de NVIDIA, y exponen el modelo como un servicio sin estado (`ENCODE`) accesible mediante los endpoints `POST /v1/systemone` y `POST /v1/decisions`.

El modelo base combina 24 capas de atención lineal Gated-DeltaNet de tipo causal con 8 capas de atención completa bidireccional no causal (un 25 % de RoPE parcial) y una cabeza `lm_head` FP32 de 255 vías sobre anclas de opción de un solo token, lo que permite leer decisiones tipadas (`choice`, `noul`, `score`) en una única pasada sin caché KV. Esta arquitectura híbrida reduce el coste de atención a memoria constante para contextos largos.

La relevancia práctica de esta publicación reside en el rendimiento medido: frente a la referencia en Transformers (BF16), el núcleo `gb202` alcanza 18/18 de coincidencia de argmax con una latencia mediana de 24,16 ms para un lote de 3 preguntas y 19.043 tokens/s, mientras que la variante compacta MXFP8 reduce la VRAM a 10,15 GiB con 17/18 de coincidencia. Es, por tanto, una alternativa de despliegue de baja latencia para sistemas de decisión estructurada sobre GPU Blackwell (SM120).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas causales Gated-DeltaNet (atención lineal) + 8 capas no causales de atención completa bidireccional, con RoPE parcial al 25 % y cabeza de decisión de 255 vías en FP32 |
| Parámetros totales | 4B (según la model card: "4B Hybrid Gated-DeltaNet"); desglose exacto no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens por lote 16 en los grafos CUDA de `ENCODE` (límite operativo del núcleo); longitud nativa del modelo base no disponible |
| Tipos de cuantización | `gb202`: BF16 sin pérdida (backbone) + FP32 en la lectura de 255 códigos; `gb202-compact`: MXFP8 con escalado por bloques en proyecciones lineales, más embeddings, normas y puertas de recurrencia GDN en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propios del runtime `flare` (repositorio de 13,1 GB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-mini emplea una arquitectura híbrida en la que 24 de las 32 capas son de atención lineal Gated-DeltaNet causal, con estado recurrente de coste constante, y 8 capas son de atención completa bidireccional no causal (`is_causal = False`) con RoPE parcial aplicado al 25 %. La salida no es una distribución de vocabulario abierta, sino una lectura de 255 vías en FP32 sobre tokens ancla de opción (`<|fim_pad|>` y `<|extra_0|>` a `<|extra_253|>`), leída desde el último token no de relleno (`<|endoftext|>`, ID 248044). Esto convierte la inferencia en una clasificación estructurada de una sola pasada sin caché KV.

Los núcleos publicados no reentrenan el modelo: son artefactos de compilación y empaquetado de Hyperflare sobre el checkpoint vllm-sr/d3-mini (`df99bf4c`), con 16 grafos CUDA `ENCODE` empaquetados hasta 16.384 tokens y lote 16. La variante `gb202-compact` aplica cuantización MXFP8 con escalado por bloques en las proyecciones lineales, manteniendo embeddings, normas y puertas de recurrencia en BF16 y la lectura de decisión en FP32. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación y toma de decisiones estructurada en una pasada: decisiones tipadas `choice`, `noul` y `score` mediante el endpoint `/v1/decisions`.
- Evaluación por lotes de múltiples preguntas en un mismo contexto large mediante `system_one` sobre `/v1/systemone`.
- Contextos de hasta 16.384 tokens por grafo `ENCODE` sin caché KV, lo que permite ventanas largas con huella de memoria estable.
- Aislamiento de cadenas no confiables: el runtime tokeniza las cadenas de `decision_state` proporcionadas por el llamante como texto BPE ordinario, de modo que no pueden inyectar delimitadores especiales ni marcadores de opción `<|extra_k|>`.
- Núcleos sin estado y firmados con Ed25519 por el publicador `malaiwah`, verificables antes del despliegue mediante `flare trust`.
- No soporta visión ni audio: las peticiones con activos de imagen en `/v1/systemone` se rechazan con HTTP 400.
- No se documenta soporte de tool calling, razonamiento multi-paso abierto ni generación de texto libre; la interfaz es de extracción de decisión.

## Casos de uso

- Clasificación de incidencias en producción: el modelo evalúa lotes de preguntas de triaje con opciones predefinidas y devuelve una elección tipada por pregunta, con latencias medianas de 24 ms para lotes de tres preguntas en `gb202`.
- Enrutamiento de consultas en atención al cliente: cada petición entrante se puntúa contra un conjunto cerrado de categorías o intenciones, aprovechando la lectura de 255 anclas para cubrir muchos destinos sin una pasada generativa.
- Puntuación (`score`) de pares consulta-documento: la decisión de tipo `score` permite ordenar candidatos en un pipeline de recuperación para re-ranking con coste de inferencia muy bajo.
- Gatekeeper de seguridad en APIs de agentes: el aislamiento de texto no confiable evita que las cargas del usuario inyecten tokens especiales en la evaluación de la decisión, lo que encaja como filtro previo a la ejecución de herramientas.
- Evaluación estructurada de formularios y flujos de negocio: respuestas de usuarios sobre opciones cerradas se convierten en decisiones verificables y registrables en un sistema transaccional.
- Despliegue en borde o estación de trabajo con GPU Blackwell: la variante `gb202-compact` cabe en 10,15 GiB de VRAM, lo que permite servir en RTX 5070 Ti de 16 GB o RTX 5090 de 32 GB con 22.279 tokens/s.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120, 96 GB) frente a la referencia `AutoModel.from_pretrained("vllm-sr/d3-mini", trust_remote_code=True).system_one(...)`, sobre 6 cargas de trabajo y 18 decisiones tipadas:

| Motor / núcleo | Arranque en frío | VRAM en vivo | Coincidencia de argmax | Pearson r | Mediana de \|ΔP\| | p50 1 pregunta | p50 lote de 3 | Media lote de 3 | Throughput |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Transformers `D3Model.system_one` (BF16) | 4,12 s | 9.729 MiB | referencia (18/18) | 1,00000000 | 0,000000 | — | 44,00 ms | 47,06 ms | — |
| Flare `gb202` (BF16 sin pérdida) | 2,52 s | 13.582 MiB | 18/18 (100,0 %) | 0,99527886 | 0,000297 | 17,88 ms | 24,16 ms | 28,66 ms (1,64×) | 19.043 tok/s |
| Flare `gb202-compact` (MXFP8) | 2,02 s | 10.396 MiB | 17/18 (94,4 %) | 0,99522801 | 0,000301 | 16,38 ms | 21,20 ms | 24,49 ms (1,92×) | 22.279 tok/s |

Nota de la model card: cinco de las seis cargas coinciden en número de tokens con la referencia (493, 452, 482, 542 y 630 tokens). La sexta, `incident_triage_structured_json`, incluye una cadena de inyección de token de control dentro de un JSON no confiable; la referencia la tokeniza como token especial (666 tokens) y Hyperflare como texto BPE (675 tokens). En las 15 decisiones sin inyección, `gb202` obtiene 15/15 de coincidencia con `max |ΔP| = 0,0206` y mediana de 0,00025.

No constan resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos en la información disponible.

## Requisitos de hardware

- VRAM en vivo: 13.582 MiB (13,26 GiB) para `gb202`; 10.396 MiB (10,15 GiB) para `gb202-compact`. Almacenamiento retenido: 12,77 GiB y 9,73 GiB respectivamente.
- GPU objetivo: NVIDIA Blackwell SM120. Tiers indicados por el autor: RTX PRO 6000 Blackwell de 96 GB y RTX 5090 de 32 GB para `gb202`; RTX 5090 de 32 GB, RTX 5070 Ti de 16 GB y SM120 de 96 GB para `gb202-compact`.
- Compatibilidad con GPU de consumo: sí, restringida a RTX 5090 y RTX 5070 Ti de la generación Blackwell; no se documenta soporte para Ada, Ampere ni anteriores.
- Despliegue: binario `flare` de Hyperflare con soporte de servicio de modelos de decisión `ENCODE` sin estado (requiere la revisión de NVIDIA/hyperflare-inference#1674). Comandos: `flare download` y `flare run` con `--revision gb202` o `gb202-compact`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p50 de 17,88 ms / 16,38 ms por pregunta única; 24,16 ms / 21,20 ms por lote de 3; throughput de 19.043 y 22.279 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| malaiwah/d3-mini-FLARE (`gb202`) | 4B backbone; 255-vías de salida | 16.384 tokens por grafo | 18/18 argmax, 24,16 ms p50 (lote 3), 19.043 tok/s | Apache 2.0 | Hugging Face (rama `gb202`) |
| malaiwah/d3-mini-FLARE (`gb202-compact`) | 4B backbone; MXFP8 en proyecciones | 16.384 tokens por grafo | 17/18 argmax, 21,20 ms p50 (lote 3), 22.279 tok/s | Apache 2.0 | Hugging Face (rama `gb202-compact`) |
| vllm-sr/d3-mini (referencia Transformers) | 4B | No disponible | 18/18 argmax (línea base), 44,00 ms p50 (lote 3) | No disponible en la información proporcionada | Hugging Face |
| Otras alternativas de clasificación de 3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere un binario `flare` que incluya el servicio `ENCODE` de modelos de decisión (NVIDIA/hyperflare-inference#1674); no funciona con runtimes estándar de Hugging Face ni con vLLM.
- Dependencia dura de GPU NVIDIA Blackwell SM120: no se ofrece soporte para otras arquitecturas.
- `gb202-compact` (MXFP8) coincide con la referencia en 17/18 argmax (94,4 %); debe usarse `gb202` BF16 cuando se exija paridad exacta.
- Sin contrato de visión ni de audio: las peticiones con imágenes en `/v1/systemone` son rechazadas con HTTP 400.
- La enfocación del núcleo es de clasificación y decisión cerradas sobre un vocabulario de 255 opciones; no es apto para generación abierta, razonamiento multi-paso libre ni tool calling.
- Diferencias de tokenización en presencia de tokens de control dentro de entradas no confiables: la referencia puede interpretar los tokens especiales como activos, lo que produce desviaciones sobre entradas concretas (documentado en `incident_triage_structured_json`).
- Riesgo de alucinación inherente a un modelo de clasificación: la salida es una elección sobre opciones predefinidas, por lo que puede elegir una opción incorrecta con alta confianza; se recomienda calibrar umbrales sobre la probabilidad de salida.
- Sesgos y cobertura lingüística: los idiomas soportados y los sesgos no están documentados en la información disponible.
- Licencia Apache 2.0 en el repositorio de núcleos; la licencia del modelo base vllm-sr/d3-mini no figura en la información proporcionada y debe verificarse antes de un uso comercial.
- Núcleos firmados con Ed25519 por el publicador `malaiwah`; es necesario registrar la clave de publicador con `flare trust add` antes de servir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/d3-mini-FLARE
- Manifiesto de publicador (Ed25519): https://huggingface.co/malaiwah/d3-mini-FLARE/raw/gb202/publisher.json
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Repositorio Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Pull request con servicio de modelos de decisión `ENCODE`: https://github.com/NVIDIA/hyperflare-inference/pull/1674
- Ejemplos y salidas de benchmark: directorio `examples/` de la model card (no se proporciona URL directa)
