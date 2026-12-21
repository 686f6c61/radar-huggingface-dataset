# M31-Labs/Inkling-2-Mini-Coder-Eos-Needle

## Resumen

Inkling-2-Mini-Coder-Eos-Needle, comercializado como Aether Mini, es un adaptador LoRA de codigo para el modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicado por M31-Labs. Se distribuye en el formato propietario `.eosn` (v3) con ABI `looped-moe-lora-v1`, pensado para ejecutarse sobre el runtime Eos con kernels CUDA propios escritos en Go. El adaptador cubre las capas 14 a 23 del modelo base (rank 16, alpha 32) y actua sobre `attn_out`, `mlp_parallel`, `router` y `vocab_head`.

Su relevancia practica esta en el objetivo declarado de ejecucion en GPU de consumo con menos de 15 GiB de VRAM: la variante cuantizada `q4` ocupa 6.343.142 bytes y, segun el autor, consume 10.595 MiB en residente combinando expertos enrutados TQ3 con pesos densos Q4. Sobre un modelo base de arquitectura MoE enrutada, el adaptador mejora de forma sustancial las metricas de generacion de codigo: `pass@1` de ejecucion pasa de 0,2500 a 0,6250 (+37,50 puntos) tanto en NVIDIA L4 como en Tesla T4.

