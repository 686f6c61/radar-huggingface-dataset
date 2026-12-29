# Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave es una cuantización elástica de tipo "Weave" (WV-v8.2) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch. El checkpoint reduce el modelo base a una tasa media de 3,51 bits por peso (bpw) combinando dos slabs cuantizados (Slab A de 1,50 bpw y Slab B de 2,00 bpw) para los expertos enrutados del bloque MoE, y mantiene un "spine" denso en formato SWZ8.

El aspecto diferencial es su capacidad de adaptarse al presupuesto de VRAM disponible: en GPUs de 24 GB o más ejecuta el checkpoint completo, y en GPUs de 8–16 GB mantiene residente Slab A mientras "cincha" dinámicamente Slab B mediante una Learned Cinch Gate de 160 KB y una caché LRU en GPU. Incluye además un borrador especulativo DFlash2 y una torre de visión cuantizada.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de gran tamaño (56,82 B parámetros totales según la model card) en hardware de consumo o semiprofesional sin renunciar a decodificación especulativa ni a capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (GDN, QSA, shared experts) con torre de visión de 27 bloques, según la model card del autor |
| Parametros totales | 56,82 B (incluye 20,5 B de tabla Per-Layer Embedding) |
| Parametros activos | 3 B (denominación A3B del modelo base) |
| Longitud de contexto | 32 768 tokens (configuración `--max-seq 32768` usada en los benchmarks del autor) |
| Tipos de cuantizacion | Weave WV-v8.2 con QTIP-V3 dual-slab (Slab A 1,50 bpw + Slab B 2,00 bpw = 3,51 bpw), spine denso SWZ8, torre de visión SWZ8, PLE en `q8_0` con LUT de amax, borrador especulativo DFlash2 SWZ4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye `vision_swz8.safetensors`; tamaño del repo 33,8 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior al entrenamiento (PTQ) de Qwen/Qwen4-35B-A3B. No se ha entrenado desde cero: la model card describe un esquema de cuantización que separa los expertos enrutados del bloque MoE en dos slabs con precisión distinta (1,50 y 2,00 bpw), mientras que las capas densas (GDN, QSA, expertos compartidos y `lm_head`) y la torre de visión se mantienen en SWZ8. La tabla de embeddings por capa (PLE) se almacena con copia cero mediante mmap usando cuantización `q8_0` y una lookup table de amax de 4 bits.

La innovación principal es la Learned Cinch Gate: una puerta de 40 capas y 160 KB que decide qué pesos de Slab B deben cargarse en VRAM en cada momento. El autor reporta una mejora de KLD frente a un cinch estático a igual tasa de Slab B (0,14973 frente a 0,15820 en ALL-10). Se incluye un borrador especulativo DFlash2 SWZ4 que, según la model card, mantiene paridad bit a bit con la decodificación greedy `M=1`. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tags `conversational`).
- Comprensión de imágenes y respuesta visual a preguntas (VQA), con torre de visión cuantizada verificada según el autor.
- Razonamiento y código: el autor menciona una evaluación "OOD-6 Multilingual / Polyglot Code Gate" frente al profesor BF16 nativo.
- Tool calling y function calling: la model card indica "8/8 headless tool-calling + prefix-cache verified".
- Decodificación especulativa con DFlash2 y paridad greedy exacta con `M=1`.
- Caché de prefijo (prefix caching) verificada.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información).

## Casos de uso

- Asistente multimodal en GPU de 16 GB: con `--vram-budget-gb 16` el modelo funciona a 157,6 tok/s de decodificación con Slip-Knot elástico y Cinch Gate; adecuado para aplicaciones de escritorio con entrada de imagen y texto.
- Procesamiento de documentos con imágenes en GPU de 24 GB: el perfil `cap24` ocupa 22,33 GiB y alcanza 20 733 tok/s de prefill a 4K, lo que permite analizar capturas, diagramas o páginas escaneadas con contexto largo.
- Agente con tool calling en producción: las pruebas de tool calling y prefix caching verificadas por el autor permiten integrarlo en pipelines de agentes con llamadas a funciones y reutilización de contexto.
- Servicio de chat de baja latencia: el perfil completo con decodificación especulativa alcanza 377,5 tok/s en RTX PRO 6000 Blackwell, adecuado para atención al cliente o asistentes interactivos de alto tráfico en una sola GPU.
- Ejecución local en equipos de 8 GB: el perfil `cap8` ocupa 7,80 GiB a 94,3 tok/s; útil para prototipado y demos en portátiles con GPU de gama media.
- Generación de código asistida en entornos con presupuesto de VRAM ajustado: el modelo conserva el comportamiento del modelo base con una pérdida de calidad controlada (KLD 0,07146 en ALL-10 para la versión completa) y puede servir de backend para autocompletado y revisión.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad frente al profesor BF16 (KLD) y de velocidad/VRAM sobre RTX PRO 6000 Blackwell. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

Calidad (suite ciega de 10 dominios frente al profesor BF16 nativo):

| Modo | Tasa Slab B | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | p95 ALL-10 |
|---|---:|---:|---:|---:|---:|
| Completo 3,51 bpw (tau = 0,0) | 100,0 % | 0,07146 | 0,06659 | 0,07876 | 0,2905 |
| Cinch ligero (tau = 0,3827) | 77,9 % | 0,08600 | 0,07928 | 0,09606 | 0,3557 |
| Cinch estático (tau = 0,7383) | 28,9 % | 0,15820 | 0,14183 | 0,18222 | 0,6749 |
| Learned Cinch Gate (delta_b = -0,0625) | 29,2 % | 0,14973 | 0,1370 | 0,16856 | 0,6258 |
| Learned Cinch Gate (delta_b = +0,50) | 42,9 % | 0,12283 | 0,11428 | 0,13566 | 0,5167 |
| Learned Cinch Gate (delta_b = +1,00) | 60,1 % | 0,09886 | 0,09219 | 0,10888 | 0,4093 |
| Solo Slab A (1,51 bpw, tau = 1,01) | 0,0 % | 0,34845 | 0,31351 | 0,40085 | 1,4712 |

Velocidad y VRAM (RTX PRO 6000 Blackwell, `wv_runtime >= v2.0.1`, `--max-seq 32768`):

| Perfil | VRAM pico | Decode (media 5 dominios) | Prefill 4K | ms/ronda | Aceptación media | Paridad M=1 |
|---|---:|---:|---:|---:|---:|---|
| `full_tau0_spec` (por defecto) | 35,38 GiB | 377,5 tok/s | 23 470 tok/s | 7,78 ms | 2,980 | Exacta |
| `full_nospec` (M=1 crudo) | 33,99 GiB | 254,2 tok/s | 23 517 tok/s | 3,93 ms | 1,000 | Exacta |
| `cap24` (`--vram-budget-gb 24`) | 22,33 GiB | 374,9 tok/s | 20 733 tok/s | 7,84 ms | 2,980 | Exacta |
| `cap16` (`--vram-budget-gb 16`) | 15,83 GiB | 157,6 tok/s | 6 459 tok/s | 17,97 ms | 2,817 | Exacta |
| `cap12` (`--vram-budget-gb 12`) | 12,06 GiB | 134,5 tok/s | 5 019 tok/s | 21,13 ms | 2,817 | Exacta |
| `cap8` (`--vram-budget-gb 8`) | 7,80 GiB | 94,3 tok/s | 1 085 tok/s | 10,61 ms | 1,000 | Exacta |

## Requisitos de hardware

- VRAM estimada: entre 7,80 GiB (perfil `cap8`) y 35,38 GiB (perfil completo con especulación); con `--vram-budget-gb 24` el pico es 22,33 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (mediciones del autor, tags `blackwell`, `sm120`); el runtime requiere CUDA, por lo que se asume una GPU NVIDIA.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB (perfil `cap8`, 7,80 GiB), 12 GB (`cap12`, 12,06 GiB) y 16 GB (`cap16`, 15,83 GiB). Para GPUs de 24 GB o más se ejecuta el perfil completo o `cap24`.
- Opciones de despliegue: el autor solo publica `wv-serve` del paquete `wv-runtime` (librería `custom`), instalado con `pip install --no-cache-dir -U -r https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt`. No hay información disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 94,3 tok/s en `cap8`; 134,5 tok/s en `cap12`; 157,6 tok/s en `cap16`; 374,9 tok/s en `cap24`; 377,5 tok/s en el perfil completo con especulación. Prefill 4K entre 1 085 y 23 517 tok/s según el perfil.
- El modelo incluye una alternativa NVFP4 publicada por el mismo autor para GPUs de 8 GB y 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave (este) | 56,82 B totales / 3 B activos (cuantizado a 3,51 bpw) | 32 768 (config. medida) | apache-2.0 | ALL-10 KLD 0,07146 frente al profesor BF16; 377,5 tok/s en RTX PRO 6000 | Hugging Face, runtime `wv_runtime` |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,82 B totales / 3 B activos (BF16) | no disponible | apache-2.0 | Profesor de referencia de los KLD | Hugging Face |
| Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave | 56,82 B totales / 3 B activos | no disponible | apache-2.0 | 102,6–126,5 tok/s en 8 GB; 182,2 tok/s en 16 GB (según este modelo) | Hugging Face |
| Qwen4-35B-A3B-2.95bpw-Weave | no disponible | no disponible | no disponible | OOD-6 KLD 0,08295 frente a 0,07876 de este modelo | Hugging Face (mencionado en la model card) |

## Limitaciones y advertencias

- La model card solo reporta métricas de fidelidad frente al profesor BF16 (KLD) y de velocidad; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos.
- En el perfil `cap8` la calidad de Slab B se reduce hasta el 0 % (solo Slab A, KLD ALL-10 0,34845): es un modo de compromiso con degradación notable.
- La Cinch Gate introduce variabilidad de calidad dependiente de `delta_b`; el autor solo demuestra el comportamiento de la puerta en su propia suite, no en tareas arbitrarias.
- Requiere el runtime propietario `wv_runtime >= v2.0.1` y CUDA; no consta compatibilidad con stacks estándar como vLLM o llama.cpp.
- Las mediciones de velocidad provienen de una sola GPU (RTX PRO 6000 Blackwell, arquitectura Blackwell SM120) y de un único operador; el rendimiento puede variar en otras plataformas.
- Riesgo de alucinación y sesgos: típico de modelos generativos de su categoría; no hay evaluación específica publicada.
- Idiomas soportados no documentados; no se debe asumir soporte multilingüe más allá del comportamiento del modelo base.
- Licencia apache-2.0, que permite uso comercial con atribución; sin embargo, el uso de un runtime no auditado debe evaluarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: se trata de una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
