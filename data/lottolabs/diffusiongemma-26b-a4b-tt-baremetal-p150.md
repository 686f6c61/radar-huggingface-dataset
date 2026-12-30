# Lottolabs/DiffusionGemma-26B-A4B-TT-Baremetal-P150

## Resumen

DiffusionGemma-26B-A4B-TT-Baremetal-P150 es un paquete de despliegue preparado por Lottolabs para ejecutar el modelo `google/diffusiongemma-26B-A4B-it` de Google directamente sobre una única tarjeta Tenstorrent Blackhole P150a, sin TT-Metal, sin Docker y sin PyTorch en el dispositivo. Se distribuye como un bundle `ttx.bundle/v1` que incluye pesos cuantizados, runtime C++20 precompilado, firmware RISC-V embebido para los núcleos Blackhole y un servidor compatible con la API de OpenAI.

El modelo base es un diffusion LLM con 26B parámetros totales y 4B activos por paso (esquema MoE), diseñado por Google para generar tokens mediante un proceso de difusión sobre un lienzo de 256 tokens en lugar de la decodificación autorregresiva clásica. Lottolabs aplica cuantización mixta BFP4 (expertos MoE) y BFP8 (atención, MLP denso, LM-head y KV cache) para encajar el modelo completo, con contexto nominal de 262.144 tokens, en los 32 GiB de GDDR6 de la P150a (18,36 GiB usados).

Es relevante porque demuestra que un modelo MoE de difusión de 26B puede servir en un acelerador no-GPU con latencias de 132,5–134,9 ms/step y throughput de decodificación de 157–207,7 tok/s, además de ofrecer prefill de 1.708–1.831 tok/s y reutilización de prefijos de 16k en 315,5 ms. Para desarrolladores que evalúan alternativas a GPU en inferencia de LLM open source, el bundle es un punto de partida reproducible y con servidor OpenAI-compatible listo para usar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion LLM MoE (modelo base `google/diffusiongemma-26B-A4B-it`) |
| Parametros totales | 26B (denominación del modelo base) |
| Parametros activos | 4B (denominación del modelo base) |
| Longitud de contexto | 262.144 tokens (256K nominales) |
| Tipos de cuantizacion | BFP4 para los 128 expertos MoE; BFP8 para atención, MLP denso, LM-head y KV cache |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use para pesos (runtime Apache-2.0) |
| Formato de pesos | `dg26b_bfp4.dgq` (pesos empaquetados) y `embed_tokens.bf16`; bundle `ttx.bundle/v1` |

Otros datos del paquete: generación con lienzo de 256 tokens por paso de difusión; VRAM/DRAM usada 18,36 GiB sobre 32 GiB GDDR6; 120 núcleos Tensix a 1,35 GHz; KMD >= 2.11.0; repo de 16,9 GB.

## Arquitectura y entrenamiento

El paquete envuelve el modelo base DiffusionGemma-26B-A4B-it de Google, que emplea un esquema de difusión sobre token canvases: en lugar de predecir el siguiente token de forma autorregresiva, el modelo genera bloques de 256 tokens mediante pasos de difusión iterativos, lo que permite controlar el número de pasos, la temperatura (t_max, t_min), el umbral de confianza (conf_thresh) y la cota de entropía (entropy_bound). La arquitectura subyacente combina una mezcla de expertos (128 expertos, 4B parámetros activos de 26B totales) con atención y MLP denso; los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están presentes en la información disponible.

En el lado del despliegue, Lottolabs implementa un motor de inferencia propio en C++20 con firmware RISC-V para los núcleos BRISC, NCRISC y TRISC0..2 de Blackhole, sin instrucciones RV32F prohibidas, lo que evita el uso de TT-Metal. El motor incorpora un `EntropyBoundScheduler` adaptativo para la decodificación multi-lienzo, cacheo exacto de prefijos KV de 64 tokens con snapshots del anillo de SWA (sliding window attention) para acelerar prefijos repetidos, y micro-chunk streaming en el servidor HTTP/SSE. La cuantización mixta BFP4/BFP8 se aplica sobre los pesos del modelo base para reducir el consumo de DRAM.

## Capacidades

- Generación de texto autoregresiva simulada mediante difusión sobre lienzos de 256 tokens.
- Razonamiento de contexto largo: recall tipo needle-in-a-haystack 4/4 PASS en 1k, 4k, 8k y 16k.
- Chat multi-turno con ventana nominal de 262.144 tokens.
- API compatible con OpenAI: endpoints `/v1/chat/completions`, `/v1/completions`, `/tokenize`, `/v1/models` (con `max_model_len: 262144`), `/health`, `/v1/diffusion/stats` y `/metrics` (Prometheus).
- Streaming SSE y modo no-streaming, con parámetros de difusión expuestos (`diffusion_steps`, `t_max`, `t_min`, `entropy_bound`, `conf_thresh`, `seed`, `ignore_eos`).
- Telemetría de difusión en vivo (pasos, lienzo) vía API y métricas Prometheus.
- Multilingüismo: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el servidor OpenAI-compatible permite gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para arrastrar historiales extensos y documentación sin trocear, manteniendo latencias de aproximadamente 133 ms por paso de difusión.
- Análisis de documentos largos: con recall verificado en needles a 1k, 4k, 8k y 16k y un contexto nominal de 256K, el modelo es adecuado para extraer datos concretos de expedientes, contratos o informes extensos.
- Generación de código en servidores de desarrollo: el bundle expone `/v1/chat/completions` y `/v1/completions` con streaming, de modo que herramientas como editores o agentes pueden conectar directamente sin cambiar de API.
- Servicios de búsqueda y resumen con prefijos repetidos: el cacheo exacto de prefijos KV de 64 tokens y los snapshots SWA reducen una repetición de prefijo de 16k a 315,5 ms (28,8× más rápido), útil en pipelines donde el mismo contexto (sistema, RAG) se reutiliza entre peticiones.
- Prototipado e investigación sobre aceleradores no-GPU: desarrolladores que quieran experimentar con inferencia de diffusion LLMs en Tenstorrent Blackhole P150a pueden arrancar el servidor con `run.sh` y el endpoint OpenAI, sin instalar stacks de GPU.
- Benchmarking interno reproducido: el bundle incluye el informe `benchmarks/dg26b_p150_matrix_ttmx_final.json` (LocalMaxxing) y `/metrics` Prometheus, lo que permite integrar el modelo en cuadros comparativos de latencia y throughput por paso.
- Aplicaciones con presupuesto de DRAM ajustado: el uso de 18,36 GiB de los 32 GiB disponibles con contexto completo (13,64 GiB libres) deja margen para microbatch y buffers de servicio.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Latencia por paso (lienzo 256 tokens) | 132,5–134,9 ms/step (1,91× frente al baseline bare-metal inicial) |
| Throughput de decodificación | 157–207,7 tok/s en generación real single/multi-canvas |
| Prefill en frío (1k → 16k) | 1.708–1.831 tok/s |
| Prefill con prefijo cacheado de 16k | 315,5 ms (28,8× más rápido) |
| Needle-in-a-haystack | 4/4 PASS en 1k, 4k, 8k y 16k |
| DRAM usada (contexto completo) | 18,36 / 32 GiB |
| Núcleos y reloj | 120 Tensix @ 1,35 GHz |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole P150a con 32 GiB GDDR6, 120 núcleos Tensix a 1,35 GHz y KMD >= 2.11.0.
- Uso de DRAM del bundle: 18,36 GiB con contexto de 262.144 tokens, dejando 13,64 GiB libres.
- No cabe en GPU consumer (RTX 4090, etc.): el bundle está compilado para el ISA RISC-V de Blackhole y no se ejecuta en CUDA.
- Despliegue: bundle `ttx.bundle/v1` con `run.sh` y servidor `tools/ttmx_diffusion_serve.py`; no se mencionan backends vLLM, llama.cpp, Ollama o TGI. El servidor expone una API compatible con OpenAI y métricas Prometheus.
- Latencia/throughput conocidos: ver la tabla de benchmarks (132,5–134,9 ms/step; 157–207,7 tok/s; 1.708–1.831 tok/s en prefill en frío; 315,5 ms en prefijo cacheado de 16k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-TT-Baremetal-P150 | 26B totales / 4B activos (base) | 262.144 tokens | Tenstorrent Blackhole P150a | Gemma (pesos) / Apache-2.0 (runtime) | Bundle en Hugging Face |
| google/diffusiongemma-26B-A4B-it | 26B / 4B activos | no disponible | GPU / genérico (no especificado) | Gemma Terms of Use | Modelo base en Hugging Face |

Comparativas con otras alternativas de diffusion LLM o MoE de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se reportan tasas de alucinación; el recall needle-in-a-haystack 4/4 PASS no equivale a fiabilidad factual general.
- El bundle solo está compilado para Tenstorrent Blackhole P150a; el firmware RISC-V (BRISC/NCRISC/TRISC) y el runtime `dg-run` no son portables a GPUs.
- Licencia de pesos: Gemma Terms of Use de Google, con términos de uso comercial definidos por Google; el código del runtime es Apache-2.0. Es necesario revisar ambas licencias antes de un uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- No se documentan capacidades de tool calling, visión o audio.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K), por lo que la evaluación cualitativa debe hacerse con pruebas propias.
- En el momento de la consulta el repo tenía 0 descargas y 0 likes; es un paquete recién publicado que conviene validar en producción.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Lottolabs/DiffusionGemma-26B-A4B-TT-Baremetal-P150
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
