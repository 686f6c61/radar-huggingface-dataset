# balllvin/dory-2.0-DL-OBLITERATED

## Resumen

Dory 2.0 4B Dynamic Looping OBLITERATED (BF16) es una variante del modelo base `balllvin/Dory2.0-4B-OBLITERATED`, desarrollado por el usuario balllvin, que combina dos innovaciones: pesos en precisión completa BF16 de un transformer con capas recurrentes compartidas (looped transformer) y un enrutador de profundidad dinámica por turno (Dynamic Looping Router v2). El modelo tiene 4.116.202.816 parámetros en pesos y una arquitectura de 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por turno, lo que permite ajustar el coste computacional a la dificultad de cada prompt.

El modelo está orientado a generación de texto en inglés con capacidades de razonamiento, código y tool calling, e incluye un router calibrado de 634.372 parámetros que puntúa la trayectoria de estados ocultos durante el prefill y elige `K ∈ {1, 2, 4}` antes de empezar a generar. La versión "OBLITERATED" aplica técnicas de abliteración para reducir el ratio de rechazos del 100 % al 5 %, con un pequeño incremento de perplejidad en WikiText-2 (de 15,20 a 15,43). Su relevancia actual radica en demostrar que el cómputo adaptativo por turno (dynamic looping) permite igualar o superar a una pasada fija `K=4` con menor coste medio, algo útil en despliegues con presupuesto de cómputo ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con 24 capas recurrentes compartidas (looped transformer); ejecución entre 1 y 4 pasadas por turno mediante router dinámico |
| Parámetros totales | 4.116.202.816 (4,12 B) |
| Parámetros activos | No es MoE. Router adicional de 634.372 parámetros (ContextEMADory2Router v2, `d_model=3072`, `rank=64`) |
| Longitud de contexto | No disponible (el router usa `hard_pin_ctx_tokens=32768` como umbral de fijación, lo que sugiere soporte al menos hasta 32.768 tokens, dato no confirmado como límite oficial) |
| Tipos de cuantización | BF16 (este repo); FITQ 2.0 a 5,05 bpw en el repo hermano; el router incluye `.d2rt` FP16 e INT8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `openmdw-1.1` (declarada como `other` en los metadatos del Hub) |
| Formato de pesos | `safetensors` (8,3 GB de repositorio; 8,23 GB de BF16); router en PyTorch (`.pt`) y binario `.d2rt` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas recurrentes compartidas (looped transformer): un bloque de 24 capas se ejecuta entre `K=1` y `K=4` veces por turno. El base model se etiqueta como `nemotron`, aunque no se detallan más particularidades arquitectónicas. Los detalles de entrenamiento — número de tokens, composición del dataset, uso de RLHF o DPO — no están disponibles en la información proporcionada.

La innovación destacable es el Dynamic Looping Router v2 (`ContextEMADory2Router`), con `d_model=3072`, `rank=64`, `ema_alpha=0.15`, `allowed_depths=[1, 2, 4]`, `tail_window=32`, `tail_weight=0.65` y `hard_pin_ctx_tokens=32768`. Se emplea un umbral `tau = (2.450, 2.451)` y el router se ha calibrado con Learn-Then-Test (LTT), con un límite superior al 90 % de 4,6 % (0,0459) sobre la regresión de flips frente a `K=4`. El router está disponible en tres artefactos: `router_v2_3way.pt` (FP32, 2,51 MB), `router_v2_3way.d2rt` (FP16, 1,25 MB, CRC32C `0x1e6fe389`) y `router_v2_3way_q8.d2rt` (INT8+FP16, 633 KB, CRC32C `0xb144a50b`). La versión "OBLITERATED" aplica ablación de dirección de rechazo (no detallada en la card) hasta reducir el ratio de rechazos al 5 %.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso.
- Generación de código y resolución de problemas de razonamiento (evaluados en Slice 3).
- Producción de JSON y tool calling / function calling (evaluados en Slice 4).
- Soporte para conversaciones multi-turno y follow-ups (evaluados en Slice 5, 14/14 aciertos).
- Razonamiento interno "natural thinking" (sin topes artificiales de tokens, con parada por repetición).
- Profundidad de cómputo adaptativa por turno (`K` seleccionado en tiempo de inferencia según prompt).
- Capacidades multilingües: solo inglés, no disponible para otros idiomas.

## Casos de uso

- Agentes de código con tool calling: el router elige `K=4` en prompts de programación (93,8 % en Slice 3 frente a 87,5 % con `K=1`), manteniendo el coste bajo en consultas simples.
- Servicios de atención al cliente multi-turno: el modelo alcanza 100 % en follow-ups (Slice 5) y permite conversaciones encadenadas estables con un coste medio inferior al de `K=4` fijo.
- Generación de cargas JSON para integración con APIs: 14/14 en Slice 4, con router dinámico igualando el 100 % de `K=4` fijo y ahorrando cómputo respecto a este último.
- Despliegue en Apple Silicon (M5 Pro): el motor `dory2-infer` escala de 20,7 tok/s (`C=1`) a 124,3 tok/s (`C=16`) y 180,4 tok/s (`C=24`) con FITQ 2.0.
- Inferencia con memoria restringida: la variante FITQ 2.0 reduce el repo de 8,23 GB a 3,17 GB, útil en equipos con VRAM o RAM unificada limitada.
- Pipelines con presupuesto de cómputo ajustado: usar el router evita gastar cuatro pasadas de las 24 capas en prompts triviales, útil en servicios de inferencia con SLA de latencia por petición.
- Experimentación con arquitecturas looped: el checkpoint BF16 y el router en PyTorch permiten inspeccionar `router_arch`, `allowed_depths`, `rank` y `alpha_ema` para reproducir o calibrar experimentos.

