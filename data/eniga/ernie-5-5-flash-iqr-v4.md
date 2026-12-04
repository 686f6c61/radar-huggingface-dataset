# eniga/ernie-5.5-flash-iqr-v4

## Resumen

ERNIE-5.5-Flash IQR-V4 (Radiance) es una cuantización del modelo baidu/ERNIE-5.5-Flash-Preview, un transformer MoE desarrollado por Baidu, convertido por el usuario eniga a un contenedor propietario del servidor de inferencia Radiance, orientado exclusivamente a GPUs AMD. El modelo base es un MoE de 43 capas con 512 expertos enrutados y 10 activos por token, tamaño oculto de 4096, seis capas de atención DSA y un drafter especulativo DSpark de 7 tokens. La conversión aplica códigos de 3 bits (IQR-V4) a las proyecciones gate_up de los expertos y códigos de 4 bits a las proyecciones down, manteniendo el tronco en el block-FP8 original de Baidu.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización agresiva (trellis de 3 bits con rotación Walsh-Hadamard de 128 puntos y ajuste GPTQ sin calibración) sobre un MoE de gran tamaño; por otro, es un ejemplo de empaquetado para hardware AMD mediante ROCm, un ecosistema con menos tooling que el de NVIDIA. El contenedor ocupa 136,4 GB y no carga en transformers, vLLM ni llama.cpp: requiere una build específica de Radiance con el plugin `ernie55` en su variante int8, disponible en la rama `ernie55-iqr` (PR #794).

El modelo está pensado para servir en dos GPUs de 32 GB con un pool de memoria host de unos 84 GiB, con caché KV en int8 y decodificación especulativa de 7 tokens. La licencia es Apache 2.0, los idiomas soportados son inglés y chino, y el repo no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 6 capas de atención DSA (Deep Sparse Attention) y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos de 512 enrutados por token |
| Longitud de contexto | 131.072 tokens (max-model-len en la config de ejemplo) |
| Tipos de cuantizacion | Expertos gate_up: trellis IQR-V4 de 3 bits (u3) con GPTQ tras rotación fwht128; expertos down: 4 bits en codebook no uniforme de 16 niveles (w4nl) con escala E4M3 por cada 64 pesos; tronco: block-FP8 de Baidu; MLA kv_b y rope en bf16; mixers hyper-connection en f32; cabeza Markov DSpark en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor propietario `.rad` (Radiance); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE de 43 capas con 512 expertos enrutados y 10 activos por token, tamaño oculto 4096, seis capas de atención DSA (atención dispersa con índice latente) y un drafter DSpark de 7 tokens para decodificación especulativa. La atención MLA conserva las proyecciones `kv_b` y rope en bf16, y los mixers de hyper-connection se mantienen en f32. El tronco se conserva en el block-FP8 original de Baidu, ya que recuantizarlo perdería precisión sin ahorrar espacio.

La conversión a Radiance se realizó con `rad-convert` sobre dos R9700 durante aproximadamente 4,5 horas. No se usaron datos de calibración: no existen Hessians registrados de ERNIE, por lo que GPTQ ajusta cada peso de forma independiente. Los expertos de origen ya estaban en MXFP4, de modo que la conversión es una cuantización con pérdida sobre un formato ya con pérdida. Tampoco se seleccionaron expertos protegidos en bf16 porque esa elección requiere estadísticas de activación. La receta aplica una rotación Walsh-Hadamard de 128 puntos (fwht128) antes del ajuste y tres pasadas de descenso por coordenadas en las proyecciones down.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento nativo: el template `<ernie:think>` se devuelve como `reasoning_content` en Radiance.
- Tool calling mediante el template nativo `<ernie:tool_call>`.
- Razonamiento matemático y de código, evaluado en el corpus de calidad con documentos de GSM8K y código.
- Decodificación especulativa integrada mediante el drafter DSpark de 7 tokens, sin necesidad de un modelo draft separado.
- Soporte de contexto largo de hasta 131.072 tokens con caché KV latente en int8.
- Capacidades de agente multi-paso a través del modo de pensamiento y las llamadas a herramientas.

## Casos de uso

- Asistencia de código en producción: el modelo mantiene una alta fidelidad en documentos de código (97-99 % de acuerdo top-1 frente a la referencia), lo que lo hace adecuado para autocompletado, revisión de parches y generación de tests en pipelines de CI/CD.
- Razonamiento matemático por lotes: con contexto de 131k y decodificación especulativa, puede procesar problemas GSM8K encadenados o demostraciones largas, aunque es el dominio donde más divergencia acumula (88-96 % top-1).
- Agentes con tool calling: el template nativo `<ernie:tool_call>` y el modo de pensamiento permiten construir bucles de agente que consultan APIs y razonan sobre los resultados.
- Servicio de chat multi-turno en chino e inglés: el contexto largo y la caché KV int8 (580 bytes por token en las capas DSA) reducen el coste de conversaciones extensas.
- Despliegue en infraestructura AMD: es una de las pocas rutas documentadas para servir un MoE de este tamaño en GPUs Radeon AI PRO R9700 mediante ROCm, sin depender de CUDA.
- Investigación en cuantización extrema: el contenedor y la receta sirven como referencia reproducible para estudiar el impacto de trellis de 3 bits sobre MoE con expertos ya cuantizados en MXFP4.
- Procesamiento de documentación técnica bilingüe: el corpus de evaluación incluye prosa técnica y el modelo mantiene buena fidelidad en ese dominio, útil para resumen y extracción sobre manuales largos.

## Benchmarks y rendimiento

Calidad frente al contenedor IQ8R con expertos MXFP4 (gostar77/ernie-5.5-flash-iq8r-dspark-radiance), sobre 248 documentos y 102.296 posiciones:

| Metrica | Valor |
|---|---|
| KL media / mediana | 0,054 / 0,0078 |
| KL p99 / p99.9 | 0,86 / 2,95 |
| Acuerdo top-1 | 93,5 % |
| Perplejidad | 4,001 frente a 3,932 (×1,018) |
| Acuerdo top-1 en código | 97-99 % |
| Acuerdo top-1 en GSM8K largo | 88-96 % |

Rendimiento en dos AMD Radeon AI PRO R9700 (32 GB, límite 210 W, sin peer-to-peer PCIe), `tp: 2`, 4 secuencias, Radiance 2.4.1 con la rama `ernie55-iqr`, benchmark BetterBench:

| Metrica | MXFP4 (pesos parciales en NVMe) | Este, KV bf16 | Este, KV i8 |
|---|---:|---:|---:|
| Decode monostream (t/s) | 20,2 | 33,0 | 38,6 |
| Agregado 1 / 2 / 4 concurrentes (t/s) | 16,2 / 16,3 / 12,3 | 32,7 / 30,9 / 41,4 | 37,1 / 43,0 / 47,0 |
| TTFT p50 (s) | 2,28 | 0,71 | 0,68 |

Prefill (tokens de prompt / TTFT, caché de prefijo fría):

| Profundidad | MXFP4 | KV bf16 | KV i8 |
|---:|---:|---:|---:|
| 2k | 274 | 782 | 683 |
| 8k | 403 | 1.037 | 785 |
| 16k | 455 | 1.060 | 827 |
| 32k | 519 | 1.116 | 859 |
| 64k | 575 | 1.102 | 861 |

Con caché i8 el prefill es aproximadamente un 20 % más lento que con bf16 porque la fila int8 no está alineada a 16 bytes y usa el kernel wave en lugar del WMMA; a cambio, decode y concurrencia mejoran al liberar VRAM para expertos.

## Requisitos de hardware

- Dos GPUs de 32 GB (el ejemplo usa AMD Radeon AI PRO R9700) y unos 100 GB de RAM host libres para el pool de expertos.
- Configuración de referencia: `tp: 2`, `placement: expert_tiered`, `host-pool-mib: 86016` (unos 84 GiB de expertos fijados en memoria host), `kv-cache-dtype: i8`, `max-num-seqs: 4`, `max-model-len: 131072`, `max-num-batched-tokens: 2048`, `num-speculative-tokens: 7`.
- Con `host-pool-mib: 76800`, 4 secuencias a 131k de contexto exigen más VRAM de la que ofrece una tarjeta de 32 GB; por eso el ejemplo sube a 86016.
- Solo AMD con ROCm: requiere una build de Radiance con el plugin `ernie55` en variante int8 (rama `ernie55-iqr`, PR #794), no incluida en la release 2.4.1 estándar.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Throughput medido: 38,6 t/s en decode monostream y hasta 47,0 t/s agregados con 4 secuencias concurrentes y caché i8; TTFT p50 de 0,68 s.
- No cabe en GPUs de consumo convencionales: el contenedor pesa 136,4 GB y el pool de host añade decenas de GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| eniga/ernie-5.5-flash-iqr-v4 | MoE, 512 expertos, 10 activos | 131.072 | `.rad` (Radiance) | Apache 2.0 | AMD ROCm, 2×32 GB |
| gostar77/ernie-5.5-flash-iq8r-dspark-radiance | mismo modelo base | no disponible | `.rad` (Radiance) | no disponible | AMD ROCm |
| baidu/ERNIE-5.5-Flash-Preview | mismo modelo base | no disponible | no disponible | no disponible | no disponible |
| StillDeadcode/qwen3.8-next-flash-iqr-v4 | familia Qwen, MoE | no disponible | `.rad` (Radiance) | no disponible | AMD ROCm |

La comparación directa de rendimiento solo está publicada frente al contenedor IQ8R de gostar77, usado como referencia de calidad (KL, perplejidad y acuerdo top-1). No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con el modelo base en bf16, ya que Baidu no publica expertos en bf16.

## Limitaciones y advertencias

- Cuantización con pérdida sobre un formato ya con pérdida (MXFP4 a trellis de 3 bits), sin calibración: el ajuste GPTQ es por peso individual, no global.
- La referencia de calidad es el contenedor MXFP4 con tronco IQ8R, no el modelo en bf16; la divergencia real frente al original puede ser mayor.
- Mayor degradación en razonamiento largo de GSM8K (88-96 % de acuerdo top-1) que en código.
- Solo inglés y chino; no hay soporte declarado de otros idiomas.
- El contenedor no incluye chat template: hay que aportar `ernie55-chat-template.jinja` externamente.
- Dependencia de una rama no publicada de Radiance (PR #794); la release 2.4.1 estándar rechaza el contenedor.
- Exclusivo de AMD ROCm: no funciona en NVIDIA ni en stacks estándar de la comunidad.
- Requiere dos GPUs de 32 GB más ~100 GB de RAM host; el despliegue en una sola tarjeta no está soportado según la configuración documentada.
- Sin descargas ni validación comunitaria en el momento de la consulta; el autor es un particular, no Baidu.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/ernie-5.5-flash-iqr-v4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Rama de conversión: https://codeberg.org/eniga/radiance/src/branch/ernie55-iqr
- Pull request #794: https://codeberg.org/StillDeadcode/radiance/pulls/794
- Contenedor de referencia IQ8R: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
- Receta IQR-V4 de referencia: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
