# 1bit-MONSTER/qwen3.6-27b-loom

## Resumen

`1bit-MONSTER/qwen3.6-27b-loom` es un paquete de inferencia para el modelo Qwen3.6-27B en formato GGUF (cuantización Q5_K_M, 19,51 GB), empaquetado como programa Loom (`.loom` + `model.json`) para su ejecución con el runtime `hrx-loom` sobre GPUs AMD, específicamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No es un modelo entrenado desde cero: el checkpoint subyacente es el GGUF no modificado de `unsloth/Qwen3.6-27B-GGUF`, y el valor añadido del repositorio es la selección de cuantización y el empaquetado para un motor de inferencia concreto.

El autor justifica la elección de Q5_K_M mediante una "escalera medida" de divergencia KL frente a la referencia BF16: Q5_K_M logra un 96,62 ± 0,28 % de coincidencia en el token top-1 (KLD medio 0,0074), superando el umbral autoimpuesto del 95 % con un margen de al menos un error estándar, mientras que Q4_K_XL (95,05 ± 0,34 %) no lo consigue y Q3_K_M (90,91 ± 0,45 %) queda claramente por debajo. Es relevante ahora porque documenta con metodología reproducible el compromiso tamaño-calidad en cuantizaciones GGUF y publica mediciones de rendimiento con decodificación especulativa (DFlash, profundidad 3) frente a llama.cpp ROCm.

El paquete está orientado a despliegue local en hardware AMD con memoria unificada, con soporte de decodificación especulativa y un servidor compatible con la API de OpenAI (`/v1/chat/completions`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura del modelo base; solo el empaquetado Loom) |
| Parametros totales | 27B (según la denominación del modelo base, Qwen3.6-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las mediciones de rendimiento llegan hasta 32k tokens de contexto) |
| Tipos de cuantizacion | Q5_K_M (paquete principal, 19,51 GB); la escalera medida incluye BF16, Q8_0, Q6_K, UD-Q4_K_XL y Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento: no se documentan número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que sí documenta el autor es el proceso de empaquetado: se parte del GGUF no modificado `Qwen3.6-27B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.6-27B-GGUF` (revisión `82d411ac`) y se genera un paquete Loom mediante el flujo de trabajo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo".

