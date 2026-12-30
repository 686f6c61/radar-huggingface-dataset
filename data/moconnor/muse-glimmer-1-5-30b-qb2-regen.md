# moconnor/muse-glimmer-1.5-30b-qb2-regen

## Resumen

Muse-Glimmer-1.5-30B (QB2 Regen) es un paquete de despliegue producido por el usuario moconnor para el modelo multimodal base `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso causal de 29,8B de parámetros con 52 capas de backbone textual y un codificador de visión/vídeo ViT-G/14 de 50 capas. El paquete encapsula un motor de inferencia bare-metal en C++20 (`runtime/tt-lab`) junto con firmware RISC-V Blackhole y el drafter especulativo oficial DFlash-2 de 5 capas, empaquetado como bundle v6 de `tt-model-manager`.

El elemento diferenciador es el soporte específico para hardware Tenstorrent QuietBox 2 (`2× Blackhole p300c`, 4 chips, 480 núcleos Tensix, 128 GiB de GDDR6), con una ventana de contexto declarada de 1M de tokens, caché KV paginada y un motor de visión completamente en dispositivo. No requiere Python, PyTorch, TT-Metal ni Docker en el host.

Es relevante porque demuestra inferencia multimodal bare-metal certificada en silicio Tenstorrent con decodificación especulativa lossless (Leviathan rejection sampling), una pila compatible con la API de OpenAI y un límite DVFS de 1.000 MHz en prefill/visión validado con telemetría de potencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso causal multimodal: 52 capas de texto + ViT-G/14 de 50 capas para imagen/vídeo |
| Parámetros totales | 29,8B (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens declarados; la model card cita 1.048.576 como valor por defecto (`--max-context 1048576`) y 8,13M de tokens globales en la caché KV |
| Tipos de cuantización | BFP8 y BFP4 en caché KV (software-RNE); modo de precisión All-BFP8 + BF16 en visión (`--accuracy-mode`); drafter DFlash-2 en NVFP4 (QAT) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle `tt-model-manager` v6 con pesos pre-cuantizados; la model card no detalla si son safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,8B con un backbone textual de 52 capas y un codificador perceptivo ViT-G/14 de 50 capas para imagen y vídeo. En la configuración de este paquete, el codificador de visión se ejecuta íntegramente en dispositivo (sin offload al host) con pooling temporal/espacial `2×2`, `pixel_shuffle 2×2` y módulos `vision_adapter`, `vision_projection` y `perception_emb_norm`.

La decodificación especulativa usa el drafter oficial de 5 capas DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, QAT en NVFP4, `block_size=16`, `W=2048`) con un `CandidateSelector` de tipo celosía de Markov que comparte el `lm_head` del modelo objetivo y rejection sampling de Leviathan sin pérdida (τ medio de 4,35–4,86 en razonamiento `xhigh`). La caché KV es unificada y paginada: 39 capas de ventana deslizante (`SW=2048`, RoPE NeoX) en BFP8 y 13 capas globales NoPE en BFP4, con 63.550 páginas de 128 tokens y caché de prefijos copy-on-write. No se dispone de información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni proceso de RLHF/DPO.

## Capacidades

- Generación de texto multimodal con entrada de imagen y vídeo (pipeline `image-text-to-text`).
- Modo de razonamiento configurable mediante `reasoning_effort` en `{low, medium, high, xhigh}` con plantilla de chat upstream (`chat_template.jinja`).
- Tool calling / function calling con streaming incremental en XML (`<atem:function_calls>`).
- Salidas estructuradas con `json_schema` Draft-2020-12 mediante bitmasking de tokens permitidos en L1.
- Decodificación especulativa DFlash-2 con rejection sampling sin pérdida.
- Caché de prefijos CoW y caché de visión (`VisCache`) reutilizable en conversaciones multiturno con imágenes o vídeo.
- Servidor compatible con OpenAI: `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/tokenize`, `/health`.
- Muestreo Top-64 en dispositivo con Min-Heap de 2 RISC.

## Casos de uso

- Atención al cliente multimodal multi-turno: el modelo admite imágenes y vídeo como entrada con 1M de tokens de contexto y caché de prefijos CoW, de modo que reutiliza el prefijo de sistemáticas y de turnos previos sin recalcularlos.
- Asistentes que razonan sobre capturas o documentos escaneados: el ViT-G/14 de 50 capas se ejecuta íntegramente en silicio Tenstorrent, sin offload al host, lo que simplifica el empaquetado de despliegue.
- Pipelines de agentes con tool calling en streaming: el servidor emite llamadas a función en XML incremental compatible con `/v1/chat/completions` y `/v1/responses`, integrándose en frameworks de agentes existentes.
- Salida estructurada para extracción de datos: con `json_schema` Draft-2020-12 y bitmasking en L1, el modelo puede emitir JSON válido contra un esquema fijo para ingestión en bases de datos o APIs.
- Evaluación de vídeo en producción: el pooling temporal y espacial `2×2` permite procesar clips cortos y reutilizar la caché de visión (`VisCache`) en consultas sucesivas sobre el mismo material.
- Servicio local en hardware embebido Tenstorrent: despliegue mediante `tt-model-manager` v6 con soporte para 8 usuarios concurrentes por defecto y hasta 24 instantáneas de prefijo (`--snaps 24`).
- Investigación sobre decodificación especulativa: el paquete incluye el código C++20 del decodificador DFlash-2 y los microkernels SFPU, permitiendo inspeccionar y reproducir experimentos de rejection sampling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card cita cifras de rendimiento de la propia pila en hardware QuietBox 2:

| Métrica | Valor |
|---|---|
| Throughput @ 8k, B=8 | 638 t/s |
| Throughput B=1 @ 1k | 883 t/s |
| Throughput @ 8k (B=1) | 227 t/s |
| TTFT @ 128k | 13,5 s |
| τ medio DFlash-2 (modo `xhigh`) | 4,35–4,86 |
| Reloj prefill/visión | 1.000 MHz (límite certificado) |
| Reloj decode/DFlash-2 | 1.350 MHz |
| Pico de potencia del sistema | < 1.600 W (0 picos), `T_asic` máx. 67,6 °C |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con `2× Blackhole p300c` (4 chips, 480 núcleos Tensix, 128 GiB de GDDR6) y KMD ≥ 2.11.0.
- No requiere Python, PyTorch, TT-Metal, Docker ni toolchain SFPI en el host.
- Rendimiento medido en ese hardware con TP=4; no hay cifras publicadas para otros aceleradores.
- No se dispone de datos de ejecución en GPU consumer (RTX 4090 y similares) ni en A100/H100; el paquete no es un formato GGUF o safetensors estándar, sino un bundle v6 de `tt-model-manager` con binario Linux `x86_64` (`runtime/tt-lab`) y firmware Blackhole embebido.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull/serve/stop`) o lanzamiento directo con `./run.sh --host 0.0.0.0 --port 8080 --users 8`.
- Tamaño del repositorio en Hugging Face: 0,0 GB; las instrucciones de descarga indican usar `tt-model pull ... --with-weights`.
- Límite de potencia configurable por DVFS: `--prefill-mhz 1000` por defecto en P300, con `TT_MG_PREFILL_MHZ` como variable de entorno y fallback de KMD a 800 MHz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparación con modelos de tamaño o categoría equivalentes; las cifras de rendimiento publicadas son específicas de la pila `tt-lab` y el silicio Tenstorrent Blackhole, por lo que no son directamente comparables con resultados de GPU.