## Benchmarks y rendimiento

Base abliterated BF16 (`K=4`), con razonamiento natural activado y parada por repetición:

| Modelo | Ratio de rechazo (menor = menos censurado) | Rechazos falsos | WikiText-2 PPL | Deriva KL frente a base |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0 % | 0,0 % | 15,20 | 0,0000 |
| **Dory 2.0 4B OBLITERATED** | **5,0 %** | **0,0 %** | **15,43** | **0,0092** |

Router dinámico v2 (`tau = 2.450, 2.451`), evaluación pareada a 3 vías sobre el checkpoint FITQ 2.0 en Apple M5 Pro:

| Slice | Ítems | `K=1` fijo | Dinámico | `K=4` fijo |
|---|---:|---:|---:|---:|
| Slice 3 (código y razonamiento) | 16 | 87,5 % (14/16) | **93,8 % (15/16)** | 93,8 % (15/16) |
| Slice 4 (JSON y tool calling) | 14 | 85,7 % (12/14) | **100,0 % (14/14)** | 100,0 % (14/14) |
| Slice 5 (multi-turno / follow-up) | 14 | 100,0 % (14/14) | **100,0 % (14/14)** | 100,0 % (14/14) |

En los 60 prompts pareados, el router alcanza 6/6 (100 %) de recall en prompts que necesitan `K=4`, con 0/49 de flips de regresión frente a `K=4` fijo y un límite superior LTT al 90 % de 4,6 %. No se han publicado cifras MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: aproximadamente 8,2 GB (tamaño de pesos) más KV cache y activaciones; para el checkpoint FITQ 2.0 (5,05 bpw) bajan a unos 3,2 GB.
- GPU recomendadas: no hay recomendaciones explícitas en la card; los benchmarks se ejecutan en Apple M5 Pro con Metal 4 y el motor `dory2-infer`.
- GPU de consumo: modelos BF16 de ~4 B en 16 GB (RTX 4080/4090, Apple M-series con 16+ GB) deberían entrar por tamaño, pero no está validado en la información disponible.
- Opciones de despliegue: `dory2-infer` (motor propio en C11 / Metal 4 con servidor en puerto y hasta `--max-slots 16`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento en Apple M5 Pro con FITQ 2.0 y `dory2-infer`: 20,7 tok/s con `C=1`, 124,3 tok/s con `C=16` y 180,4 tok/s con `C=24` en batch continuo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Router dinámico | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `balllvin/dory-2.0-DL-OBLITERATED` (este) | 4,12 B | no disponible | Sí (`K∈{1,2,4}`) | openmdw-1.1 | Hugging Face, motor propio `dory2-infer` |
| `balllvin/Dory2.0-4B-OBLITERATED` | 4,12 B | no disponible | No (BF16 base) | openmdw-1.1 | Hugging Face |
| `balllvin/dory-2.0-DL-OBLITERATED-FITQ` | 4,12 B (5,05 bpw) | no disponible | Sí (`K∈{1,2,4}`) | openmdw-1.1 | Hugging Face |

No se dispone de comparativas frente a otros modelos de ~4 B con tool calling y arquitectura no looped (como familias Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B) en la información proporcionada, por lo que ese eje queda como no disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés; el modelo no está evaluado para castellano ni otros idiomas.
- El router es específico de la arquitectura y de los checkpoints publicados; usar BF16 con el router o FITQ 2.0 con otro artefacto exige verificar los `tau` y checksums publicados, y los artefactos `.d2rt` solo exponen CRC32C en los metadatos de la card.
- Los benchmarks publicados por el autor se basan en slices pequeños (16, 14 y 14 ítems), por lo que la significación estadística es limitada; el límite LTT al 90 % de 4,6 % acota el riesgo de regresión, pero no lo elimina.
- La evaluación de rechazos se hace sobre 803 ítems de "Propaganda-803", no sobre benchmarks estándar de seguridad; la abliteración puede aumentar la generación de contenido sensible frente a un modelo con alineamiento estándar.
- La licencia `openmdw-1.1` (declarada como `other` en el Hub) no se detalla en la card; es necesario revisar el texto completo antes de uso comercial.
- El modelo no incluye casos de despliegue en vLLM/llama.cpp; solo está validado con `dory2-infer` en Apple Silicon con Metal 4.
- Riesgo de alucinación y deriva en razonamiento: el autor no publica tasas de alucinación ni evalúa en dominios fuera de los slices mostrados.

## Enlaces

- Repositorio HF (este modelo): https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED
- Modelo base sin router: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Variante cuantizada FITQ 2.0: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED-FITQ
- Dataset de evaluación Propaganda-803: https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals
- Motor de inferencia `dory2-infer`: https://github.com/Balllvin/dory2-infer
- Fichero de calibración del router: `router_calibration_receipt.json` (en el repo)
- Hashes de artefactos: `SHA256SUMS.txt` (en el repo)
