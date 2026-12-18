# goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX

## Resumen

Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de tercera generacion del modelo Qwen3-Coder-Next de Qwen, publicada por el usuario goodmai en formato MLX para Apple Silicon. Se trata de un modelo MoE de clase 80B con 48 capas, 512 expertos enrutados con top-10 activos y un experto compartido, disenado originalmente para generacion de codigo y tareas de razonamiento asociadas.

La particularidad de esta version es el esquema de cuantizacion PV-MACaQ, que combina rotacion Walsh-Hadamard por bloques de 64, pre-escalado por `std^0.5`, barrido de clipping, pulido V-step y reajuste por minimos cuadrados del pre-escalado. El resultado es un checkpoint de 33,17 GB (4,17 bits por peso) que mejora el SQNR medio de 18,21 dB (afinidad RTN ingenua) a 19,54 dB, con una mejora notable en las proyecciones `switch_mlp.down_proj` de los expertos enrutados (de 12,72 dB a 17,66 dB).

Su relevancia practica reside en que permite ejecutar un modelo de clase 80B en un Mac con 24 GB de RAM unificada mediante streaming de expertos desde SSD, alcanzando 14,74 tok/s de decode bajo SLO y 19,93 tok/s en la ultima peticion, con TTFT p50 de 5,467 s e ITL p50 de 69,0 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas recurrentes GDN (36 capas GDN + 48 capas totales, 512 expertos enrutados top-10 + 1 experto compartido) |
| Parametros totales | Clase 80B (no se proporciona cifra exacta verificada) |
| Parametros activos | No disponible (top-10 de 512 expertos enrutados + 1 compartido, sin cifra de parametros activos publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PV-MACaQ 3-bit (expertos MoE enrutados, group_size=64, hadamard_block=64, per_expert_pre_scale=true); PV-MACaQ 4-bit (densas, GDN y experto compartido, group_size=64, hadamard_block=64); affine 6-bit (embeddings y lm_head, group_size=64) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (49 shards), libreria MLX |
| Tamano del repo | 35,6 GB (33,17 GB de pesos, 4,17 bpw) |
| SQNR medio | 19,54 dB |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next emplea una arquitectura MoE con 48 capas, 512 expertos enrutados con top-10 activos por token y un experto compartido adicional. Una parte relevante de la red son capas recurrentes GDN (Gated DeltaNet), 36 en concreto, lo que introduce estado recurrente en lugar de atencion puramente cuadratica. Esta mezcla de atencion y recurrencia es lo que permite mantener un coste de inferencia manejable a pesar del tamano de clase 80B.

El proceso de cuantizacion aplicado por goodmai es un pipeline PV-MACaQ con streaming de shards: rotacion Walsh-Hadamard por bloques de 64, pre-escalado con `std^0.5`, barrido de umbrales de clipping, pulido V-step con valores `±1` y reajuste por minimos cuadrados del pre-escalado. Los expertos enrutados se cuantizan a 3 bits con pre-escalado por experto, mientras que las capas densas, las GDN y el experto compartido se mantienen a 4 bits; embeddings y `lm_head` quedan en 6 bits afines. El autor reporta determinismo greedy exacto entre configuraciones de cache de 6 GB y 3 GB (239/239 coincidencias), tool calls forzadas y automaticas correctas en 2,15 s, y cero estados no finitos o saturados en las 36 capas GDN recurrentes.

## Capacidades

- Generacion de codigo en multiples lenguajes (heredada del modelo base Qwen3-Coder-Next).
- Razonamiento multi-paso y resolucion de tareas de programacion complejas.
- Tool calling y function calling: el autor verifica llamadas forzadas y automaticas con resultado correcto en 2,15 s.
- Soporte de agentes y razonamiento multi-paso con estado recurrente GDN.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada; el modelo base Qwen3-Coder-Next lo soporta, pero esta cuantizacion no lo documenta explicitamente.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede ejecutarse en un Apple M4 Pro con 24 GB de RAM unificada mediante streaming de expertos desde SSD, ofreciendo 14,74 tok/s bajo SLO y TTFT p50 de 5,467 s, adecuado para autocompletado y generacion de codigo en un entorno de desarrollo local sin GPU dedicada.
- Generacion de codigo en pipelines de CI/CD: el soporte verificado de tool calling (forzado y automatico) permite integrar el modelo en flujos que invocan herramientas externas, como linters, ejecutores de tests o gestores de repositorios, con latencia de llamada de 2,15 s.
- Revision y refactorizacion de codigo en local: la ventana de contexto (no disponible) y la arquitectura hibrida con capas GDN permiten procesar ficheros y modulos completos en una maquina de sobremesa Apple Silicon sin enviar codigo a servicios en la nube.
- Agentes autonomos de programacion multi-paso: el modelo puede encadenar razonamiento, llamadas a herramientas y generacion de codigo en bucles de varios pasos, con estado recurrente GDN que reduce el coste de atencion en secuencias largas.
- Prototipado de asistentes tecnicos en portatiles Apple: con 33,17 GB de pesos en disco y streaming de expertos, es viable ejecutar un modelo de clase 80B en un portatil con 24 GB de RAM unificada, algo inviable con cuantizaciones tradicionales de mayor tamano.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible del esquema PV-MACaQ, con SQNR medido por capa y comparativa frente a afinidad RTN, util para investigar cuantizacion de MoE a 3 bits.
- Despliegue de codigo asistido en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache-2.0, encaja en escenarios donde el codigo no puede salir de la maquina del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor solo reporta metricas de cuantizacion y de inferencia en Apple M4 Pro 24 GB:

| Metrica | Baseline streaming (cache 6 GB) | SIEVE + Route Prior + PSR + Lookahead(2) + RAM tier 2 GB |
|---|---:|---:|
| SLO Decode | 11,44 tok/s | 14,74 tok/s |
| Last Req tok/s | 14,24 tok/s | 19,93 tok/s |
| TTFT p50 | 6,790 s | 5,467 s |
| ITL p50 | 83,5 ms | 69,0 ms |
| SSD Read | 97,62 GB | 60,94 GB |
| Cache Misses | 172.174 | 105.651 |
| RAM Hits | 0 | 9.445 |
| Swapouts | 250.124 | 179.240 |

| Metrica de cuantizacion | Valor |
|---|---:|
| SQNR medio PV-MACaQ | 19,54 dB |
| SQNR medio affine RTN | 18,21 dB |
| SQNR `switch_mlp.down_proj` RTN | 12,72 dB |
| SQNR `switch_mlp.down_proj` PV-MACaQ | 17,66 dB |
| Determinismo greedy 6 GB vs 3 GB | 239/239 |
| Tool calls forzadas + automaticas | correctas en 2,15 s |
| Estados no finitos en 36 capas GDN | 0 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 33,17 GB de pesos en disco; con streaming de expertos y cache de 6 GB en RAM mas tier de 2 GB, el autor lo ejecuta en un Apple M4 Pro con 24 GB de RAM unificada.
- GPU recomendadas: Apple Silicon (M4 Pro 24 GB verificado por el autor); no hay datos para NVIDIA A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: si, en Apple Silicon de gama alta con 24 GB o mas de RAM unificada usando streaming de expertos; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: Basalt (servidor con `--expert-streaming`, `--expert-cache-gb`, `--expert-eviction-policy sieve`, `--expert-route-prior`, `--expert-route-margin`, `--expert-psr`, `--expert-prefetch-depth`, `--expert-ram-tier-gb` y modo `--rest`). Al ser formato MLX, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput: 14,74 tok/s SLO decode, 19,93 tok/s en la ultima peticion, TTFT p50 de 5,467 s e ITL p50 de 69,0 ms en M4 Pro 24 GB con la configuracion optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX | Clase 80B MoE (no verificado) | No disponible | 14,74 tok/s SLO en M4 Pro 24 GB; SQNR 19,54 dB | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-Coder-Next (modelo base) | Clase 80B MoE | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-Coder-Next | No disponible | No disponible | No disponible | Apache-2.0 (heredada) | No disponible |

No se dispone de datos de benchmarks ni de otras cuantizaciones comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la propia ficha.

## Limitaciones y advertencias

- La cuantizacion a 3 bits en los expertos enrutados introduce perdida de calidad medible: el SQNR medio es de 19,54 dB, y aunque mejora el RTN, sigue siendo una cuantizacion agresiva que puede degradar tareas sensibles a precision.
- El modelo requiere streaming de expertos desde SSD para caber en 24 GB de RAM; sin esa configuracion, el footprint de 33,17 GB excede la memoria de muchos equipos Apple Silicon.
- El rendimiento medido (14,74 tok/s SLO, TTFT 5,467 s) corresponde a un Apple M4 Pro 24 GB con una configuracion especifica de Basalt; no hay datos para otras plataformas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-Coder-Next impone sus propios terminos que deben verificarse antes de produccion.
- No se documentan idiomas soportados ni longitud de contexto en la informacion disponible; no se debe asumir el contexto del modelo base sin verificarlo.
- El modelo tiene 35 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria muy limitada.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual ni de tasas de alucinacion para esta cuantizacion.
- El pipeline de inferencia depende de Basalt, una herramienta especifica del autor; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Los 49 shards de safetensors y el esquema de cuantizacion PV-MACaQ son especificos de MLX; la portabilidad a otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Demo Basalt (Run with Basalt): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX&role=moe-stream&lang=en