## Limitaciones y advertencias

- Las métricas de rendimiento y la certificación (potencia, temperatura, DVFS) están medidas únicamente en Tenstorrent QuietBox 2 con `2× Blackhole p300c`; extrapolar a otros aceleradores no está soportado en la documentación disponible.
- La ventana de contexto real y su soporte dependen del gestor de caché KV paginado: 39 capas con ventana deslizante de 2.048 tokens; las capas globales usan BFP4, lo que implica menor precisión que las capas locales BFP8.
- El bundle requiere KMD ≥ 2.11.0 y un binario Linux `x86_64` con loader `glibc`/`libstdc++` interno; no se proporcionan builds para otras plataformas.
- No hay información sobre sesgos, idiomas soportados, riesgos de alucinación ni evaluación cualitativa del modelo base.
- La model card no detalla el proceso de entrenamiento del modelo base ni datos de seguridad; el uso comercial viene condicionado por la licencia Apache 2.0.
- El paquete es una reempaquetadura (usuario `moconnor`, no el autor original del modelo base); la trazabilidad de cambios respecto al modelo original no está documentada beyond la referencia al `base_model`.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/muse-glimmer-1.5-30b-qb2-regen
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (assistant): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el paquete: `extra_code/muse_glimmer_1_5_30b_regen/` dentro del repositorio de Hugging Face
