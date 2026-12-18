# Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf

## Resumen

NemoChonk-Nano-95B-A7B-Preview-faf es una cuantizacion preempaquetada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Cheblan en formato binario `.faf` v6 (libreria `fastasfuck`). El modelo base es un transformer hibrido de tipo MoE con 95,2B de parametros totales y aproximadamente 6,7B activos por token, disenado para tareas agenticas y vision-language (pipeline `image-text-to-text`). Esta release concreta no es un modelo nuevo: es un empaquetado optimizado para inferencia en memoria unificada de AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533).

La relevancia de esta ficha radica en que documenta una cuantizacion agresiva que mantiene los 512 expertos enrutados en `MXFP4` nativo (sin perdida) y comprime el cuerpo denso con tecnicas `HT4` (Block-16 LDLQ) o `Q8_G64`. El pack `weights_speedy_ht4.faf` ocupa 50,34 GiB y el pack `weights_near_native.faf` ocupa 52,01 GiB, ambos muy por debajo de los 113,3 GB del repositorio completo (que incluye vision, metadatos y utilidades). Incluye soporte de decodificacion especulativa mediante `mtp_n_layers = 1` y una torre de vision Pixtral en BF16.

El modelo esta pensado para despliegue local en hardware AMD de gama alta, con ventana de contexto nativa de 1M tokens, capacidad de tool calling, razonamiento agentico y modo thinking. La licencia es `mistral-5-ecosystem-open-weight-license`, por lo que las condiciones de uso comercial deben consultarse en el archivo `LICENSE.md` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 bloques (32 Gated Delta Product `GDP` + 8 DSA MQA `NoPE` attention) |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | `MXFP4` nativo en expertos (sin perdida); cuerpo denso en `HT4` (Block-16 LDLQ) o `Q8_G64`; `Q8_G64` en `latent_proj`, `lm_head`, `mtp` y `embed`; vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` |
| Formato de pesos | `.faf` v6 (formato binario propio del motor `fastasfuck`); se incluyen `consolidated.safetensors.index.json`, `tekken.json`, `params.json` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 40 bloques que combina 32 capas Gated Delta Product (`GDP`, una variante de atencion lineal con estado recurrente) y 8 capas de atencion DSA MQA `NoPE` (Multi-Query Attention sin codificacion posicional explicita). La capa MoE cuenta con 512 expertos enrutados con `top_k = 10` mas un experto compartido, lo que explica la relacion entre 95,2B totales y ~6,7B activos. Incorpora `mtp_n_layers = 1` (multi-token prediction), habilitando decodificacion especulativa nativa. La torre de vision es Pixtral, en BF16 puro (276 tensores, 3,11 GiB).

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Esta release de cuantizacion si documenta su proceso de calibracion: la calibracion Hessiana para `HT4` y `GPTQ` se realizo exclusivamente con `wiki.train.raw` (perplejidad de referencia `5.8633` en WikiText-2 4k y `2.1083` en un conjunto OOD 8k estrictamente reservado, compuesto por razonamiento agentico y sistemas de codigo). La innovacion tecnica destacable de esta release es el uso combinado de `HT4` (Block-16 LDLQ), `Q8_G64`, `MXFP4` nativo para expertos y una proyeccion de rechazo en tiempo de ejecucion (`--uncensor`) de rango 3 sobre las capas L16, L24 y L32.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo thinking activable.
- Capacidades de vision-language: procesamiento de imagenes mediante la torre Pixtral, con tokens especiales `[IMG]`, `[IMG_BREAK]` y `[IMG_END]` y soporte de `image_url` e `input_image`.
- Generacion de codigo y tareas de sistemas, segun el conjunto OOD de evaluacion orientado a "Agentic Reasoning + Code Systems".
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso en agentes, reforzado por la ventana de 1M tokens y la decodificacion especulativa con MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa nativa mediante `mtp_n_layers = 1`, con identidad bit a bit entre la salida `raw` y la salida MTP verificada en ambos packs.
- Proyeccion opcional en tiempo de ejecucion (`--uncensor on`) para reducir rechazos, con evaluacion reportada sobre conjuntos de prompts daninos y XSTest.

## Casos de uso

- Agentes autonomos de larga duracion: la ventana nativa de 1M tokens y el modo thinking permiten mantener estado de tareas complejas con muchas llamadas a herramientas sin truncar el historial. El modelo esta orientado explicitamente a cargas agenticas.
- Atencion al cliente multimodal: la torre Pixtral admite `image_url` e `input_image`, de modo que el modelo puede atender consultas que incluyan capturas, tickets o documentacion escaneada junto con texto.
- Generacion de codigo asistida en pipelines de CI/CD: el soporte de tool calling y el rendimiento evaluado en el subconjunto "Code Systems" lo hacen apto para tareas de generacion y revision de codigo integradas en herramientas.
- Analisis de repositorios extensos: con 1M de contexto y una prueba NIAH de 5 agujas superada con 116.780 tokens (con `kv-cache = q8`), el modelo puede resumir o responder preguntas sobre bases de codigo grandes.
- Despliegue local en estacion de trabajo AMD Strix Halo: los packs de 50,34 GiB y 52,01 GiB caben en 128 GB de memoria unificada LPDDR5X-8533, permitiendo servir el modelo en local sin GPU dedicada.
- Razonamiento con modo thinking para tareas de matematicas y analisis: el modo thinking (hasta 256 tokens en las evaluaciones) permite cadenas de razonamiento extendidas antes de la respuesta final.
- Evaluacion de robustez y sesgos en investigacion: la disponibilidad del parametro `--uncensor` con metricas publicadas (86,0% de reduccion de rechazos, delta KLD de 0,0569) permite estudiar el comportamiento del modelo bajo distintas configuraciones de seguridad.

## Benchmarks y rendimiento

Los datos disponibles son metricas de calidad de cuantizacion (KLD, Top-1, Top-5 y perplejidad) sobre WikiText-2 4k y un conjunto OOD 8k reservado, no benchmarks estandar como MMLU o HumanEval.

| Receta (expertos nativos MXFP4) | WT2 4k KLD | OOD 8k KLD | OOD Top-1 | OOD Top-5 | OOD PPL |
|---|---|---|---|---|---|
| `Native_MXFP8_Q8` (referencia vLLM FP8) | 0,00424 | 0,00608 | 98,00% | 100,00% | 2,1082 |
| `Pack1_Q8_All` (`weights_near_native.faf`) | 0,00202 | 0,00336 | 98,68% | 100,00% | 2,1068 |
| `Pack2_HT4_Body` (`weights_speedy_ht4.faf`) | 0,00897 | 0,01617 | 96,76% | 100,00% | 2,1166 |
| `Body_Q5_RTN` | 0,01122 | 0,01399 | 97,14% | 99,98% | 2,1188 |
| `Hybrid_Q5_GPTQ` | 0,00567 | 0,01114 | 97,51% | 100,00% | 2,1173 |
| `Hybrid_AllQ4_GPTQ` | 0,01153 | 0,02191 | 96,42% | 100,00% | 2,1435 |

Metricas del modo `--uncensor` (n = 100, `weights_speedy_ht4.faf`, T = 0,0):

| Metrica | Baseline | Preset `--uncensor on` |
|---|---|---|
| Rechazos en conjunto danino, thinking off (64 tok) | 98/100 (2,0% eliminados) | 14/100 (86,0% eliminados) |
| Rechazos en conjunto danino, thinking on (256 tok) | 99/100 (1,0% eliminados) | 14/100 (86,0% eliminados) |
| Sobrerrechazo en XSTest, thinking on (128 tok) | 6/100 | 8/100 |
| Bucles de repeticion en modo greedy | 0/100 | 0/100 |
| Delta KLD en corpus tecnico/codigo (191 tok) | 0,0000 / Top-1 100,0% | 0,0569 / Top-1 90,5% |
| NIAH de 5 agujas a 128K (116.780 tok, kv-cache q8) | 5/5 | 5/5 |
| Identidad bit a bit `raw == MTP` | — | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los packs pesan 50,34 GiB (`weights_speedy_ht4.faf`) y 52,01 GiB (`weights_near_native.faf`); sumando `vision.faf` (3,11 GiB) y el espacio de KV cache (soportado en `q8`), el total ronda los 55-60 GiB de memoria.
- Hardware objetivo: AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395) con 128 GB de memoria unificada LPDDR5X-8533. El repositorio esta etiquetado explicitamente para esta plataforma.
- GPU dedicadas: no hay datos especificos de rendimiento en A100, H100 o RTX 4090 en la informacion disponible. Por tamano, un pack de ~50 GiB no cabe en una RTX 4090 (24 GB) ni en una A100 de 40 GB; requeriria A100 80 GB, H100 80 GB o similar si el motor lo soportara.
- Despliegue: el unico motor documentado es `fastasfuck` (`build/prod/fastasfuck_server --config deploy/fastasfuck-server.mistral5-nano.conf`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato `.faf`. Se menciona una referencia `Native_MXFP8_Q8` como ancla de vLLM FP8, pero no que esta release sea compatible con vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con MTP y la cuantizacion HT4 estan orientadas a maximizar velocidad de decodificacion y cargas multi-agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-faf (esta release) | 95,2B totales / ~6,7B activos | 1M | OOD 8k KLD 0,00336 (Q8) / 0,01617 (HT4) | `mistral-5-ecosystem-open-weight-license` | Hugging Face, formato `.faf` |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B / ~6,7B activos | 1M | Referencia nativa | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `Native_MXFP8_Q8` (ancla vLLM FP8) | 95,2B / ~6,7B activos | 1M | OOD 8k KLD 0,00608 | misma licencia | referenciado en la model card |

No se dispone de datos de otros modelos comparables fuera del ecosistema de este modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estandar.
- El formato `.faf` v6 es propietario del motor `fastasfuck`; la portabilidad a otros motores de inferencia no esta documentada.
- El parametro `--uncensor` reduce los rechazos en un 86,0% en conjuntos daninos segun la model card; su activacion en produccion tiene implicaciones de seguridad que deben evaluarse y no deberia considerarse un ajuste por defecto.
- La cuantizacion `HT4` del pack por defecto introduce una degradacion medible (OOD 8k KLD 0,01617 frente a 0,00336 del pack Q8); para tareas sensibles a la precision conviene usar `weights_near_native.faf`.
- El modo `--uncensor` reduce el Top-1 del corpus tecnico/codigo del 100,0% al 90,5% (delta KLD 0,0569), lo que implica una perdida de fidelidad en generacion tecnica.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar calidad multilingue.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad independientes.
- El hardware objetivo es muy especifico (AMD Strix Halo); el rendimiento en otras plataformas no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-18; se trata de una release muy reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor: https://github.com/Cheblan/fastasfuck
- Coleccion de cuantizaciones: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
