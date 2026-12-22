# nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF es una cuantización GGUF derivada de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). El modelo original tiene 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia eficiente en hardware de consumo. Esta variante, publicada por el usuario nanashix74, modifica exclusivamente los tensores de expertos enrutados (ffn_gate_exps, ffn_up_exps, ffn_down_exps) convirtiéndolos de formatos IQ a K-quants para acelerar la decodificación en CPU mediante kernels AVX2.

La relevancia de esta versión radica en su optimización para escenarios de offload de expertos MoE a RAM del sistema (--n-cpu-moe en llama.cpp), un patrón común cuando se ejecutan modelos MoE grandes en GPUs con VRAM limitada. Según las mediciones del autor, la conversión a K-quants proporciona una mejora del 16% en velocidad de decodificación (de 27,9-28,9 tok/s a 32,8 tok/s) con una penalización mínima de calidad (divergencia KL media de 0,044 y aumento de perplejidad del 0,9%). El archivo único ocupa 29,54 GB y está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención dispersa y cabeza MTP |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B-A3B según nomenclatura del modelo base |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 64K tokens (configuración recomendada por el autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ3_XXS con expertos convertidos a Q3_K y Q4_K; KV cache f16 o q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, 29,54 GB / 27,51 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atención dispersa (sparse attention) y una cabeza MTP (Multi-Token Prediction). Incluye expertos compartidos además de expertos enrutados, y una tabla de embeddings n-grama por capa (per_layer_token_embd) de 11,5 GB que el autor conserva sin modificar. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica de esta variante GGUF concreta consiste en la reconversión de 112 tensores de expertos enrutados: 48 tensores IQ3_XXS pasan a Q3_K, 40 tensores IQ3_S pasan a Q3_K y 24 tensores IQ4_XS pasan a Q4_K. El resto de tensores (atención, expertos compartidos, cabeza MTP y tabla n-grama) se copian sin cambios del archivo original de Unsloth. El motivo es que los formatos IQ decodifican mediante tablas de búsqueda, lentas en x86, mientras que los K-quants disponen de kernels AVX2 rápidos. El coste es un archivo 0,8 GB más grande.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Modo de razonamiento ("thinking") con presupuesto de tokens configurable (el autor prueba con 4.096 tokens).
- Generación y edición de código: el autor evalúa 30 tareas Python difíciles con tests unitarios ocultos.
- Recuperación en contexto largo: needle in a haystack validado a 32K y 60K tokens con 6/6 aciertos.
- Soporte de tool calling y function calling (el autor menciona uso con --jinja para plantillas de chat).
- Capacidades de agente: el autor describe sesiones de agente de código con peticiones laterales (títulos, resúmenes) gestionadas con dos slots KV compartidos.
- Decodificación especulativa mediante borrador n-grama (--spec-type ngram-mod).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en portátil con GPU de 8 GB: el modelo puede ejecutarse con expertos en RAM y GPU para atención, logrando ~56 tok/s en edición de código con borrador n-grama y ~34 tok/s escribiendo, suficiente para autocompletado y refactorización interactiva.
- Agente de programación autónomo con contexto de 64K: la combinación de dos slots KV compartidos (-np 2 -kvu) permite que peticiones auxiliares del agente (títulos, resúmenes) no expulsen la conversación principal de la caché, reduciendo el tiempo de retorno de 9,6 s a 0,4 s.
- Análisis de documentos largos (32K-60K tokens): validado con 6/6 aciertos en needle in a haystack, adecuado para resumen y extracción de información en contratos, informes o bases de código extensas.
- Generación de código en pipelines de CI/CD: con modo thinking activado alcanza 85,6% en 30 tareas Python difíciles con tests ocultos, útil para revisión automática de PRs o generación de tests.
- Chat multi-turno de atención al cliente: la ventana de 64K y el soporte conversacional permiten mantener historiales extensos sin truncamiento agresivo.
- Inferencia en CPU pura o híbrida CPU-GPU: el formato K-quant de expertos acelera la decodificación cuando los expertos residen en RAM, siendo viable en equipos sin GPU dedicada o con VRAM muy limitada.
- Evaluación de modelos MoE cuantizados: útil para investigadores que comparan calidad y velocidad entre formatos IQ y K-quant en el mismo modelo base.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4060 Laptop (8 GB), i7-13650HX (6P+8E), 24 GB DDR5-4800, Windows 11, llama.cpp b12973, CUDA 12.9, contexto 64K, -fa on, KV q8_0, -np 1:

| Metrica | Original UD-IQ3_XXS | Este archivo | Cambio |
|---|---|---|---|
| Decode (escritura) | 27,9-28,9 tok/s | 32,8 tok/s | +16% |
| Prefill (prompt 12K) | 886-1.006 tok/s | 733-882 tok/s | ~-12% |
| Perplejidad | 2,970 | 2,997 | +0,9% |
| Divergencia KL media | — | 0,044 | — |
| Mismo token top-1 | — | 92,9% | — |
| Needle in haystack (32K/60K) | 6/6 | 6/6 | igual |
| Coding thinking off | 76,7% | 78,9% | +2,2 pts (no significativo) |
| Coding thinking on (4.096 tokens) | 88,9% | 85,6% | -3,3 pts (no significativo) |

Desglose de configuración acumulativa (mismo portátil, 64K contexto):

| Paso | Escritura | Edición código | Lectura 12K | Requiere |
|---|---|---|---|---|
| Original Unsloth, defaults | 29,8 tok/s | 27,7 tok/s | 342 tok/s | llama.cpp estándar |
| + este archivo (K-quant expertos) | 33,7 | 29,9 | 294 | llama.cpp estándar |
| + balanceo CPU MoE híbrido | 36,8 | 29,9 | 310 | PR #34600 (no mergeado) |
| + -ub 4096 -b 4096 | — | 31,2 | 885 | llama.cpp estándar |
| + memoria privada (--load-mode none) | — | 33,7 | 1.104 | llama.cpp estándar |
| + borrador n-grama corto | — | 56,2 | 850-1.100 | llama.cpp estándar |
| + parche GPU-CPU handoff | 39,9 | 62,1 | 930-1.100 | build propio, no upstream |

Con llama.cpp estándar (sin los dos parches): ~34 tok/s escribiendo, ~56 tok/s editando código y ~1.100 tok/s leyendo.

## Requisitos de hardware

- VRAM estimada: 8 GB es suficiente para atención y capas no-expertas con --n-cpu-moe 37 a 64K de contexto; el resto de expertos reside en RAM del sistema.
- RAM del sistema: 24 GB DDR5 recomendados por el autor; el archivo pesa 29,54 GB, por lo que se requiere al menos 32 GB de RAM total o memoria mapeada.
- GPU recomendadas: RTX 4060 Laptop (8 GB) validada por el autor; cualquier GPU con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) puede ejecutarlo con mayor proporción de capas en GPU.
- Consumer GPU: sí, cabe en GPUs de 8 GB con offload de expertos a RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench), Ollama (formato GGUF compatible), vLLM (soporte GGUF limitado, no validado por el autor), TGI (no validado).
- Latencia y throughput: ~34 tok/s escritura, ~56 tok/s edición de código, ~1.100 tok/s lectura con configuración recomendada en el portátil de prueba.
- Configuración recomendada por el autor: llama-server con -ngl 99 --n-cpu-moe 37 -c 65536 -fa on -ctk f16 -ctv f16 -ub 4096 -b 4096 -np 2 -kvu --threads 14 --threads-batch 20 --jinja --load-mode none --backend-sampling --cache-ram 0 --spec-type ngram-mod --spec-ngram-mod-n-min 4 --spec-ngram-mod-n-max 16 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo base sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ3_XXS | 35B-A3B | no disponible | Apache 2.0 | GGUF (2 shards, 28,74 GB) | Cuantización IQ original; 27,9-28,9 tok/s en el test del autor |
| Este archivo (K-quant experts) | 35B-A3B | 64K (config. recomendada) | Apache 2.0 | GGUF (1 archivo, 29,54 GB) | +16% decode, -0,9% perplejidad vs original |
| Modelos MoE comparables de 30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks comparativos con otros modelos MoE en la información proporcionada |

