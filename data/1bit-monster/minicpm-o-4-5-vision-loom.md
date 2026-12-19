# 1bit-MONSTER/minicpm-o-4.5-vision-loom

## Resumen

`1bit-MONSTER/minicpm-o-4.5-vision-loom` es un paquete de despliegue para el modelo multimodal MiniCPM-o-4.5 de OpenBMB, empaquetado en el formato Loom (`.loom` y `model.json`) para su ejecución en GPUs AMD mediante el runtime `loom-serve` (hrx-loom). No se trata de un modelo nuevo ni de un fine-tune: el checkpoint subyacente es el GGUF oficial `OpenBMB/MiniCPM-o-4_5-gguf`, concretamente la cuantización `Q8_0` (8,71 GB), sin modificar.

El valor diferencial del paquete es la selección de cuantización y las mediciones asociadas. El autor establece un criterio de "sweet spot": la cuantización más pequeña que supera el umbral del 95 % de coincidencia en el top-1 de logits frente a la referencia F16. `Q8_0` alcanza un 95,42 ± 0,33 % con una divergencia KL media de 0,0255 frente a F16, mientras que las K-quants del upstream (`Q4_K_S` a `Q6_K`) se quedan en torno al 81-86 % con KLD ≈ 0,40, un comportamiento plano que el autor señala como defecto no investigado.

Es relevante para desarrolladores que despliegan modelos multimodales en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y quieren una vía de servicio con `loom-serve` que, según las mediciones del autor, supera a llama.cpp ROCm en prefill (hasta +87 % en documentos de 16k) y decode en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones cubren hasta 32k tokens) |
| Tipos de cuantizacion | Q8_0 (paquete incluido); el autor mide tambien Q6_K, Q5_K_M, Q4_K_M, Q4_K_S y F16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |
| Modelo base | OpenBMB/MiniCPM-o-4_5-gguf |
| Tamano del paquete Q8_0 | 8,71 GB |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151), runtime hrx-loom 0.3.0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (MiniCPM-o-4.5 de OpenBMB), ni los datos de entrenamiento, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo unico que se deduce del paquete es que se trata de un modelo multimodal (la etiqueta del repositorio incluye "vision" y el nombre del modelo base es MiniCPM-o-4_5), con un modo de razonamiento opcional controlado por el parametro `enable_thinking` en el chat template.

