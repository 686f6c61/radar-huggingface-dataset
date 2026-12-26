# AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp

## Resumen

Qwen3.5-9B-AX8860-llama.cpp es una distribucion de pesos GGUF del modelo multimodal Qwen3.5-9B de Qwen, preparada por AXERA-TECH para ejecutarse sobre los aceleradores NPU AX8860 y AX8860P mediante el backend generico ggml-axera de llama.cpp. El modelo base combina atencion lineal hibrilada Gated DeltaNet con atencion completa Gated Attention e incorpora un codificador visual nativo, de modo que admite entradas de texto e imagen (pipeline image-text-to-text).

El repositorio publica tres niveles de cuantizacion estandar de la comunidad (`Q4_K_M`, `Q8_0` y `BF16`) junto con el proyector multimodal `mmproj-BF16.gguf`. La propuesta diferencial es ejecutar los GGUF directamente en la NPU, sin reconversion offline a `.axmodel`, con reparto elastico de 1, 2 o 4 nucleos y servicio OpenAI-compatible con soporte multimodal y contexto de hasta 32K tokens.

Con 8.953.803.264 parametros (unos 8,95 mil millones), licencia Apache 2.0 y cerca de 4.700 descargas en el Hub, la ficha resulta relevante para equipos que despliegan inferencia de un modelo de casi 9B en hardware de borde AX8860 y necesitan conocer los rendimientos reales medidos (hasta 3.716 t/s de prefill y 41,63 t/s de decode en Q4_K_M con cuatro nucleos) y los requisitos de memoria de cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet + atencion completa Gated Attention, con codificador visual nativo (ViT) y proyector mmproj |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | Hasta 32.768 tokens en las pruebas publicadas (servidor lanzado con `-c 36864`) |
| Tipos de cuantizacion | `Q4_K_M` (5,28 GiB), `Q8_0` (8,86 GiB), `BF16` (16,68 GiB); proyector `mmproj-BF16.gguf`; en NPU, BF16 se convierte online a MXFP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estandar de la comunidad, sin reconversion a `.axmodel`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de casi 9.000 millones de parametros que combina dos tipos de mecanismo de atencion: capas de atencion lineal Gated DeltaNet, que reducen el coste de secuencias largas, y capas de atencion completa Gated Attention. A esto se suma un codificador de vision nativo (ViT) cuyas representaciones se proyectan al espacio del modelo de lenguaje mediante el archivo `mmproj-BF16.gguf`, habilitando la entrada conjunta imagen-texto.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. En lo que afecta a la ejecucion, la innovacion del paquete de AXERA-TECH es el backend `ggml-axera`: ejecuta los GGUF directamente en la NPU AX8860, reparte el calculo entre 1, 2 o 4 nucleos de forma elastica (hasta 3,54x de aceleracion en prefill y 3,73x en decode al pasar de 1 a 4 nucleos), mantiene `cpu graphs = 0` y compila y cachea en `AXERA_CACHE_DIR` las formas de computo la primera vez que se ejecutan. Las rutas de decoder son tambien batch/deteccion rapida de mas de 3.000 t/s de prefill en Q4_K_M; las capturas de memoria y viabilidad se basan en placas con CMM de 48, 64 y 112 GiB.

## Capacidades