## Limitaciones y advertencias

- La cuantización IQ3_XXS con expertos Q3_K/Q4_K introduce una pérdida de calidad medible: +0,9% de perplejidad y 92,9% de coincidencia en token top-1 respecto al original.
- El prefill empeora ~12% respecto al original (733-882 tok/s vs 886-1.006 tok/s), lo que afecta a cargas con prompts muy largos.
- El autor advierte que Qwen4 a veces se niega a revelar una "frase secreta" encontrada en un documento largo; en sus pruebas, el original lo hizo 1/6 veces y este archivo 3/6 veces con esa formulación. Recomienda usar lenguaje neutro en pruebas de recall.
- El rendimiento óptimo depende de parches no mergeados en llama.cpp (PR #34600 para balanceo de CPU híbrida) y de un build propio (GPU-CPU handoff); con llama.cpp estándar el rendimiento es menor.
- La configuración con --cache-ram 0 es necesaria en equipos de 24 GB porque el valor por defecto (8 GB de caché de prompt en RAM) provocó cierres del servidor.
- En Windows es necesario añadir --load-mode none.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El modelo base Qwen4-35B-A3B y su model card original no están incluidos en la información proporcionada; las capacidades y limitaciones del modelo base deben consultarse en su repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de llama.cpp para balanceo CPU MoE híbrido: https://github.com/ggml-org/llama.cpp/pull/34600
