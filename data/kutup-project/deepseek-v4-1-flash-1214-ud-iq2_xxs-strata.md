# kutup-project/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Strata

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Strata es un pack de cuantizacion de tipo `.basalt` para el motor de inferencia `kutup-strata` (AMD RDNA 4, arquitectura `gfx1201`, con backend HIP/ROCm). Lo publica el proyecto kutup-project a partir de los pesos objetivo `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (formato UD-IQ2_XXS con Unsloth Dynamic 3.0) y del borrador especulativo oficial DSpark de `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un modelo base de tipo MoE con soporte de capabilities de visión (proyector multimodelo `mmproj-BF16`), una tabla Engram de 768 millones de filas y decodificacion especulativa nativa de 5 tokens mediante el drafter DSpark. En este pack, la cuantizacion IQ2_XXS se aplica a los expertos enrutados (384 expertos x 40 capas) mientras se preservan en alta precision las cabezas, routers, normas y la tabla Engram en `Q5_K`, lo que busca comprimir la huella de los expertos sin degradar el conocimiento parametrico ni la atencion.

El resultado ocupa 288,74 GiB en disco y esta verificado en un sistema con 2x Radeon AI PRO R9700 de 32 GB y 256 GB de DDR5, con el peso residente al 100% en VRAM + RAM y 0 B/tok de I/O a NVMe durante la ejecucion a contexto nativo de 1.048.576 tokens (FP8 KV). Es relevante porque demuestra una inferencia MoE de contexto millonario completamente residente sobre hardware AMD RDNA 4 de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tabla Engram, atencion densa y decodificacion especulativa DSpark (5 tokens) |
| Parametros totales | no disponible (el pack ocup 288.74 GiB; seccionado por componentes) |
| Parametros activos | no disponible |
| Longitud de contexto | 1,048,576 tokens (contexto nativo, KV en FP8) |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos enrutados, Unsloth Dynamic 3.0), Q5_K (tabla Engram), BF16 (proyector de vision), alta precision para atencion/routers/normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack nativo de `kutup-strata`); origen: GGUF (UD-IQ2_XXS) + BF16 `mmproj` |

## Arquitectura y entrenamiento

El pack se construye directamente a partir de dos fuentes oficiales: los pesos cuantizados `UD-IQ2_XXS` de Unsloth Dynamic 3.0 (repo `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`) junto con un proyector multimodelo `mmproj-BF16.gguf`, y el borrador especulativo oficial DSpark (`mtp.*`, 5 tokens) extraido del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El script de construccion es `build_deepseek41_pack.sh` del repositorio `kutup-inference`, y el autor indica explicitamente que no intervienen repackagers de terceros.

La arquitectura del modelo subyacente es un MoE con 384 expertos enrutados distribuidos en 40 capas, un bloque denso de atencion, shared experts, router y cabeza, mas una tabla Engram de 768 millones de filas. Esta tabla Engram se mantiene en `Q5_K` (125,89 GiB) por ser el componente que almacena conocimiento parametrico y, segun el autor, la cuantizacion agresiva a IQ2_XXS solo se aplica a los expertos enrutados. El pack distribuye el peso en cinco secciones: expertos enrutados (146,11 GiB), tabla Engram (125,89 GiB), bloque denso + atencion + shared + router + head (7,84 GiB), drafter DSpark con 3 capas objetivo (7,41 GiB) y proyector de vision (0,91 GiB).

El detalle de datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en formato de chat sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Soporte multimodal de vision mediante el proyector `mmproj-BF16` incluido en el pack.
- Decodificacion especulativa nativa con el drafter oficial DSpark de 5 tokens, integrada en el pack.
- Contexto nativo de hasta 1.048.576 tokens con KV en FP8.
- Tipo de pipeline: `text-generation` (segun el campo `pipeline_tag` de la ficha de Hugging Face).
- Capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking y multilinguesismo: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos completos o corpus extensos: la ventana de 1.048.576 tokens permite cargar libros, expedientes o repositorios enteros en una sola peticion sin troceado externo, manteniendo el KV en FP8 en memoria.
- Despliegue de inferencia MoE sobre hardware AMD RDNA 4: el pack esta verificado en 2x Radeon AI PRO R9700 de 32 GB + 256 GB DDR5, lo que permite servir el modelo de forma residente en estaciones de trabajo o nodos con GPUs Radeon en lugar de NVIDIA H100/A100.
- Experimentacion con decodificacion especulativa: el pack incluye el drafter DSpark integrado y los datos de rendimiento medidos (`20,29 tok/s` con `d=5`, `3,43 tok/step`), lo que sirve para evaluar tecnicas de speculative decoding sobre el motor `kutup-strata`.
- Servicio con capacidad de vision: el proyector `mmproj-BF16` incluido permite tareas que combinan imagen y texto (por ejemplo, describir capturas o extraer informacion de imagenes) dentro del mismo stack de inferencia.
- Entornos sin I/O a disco por token: el pack esta diseno para lectura completa en RAM + VRAM (`0 B/tok` de I/O a NVMe), adecuado para despliegues donde el almacenamiento es limitado o donde se busca latencia estable sin dependencia de cache de disco.
- Investigacion sobre trade-offs de cuantizacion en MoE: al separar expertos (IQ2_XXS) de conocimiento (Engram en Q5_K), permite comparar la calidad de respuestas frente a variantes como la pack `UD-IQ1_M` del mismo autor, que reduce tamano y acelera decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La ficha solo reporta metricas de ejecucion medidas por el autor:

| Metrica | Resultado medido |
|---|---|
| VRAM residente | GPU0 = 29,3 GiB (151/384 expertos calientes), GPU1 = 29,2 GiB (99/384 expertos calientes + 4,07 GiB DSpark 64/128) |
| RAM DDR5 residente | 226,4 GiB (99,8 GiB expertos frios + 125,9 GiB Engram Q5_K + 0,7 GiB embedding) |
| I/O a NVMe en ejecucion | 0 B/tok |
| Decodificacion con DSpark d=5 | 20,29 tok/s (3,43 tok/step, 73,2% de hit rate de expertos en GPU con prompt de 1 token en frio) |
| Contexto maximo verificado | 1.048.576 tokens (FP8 KV) |
| Variante UD-IQ1_M (referencia) | 242,1 GiB de pack, 42,75 tok/s en decodificacion en caliente, 181,5 GiB de DDR5 |

## Requisitos de hardware

- VRAM: 2x 32 GB en el escenario verificado (29,3 GiB y 29,2 GiB residentes en VRAM), con el resto del peso en DDR5.
- RAM del sistema: 256 GB DDR5 en el escenario verificado (226,4 GiB residentes); la variante `UD-IQ1_M` reduce el requisito a 181,5 GiB de DDR5.
- GPU verificadas: 2x Radeon AI PRO R9700 32 GB (AMD RDNA 4, `gfx1201`, backend HIP/ROCm con `kutup-strata`).
- GPUs recomendadas alternativas (A100, H100, RTX 4090, etc.): no disponible; el pack esta diseno especificamente para motor `strata-ds41` sobre AMD RDNA 4.
- Encaje en GPU de consumo: no disponible; no se documenta soporte para GPUs de consumo.
- Opciones de despliegue: `kutup-strata` + `kutup-inference` (`serve.sh` de `deepseek-v4.1-flash`), con descarga mediante `hf download`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (el formato `.basalt` es propio del motor).
- Latencia y throughput estimados: `20,29 tok/s` con DSpark `d=5` a contexto nativo completo y 0 B/tok de I/O; el autor indica que la variante `UD-IQ1_M` alcanza `42,75 tok/s`.

## Comparativa con modelos similares

| Modelo | Parametros / cuantizacion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Strata (este pack) | MoE, 384 expertos x 40 capas; UD-IQ2_XXS + Q5_K Engram; 288,74 GiB | 1.048.576 | 20,29 tok/s (DSpark d=5) | MIT | Hugging Face (kutup-project) |
| DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata | Mismo modelo base; UD-IQ1_M; 242,1 GiB | 1.048.576 (segun ficha del pack) | 42,75 tok/s en caliente | MIT | Hugging Face (kutup-project) |
| DeepSeek-V4.1-Flash-1214 (original) | MoE; pesos sin cuantizar | no disponible | no disponible | MIT (segun tags de la ficha) | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GGUF (Unsloth) | MoE; UD-IQ2_XXS Dynamic 3.0 | no disponible | no disponible | MIT (segun tags de la ficha) | Hugging Face (unsloth) |

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS en los expertos enrutados puede degradar la calidad frente a cuantizaciones mayores; no hay benchmarks publicados que cuantifiquen esa perdida.
- El pack solo es ejecutable con el motor `kutup-strata` sobre AMD RDNA 4 (`gfx1201`) con ROCm/HIP; no es portable a otras pilas de inferencia sin conversion.
- Requiere 256 GB de DDR5 en el escenario verificado, lo que limita su despliegue a estaciones de trabajo o servidores de alta memoria.
- El contexto de 1.048.576 tokens con KV en FP8 consume recursos y puede incrementar la latencia; no se reportan tiempos de prefill.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados en la ficha.
- Licencia MIT declarada en la ficha; conviene verificar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y del repo GGUF de Unsloth antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 2026-12-29); las cifras de rendimiento provienen exclusivamente del autor y no estan verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Strata
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GGUF de origen: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Variante UD-IQ1_M: https://huggingface.co/kutup-project/DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata
- Motor de inferencia: https://github.com/kutup-project/kutup-strata
- Script de construccion: https://github.com/kutup-project/kutup-inference/blob/main/quant/build_deepseek41_pack.sh
- Documentacion del proyecto: https://inference.kutup.dev
