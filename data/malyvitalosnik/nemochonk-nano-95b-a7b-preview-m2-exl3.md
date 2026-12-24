# MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-M2-EXL3

## Resumen
NemoChonk-Nano-95B-A7B-Preview-M2-EXL3 es una cuantizacion comunitaria de formato mixto del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE (mixture of experts) con 95B de parametros totales y 7B activos segun la nomenclatura del autor original. La build ha sido realizada por MalyVitalosnik y esta empaquetada especificamente para el motor de inferencia Shelf, con objeto de servir dos contextos simultaneos de 524.288 tokens en dos GPU Radeon AI PRO R9700 de 32 GB cada una.

El modelo resultante ocupa 57,734,095,834 bytes distribuidos en 14 ficheros de pesos y 60.662 tensores. Combina expertos enrutados en MXFP4 sin modificar, 25 matrices de atencion `wk` cuantizadas a 8 bits por peso en formato EXL3, embeddings y cabeza de salida en int8 con una escala por cada 32 pesos, y el resto de tensores del modelo principal y de la capa MTP en BF16 y F32 originales. El encoder de vision ha sido eliminado, por lo que la build es solo de texto.

Es relevante porque demuestra que es viable ejecutar contexto de 524K tokens en hardware AMD consumer/prosumer (dos R9700) mediante cuantizacion selectiva y decodificacion especulativa con MTP, manteniendo una calidad practicamente identica al modelo original: la divergencia KL media frente al original es de 0.00334 y la tasa de acierto en GPQA pasa de 86,7 % a 87,3 %, dentro del intervalo de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; incluye capa MTP (multi-token prediction) |
| Parametros totales | 95B segun nomenclatura del modelo base; 51.522.510.559 parametros de pesos completos reportados por los metadatos del Hub |
| Parametros activos | 7B segun nomenclatura del modelo base (A7B) |
| Longitud de contexto | 524.288 tokens maximo (524.289 rechazado en pruebas) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 28 capas y capa MTP, sin modificar), EXL3 8 bits por peso en 25 matrices `wk` de atencion, int8 con escala por cada 32 pesos en embedding y cabeza de salida, BF16/F32 en el resto de tensores principales y MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (14 ficheros, 60.662 tensores, 57,73 GB) |

## Arquitectura y entrenamiento
La build parte del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, del que hereda la arquitectura MoE con 95B de parametros totales y 7B activos. La cuantizacion es de formato mixto y selectiva: los 28 capas de expertos enrutados y la capa MTP conservan sus tensores MXFP4 originales; de las 253 matrices grandes fuera de los expertos enrutados, 25 (matrices key `wk`) se convierten a EXL3 de 8 bits por peso, mientras que 228 permanecen en BF16; los embeddings y la cabeza de salida pasan a int8 con una escala por cada 32 pesos. El encoder de vision se ha eliminado, aunque `config.json` mantiene los ajustes de vision originales.