El entrenamiento se realizo en 96 pasos (48 en fase 1, reanudacion desde checkpoint `.eosckpt`, 48 en fase 2) sobre una NVIDIA L4, con una perdida que baja de 0,546297 a 0,330892 en la evaluacion de fase 2. El modelo se publica bajo licencia Apache 2.0, pero su uso esta ligado al ecosistema Eos y al formato `.eosn`, no a formatos estandar como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE enrutada con adaptador LoRA (looped-moe-lora-v1) sobre Inkling-2-Mini-Base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 y bf16 (formato `.eosn`); expertos enrutados en TQ3 y pesos densos en Q4 en la prueba de VRAM |
| Idiomas soportados | no disponible (se verifica fluidez general en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.eosn` (v3, ABI `looped-moe-lora-v1`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini-Base` (revision `b733a3f3232b24bf3f8015d80ca16705d972d40a`), un modelo base de arquitectura MoE enrutada. El adaptador es un LoRA con `rank=16` y `alpha=32` restringido a las capas `[14..23]` y a los modulos `attn_out`, `mlp_parallel`, `router` y `vocab_head`. El `geometry_hash` asociado es `c1411bc8ff82d3e89b9348c2de97b31934d15767fcab84d61e711f06bd5ee9d5`.

El entrenamiento se ejecuto en Go puro con kernels CUDA de Eos, en dos fases de 48 pasos cada una (96 en total) sobre una NVIDIA L4. La trayectoria de perdida registrada es 0,546297 inicial, 0,353320 en evaluacion de fase 1 y 0,330892 en evaluacion de fase 2. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Se publican cuatro artefactos: `v2` promovido (q4 y bf16) y `v1` preservado (q4 y bf16), con hash SHA-256 por fichero.

## Capacidades

- Generacion de codigo en tareas de sintaxis y de ejecucion, con mejora medida en AST valido, patrones y `pass@1`.
- Razonamiento tecnico general en ingles, verificado con explicaciones multi-frase sobre CAS y TCP/UDP.
- Ejecucion como adaptador de un modelo base MoE enrutada, con enrutado de expertos y pesos densos cuantizables de forma independiente.
- Servido mediante API compatible con OpenAI (`/v1/models` y `/v1/chat/completions`) a traves de `eos serve`.
- Decodificacion especulativa opcional (`--speculative auto`), con 14 aceptados de 47 borrador en la prueba publicada.
- Soporte de tool calling, agentes, modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en estaciones de trabajo con GPU de consumo: el adaptador `q4` ocupa 10.595 MiB en residente, por lo que cabe en tarjetas de 15-16 GiB (Tesla T4, RTX 4080) y permite servir un asistente de codigo local sin depender de la nube.
- Integracion en pipelines de CI como corrector de parches: con `pass@1` de 0,6250 en tareas de ejecucion, el modelo puede proponer correcciones que despues se validan con la suite de tests del repositorio.
- Servicio interno de completado de codigo via API OpenAI-compatible: `eos serve` expone `/v1/chat/completions`, de modo que herramientas existentes (editores, plugins) pueden apuntar al endpoint local sin cambios de cliente.
- Generacion de esqueletos y firmas de funciones: el modelo alcanza 0,8125 en AST valido frente a 0,0625 del base, lo que lo hace util para producir codigo sintacticamente correcto que luego se completa manualmente.
- Evaluacion comparativa de adaptadores LoRA sobre MoE: el repo publica artefactos v1 y v2 con hashes y metricas, lo que permite reproducir el delta de cada fase de entrenamiento en un banco propio.
- Prototipado en entornos con VRAM limitada: la prueba en Tesla T4 (15.360 MiB) con Python 3.13 y Node 22 confirma que el modelo convive con toolchains completos en la misma tarjeta.
- Experimentacion academica con decodificacion especulativa: el modo `--speculative auto` esta medido (6,98 tok/s frente a 15,14 tok/s sin especulacion), lo que sirve para estudiar el equilibrio entre aceptacion y rendimiento.

## Benchmarks y rendimiento

Evaluacion `eval-code` del autor: 16 tareas AST y 24 tareas de ejecucion.

| Variante | AST valido (16) | Patron (16) | Ref NLL | Compila (24) | `pass@1` (24) |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini-Base | 0,0625 | 0,8125 | 0,288295 | 0,2500 (6/24) | 0,2500 (6/24) |
| v1 q4 | 0,1250 | 0,8750 | 0,282281 | 0,3750 (9/24) | 0,3333 (8/24) |
| v2 bf16 | 0,8125 | 0,9375 | 0,264709 | 0,6667 (16/24) | 0,6250 (15/24) |
| v2 q4 | 0,8125 | 0,9375 | 0,265963 | 0,6667 (16/24) | 0,6250 (15/24) |

Rendimiento en Tesla T4 (15.360 MiB de VRAM) con `v2-q4`: mismas metricas que en L4 (AST 0,8125, compila 0,6667, `pass@1` 0,6250). `eos moe bench` (3 ejecuciones): 15,14 tok/s en decodificacion, 14,43 tok/s en prefill, carga en frio de 80.557,68 ms y carga en cache de 22,35 ms. Con especulacion automatica: 6,98 tok/s (14 aceptados de 47 borrador).

## Requisitos de hardware

- VRAM residente medida con `v2-q4`: 10.595 MiB (10,35 GiB), con 4,65 GiB de margen sobre 15 GiB.
- GPU validadas por el autor: NVIDIA L4 (22,5 GiB) y NVIDIA Tesla T4 (15.360 MiB).
- Cabe en GPU de consumo de 16 GiB o superior; no hay datos para tarjetas de 8-12 GiB.
- Despliegue exclusivamente mediante el runtime Eos (`eos moe prepare`, `eos serve` con backend CUDA y formato de expertos TQ3); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en T4: 15,14 tok/s de decodificacion y 14,43 tok/s de prefill; carga en cache de 22,35 ms.
- Requiere descargar por separado el modelo base `thinkingmachines/Inkling-2-Mini-Base` en la revision indicada y preparar una cache MoE con `--expert-formats tq3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `pass@1` publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Coder-Eos-Needle (v2 q4) | no disponible | no disponible | 0,6250 (eval-code, 24 tareas) | Apache 2.0 | `.eosn` via Eos |
| Inkling-2-Mini-Base | no disponible | no disponible | 0,2500 (misma eval) | no disponible | Hugging Face |
| Inkling-2-Mini-Coder v1 q4 | no disponible | no disponible | 0,3333 (misma eval) | Apache 2.0 | `.eosn` via Eos |

No se dispone de datos publicados de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- El formato `.eosn` y la ABI `looped-moe-lora-v1` son propietarios del runtime Eos; sin ese runtime el adaptador no es utilizable.
- No se publican datos de sesgos, composicion del dataset ni numero de tokens de entrenamiento, por lo que no es posible evaluar riesgo de contaminacion ni sesgo de dominio.
- El riesgo de alucinacion en codigo persiste: el `pass@1` de 0,6250 implica que aproximadamente un 37,5 % de las tareas de ejecucion no se resuelven correctamente.
- Las metricas proceden de una evaluacion interna de 16 y 24 tareas; no son comparables con HumanEval o MBPP y tienen alta varianza estadistica.
- La fluidez multilingue no esta verificada; solo se confirma ingles general.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base queda sujeto a los terminos de `thinkingmachines/Inkling-2-Mini-Base`, no detallados en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La decodificacion especulativa reduce el throughput medido (6,98 tok/s frente a 15,14 tok/s), por lo que no conviene activarla por defecto en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/Inkling-2-Mini-Coder-Eos-Needle
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Revision del modelo base: `b733a3f3232b24bf3f8015d80ca16705d972d40a`
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