La innovación técnica destacable del paquete es la decodificación especulativa con DFlash a profundidad 3, que en las mediciones del autor eleva la velocidad de decodificación de 11,46 a 18,74 tok/s en prompts cortos y de 11,22 a 22,57 tok/s tras un prompt de ~2k tokens, a costa de una ligera reducción en prefill (de ~534 a ~505 tok/s). El runtime `hrx-loom` (versión 0.3.0) sirve el modelo con un preset de chat y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto conversacional mediante servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking` (desactivado en el ejemplo de la model card).
- Decodificación especulativa con DFlash (profundidad 3) para acelerar la generación.
- Servicio multi-stream: las mediciones incluyen 4 streams concurrentes con decodificación agregada de 46,1 tok/s.
- Capacidades de código, matemáticas, tool calling o agentes: no documentadas en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Despliegue local de un LLM de 27B en un equipo con Ryzen AI Max+ 395: el paquete Loom permite servir el modelo cuantizado a Q5_K_M (19,51 GB) aprovechando la memoria unificada del SoC, con un flujo de instalación de dos comandos (`loom-fetch` y `loom-serve`).
- Servidor de chat compatible con OpenAI para aplicaciones existentes: el endpoint `/v1/chat/completions` permite conectar clientes que ya hablan el protocolo de OpenAI sin adaptadores adicionales, con control del modo de razonamiento mediante `chat_template_kwargs`.
- Evaluación de cuantizaciones GGUF: la escalera de KLD y coincidencia top-1 publicada sirve como referencia metodológica para decidir qué cuantización usar según el presupuesto de memoria y la tolerancia a la degradación de calidad.
- Inferencia con prompts largos (hasta 32k tokens): las mediciones de prefill a 8k, 16k y 32k tokens (467-500 tok/s en Loom) respaldan casos de resumen de documentos extensos o análisis de contexto largo en local.
- Servicio concurrente para varios usuarios o sesiones: con 4 streams simultáneos el sistema sostiene 46,1 tok/s agregados, adecuado para un pequeño equipo de desarrollo compartiendo una única máquina.
- Benchmarking comparativo de motores de inferencia: el repositorio incluye el instrumento (`loom-benchmark perf.py`) y la metodología para comparar Loom frente a llama.cpp ROCm en el mismo hardware y con los mismos prompts.

## Benchmarks y rendimiento

Calidad de cuantización (KLD medio frente a BF16 y coincidencia top-1, medida con `llama-perplexity --kl-divergence`, 16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 53,81 GB | 0,0000 | 100,00 % |
| Q8_0 | 28,60 GB | 0,0008 | 98,78 ± 0,17 % |
| Q6_K | 22,52 GB | 0,0046 | 97,30 ± 0,25 % |
| Q5_K_M (este paquete) | 19,51 GB | 0,0074 | 96,62 ± 0,28 % |
| UD-Q4_K_XL (paquete anterior) | 17,61 GB | 0,0132 | 95,05 ± 0,34 % |
| Q3_K_M | 13,59 GB | 0,0536 | 90,91 ± 0,45 % |

Rendimiento en el paquete Q5_K_M (Ryzen AI Max+ 395, gfx1151, 2026-12-17):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| Con drafting (DFlash, profundidad 3) | 18,74 | 22,57 | 504,7 | 502,4 |
| Sin drafting (`draft_depth` 0) | 11,46 | 11,22 | 534,6 | 539,1 |

Comparativa Loom vs llama.cpp ROCm (medida sobre el paquete anterior UD-Q4_K_XL, no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 18,2 | 24,5 | +35 % |
| Decode tok/s, contexto 2k | 15,4 | 24,2 | +57 % |
| Decode tok/s, contexto 32k | 13,2 | 20,8 | +58 % |
| Prefill tok/s, documento 1k | 296,9 | 497,2 | +67 % |
| Prefill tok/s, documento 2k | 300,9 | 495,5 | +65 % |
| Prefill tok/s, documento 8k | 312,3 | 500,0 | +60 % |
| Prefill tok/s, documento 16k | 287,9 | 467,3 | +62 % |
| Prefill tok/s, documento 32k | 263,3 | 419,8 | +59 % |
| 4 streams, decode agregado | 38,6 | 46,1 | +19 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparativa Loom vs llama.cpp no es completamente equivalente: Loom usa drafting a profundidad 3 y llama.cpp ROCm no, y las mediciones son la mediana de una sola sesión.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 19,51 GB para los pesos Q5_K_M, más overhead del runtime y del pool de memoria (reservado de forma fija con `--pool_backing=fixed`).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está construido y medido específicamente en ese hardware.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete es un programa Loom para AMD y no se documenta su uso en otras plataformas.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` como servidor. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`. El GGUF subyacente puede usarse con otros motores (la comparativa incluye llama.cpp ROCm), aunque el paquete Loom en sí es específico de `hrx-loom`.
- Latencia y throughput: 18,74 tok/s de decodificación con drafting en prompts cortos, 22,57 tok/s tras ~2k de contexto, y ~500 tok/s de prefill hasta 2k de contexto en el paquete Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.6-27b-loom` (Q5_K_M) | 27B | no disponible (medido hasta 32k) | 96,62 % top-1 vs BF16; 18,74 tok/s decode con drafting en Strix Halo | Apache 2.0 | Hugging Face, 89 descargas, 0 likes |
| `unsloth/Qwen3.6-27B-GGUF` (base) | 27B | no disponible | Referencia BF16: PPL 7,3300 ± 0,29242 en wikitext-2-raw | Apache 2.0 (según el paquete) | Hugging Face |
| Paquete anterior `Qwen3.6-27B-UD-Q4_K_XL` | 27B | no disponible | 95,05 ± 0,34 % top-1 vs BF16; 17,61 GB | Apache 2.0 | Sustituido por este paquete |

No se dispone de datos de otros modelos de 27B comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta información sobre sesgos, alucinación, idiomas soportados ni limitaciones del modelo base; hay que consultar la documentación de Qwen3.6-27B para esos aspectos.
- La cuantización Q5_K_M introduce una degradación medible: 96,62 % de coincidencia top-1 frente a BF16 y KLD medio de 0,0074; para tareas sensibles a la precisión numérica conviene valorar Q6_K o Q8_0.
- Las mediciones de rendimiento son la mediana de una única sesión y, en la comparativa con llama.cpp, los motores no usan la misma configuración de drafting, por lo que los márgenes deben interpretarse con cautela.
- El paquete está construido y validado únicamente en AMD Ryzen AI Max+ 395 (gfx1151); no hay datos de funcionamiento en otras GPUs.
- En hosts con límite de memlock de 8 MiB, `loom-serve` requiere el arranque bajo `systemd-run` con el filtro de syscalls indicado, o elevar `ulimit -l`; de lo contrario puede fallar.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que se aplique también al checkpoint base de Qwen3.6-27B.
- El modelo tiene un historial muy reducido (89 descargas, 0 likes) y no hay pipeline declarado en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
