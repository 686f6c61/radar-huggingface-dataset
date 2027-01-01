# AXERA-TECH/Inkling-2-Mini-AX8860-llama.cpp

## Resumen

Inkling-2-Mini-AX8860-llama.cpp es un paquete de inferencia publicado por AXERA-TECH que permite ejecutar el modelo Thinking Machines Inkling-2-Mini (26,07 mil millones de parametros totales, arquitectura MoE con transformer en bucle de 3 pasadas) sobre el SoC NPU AX8860P usando llama.cpp con el backend generico `ggml-axera`. El repositorio incluye dos pesos GGUF ya cuantizados (una version NVFP4 de alta precision de 21,34 GiB y una version mixta de 14,57 GiB), binarios ARM64 precompilados (`llama-server`, `llama-cli`, `llama-bench`, `llama-completion`, `llama-perplexity`), scripts de arranque y de benchmark, y un script para reproducir la receta de cuantizacion mixta.

El interes practico del modelo es doble: por un lado, Inkling-2-Mini introduce un transformer en bucle (3 pasadas) con atencion hibrida local/global mediante RelBias y Attention Sink; por otro, esta publicacion demuestra un flujo de despliegue 100 % sobre NPU (sin fallback a CPU ni errores NPU), con decodificacion ejecutada como grafo unico de 10 466 nodos y un rendimiento de 28,87 tokens/s en `tg128` (31-32,7 tokens/s estables) sobre un AX8860P de 48 GiB de CMM.

Es relevante ahora porque ofrece pesos GGUF estandar listos para `llama.cpp` en un chip NPU de borde, con metricas de precision (KLD, same top-1) documentadas frente a una referencia FP32/CPU, lo que facilita evaluar el compromiso entre velocidad y fidelidad numerica en entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (3 pasadas) MoE con atencion hibrida local/global (RelBias y Attention Sink) |
| Parametros totales | 26 070 390 272 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de `run.sh` permite sobreescribir con `CTX=32768`) |
| Tipos de cuantizacion | NVFP4, Q4_K, Q5_0 (version Mixed) y NVFP4 + BF16/MXFP8 (version NVFP4) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 (con la Model Acceptable Use Policy del modelo base) |
| Formato de pesos | GGUF (dos ficheros: `Inkling-2-Mini-Mixed.gguf` de 14,57 GiB y `Inkling-2-Mini-NVFP4.gguf` de 21,34 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 26,07B parametros con un transformer de 3 pasadas en bucle ("3-Pass Looped Transformer") y una atencion hibrida que combina mecanismos locales y globales mediante RelBias y Attention Sink. La model card describe 48 capas efectivas y una adaptacion especifica para el NPU AX8860P: en la version mixta, las capas `blk.0..19` conservan los 40 tensores de expertos en NVFP4 copiados byte a byte, mientras que 24 proyecciones de atencion, `output.weight` y los expertos de `blk.20..23` se cuantizan a Q4_K/Q5_0, ejecutandose todo de forma unificada en hardware NVFP4.

No se han facilitado en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, fase de RLHF/DPO o preentrenamiento). Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal. Si se indica que la decodificacion completa se ejecuta como un unico grafo NPU de 10 466 nodos y que el backend `ggml-axera` agrupa la ejecucion sin fallback a CPU (`0 CPU fallback / 0 bisect / 0 NPU_ERR`). La cuantizacion mixta se obtiene con el script `convert/make_inkling2_mixed.py`, que soporta varias recetas (`t3a`, `t2c`, `t2a`, `t1a`) sobre `llama-quantize`.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de cuantizacion NVFP4 y Q4_K/Q5_0 con ejecucion en NPU, pensado para inferencia local en borde.
- Despliegue con `llama-server` compatible con OpenAI endpoints (puerto 8080 por defecto).
- Uso en `llama.cpp` con modelos GGUF estandar, sin recetas ni formatos propietarios para el usuario final.
- Multilingue limitado a chino e ingles.
- Razonamiento en bucle: arquitectura de 3 pasadas que favorece el razonamiento iterativo interno.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.
- Modo de pensamiento: no se menciona ni se describen "etiquetas think" en la model card; no confirmado.

## Casos de uso

- Atencion al cliente en borde: `llama-server` expone una API compatible con OpenAI y permite integrar el modelo en un asistente conversacional multi-turno que se ejecuta integramente en el AX8860P, sin depender de la nube; los 31-32,7 tokens/s estables de `tg128` son suficientes para conversacion interactiva.
- Sustitucion de inferencia en la nube por inferencia local controlada: un despliegue privado con el GGUF mixto (14,57 GiB) cabe en el CMM de 48 GiB del AX8860P con un pico de 20,41 GiB; util para entornos donde los datos no pueden salir de la planta.
- Generacion de texto de larga entrada en pipelines de borde: con `pp2048` de 1 291,7 t/s en la version Mixed (1 042,8 t/s en NVFP4), el modelo procesa prompts largos o documentos extensos rapidamente en un dispositivo embebido.
- Evaluacion y benchmarking de precision numerica de cuantizaciones: el repositorio publica metricas KLD, PPL y same top-1 frente a FP32/CPU, por lo que es util para validar recetas de cuantizacion NVFP4/Mixed antes de adoptar una configuracion en produccion.
- Prototipado de asistentes en dispositivos industriales o de automocion con AX8860/AX8860P: scripts `run.sh` y `bench.sh` permiten pasar de la descarga al servicio OpenAI-compatible en pocos comandos, sin configurar variables NPU.
- Reproduccion de recetas de cuantizacion: el script `make_inkling2_mixed.py` y las recetas `t3a`/`t2c`/`t2a`/`t1a` sirven para generar GGUF personalizados a partir de `Inkling-2-Mini-NVFP4.gguf` sobre una maquina x86 antes de llevarlo al SoC.