La contribucion tecnica del paquete es de despliegue, no de entrenamiento: generacion de programas `.loom` y una tarjeta `model.json` mediante el flujo `loom-skills`, con opciones de servicio como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El autor documenta una metodologia reproducible de evaluacion de cuantizaciones usando `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de `wikitext-2-raw`, con referencia F16 (PPL 15,8196 ± 0,82508).

## Capacidades

- Generacion de texto conversacional servida mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades multimodales de vision, segun la denominacion del repositorio y el modelo base MiniCPM-o-4.5.
- Modo de razonamiento opcional mediante `chat_template_kwargs.enable_thinking` (activado o desactivado por peticion).
- Procesamiento de contexto largo: las mediciones de rendimiento cubren prompts y documentos de hasta 32k tokens.
- Servicio concurrente: el benchmark incluye 4 streams con decode agregado de 167,6 tok/s.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente multimodal en hardware AMD de escritorio**: desplegar el modelo con `loom-serve` en un Ryzen AI Max+ 395 para consultas que combinan imagen y texto, con un paquete Q8_0 que cabe en 8,71 GB y mantiene el 95,42 % de coincidencia top-1 con la referencia F16.
- **Procesamiento de documentos largos**: el prefill medido de 794,7 tok/s a 32k tokens (frente a 472,3 tok/s de llama.cpp) permite analizar documentos extensos en una sola pasada sin trocear el contexto.
- **Servicio conversacional multi-usuario**: con 4 streams concurrentes y 167,6 tok/s de decode agregado, es adecuado para un servicio local de chat con varios usuarios simultaneos en una sola GPU integrada.
- **Evaluacion y seleccion de cuantizaciones**: el repositorio documenta una metodologia reproducible (KLD y same-top-1 sobre wikitext-2-raw) que sirve de plantilla para auditar cuantizaciones GGUF antes de llevarlas a produccion.
- **Integracion en pipelines con API OpenAI-compatible**: el endpoint `/v1/chat/completions` permite sustituir clientes existentes sin cambios de codigo, con control del modo de razonamiento por peticion.
- **Despliegue en entornos sin root**: el autor documenta el arranque con `systemd-run --user` y el fallback de IREE al proactor POSIX cuando `io_uring` no esta disponible, util en hosts con memlock de 8 MiB.
- **Benchmarking comparativo de runtimes**: las tablas de decode, prefill y roofline permiten comparar Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF.

## Benchmarks y rendimiento

Rendimiento del paquete Q8_0 medido el 2026-12-19 con `loom-benchmark perf.py` en un Ryzen AI Max+ 395 (gfx1151), hrx-loom 0.3.0, preset `chat`:

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens, greedy sin drafter) | 26,58 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 25,12 |
| Prefill tok/s (~1,1k) | 1690,4 |
| Prefill tok/s (~2,2k) | 1751,7 |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete anterior `Q4_K_M`, no re-medida sobre Q8_0):

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,4 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,9 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 921,7 | 1516,2 | +65 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 837,4 | 1539,6 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 774,9 | 1332,7 | +72 % | 2695,2 | 49 % |
| Prefill tok/s, documento 16k | 586,1 | 1093,6 | +87 % | 2353,6 | 46 % |
| Prefill tok/s, documento 32k | 472,3 | 794,7 | +68 % | 1877,5 | 42 % |
| Decode agregado, 4 streams | 132,9 | 167,6 | +26 % | 189,7 | 88 % |

Escalera de cuantizaciones medida el 2026-12-16 (KLD y same-top-1 frente a F16):

| Fichero | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| F16 (referencia) | 16,38 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete) | 8,71 GB | 0,0255 | 95,42 ± 0,33 % |
| Q6_K | 6,72 GB | 0,4414 | 85,93 ± 0,54 % |
| Q5_K_M | 5,85 GB | 0,4202 | 85,32 ± 0,55 % |
| Q4_K_M | 5,03 GB | 0,3947 | 83,65 ± 0,58 % |
| Q4_K_S | 4,80 GB | 0,4063 | 81,28 ± 0,61 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,71 GB para el paquete Q8_0 en peso; la referencia F16 ocupa 16,38 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"), memoria unificada; el paquete esta generado y medido en esa plataforma.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible en la informacion proporcionada; el paquete esta orientado a `loom-serve` sobre `amdgpu://`.
- Despliegue: `loom-fetch` + `loom-serve` (hrx-loom 0.3.0) con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. Compatible con llama.cpp como alternativa (se comparan ambos runtimes).
- En hosts con memlock de 8 MiB: arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o elevar `ulimit -l`.
- Throughput y latencia: 26,58 tok/s de decode y 1690-1752 tok/s de prefill con Q8_0 en Loom; 167,6 tok/s de decode agregado con 4 streams (medido sobre Q4_K_M).
- Nota: la comparativa frente a llama.cpp se midio sobre Q4_K_M, no sobre el paquete Q8_0 actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-4.5 Q8_0 (este paquete) | no disponible | no disponible (medido hasta 32k) | GGUF + Loom | Apache 2.0 | 8,71 GB; 95,42 % same-top-1 vs F16 |
| MiniCPM-o-4.5 Q4_K_M (upstream) | no disponible | no disponible | GGUF | Apache 2.0 | 5,03 GB; 83,65 % same-top-1, no supera el umbral del autor |
| MiniCPM-o-4.5 F16 (referencia) | no disponible | no disponible | GGUF | Apache 2.0 | 16,38 GB; PPL 15,8196 ± 0,82508 |
| Otros modelos multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete no modifica el checkpoint: cualquier limitacion del modelo base MiniCPM-o-4.5 (sesgos, alucinaciones, idiomas) aplica integramente.
- La informacion disponible no detalla sesgos conocidos, idiomas soportados ni comportamiento de alucinacion del modelo base.
- Las cuantizaciones K-quant del upstream (`Q4_K_S` a `Q6_K`) presentan un KLD plano de ~0,40 frente a F16; el autor lo describe como defecto no investigado. No se recomienda usar esas cuantizaciones si se necesita fidelidad alta respecto a F16.
- La comparativa de rendimiento frente a llama.cpp se midio sobre el paquete Q4_K_M anterior, no sobre el Q8_0 actual; los numeros no son directamente trasladables.
- El paquete esta orientado a `loom-serve` sobre AMD gfx1151; el soporte en otras GPU o en NVIDIA no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de OpenBMB y conviene verificar los terminos del repositorio upstream.
- El modo de razonamiento (`enable_thinking`) esta desactivado por defecto en el ejemplo de peticion; activarlo puede alterar latencia y formato de salida.
- El despliegue requiere `hrx-loom` 0.3.0 y, en hosts con memlock bajo, configuracion adicional de `systemd-run` o `ulimit -l`.
- El repositorio tiene 298 descargas y 0 likes en el momento de la consulta; es un paquete de terceros, no oficial de OpenBMB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-4.5-vision-loom
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-o-4_5-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
