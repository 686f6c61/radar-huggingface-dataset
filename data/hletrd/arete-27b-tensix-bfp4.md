# hletrd/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion en formato de bloque de punto flotante (block floating point) de NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B, empaquetada como tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica el usuario hletrd y el trabajo de cuantizacion y empaquetado lo firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El objetivo es ejecutar un modelo de ~27B parametros en hardware Tensix con precisiones nativas `bfloat4_b` y `bfloat8_b`, reduciendo el peso empaquetado a 18,572 GB (BFP4) o 31,927 GB (BFP8) frente al BF16 de referencia.

La relevancia de esta ficha es doble: por un lado, demuestra una via de despliegue en NPUs Tensix con metricas de rendimiento y energia publicadas (hasta 52,75 tok/s sostenidos en decodificacion con 4 chips Blackhole en BFP4); por otro, documenta una cuantizacion de 4 bits en bloque con una divergencia KL media de 0,02909 frente a BF16, medida sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, en modo plano y con plantilla de chat.

El repositorio ocupa 47,0 GB e incluye dos carpetas de precisiones empaquetadas. No se han publicado datos sobre idiomas soportados ni sobre arquitectura y entrenamiento en la informacion disponible; la model card solo identifica el modelo base y las precisiones usadas por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NousResearch/Arete-27B, ajuste fino supervisado de Qwen/Qwen3.8-27B) |
| Parametros totales | no disponible (el identificador del modelo indica 27B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: `bfloat4_b` y `bfloat8_b` (tiles Tensix empaquetados); resto de pesos en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

Detalle de las dos carpetas publicadas:

| Carpeta | Precisiones por componente | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Attention, DeltaNet y MLP en `bfloat4_b`; LM head en `bfloat8_b`; resto en `bf16` | 18,572 | 0,02909 |
| `bfp8-packed/` | Attention, DeltaNet y MLP en `bfloat8_b`; resto en `bf16` | 31,927 | 0,00071 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. La model card de esta cuantizacion solo indica que NousResearch/Arete-27B es un ajuste fino supervisado de Qwen/Qwen3.8-27B y que la cuantizacion aplica `bfloat4_b` o `bfloat8_b` a los bloques de atencion, DeltaNet y MLP, dejando el LM head en `bfloat8_b` (en la variante BFP4) y el resto de tensores en `bf16`. La mencion a DeltaNet en el reparto de precisiones sugiere la presencia de capas de atencion lineal en el modelo base, pero no se detalla su configuracion ni el numero de capas.

Tampoco se han publicado datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del ajuste. Lo unico documentado es el procedimiento de cuantizacion y empaquetado, realizado con las herramientas `tensix-bfp-gptq` (desempaquetado a BF16) y ejecutado con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0. La verificacion de fidelidad reportada indica que la decodificacion greedy de 32 tokens coincide con transformers (32/32) y que la PCC por capa es mayor o igual a 0,999975 en todas las filas evaluadas.

## Capacidades

- Generacion de texto en modo completado y con plantilla de chat (la evaluacion KL cubre ambos formatos).
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados y kernels especificos.
- Decodificacion greedy verificada numericamente frente a la implementacion de referencia en transformers.
- Soporte de decodificacion multi-token (MTP) en el runtime, aunque las metricas publicadas se tomaron con MTP desactivado.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole: el modelo se distribuye como tiles Tensix listos para `tensix-runner`, por lo que el caso principal es servir generacion de texto en TT-QuietBox 2 con 1, 2 o 4 chips, donde se reportan entre 21,09 y 49,41 tok/s en decodificacion tg128 segun configuracion.
- Despliegue con restricciones de memoria: la variante `bfp4-packed/` ocupa 18,572 GB empaquetados, lo que permite cargar el modelo en configuraciones de un solo chip Blackhole alli donde la variante BFP8 (31,927 GB) no cabria.
- Escenarios con presupuesto energetico ajustado: con BFP4 en un chip Blackhole se miden 84,9 W y 3,877 J/token en decodificacion sostenida, datos utiles para dimensionar instalaciones con limite de potencia por placa (p300c, 180 W).
- Evaluacion de calidad de cuantizacion: la metrica KL frente a BF16 (0,02909 en BFP4 y 0,00071 en BFP8) permite decidir entre ambas variantes segun la tolerancia a degradacion en una tarea concreta.
- Investigacion en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` y `bfloat8_b` por componente (attention, DeltaNet, MLP, LM head) en un modelo de ~27B.
- Conversiones a BF16 para otros runtimes: el desempaquetado con `tensix-bfp-gptq` permite recuperar pesos BF16 y reutilizarlos en stacks distintos de Tensix, aunque no se documenta compatibilidad con vLLM, llama.cpp u Ollama.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Fidelidad de la cuantizacion:

| Metrica | `bfp4-packed/` | `bfp8-packed/` |
|---|---:|---:|
| KL media frente a BF16 | 0,02909 | 0,00071 |
| Posiciones evaluadas | 16.240 | 16.240 |
| Corpus | WikiText-2 test y Wikipedia en coreano, plano y con plantilla de chat | idem |
| Coincidencia greedy-32 con transformers | 32/32 | no disponible |
| PCC por capa | >= 0,999975 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 18,572 GB empaquetados en `bfp4-packed/` y 31,927 GB en `bfp8-packed/`; el repositorio completo ocupa 47,0 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2 con 1, 2 y 4 chips).
- GPU consumer (NVIDIA, AMD): no disponible; el repositorio esta empaquetado como tiles Tensix y no se documenta ejecucion en GPU.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 (versiones de commit `ce67aea` para 1 chip, `cdf96e7` para BFP4 con 2 y 4 chips, `2e9d5c7` para BFP8 con 2 y 4 chips). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 entre 1.019,00 y 2.176,26 tok/s en BFP4 segun numero de chips; decodificacion tg128 entre 21,09 y 49,41 tok/s; sostenido entre 21,91 y 52,75 tok/s.
- Consumo: 84,9 W (1 chip BFP4) hasta 281,6 W (4 chips BFP8), con 3,877 a 7,040 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (`bfp4-packed/`) | no disponible (~27B por nombre) | no disponible | `bfloat4_b` + `bfloat8_b` + `bf16`, tiles Tensix | 21,09-49,41 tok/s tg128 en Blackhole; KL 0,02909 | Apache 2.0 | Hugging Face, 102 descargas |
| Arete-27B-Tensix-BFP8 (`bfp8-packed/`) | no disponible (~27B por nombre) | no disponible | `bfloat8_b` + `bf16`, tiles Tensix | 22,67-36,57 tok/s tg128 en Blackhole; KL 0,00071 | Apache 2.0 | misma ficha |
| NousResearch/Arete-27B | no disponible | no disponible | BF16 (modelo base sin cuantizar) | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | BF16 (modelo origen) | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de tarea ni de contexto para establecer comparativas de calidad frente a modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, aproximadamente 41 veces mayor que la de BFP8 (0,00071); para tareas sensibles a la precision conviene evaluar BFP8.
- Los pesos estan empaquetados como tiles Tensix: no son directamente cargables en transformers, vLLM, llama.cpp ni Ollama sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Las metricas de rendimiento se midieron con versiones concretas de `tensix-runner` y `tensix-kernels` y con MTP desactivado; no se garantiza que se reproduzcan en otras versiones.
- La evaluacion de fidelidad se limita a 16.240 posiciones de WikiText-2 y Wikipedia en coreano; no cubre otros dominios ni idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni idiomas soportados.
- La licencia Apache 2.0 es la del modelo base; las modificaciones se documentan en el fichero `NOTICE`, que conviene revisar antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio del runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