- Generacion de texto en ingles y chino, con modo conversacional y compatibilidad con endpoints OpenAI `/v1/chat/completions`.
- Comprension imagen-texto: descripcion de escenas, lectura de rotulos en imagen y preguntas sobre fotografias (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones de formato largo, con ventana de contexto verificada de hasta 32K tokens.
- Soporte de cuantizacion a tres niveles para equilibrar velocidad y precision, incluido BF16 con conversion automatica a MXFP8 en la NPU.
- Ejecucion multimodelo en NPU sin paso offline: el mismo GGUF sirve en llama-bench, llama-server y modo CLI.
- Capacidades de codigo, matematicas, tool calling o agentes multietapa: no documentadas en la informacion disponible.

## Casos de uso

- Servicio de chat o asistente en dispositivos de borde con NPU AX8860: el lanzamiento con `sh run.sh -s 8080` expone una API OpenAI-compatible, y con 32K de contexto y un decode de ~31 t/s en Q4_K_M sirve conversaciones multiturno locales sin depender de la nube.
- Descripcion y analisis de imagenes en placa: el flujo `sh run.sh -i foto.jpg "..."` ejecuta el ViT y el LLM en el mismo dispositivo; con 896x896 la codificacion completa toma ~2,31 s, adecuado para inspeccion de carteles o lectura de rotulos en aplicaciones de campo.
- Control de calidad visual en cadenas de montaje: la resolucion de 1024x1024 procesada en ~2,93 s permite comprobar etiquetas y detalles de producto en linea a traves de la API multimodal.
- Procesado de documentos largos (hasta 32K): con 2.573 t/s de prefill y 31,49 t/s de decode en Q4_K_M, es viable ingerir informes extensos y responder preguntas sobre ellos en un solo proceso local.
- Evaluacion y benchmarking de hardware: los scripts `bench.sh` y los comandos `llama-bench` publicados permiten reproducir las cifras de 1, 2 y 4 nucleos y comparar cuantizaciones en una misma placa.
- Inferencia embebida en sistemas industriales o domesticos con restricciones de conectividad: el modo CLI (`sh run.sh -c`) y el servidor local funcionan sin servicios externos, y el reparto de 1 a 4 nucleos permite ajustar el consumo de la NPU al presupuesto de la placa.
- Prototipado academico con modelos de casi 9B en castellano o ingles: aunque los idiomas declarados son en y zh, la arquitectura general se usa habitualmente para investigacion multilingue; conviene verificar calidad en castellano antes de produccion (ver limitaciones).

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de inferencia sobre AX8860P (LPDDR5X-8533, ~192-195 GB/s), commit `334bf9025`, no de benchmarks academicos de calidad. Se incluyen porque son la metrica objetiva disponible.

Rendimiento por cuantizacion y numero de nucleos (llama-bench, 4K prefill / decode 128):

| Cuantizacion | Tamano | Nucleos | Prefill 4096 (t/s) | Decode 128 (t/s) | Escalado 4K | Escalado decode |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 5,28 GiB | 1 | 1.060,5 | 12,05 | 1,00x | 1,00x |
| Q4_K_M | 5,28 GiB | 2 | 2.113,5 | 21,79 | 1,99x | 1,81x |
| Q4_K_M | 5,28 GiB | 4 | 3.716,3 | 41,63 | 3,50x | 3,45x |
| Q8_0 | 8,86 GiB | 1 | 804,5 | 5,71 | 1,00x | 1,00x |
| Q8_0 | 8,86 GiB | 2 | 1.576,3 | 11,12 | 1,96x | 1,95x |
| Q8_0 | 8,86 GiB | 4 | 2.848,3 | 21,30 | 3,54x | 3,73x |
| BF16 | 16,68 GiB | 4 | 2.819,2 | 21,02 | 3,50x | 3,73x |

Escalado de contexto en llama-server (4 nucleos, Q4_K_M / Q8_0 / BF16, prefill / decode):

| Ventana | Q4_K_M | Q8_0 | BF16 |
|---|---:|---:|---:|
| 4K (4.096 tok) | 3.498,4 / 38,70 t/s | 2.752,4 / 20,67 t/s | 2.723,2 / 20,63 t/s |
| 8K (8.192 tok) | 3.149,4 / 37,27 t/s | 2.508,9 / 20,25 t/s | 2.486,4 / 20,15 t/s |
| 16K (16.384 tok) | 2.875,4 / 34,80 t/s | 2.330,2 / 19,53 t/s | 2.317,5 / 19,42 t/s |
| 32K (32.768 tok) | 2.573,6 / 31,49 t/s | 2.155,0 / 18,41 t/s | 2.145,6 / 18,40 t/s |

Vision (ViT, 4 nucleos, Q4_K_M + mmproj-BF16, imagen `bus.jpg`):

| Resolucion | Tokens totales | Codificacion ViT + prefill | Decode | Efecto |
|---|---:|---:|---:|---|
| 336x336 | 122 | 358,2 ms | 40,47 t/s | Detecta el autobus electrico y el rotulo |
| 448x448 | 218 | 614,4 ms | 40,39 t/s | Detecta rotulo y detalles de calle |
| 672x672 | 463 | 1.527,5 ms | 40,43 t/s | Reconoce pintura del autobus y fondo |
| 896x896 | 806 | 2.310,2 ms | 40,60 t/s | Lee "EMT Madrid" y "cero emisiones" |
| 1024x1024 | 1.046 | 2.934,1 ms | 40,39 t/s | Reconoce todo el texto de la carroceria |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Para el modelo base sin cuantizar se remite a la model card de Qwen/Qwen3.5-9B.

## Requisitos de hardware

- Plataforma objetivo: placas AX8860 o AX8860P con SDK V0.9.0 o superior; las tres cuantizaciones corren en placas con CMM de 48, 64 y 112 GiB segun version.
- Memoria por variante: 5,28 GiB (Q4_K_M), 8,86 GiB (Q8_0), 16,68 GiB (BF16, convertido en linea a MXFP8); anadir el `mmproj-BF16.gguf` y la cache KV para contexto largo.
- VRAM equivalente para GPU no disponible: el paquete esta orientado a NPU AXERA; no se publican cifras para CUDA.
- GPU de consumo: no aplica en la configuracion documentada; el despliegue usa la NPU integrada en la placa.
- Opciones de despliegue: llama.cpp con backend ggml-axera, mediante `bin/llama-server` (API OpenAI-compatible en el puerto 8080), `bin/llama-bench`, `run.sh`, `bench.sh` y modo CLI. El repositorio incluye binarios precompilados.
- Latencia y throughput medidos: decode de 40-42 t/s en Q4_K_M a 4 nucleos (24,0-25,8 ms por token), 21,0-21,3 t/s en Q8_0 y BF16, 12,05 t/s en Q4_K_M con un solo nucleo; prefill de hasta 3.716 t/s; vision de 0,36 s (336x336) a 2,93 s (1024x1024) por imagen.
- Reparto elastico: 1, 2 o 4 nucleos via `AXERA_CORES`, con 3,5x de aceleracion de prefill al pasar de 1 a 4 nucleos.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la informacion proporcionada; se incluye el estado de datos basicos del propio modelo y del base cuando constan. El resto queda como "no disponible".

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-AX8860-llama.cpp | 8,95B, GGUF Q4_K_M/Q8_0/BF16 | Hasta 32K verificado | Hasta 3.716 t/s prefill y 41,63 t/s decode en Q4_K_M, 4 nucleos (NPU AX8860P) | Apache 2.0 | Repositorio HF con ~4.700 descargas |
| Qwen/Qwen3.5-9B | 8,95B (mismo modelo base) | no disponible | no disponible (benchmarks de calidad no consultados) | Apache 2.0 | Repositorio HF del autor original |
| Alternativas comparables de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: la model card declara solo ingles y chino; no hay evaluacion publicada en castellano y la calidad en otros idiomas deben validarse antes de produccion.
- Contexto: el contexto maximo verificado en pruebas es 32K; el modelo se lanzo con `-c 36864`, pero no se documenta comportamiento mas alla de esa ventana.
- Rendimiento no extrapolable: las cifras de t/s corresponden a la placa AX8860P (LPDDR5X-8533, ~192-195 GB/s); otros modelos de placa o versiones de SDK pueden variar.
- Requisito de placas: depende de hardware AX8860/AX8860P y SDK V0.9.0+; no es ejecutable en GPU convencional ni en CPU con las cifras publicadas.
- Primera ejecucion: la primera vez se compilan y cachean las formas de computo en `AXERA_CACHE_DIR`, lo que anade latencia inicial; las cifras publicadas son en caliente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y la documentacion de AXERA para despliegues derivados.
- Riesgo de alucinacion: es un modelo generativo de lenguaje; no hay datos publicados de evaluacion de fiabilidad o tasas de alucinacion en vision ni texto.
- Capacidades no documentadas: no se acredita soporte de tool calling, function calling, agentes ni codigo/matematicas verificados con benchmarks; el pipeline declarado es image-text-to-text.
- No son documentos de confianza para decisiones medicas, legales o de seguridad sin revision humana, dado que no hay evaluacion publicada en la informacion disponible.
- Los scripts y binarios se distribuyen sin permisos de ejecucion por defecto en el Hub; hay que lanzarlos con `sh`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Backend ggml-axera y llama.cpp: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada
