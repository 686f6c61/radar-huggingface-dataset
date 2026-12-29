# Grawnch/Qwen4-35B-A3B-3.51bpw-NVFP4-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-NVFP4-Weave es una cuantizacion de tercera generacion del modelo multimodal Qwen4-35B-A3B (familia Qwen4, MoE con 56,82B parametros totales y 3B activos segun la nomenclatura del base), publicada por el usuario Grawnch. Combina un "spine" en NVFP4 (E2M1 con escalas de bloque FP8) para todas las proyecciones densas, expertos compartidos, QSA y GDN, con un esquema QTIP-V3 Dual-Slab de 3,51 bits por peso (bpw) para el enrutado del MoE, y un drafter DFlash2 incluido para decodificacion especulativa.

Su relevancia actual radica en que reduce el requisito de VRAM hasta perfiles de 8 GB, 12 GB y 16 GB manteniendolo funcional en GPUs Blackwell (SM120) gracias a kernels BF16xFP4 nativos, con velocidades verificadas de 102,6 tok/s en 8 GB y hasta 372-375 tok/s en configuraciones de 24 GB o mas. Incluye ademas una compuerta aprendida ("Learned Cinch Gate", 160 KB en 40 capas) que permite degradar dinamicamente los pesos Slab-B para ajustar el consumo de memoria con una penalizacion medible en KLD.

La licencia Apache 2.0 y la disponibilidad del runtime wv-runtime (instalable via pip) hacen de esta variante una opcion practica para desplegar un MoE multimodal de 35B base en equipos modestos siempre que se disponga de GPU NVIDIA Blackwell o compatible con offload gestionado por el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basado en Qwen4-35B-A3B, con proyecciones densas GDN/QSA en NVFP4 y expertos enrutados en QTIP-V3 Dual-Slab |
| Parametros totales | 56,82B (modelo base); 35B segun nomenclatura comercial |
| Parametros activos | 3B (segun nomenclatura A3B; el modelo card no detalla cifra exacta) |
| Longitud de contexto | Hasta 32.768 tokens configurados en los benchmarks (--max-seq 32768) |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas FP8) en spine denso; QTIP-V3 Dual-Slab 1,51 + 2,00 bpw en MoE enrutado; SWZ8 en lm_head y vision tower; SWZ4 en drafter DFlash2; blended ~3,67 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Repositorio propio de 29,9 GB con runtime personalizado wv-runtime (no safetensors/GGUF estandar); libreria "custom" |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) multimodal con torre de vision, pensada para tareas image-text-to-text. La cuantizacion de Grawnch sustituye las proyecciones densas (GDN, QSA y expertos compartidos) por bloques NVFP4 con escalas de bloque FP8, lo que ahorra 652 MiB de VRAM frente a la variante SWZ8 y habilita GEMV nativo BF16xFP4 en Blackwell. Los expertos enrutados se codifican con QTIP-V3 Dual-Slab en dos slabs (Slab-A a 1,51 bpw y Slab-B a 2,00 bpw, sumando 3,51 bpw sin bytes de escala), y el lm_head y la torre de vision usan SWZ8.

Adicionalmente, el paquete incluye un mecanismo de "Cinch Gate" aprendido de 160 KB distribuido en 40 capas que decide dinamicamente que porcentaje de Slab-B mantener activo (tau / delta_b), permitiendo operar en regimenes entre ~29% y 100% de Slab-B. Tambien incorpora un drafter DFlash2 en SWZ4 para decodificacion especulativa (mean accept ~2,8 tokens por ronda) y una LUT `ple_amax_lut4` con mmap de copia cero. No hay informacion publicada sobre dataset de entrenamiento, composicion, tokens vistos ni si se aplico RLHF o DPO; el modelo es una cuantizacion derivada del base Qwen4-35B-A3B, no un reentrenamiento completo.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles).
- Comprension de imagenes (pipeline image-text-to-text, torre de vision incluida en el repo).
- Razonamiento y generacion de codigo dentro del rango de capacidad del base Qwen4-35B-A3B (el modelo card no lista benchmarks especificos).
- Decodificacion especulativa mediante drafter DFlash2 incluido, con aceptacion media de ~2,8 tokens por ronda.
- Modo "elastic cinch" para reducir el numero de expertos Slab-B activos segun presupuesto de VRAM.
- Soporte CUDA nativo con kernels BF16xFP4 para SM120 (Blackwell).
- Compatible con el runtime `wv-serve` (wv_runtime >= v2.0.1) y su bandera `--turbo-offload`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en equipos con 8 GB de VRAM: con `--vram-budget-gb 8 --turbo-offload` se obtienen 102,6 tok/s (hasta 126,5 con turbo-offload) sobre 7,79 GiB, lo que permite servir un MoE de 35B multimodal en GPUs consumer de gama media.
- Asistentes multimodales en portatiles o estaciones con 12-16 GB: el perfil `cap16` (15,88 GiB, 182,2 tok/s) y `cap12` (12,05 GiB, 138,6 tok/s) cubren escenarios de captioning, VQA y agentes conversacionales con imagen.
- Servidores de inferencia con 24 GB o mas: `cap24` mantiene 372,5 tok/s a 21,71 GiB, adecuado para endpoints de chat multi-usuario con prefill de 4K a ~20.600 tok/s.
- Pipelines de vision por computador en produccion: la torre de vision SWZ8 permite clasificacion, descripcion y OCR de imagenes dentro del flujo conversacional sin depender de servicios externos.
- Evaluacion de calidad bajo restriccion de memoria mediante Cinch Gate: para aplicaciones sensibles al coste, ajustar `delta_b` (por ejemplo +0,25 con 29,2% de Slab-B) reduce VRAM con un KLD de 0,175 frente a 0,103 del modo completo.
- Prototipado de decodificacion especulativa y offload: el paquete incluye drafter DFlash2 y perfiles de offload documentados, util para investigar tecnicas de serving eficiente en Blackwell.
- Sustitucion local de APIs de modelos multimodales cerrados en entornos con requisitos de privacidad, gracias a licencia Apache-2.0 y ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica, en su lugar, metricas de fidelidad frente al modelo base (KLD, p95) y de velocidad/VRAM:

| Modo de operacion | Slab-B activo | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | p95 |
|---|---:|---:|---:|---:|---:|
| Full 3,51 bpw (tau=0) | 100,0% | 0,10313 | 0,09758 | 0,11146 | 0,4260 |
| Light Cinch (tau=0,3827) | 78,1% | 0,11538 | 0,10832 | 0,12598 | 0,4794 |
| Static Cinch (tau=0,7383) | 29,0% | 0,18274 | 0,16609 | 0,20770 | 0,7783 |
| Learned Cinch Gate (delta_b=+0,25) | 29,2% | 0,17499 | 0,1610 | 0,19527 | 0,7361 |
| Learned Cinch Gate (delta_b=+1,00) | 49,9% | 0,13875 | 0,12939 | 0,15278 | 0,5838 |
| Slab A Only (1,51 bpw, tau=1,01) | 0,0% | 0,37055 | 0,33430 | 0,42494 | 1,5627 |

| Perfil | VRAM pico | Decode (media 5 dominios) | Prefill 4K | ms/ronda | Aceptacion media |
|---|---:|---:|---:|---:|---:|
| full_default (DFlash2) | 34,74 GiB | 374,7 tok/s | 23.341 tok/s | 7,42 | 2,797 |
| full_nospec (M=1) | 33,36 GiB | 267,4 tok/s | 23.418 tok/s | 3,74 | 1,000 |
| cap24 | 21,71 GiB | 372,5 tok/s | 20.603 tok/s | 7,46 | 2,797 |
| cap16 | 15,88 GiB | 182,2 tok/s | 7.030 tok/s | 15,80 | 2,851 |
| cap12 | 12,05 GiB | 138,6 tok/s | 4.987 tok/s | 20,79 | 2,851 |
| cap8 | 7,79 GiB | 102,6 tok/s | 1.118 tok/s | 9,75 | 1,000 |

Mediciones realizadas en una RTX PRO 6000 Blackwell con wv_runtime >= v2.0.1 y --max-seq 32768.

## Requisitos de hardware

- VRAM estimada: entre 7,79 GiB (perfil cap8) y 34,74 GiB (full_default con DFlash2). Repo de pesos: 29,9 GB.
- GPU recomendadas: NVIDIA Blackwell (SM120) para aprovechar GEMV BF16xFP4; el autor valida en RTX PRO 6000 Blackwell. GPUs anteriores funcionaran solo si el runtime lo soporta (no confirmado).
- Cabe en GPU consumer de 8 GB, 12 GB y 16 GB usando `--vram-budget-gb`; en 24 GB el perfil cap24 ofrece 372,5 tok/s.
- Opciones de despliegue: `wv-serve` (wv_runtime >= v2.0.1), instalable via `pip install -r https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, ya que el repo usa libreria "custom".
- Latencia y throughput: desde 3,74 ms/token (M=1 sin spec) hasta 7,42 ms/ronda con spec; prefill 4K entre 1.118 tok/s (cap8) y 23.418 tok/s (full_nospec).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grawnch/Qwen4-35B-A3B-3.51bpw-NVFP4-Weave (este) | 56,82B totales / MoE 3B activos | Hasta 32.768 tokens | 102,6-374,7 tok/s segun perfil; KLD 0,103 (full) | Apache-2.0 | HF, runtime custom |
| Grawnch/Qwen4-35B-A3B-3.51bpw-Weave (SWZ8) | 56,82B totales / MoE 3B activos | Hasta 32.768 tokens | Mas lento en VRAM baja, mejor fidelidad (KLD 0,07146) | Apache-2.0 | HF, runtime custom |
| Qwen/Qwen4-35B-A3B (base) | 56,82B totales / MoE 3B activos | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | HF |

No se dispone de comparativas con otros modelos de la misma categoria fuera del ecosistema Qwen4-35B-A3B.

## Limitaciones y advertencias

- Al ser una cuantizacion agresiva (3,51 bpw en MoE enrutado, ~3,67 bpw blended), la fidelidad frente al base presenta un KLD de 0,103 en modo completo; en modos con cinch agresivo (Slab-A only) el KLD sube a 0,371 con riesgo claro de degradacion.
- El paquete depende de un runtime propio ("libreria custom") y de kernels CUDA para Blackwell (SM120); no hay evidencia de portabilidad a AMD, Apple Silicon ni a GPUs pre-Blackwell.
- No se publican benchmarks de tareas (razonamiento, codigo, matematicas, VQA) ni idiomas soportados; no es posible valorar calidad sin evaluacion propia.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede incrementarlo, especialmente con Cinch Gate en regimenes con delta_b bajo.
- La licencia Apache-2.0 permite uso comercial, pero el runtime `wv-runtime` tiene su propia licencia y dependencias que conviene revisar antes de desplegar en produccion.
- El repositorio se ha creado el 2026-12-29 con 0 descargas y 0 likes: es un artefacto recien publicado sin validacion comunitaria.
- Los numeros de rendimiento provienen exclusivamente del autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-NVFP4-Weave
- Variante SWZ8 de referencia: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime wv-runtime (binarios y requirements): https://huggingface.co/Grawnch/wv-runtime-binaries

Registrado el anuncio mas reciente no se encontraron papers, blogs ni demos adicionales en la busqueda web proporcionada.
