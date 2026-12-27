# kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

BTL-4-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion en formato ROCmFP4 (4 bits) del modelo multimodal badtheorylabs/BTL-4, publicada por el usuario kingjones777. BTL-4 es un modelo MoE de vision con arquitectura `Qwen3_5MoeForConditionalGeneration`, 40 capas, 256 expertos con 8 activos, hidden size de 2048 y vocabulario de 248.320 tokens, lo que da un total de 34.660.610.688 parametros. El modelo original en bf16 ocupa unos 70,2 GB. Esta version lo reduce a unos 18,59 GB (4,29 bits por peso reales), lo que permite ejecutarlo en hardware AMD de memoria unificada como el Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB.

El objetivo de esta ficha no es solo la cuantizacion: es un artefacto pensado para un motor concreto, Super Roc (un fork de llama.cpp orientado a gfx1151), con el que el autor reporta 1.841 tok/s de prompt processing y 77,21 tok/s de generacion en un Ryzen AI Max+ 395 con 128 GB. Frente al control Q4_K_M (4,88 BPW reales, 19,71 GiB), LEAN ocupa un 12 % menos en disco y decodifica un 12 % mas rapido con calidad igual o superior segun la medicion del autor. Incluye mmproj en FP16 (0,9 GB) para entrada de imagen, pero la build medida no soporta vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas recurrentes (`Qwen3_5MoeForConditionalGeneration`) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (256 expertos, 8 activos) |
| Longitud de contexto | 131.072 tokens (verificado, contexto cargado en la medicion) |
| Tipos de cuantizacion | ROCmFP4 (4 bits, 4,25 o 4,5 BPW), Q5_K en embedding, FP32 en routers, FP16 en mmproj |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX / Super Roc) |

## Arquitectura y entrenamiento

El modelo base BTL-4 emplea la arquitectura `Qwen3_5MoeForConditionalGeneration`: un modelo de mezcla de expertos con 40 capas, 256 expertos por capa (8 activos), dimension oculta de 2048, vocabulario de 248.320 tokens y capas recurrentes. El autor indica que no hay tensores MTP (`mtp_num_hidden_layers: 0`), por lo que no es posible la decodificacion especulativa. No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si hubo RLHF o DPO.

La cuantizacion ROCmFP4 es un formato de 4 bits desarrollado para GPUs AMD (proyecto ROCmFPX): usa 4,25 bits por peso con una escala por cada 32 pesos y 4,5 bits por peso con dos escalas por cada 32 pesos. El desglose del repo es: expertos, atencion, capa de salida, capas recurrentes y expertos compartidos en ROCmFP4 (18,15 GB); embedding de entrada en Q5_K (0,35 GB); routers y capas recurrentes en FP32 (89 MB). El mmproj va en FP16 (0,9 GB). El repo suma 19,5 GB.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Modo thinking configurable (`chat_template_kwargs.enable_thinking`), desactivado por defecto en el ejemplo de lanzamiento.
- Tool calling: 7/8 aciertos en tool calls obligatorias y 7/8 en modo automatico segun el autor.
- Cache de prompt: en el turno 2, 6.962 de 6.986 tokens servidos desde cache.
- Vision (image-text-to-text) segun el pipeline declarado, pero la build medida reporta "vision: unsupported".
- Capacidades multilingues: no disponible.
- 256 expertos con 8 activos: permite buena relacion calidad/coste en inferencia.

## Casos de uso

- Asistente local en estacion de trabajo con Ryzen AI Max+ 395: el modelo cabe en 128 GB de memoria unificada y permite 32K-131K de contexto en local sin GPU dedicada, usando Super Roc.
- Automatizacion de agentes con tool calling: el soporte de `--jinja` y el 7/8 en tool calls lo hacen usable para pipelines con funciones externas, siempre que se testee antes en produccion.
- Generacion de codigo en local: 77,3 tok/s de media en dos prompts de codigo; viable para completado interactivo y scripts, no para grandes volumenes sin batching.
- Investigacion sobre cuantizacion de bajo bit en AMD: es un artefacto de referencia para medir ROCmFP4 frente a Q4_K_M (4,29 frente a 4,88 BPW reales).
- Despliegue en memoria unificada con cabecera HTTP compatible con OpenAI: el ejemplo de `superroc serve` expone `--served-model-name btl-4` y usa `--context 131072`, adecuado para integraciones con SDKs OpenAI.
- Chat de contexto largo con cache de prompt: la cache de 6.962/6.986 tokens acelera turnos de conversacion de varias iteraciones sobre documentos largos.
- Estandarizacion en hardware RDNA 3/3.5/4: el autor publica una "AMD Preview 1" que permite probar el modelo en gfx1100-1103, gfx1150 y gfx1200-1201, aunque sin velocidades medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos disponibles son mediciones propias del autor en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0:

| Metrica | Valor |
|---|---|
| Tamano LEAN | 18.597.336.928 B (17,32 GiB) |
| BPW real LEAN | 4,29 |
| Decodificacion relativa frente a Q4_K_M | +12 % |
| Calidad auto-reportada LEAN /10 | 9 |
| Control Q4_K_M size | 21.166.757.728 B (19,71 GiB) |
| Control Q4_K_M BPW real | 4,88 |
| Control Q4_K_M calidad /10 | 8 (dos pasadas, delta 0) |
| Tamano hermana STRIX | 17,39 GiB, 4,31 BPW |
| Mejora hermana STRIX frente a Q4_K_M | +11,4 %, 10/10 quality |

| Metrica de Super Roc 0.20.0 (Medido 2026-11-23) | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1841,2 |
| Prompt tok/s (p8k) | 1870,3 |
| Generacion tok/s (p1k) | 77,21 |
| Generacion tok/s (p8k) | 70,14 |
| Code generation tok/s | 77,3 (media de 2 prompts) |
| Tool calls obligatorias / auto | 7/8 / 7/8 |
| Cache prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada en esta build |
| Drafter | off |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: repo de 19,5 GB; pesos LEAN de 17,32 GiB; sumar ~0,9 GB de mmproj si se usa; con contexto de 131K y cache KV la memoria sube.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Otras GPU AMD: preview para RDNA 3 (gfx1100-1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). En GPUs con menos memoria que el modelo, Super Roc mantiene capas en memoria del sistema a menor velocidad.
- GPU NVIDIA / consumer dedicadas: no soportadas directamente, porque los tensores ROCmFP4 no los carga llama.cpp estandar.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull`, `lemonade chat`), llama-server con build ROCmFP4 (ROCmFPX o Super Roc).
- Variables de entorno recomendadas: `HSA_OVERRIDE_GFX_VERSION=11.5.1` y `GGML_HIP_ENABLE_UNIFIED_MEMORY=1`.
- Comando example llama-server: `-ngl 999 -fa on -dio --no-warmup --jinja -c 32768 --parallel 1`, mas `--mmproj mmproj-BTL-4-f16.gguf`.
- Latencia y throughput: ver tabla de benchmarks mas arriba (lo medido por el autor). No hay datos publicados para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPW / tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BTL-4-ROCmFP4-STRIX_LEAN-GGUF (este) | 34,6B MoE, 8 activos | 131K | 4,29 BPW / 17,32 GiB | 77,2 tok/s gen en Ryzen AI Max+ 395 | no disponible | HF, 475 descargas |
| BTL-4-Q4_0_ROCMFP4_STRIX-GGUF | 34,6B MoE, 8 activos | no disponible | 4,31 BPW / 17,39 GiB | +11,4 % frente a Q4_K_M, 10/10 calidad | no disponible | HF |
| Q4_K_M (control) | 34,6B MoE, 8 activos | no disponible | 4,88 BPW / 19,71 GiB | baseline, 8/10 calidad | no disponible | build de control |
| Q3_0_ROCMFPX | 34,6B MoE, 8 activos | no disponible | 4,45 BPW real (anunciado 3,50) | trampa de tamano, ver aviso | no disponible | no disponible |

No se han proporcionado comparativas con modelos de referencia como Qwen3-MoE o Llama 4 Scout; no disponible.

## Limitaciones y advertencias

- Vision no soportada por la build medida, aunque el pipeline declarado sea image-text-to-text y se incluya mmproj.
- No hay decodificacion especulativa: el modelo base tiene `mtp_num_hidden_layers: 0` y no tiene tensores draft. Pasar una bandera de especulacion/MTP carga el modelo y reporta READY pero produce basura.
- Q3_0_ROCMFPX es una trampa: su tamano real en disco (4,45 BPW) es mayor que LEAN (4,29 BPW) aunque anuncie 3,50. Hay que ejecutar `--dry-run` y leer el BPW real.
- El repo solo carga con builds ROCmFP4-capaces (ROCmFPX / Super Roc). llama.cpp estandar no reconoce estos tipos de tensor.
- El etiquetado de Hugging Face puede mostrar un BPW distinto porque no conoce los tipos ROCmFP4; fiarse de la cabecera del fichero.
- Licencia no disponible: no se puede garantizar uso comercial sin consultar al autor original `badtheorylabs/BTL-4`.
- Salida en castellano de Espana no verificada; no se han publicado idiomas soportados.
- Rendimiento medido en un solo hilo de peticiones (`--parallel 1`); sin datos de batching ni concurrencia.
- Los resultados de calidad /10 son juicios manuales del autor, no benchmarks estandarizados.
- Repositorio con 0 likes y 475 descargas: proyecto joven, poca validacion comunitaria.
- `kingjones777` y `kingjones30` parecen cuentas del mismo autor; la trazabilidad de responsabilidad en fallos no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/BTL-4
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de fallos en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (fork llama.cpp): https://github.com/charlie12345/ROCmFPX
- Hermana STRIX: https://huggingface.co/kingjones777/BTL-4-Q4_0_ROCMFP4_STRIX-GGUF
