# 1bit-MONSTER/qwen3.6-27b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.6-27b-mtp-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF cuantizado `Qwen3.6-27B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.6-27B-MTP-GGUF`. No es un modelo entrenado desde cero: es una distribución optimizada para ejecutar el modelo Qwen3.6 de 27.000 millones de parámetros en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el runtime `loom-serve` del ecosistema Loom, con decodificación especulativa DFlash activada por defecto.

Su relevancia radica en dos aportaciones concretas: por un lado, una selección de cuantización documentada con métricas de divergencia KL frente al BF16 de referencia (Q5_K_M con 0,0074 de KLD medio y 96,62 % de coincidencia en top-1), y por otro, un conjunto de mediciones reproducibles de rendimiento que muestran entre un 42 % y un 45 % más de velocidad de decodificación que llama.cpp ROCm sobre la misma máquina, con prefill entre un 63 % y un 73 % superior.

El paquete está orientado a un nicho muy específico: inferencia local de un modelo de 27B en un APU con memoria unificada, donde el ancho de banda de memoria es el cuello de botella y la decodificación especulativa marca la diferencia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6, con cabezas MTP para decodificacion especulativa); detalles internos no disponibles |
| Parametros totales | 27B (segun el identificador del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; las mediciones cubren hasta 32k tokens |
| Tipos de cuantizacion | Q5_K_M (paquete principal, 19,83 GB); la escalera de referencia incluye BF16, Q8_0, Q6_K, UD-Q4_K_XL y Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint sin modificar) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-27B en su variante MTP (multi-token prediction), distribuida por Unsloth en GGUF. El paquete Loom no modifica los pesos: los empaqueta junto con una configuración de ejecución (`model.json`) y programas `.loom` generados con el flujo `loom-skills`. La innovación técnica del paquete no está en el entrenamiento, sino en el runtime: decodificación especulativa DFlash con profundidad 3, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que evita el crecimiento elástico durante la inferencia.