## Benchmarks y rendimiento

Los datos proceden de-mediciones sobre AX8860P (4 nucleos NPU a 1,0 GHz, 48 GiB CMM) con `llama-bench -ngl 99 -fa 1 -b 2048 -ub 2048 -r 3` y `llama-perplexity -c 512 -b 512 -ub 512 --chunks 4`, comparados con una referencia FP32/CPU en x86 (PPL 6,5642).

| Version | Tamano | pp512 (t/s) | pp2048 (t/s) | pp4096 (t/s) | tg128 estable (t/s) | Carga en frio | CMM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mixed | 14,57 GiB | 1 003,81 ± 2,10 | 1 291,73 ± 27,13 | 1 017,00 ± 2,18 | 28,87 ± 2,98 (steady 31-32,7) | 26-38 s | 20,41 GiB |
| NVFP4 | 21,34 GiB | 768,28 ± 46,72 | 1 042,79 ± 19,71 | 751,44 ± 10,69 | 25,69 ± 2,43 (steady ~28,7) | 91-95 s | ~21-24 GiB |

| Version | Mean PPL | Mean KLD | Median KLD | Same top-1 |
|---|---:|---:|---:|---:|
| Mixed | 6,8269 | 0,04354 | 0,02435 | 89,90 % |
| NVFP4 | 6,6729 (correlacion 99,38 %) | 0,02451 | 0,01179 | 91,47 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/CMM: pico de 20,41 GiB en la version Mixed y ~21-24 GiB en la NVFP4; se recomienda una placa con 48 GiB de CMM o mas (112 GiB compatible).
- CPU/GPU: la ejecucion esta pensada para el SoC NPU AX8860P (4 nucleos NPU a 1,0 GHz) con el backend `ggml-axera`; la model card no describe GPU dedicadas (A100, H100, RTX 4090).
- En consumer GPU: no disponible como plataforma validada; el repositorio distribuye binarios ARM64 para AX8860P, aunque al ser GGUF estandar el flujo es compatible con `llama.cpp` en otras plataformas (no documentado por el autor).
- Almacenamiento: 15-22 GiB para los pesos, y >=25 GiB recomendado si se incluye el cache de compilacion (`AXERA_CACHE_DIR`) en NVMe SSD.
- Despliegue: `llama-server`, `llama-cli`, `llama-bench`, `llama-completion`, `llama-perplexity` precompilados en `bin/`; scripts `run.sh` y `bench.sh`. Otros motores como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: `tg128` estable de 31-32,7 t/s (~30,6 ms/token) en Mixed y ~28,7 t/s en NVFP4; `pp2048` de 1 291,7 t/s en Mixed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (AX8860P, Mixed) | 26,07B totales | no disponible | pp2048 1 291,7 t/s; tg128 ~31-32,7 t/s; same top-1 89,90 % | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (AX8860P, NVFP4) | 26,07B totales | no disponible | pp2048 1 042,8 t/s; tg128 ~28,7 t/s; same top-1 91,47 % | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (modelo base) | 26,07B totales | no disponible | no disponible | Apache 2.0 | HF (`thinkingmachines/Inkling-2-Mini`) |

No se dispone de modelos comparables adicionales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles (segun metadatos y model card); no se garantiza calidad en castellano.
- No se documentan contextos maximos certificados; el ejemplo de `CTX=32768` es un parametro de arranque, no una especificacion verificada.
- La cuantizacion NVFP4 y Q4_K/Q5_0 suponen una degradacion numerica frente a FP32: la version Mixed tiene Mean KLD 0,04354 y same top-1 del 89,90 %, con riesgo de alucinacion mayor que una version BF16/MXFP8.
- El despliegue esta validado sobre AX8860P y el backend `ggml-axera`; otros entornos requieren compilar `llama.cpp` y no cuentan con soporte del autor.
- El repositorio ocupa 38,7 GB y los pesos 15-22 GiB, con requisito de almacenamiento rapido y >=25 GiB con cache.
- La licencia Apache 2.0 hereda la Model Acceptable Use Policy del modelo base: hay restricciones de uso aceptable que deben revisarse antes de produccion.
- No se puede confirmar cual es la temperatura, muestreo recomendado ni prompt de sistema esperado: la model card no los incluye.
- No se dispone de soporte de tool calling, agentes ni vision confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Inkling-2-Mini-AX8860-llama.cpp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
