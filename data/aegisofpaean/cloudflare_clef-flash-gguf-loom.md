# aegisofpaean/Cloudflare_clef-flash-GGUF-loom

## Resumen

Cloudflare_clef-flash-GGUF-loom es un paquete de decisión (`/v1/systemone`) para GPUs AMD nativas, distribuido por el usuario aegisofpaean bajo el runtime `hrx-loom 0.3.0`. No se trata de un modelo entrenado desde cero, sino de un empaquetado de inferencia que carga directamente el checkpoint `Cloudflare_clef-flash-Q8_0.gguf` (procedente de `bartowski/Cloudflare_clef-flash-GGUF`) junto con el tokenizer de `Cloudflare/clef-flash`, sin conversión de pesos. El modelo subyacente es un backbone híbrido Qwen3.5-9B de 32 capas (24 capas Gated DeltaNet y 8 capas de atención completa) con una cabeza de decisión Clef `JointSchemaHead` de 160 tensores.

El problema que resuelve es la inferencia de decisiones estructuradas con contexto largo en hardware AMD RDNA (RDNA3 y RDNA4) sin OOM. Mientras que `llama-server` necesita unos +23,3 GiB de VRAM para un batch de 8K y falla con 16K, este paquete sirve 16.384 tokens con un delta de pico de +10,66 GiB en una única Radeon AI PRO R9700 de 32 GB, gracias a un prefill por chunks de 4K multi-época y una raíz de almacenamiento GPU retenida de 764 MiB.

Es relevante ahora porque demuestra inferencia Q8_0 nativa en RDNA4 con WMMA, atención causal Flash tiled y recurrencia GDN residente en registros, además de exponer una API de decisión (`choice`, `noul`, `score`) con estado JSON anidado. La licencia es Apache 2.0 y el paquete tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-9B: 24 capas Gated DeltaNet + 8 capas Full Attention, con cabeza de decisión Clef `JointSchemaHead` |
| Parámetros totales | no disponible (el backbone se describe como Qwen3.5-9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (contexto por defecto de Cloudflare, 16K) |
| Tipos de cuantización | Q8_0 (checkpoint GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), cargado vía `hrx-loom`; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 32 capas que combina 24 capas Gated DeltaNet (recurrencia lineal con estado) y 8 capas de atención completa, sobre el que se monta la cabeza de decisión Clef `JointSchemaHead` con 160 tensores. El paquete no reentrena ni convierte pesos: carga el GGUF Q8_0 original de `bartowski/Cloudflare_clef-flash-GGUF` directamente desde Hugging Face y el `tokenizer.json` de `Cloudflare/clef-flash`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica está en el runtime `hrx-loom 0.3.0`: prefill por chunks de 4K en múltiples épocas (4 × 4.096 tokens) con una raíz de almacenamiento GPU retenida de 764 MiB que contiene 24 estados GDN, colas conv1d, 8 cachés KV F16 de 16K, memoria de decisión de 16K y acumuladores de span pool entre chunks. Incluye admisión exclusiva de una petición (`prepare.request_storage`), GEMMs Q8_0 con WMMA nativo en RDNA4 (`gfx12`), recurrencia GDN residente en registros con grupos de trabajo de 512 hilos sin barreras, y Flash Attention causal tiled con WMMA (`D=256`, `QH=16`, `KVH=4`, fusión `* sigmoid(gate)`). Se incluyen variantes gemelas para RDNA3 (`gfx11`).

## Capacidades

- Decisión estructurada mediante `/v1/systemone` con preguntas de tipo `choice` (ordenación alfabética de opciones y remapeo de probabilidades al orden público original, con descripciones opcionales), `noul` (criterios por defecto o personalizados) y `score` (leyendas multinivel).
- Estado de entrada como objeto o array JSON anidado y no ordenado.
- Soporte de 1 a 64 preguntas y de 1 a 256 opciones totales por petición.
- Procesamiento de contexto largo de hasta 16.384 tokens con aislamiento entre peticiones concurrentes multi-época (validado como bit-exact).
- Inferencia nativa en GPUs AMD RDNA4 y RDNA3.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el texto de la incidencia con preguntas `choice` (por ejemplo, billing, shipping, technical) y `score` de urgencia, devolviendo probabilidades remapeadas al orden original de las opciones.
- Detección de sentimiento y criticidad en atención al cliente: con preguntas `noul` del tipo "¿está enfadado el cliente?" y `score` de urgencia, adecuado para triaje en tiempo real con latencias de 209 ms en 1.212 tokens.
- Clasificación sobre documentos largos: el contexto de 16K y el prefill por chunks permiten procesar contratos, hilos de correo o informes de 8K tokens (1.481 ms medidos en el caso `8k_3q`) sin OOM en una única R9700.
- Extracción de decisiones sobre JSON anidado: el soporte de estado como objeto JSON no ordenado permite puntuar registros de CRM, logs o payloads de API directamente.
- Moderación y etiquetado multietiqueta: hasta 64 preguntas y 256 opciones por petición permiten evaluar un mismo texto contra múltiples criterios en una sola llamada.
- Despliegue en clústeres AMD con ROCm: al requerir solo +10,66 GiB de VRAM a 16K, encaja en nodos con GPUs RDNA3/RDNA4 de 32 GB donde `llama-server` no llega por memoria.
- Evaluación por lotes con aislamiento: la admisión exclusiva de una petición y la corrección bit-exact entre épocas concurrentes permiten ejecutar evaluaciones reproducibles sobre el mismo servidor.

## Benchmarks y rendimiento

Corrección frente a `llama-server b1397` (Radeon AI PRO R9700, `gfx1201`):

| Caso | Épocas Loom | Tokens (Loom / llama) | Ganadores coincidentes | Máx. \|Δp\| |
|---|---:|---:|---:|---:|
| `short_3q` | 1 | 336 / 336 | Sí (3/3) | 0,004147 |
| `unsorted_choice_desc_noul_custom` | 1 | 248 / 248 | Sí (2/2) | 0,000167 |
| `json_object_state` | 1 | 379 / 379 | Sí (3/3) | 0,001796 |
| `medium_3q` | 1 | 1.212 / 1.212 | Sí (3/3) | 0,007994 |
| `medium_10q` | 1 | 1.196 / 1.196 | Sí (10/10) | 0,012729 |
| `long_3q` | 1 | 3.882 / 3.882 | Sí (3/3) | 0,006270 |
| `boundary_span_4k` | 2 | 4.320 / 4.320 | Sí (3/3) | 0,008169 |
| `8k_3q` | 2 | 7.976 / 7.976 | Sí (3/3) | 0,011904 |
| `concurrent_multi_epoch_isolation` | 5 | 7.976 / 336 / 4.320 | Bit-exact PASS | 0,000000 |

Rendimiento, latencia y VRAM:

| Métrica / carga | Loom 0.3.0 (tope 16K) | llama-server b1397 | Mejora |
|---|---:|---:|---:|
| Arranque en frío hasta listo (7 etapas JIT, 141 kernels) | 0,82 s (545 ms de prep) | 3,16 s en caliente / 17,16 s en frío | 3,9× más rápido |
| Delta de pico de VRAM (16K vs 8K / 16K) | +10,66 GiB (16K) | +23,3 GiB (`-ub 8192`) / OOM (`-ub 16384`) | 2,2× menor a 8K; habilita 16K |
| `short_3q` (336 tok, 3q) | 73,53 ms (13,60 req/s, 4.569 tok/s) | 75,31 ms (13,28 req/s, 4.462 tok/s) | 1,02× |
| `medium_3q` (1.212 tok, 3q) | 209,25 ms (4,78 req/s, 5.792 tok/s) | 259,89 ms (3,85 req/s, 4.664 tok/s) | 1,24× |
| `medium_10q` (1.196 tok, 10q) | 209,16 ms (4,78 req/s, 5.718 tok/s) | 263,32 ms (3,80 req/s, 4.542 tok/s) | 1,26× |
| `long_3q` (3.882 tok, 3q) | 704,30 ms (1,42 req/s, 5.512 tok/s) | 986,15 ms (1,01 req/s, 3.937 tok/s) | 1,40× |
| `boundary_span_4k` (4.320 tok, 3q, 2 épocas) | 772,89 ms (1,29 req/s, 5.589 tok/s) | 1.092,10 ms (`-ub 8192`, 3.956 tok/s) | 1,41× |
| `8k_3q` (7.976 tok, 3q, 2 épocas) | 1.481 ms (datos truncados en la información) | no disponible | no disponible |

## Requisitos de hardware

- VRAM: +10,66 GiB de delta de pico para 16K de contexto; 764 MiB de almacenamiento GPU retenido (24 estados GDN + colas conv1d, 8 cachés KV F16 de 16K, memoria de decisión de 16K y acumuladores de span pool).
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, `gfx1201`) como plataforma de referencia; GPUs RDNA4 (`gfx12`, RX 9000) y RDNA3 (`gfx11`) con variantes gemelas automáticas.
- GPU de consumo: no se confirma que quepa en GPUs de consumo; el paquete está diseñado para una GPU de 32 GB y no se documentan configuraciones menores.
- Despliegue: `hrx-loom >= 0.3.0` con extra `[hf]` (`pip install "hrx-loom[hf]"`), descarga con `loom-fetch` y servicio con `loom-serve --preset=decision --device=rdna://0 --pool_backing=fixed`.
- Latencia y throughput: 73,53 ms en 336 tokens (4.569 tok/s), 209 ms en 1.212 tokens (5.792 tok/s), 704 ms en 3.882 tokens (5.512 tok/s) y 772,89 ms en 4.320 tokens con 2 épocas (5.589 tok/s); arranque en frío de 0,82 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudflare_clef-flash-GGUF-loom (este paquete) | Qwen3.5-9B híbrido (24 GDN + 8 atención) | 16.384 | 5.512–5.792 tok/s en cargas medias; +10,66 GiB a 16K | Apache 2.0 | Hugging Face, 0 descargas |
| bartowski/Cloudflare_clef-flash-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base GGUF) |
| Cloudflare/clef-flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base y tokenizer) |
| llama-server b1397 (ROCm) sobre el mismo checkpoint | mismo backbone | 8K con `-ub 8192`; OOM a 16K | 3.937–4.664 tok/s; +23,3 GiB a 8K | no aplica (runtime) | lemonade-sdk/llamacpp-rocm |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del backbone.
- Riesgo de alucinación no evaluado en la información disponible; el uso está orientado a decisiones con probabilidades, no a texto libre verificado.
- Idiomas soportados no disponibles; no se confirma cobertura multilingüe.
- El contexto está limitado a 16.384 tokens y el prefill se realiza en chunks de 4.096, con admisión exclusiva de una petición (1-slot), lo que limita el paralelismo por servidor.
- El paquete depende del runtime propietario `hrx-loom` y de GPUs AMD RDNA3/RDNA4; no hay soporte documentado para NVIDIA ni CPU.
- Requiere una GPU de 32 GB para el contexto completo; no se garantiza funcionamiento en GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (`Cloudflare/clef-flash` y el GGUF de bartowski) antes de producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 4 de diciembre de 2026; se trata de un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/aegisofpaean/Cloudflare_clef-flash-GGUF-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Cloudflare_clef-flash-GGUF
- Modelo base y tokenizer: https://huggingface.co/Cloudflare/clef-flash
- Runtime Loom: https://github.com/ROCm/hrx-system
- Runtime de comparación: lemonade-sdk/llamacpp-rocm (b1397, commit 59b716523)