El autor ha ejecutado pruebas de calidad sobre los tensores antes de empaquetarlos y verifico que los ficheros empaquetados producen los mismos tokens en sus prompts de comprobacion. La revision upstream utilizada es `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, porque este repositorio es una cuantizacion y no un entrenamiento. La innovacion tecnica de la build consiste en la receta de cuantizacion mixta para encajar dos contextos de 524K en 64 GB de VRAM agregada con decodificacion especulativa mediante MTP (3 borradores).

## Capacidades
- Generacion de texto en ingles y otros idiomas (idiomas no detallados en la model card).
- Razonamiento de conocimiento: 145/166 en GPQA (87,3 %) con una semilla y FP8 KV cache.
- Contexto largo extremo: procesa prompts de hasta 524.288 tokens.
- Capacidad de recuperacion en contexto largo: 17 de 18 codigos ocultos encontrados en dos prompts de 520K; el unico fallo estaba al 91 % del prompt.
- Decodificacion especulativa mediante capa MTP con 3 borradores, activada en las pruebas.
- No soporta vision: el encoder fue eliminado en esta build aunque el `config.json` conserve la configuracion.
- Tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de repositorios completos de codigo: los 524.288 tokens permiten ingerir el arbol completo de un proyecto mediano y consultar relaciones entre ficheros distantes en una sola pasada, con la ventaja de que cada prompt largo se lee una vez (278-286 s) y multiple decodificacion sale a 82-91 tokens/s.
- Investigacion documental de gran volumen: analisis de expedientes, legislacion o papers extensos donde se necesitan citas precisas en cualquier punto del documento; la recuperacion demostrada (17/18 codigos en 520K) es indicada para preguntas sobre informacion enterrada en el tramo final.
- Atencion a licitaciones que superan el contexto de modelos tipicos de 128K: el prompt completo cabe en memoria junto con un segundo contexto, permitiendose dos usuarios concurrentes con ventanas largas.
- Procesado de series largas de logs o trazas: la ventana de 524K encaja con incidentes de miles de lineas; la decodificacion mediante MTP mantiene el coste de salida razonable.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para investigadores que comparan EXL3+MXFP4 frente a GGUF en contextos largos (el autor incluia la comparativa de KL frente al GGUF UD-Q4_K_XL).
- Despliegue local de contexto largo en hardware AMD: alternativa para equipos con dos R9700 que necesiten un modelo MoE de 95B con 7B activos sin depender de CUDA.

## Benchmarks y rendimiento

| Prueba | Esta build | Original |
|---|---|---|
| GPQA (166 preguntas, una semilla) | 145/166 (87,3 %) | 144/166 (86,7 %) |
| Respuestas cortadas a 32.768 tokens | 7 | 8 |
| Divergencia KL media (48 textos) | 0,00334 [0,00276, 0,00397] | — |
| Concordancia top-1 con original | 98,23 % | — |
| KL del GGUF UD-Q4_K_XL (53,38 GB, F16 KV) | 0,00305 [0,00247, 0,00367] | — |

| Prueba de sistema | Resultado |
|---|---|
| Carga desde NVMe local | 3 min 57 s |
| VRAM pico | 33,54 GB y 33,51 GB por tarjeta (~665 MB libres) |
| Dos prompts de 520.192 tokens con 4.096 de salida | aceptados y completados |
| Decodificacion con ambos escribiendo | 91 y 82 tokens/s |
| Prefill de 520.192 tokens | 278-286 s (~1.850 tokens/s) |
| Solicitud mas larga | 524.288 aceptada, 524.289 rechazada |

La diferencia en GPQA (+0,6 puntos, IC 95 % de -3,0 a +4,2) no permite afirmar que exista mejora ni degradacion. El autor declara no reivindicar mejor calidad que el GGUF UD-Q4_K_XL. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM: dos Radeon AI PRO R9700 de 32 GB cada una; pico medido 33,54 y 33,51 GB por tarjeta (~665 MB libres). Con una sola tarjeta hace falta una build menor, como NemoChonk-Nano-95B-A7B-Preview-S01-EXL3.
- GPU NVIDIA, CUDA, RTX 4090, A100, H100: no probado; el autor no ha verificado compatibilidad.
- Motor: Shelf en commit `eecc10e745ab7da4465fd98f9ac83b0c9a5293e0`, compilado para `gfx1201`, con ROCm 7.2.4.
- Transformers, vLLM, llama.cpp y ExLlamaV3 estandar: no probado; el autor advierte de que no cargan esta combinacion de formatos.
- Servidor: `shelf-compute mistral5 --serve-stdio` (JSON lines). `shelf-server` HTTP no fue probado.
- Ejecucion en contenedor con limite de memoria de 60 GB y memlock ilimitado.
- Prefill sobre contexto de 520K: 278-286 s (~1.850 tokens/s); carga desde NVMe: 3 min 57 s.
- En maquinas NUMA el autor usa una preload library `mempol.so` que fuerza MPOL_BIND para evitar timeouts del escaneo NUMA automatico en colas de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GPQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible en detalle | 86,7 % | mistral-5-ecosystem-open-weight-license | HF oficial |
| Esta build M2-EXL3 | 95B / 7B | 524.288 | 87,3 % | misma licencia | HF comunidad, Shelf + 2 R9700 |
| GGUF UD-Q4_K_XL (53,38 GB, llama.cpp) | 95B / 7B | no probado en 524K en esta info | KL frente a original 0,00305 | misma licencia | llama.cpp |
| Build S01-EXL3 (una tarjeta) | 95B / 7B | no disponible | no disponible | misma licencia | HF comunidad |

Comparativa detallada no disponible: la informacion proporcionada solo cubre el original y dos builds del mismo autor.

## Limitaciones y advertencias
- La salida puede variar con la carga: con MTP activado, la salida greedy a temperatura 0 depende de si el modelo esta escribiendo en paralelo (texto de la model card incompleto en este punto).
- Los prompts largos se leen de uno en uno aunque quepan dos contextos: mientras se procesa un prompt de 520K, la otra peticion espera unos 280 segundos.
- El encoder de vision ha sido eliminado aunque el `config.json` conserve la configuracion de vision.
- No hay garantia de carga en Transformers, vLLM, llama.cpp ni ExLlamaV3 estandar; el formato mixto EXL3/MXFP4/int8 es especifico de Shelf.
- En maquinas NUMA el escaneo automatico puede provocar `P2P barrier timed out`; requiere la preload library `mempol.so` o desactivar el escaneo.
- La licencia es `mistral-5-ecosystem-open-weight-license` (no una licencia permisiva estandar); revisar el fichero `LICENSE.md` antes de uso comercial.
- Build no oficial: ni Mistral ni los autores de Shelf la han creado ni la respaldan.
- `SHA256SUMS` no cubre la model card.
- Se ha verificado GPQA solo con una semilla y 166 preguntas; la diferencia de calidad no es estadisticamente significativa frente al original.
- El propio autor no reivindica mejor calidad que el GGUF UD-Q4_K_XL en KL.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; aplican los del modelo base.
- Idiomas concretos no disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-M2-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build para una tarjeta: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-S01-EXL3
- Motor Shelf: https://github.com/kusuriya-labs/shelf