La selección de cuantización se hizo con un criterio explícito y medible: el cuantizado más pequeño que supera el umbral del 95 % de coincidencia en el token top-1 frente al BF16 de referencia, con al menos un error estándar de margen. Q5_K_M (96,62 ± 0,28 %) cumple; UD-Q4_K_XL (95,03 ± 0,34 %) no. Las mediciones se realizaron con `llama-perplexity --kl-divergence` de un fork de llama.cpp en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. La perplejidad del BF16 de referencia es 7,3300 ± 0,29242. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking` (desactivado en el ejemplo de la model card).
- Decodificación especulativa integrada (DFlash, profundidad 3) que duplica aproximadamente la velocidad de decodificación respecto al modo sin draft.
- Soporte multi-stream: la model card reporta mediciones con 4 streams concurrentes.
- Capacidades de código y matemáticas: no disponibles de forma explícita en la información proporcionada (el modelo base Qwen3.6 las cubre, pero el paquete no las documenta).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas: no disponible.

## Casos de uso

- Asistente local en estación de trabajo con APU AMD Strix Halo: el paquete está calibrado para un Ryzen AI Max+ 395 con memoria unificada, donde ofrece 22,6 tokens/s de decodificación con drafting y 526-529 tokens/s de prefill en prompts de 1k-2k tokens, suficiente para uso interactivo de un modelo de 27B sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill medido se mantiene por encima de 426 tokens/s incluso con documentos de 32k tokens, lo que permite resumir o extraer información de contratos, informes o código fuente extensos en una sola pasada.
- Servicio de chat multi-usuario en una sola máquina: con 4 streams concurrentes el paquete reporta 46,7 tokens/s agregados, viable para un equipo pequeño que comparte un servidor de inferencia sin salida a la nube.
- Evaluación de cuantizaciones para ingeniería de modelos: la escalera KLD/top-1 publicada (BF16, Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, Q3_K_M) sirve como referencia metodológica para elegir cuantización con criterios estadísticos en lugar de intuición.
- Prototipado de agentes con razonamiento opcional: el control `enable_thinking` permite activar o desactivar la cadena de razonamiento por petición, útil para alternar entre respuestas rápidas y respuestas con mayor profundidad en el mismo despliegue.
- Benchmarking de runtimes de inferencia: el paquete incluye mediciones comparativas frente a llama.cpp ROCm con la misma máquina, los mismos prompts y el mismo GGUF, lo que lo convierte en un caso de estudio reproducible para comparar motores de ejecución en hardware AMD.

## Benchmarks y rendimiento

Fidelidad de cuantización frente al BF16 de referencia (KLD medio y coincidencia top-1, wikitext-2-raw, 16 ventanas de 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Mismo token top-1 |
|---|---|---|---|
| BF16 (referencia) | 54,66 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 29,05 GB | 0,0008 | 98,78 ± 0,17 % |
| Q6_K | 22,88 GB | 0,0046 | 97,30 ± 0,25 % |
| Q5_K_M (este paquete) | 19,83 GB | 0,0074 | 96,62 ± 0,28 % |
| UD-Q4_K_XL | 17,91 GB | 0,0130 | 95,03 ± 0,34 % |
| Q3_K_M | 13,82 GB | 0,0536 | 90,91 ± 0,45 % |

Rendimiento medido sobre el paquete Q5_K_M (Ryzen AI Max+ 395, gfx1151, loom-benchmark `perf.py`):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| Con drafting (DFlash, profundidad 3) | 22,61 | 22,63 | 526,3 | 529,3 |
| Sin drafting (`draft_depth` 0) | 11,57 | 11,41 | 535,0 | 539,0 |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete anterior UD-Q4_K_XL, no re-medida sobre Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 18,1 | 25,7 | +42 % |
| Decode tok/s, contexto 2k | 15,4 | 22,4 | +45 % |
| Decode tok/s, contexto 32k | 14,4 | 18,7 | +30 % |
| Prefill tok/s, documento 1k | 294,1 | 509,0 | +73 % |
| Prefill tok/s, documento 2k | 295,0 | 498,8 | +69 % |
| Prefill tok/s, documento 8k | 303,9 | 509,7 | +68 % |
| Prefill tok/s, documento 16k | 286,6 | 477,3 | +67 % |
| Prefill tok/s, documento 32k | 261,3 | 426,0 | +63 % |
| 4 streams, decode agregado | 38,4 | 46,7 | +22 % |

Advertencia metodológica de la propia model card: la comparativa Loom vs llama.cpp no usa la misma configuración de drafting en ambos motores (Loom con DFlash profundidad 3, llama.cpp ROCm sin drafting), y los valores son la mediana de una sola sesión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero Q5_K_M ocupa 19,83 GB, por lo que se necesita al menos ~20 GB de memoria accesible para el modelo, más overhead del runtime y de la caché KV.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es la plataforma sobre la que se generaron todas las mediciones.
- GPU dedicadas: no se documenta compatibilidad ni rendimiento en A100, H100 o RTX 4090; el paquete está orientado a AMD vía `--device=amdgpu://`.
- Consumer GPU: no disponible; el tamaño de 19,83 GB excede la VRAM de la mayoría de tarjetas de consumo, aunque cabría en modelos con 24 GB si el runtime lo soportase (no confirmado).
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve --model=Qwen3.6-27B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput: 22,6 tokens/s de decodificación con drafting y 526-529 tokens/s de prefill en prompts de 1k-2k; 46,7 tokens/s agregados con 4 streams.
- Alternativa de ejecución: llama.cpp ROCm con el mismo GGUF (rendimiento entre un 22 % y un 73 % inferior según métrica).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-MTP (Q5_K_M, paquete Loom) | 27B | No disponible (medido hasta 32k) | 22,6 tok/s decode, 526 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face, runtime Loom |
| Qwen3.6-27B-MTP (mismo GGUF en llama.cpp ROCm) | 27B | No disponible | 18,1 tok/s decode, 294 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen3.6-27B-MTP (UD-Q4_K_XL en Loom) | 27B | No disponible | 25,7 tok/s decode, 509 tok/s prefill; 95,03 % top-1 vs BF16 | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-MTP (Q3_K_M) | 27B | No disponible | 90,91 % top-1 vs BF16 (por debajo del umbral del autor) | Apache 2.0 | Hugging Face |

La comparativa relevante no es frente a otros modelos de 27B, sino frente a otras cuantizaciones y otros motores de ejecución del mismo modelo. No hay datos en la información proporcionada para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El paquete está diseñado y medido exclusivamente para AMD Ryzen AI Max+ 395 (gfx1151) con el runtime Loom; no hay evidencia de funcionamiento en otras GPU o en CPU.
- La comparativa de rendimiento frente a llama.cpp no emplea la misma configuración de decodificación especulativa en ambos motores, por lo que el margen reportado no es una comparación de igual a igual.
- Los valores de rendimiento son la mediana de una sola sesión; no se reporta varianza ni número de repeticiones para la comparativa entre motores.
- La tabla comparativa Loom vs llama.cpp se midió sobre el paquete UD-Q4_K_XL y no se ha re-medido sobre el Q5_K_M que distribuye esta ficha.
- El modelo puede alucinar como cualquier LLM; no se documentan evaluaciones de fidelidad factual ni de seguridad.
- No se especifican los idiomas soportados ni el sesgo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6 puede tener términos adicionales que no se detallan en esta ficha.
- En hosts con límite de memlock bajo (8 MiB por defecto) es necesario ajustar `ulimit -l` o usar `systemd-run` con el filtro de syscalls indicado, o el servicio fallará.
- El paquete tiene 123 descargas y 0 likes en el momento de la consulta: es un artefacto de nicho con validación comunitaria mínima.
- No hay datos sobre tool calling, visión, contexto máximo oficial ni benchmarks estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-mtp-loom
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3.6-27B-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
