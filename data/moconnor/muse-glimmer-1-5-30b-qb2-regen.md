# moconnor/muse-glimmer-1.5-30b-qb2-regen

## Resumen

Muse-Glimmer-1.5-30B (QB2 Regen) es un paquete de despliegue para el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `moconnor`. No es un modelo nuevo, sino un bundle de inferencia "bare-metal" en C++20 que compila y ejecuta el modelo base sobre hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips, 480 núcleos Tensix, 128 GiB de GDDR6), sin Python, PyTorch, TT-Metal ni Docker.

El modelo base es un transformer causal multimodal denso de 29,8B parámetros con un backbone de texto de 52 capas y un codificador de visión ViT-G/14 de 50 capas, con una ventana de contexto de 1M tokens. El bundle añade decodificación especulativa mediante el drafter oficial DFlash-2 de 5 capas (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`) y un stack de servido compatible con OpenAI.

Su relevancia es de nicho: demuestra cómo servir un modelo de 30B multimodal con contexto de un millón de tokens en aceleradores Tenstorrent con firmware RISC-V embebido, alcanzando 641 t/s a 8k de contexto con B=8 según las cifras declaradas por el autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal denso (52 capas de texto + 50 capas ViT-G/14 de visión) |
| Parametros totales | 29,8B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (8,13M tokens globales en caché KV paginada) |
| Tipos de cuantizacion | BFP8 (39 capas de ventana deslizante), BFP4 con RNE software (13 capas globales NoPE), NVFP4 en el drafter DFlash-2, modo de precisión All-BFP8 + BF16-Vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (bundle `tt-model-manager` v6 con pesos pre-cuantizados; runtime binario Linux x86_64) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,8B parámetros con 52 capas en el backbone de texto y un codificador de percepción de imagen y vídeo ViT-G/14 de 50 capas. La caché KV se organiza de forma unificada y paginada: 39 capas de ventana deslizante (SW=2048, RoPE NeoX) en BFP8 y 13 capas globales sin RoPE (NoPE) en BFP4 con redondeo RNE por software, con 63.550 páginas de 128 tokens que permiten hasta 8,13M tokens globales repartidos entre 8 usuarios concurrentes. Se incluye caché de prefijos por copia al escribir (CoW) con 24 instantáneas y aislamiento por stride-checkpoint.

El bundle incorpora decodificación especulativa con el drafter oficial DFlash-2 de 5 capas (NVFP4-assistant, QAT de Meta, `block_size=16`, `W=2048`, `CandidateSelector` Markov que comparte el `lm_head` del modelo objetivo) y muestreo por rechazo de Leviathan sin pérdidas, con un `mean tau` declarado de 4,35 a 4,86 en modo de razonamiento `xhigh`. La inferencia se ejecuta sobre 16 ELFs de firmware RISC-V Blackhole (`BRISC`, `NCRISC`, `TRISC0-2`, `ERISC1`) con 480 núcleos Tensix, decodificación en lockstep de 5 RISC y prefill por multicast 2D en 3 TRISC de 64×64. No hay datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` en low, medium, high y xhigh).
- Comprensión de imagen y vídeo mediante el codificador ViT-G/14 de 50 capas, con pooling temporal y espacial 2×2, `pixel_shuffle` 2×2 y proyección de visión.
- Caché de visión en dispositivo (VisCache) para reutilizar imágenes y vídeos entre turnos sin lecturas de vuelta al host.
- Llamada a herramientas mediante streaming incremental de XML `<atem:function_calls>`.
- Salidas estructuradas con `json_schema` Draft-2020-12 mediante máscara de bits de tokens permitidos en L1.
- Muestreo Top-64 con montículo mínimo en dispositivo sobre 2 RISC.
- Servido compatible con OpenAI: `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/tokenize` y `/health`.
- Contexto de 1M tokens con hasta 8 usuarios concurrentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat multimodal en producción sobre QuietBox 2: el bundle expone una API compatible con OpenAI en el puerto 20000 con 8 usuarios concurrentes y contexto de 1M tokens, lo que permite desplegar un asistente de texto e imagen sin capa de Python.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la caché de prefijos CoW permiten procesar informes extensos con figuras adjuntas y reutilizar el prefijo entre consultas sucesivas.
- Atención al cliente con razonamiento graduado: los niveles `reasoning_effort` permiten usar `low` en consultas simples y `xhigh` en casos complejos, ajustando el coste de decodificación especulativa.
- Agentes con llamada a herramientas: el streaming incremental de XML de function calls y las salidas `json_schema` lo hacen adecuado para pipelines de agentes que necesitan respuestas estructuradas verificables.
- Análisis de vídeo en tiempo casi real: el codificador de visión con pooling temporal 2×2 y la VisCache permiten reutilizar fotogramas entre turnos de una conversación sobre un mismo vídeo.
- Inferencia en entornos sin pila Python: el binario `runtime/tt-lab` con firmware embebido y librerías glibc/libstdc++ empaquetadas evita dependencias de PyTorch, TT-Metal o Docker, útil en despliegues bare-metal con KMD >= 2.11.0.
- Evaluación de hardware Tenstorrent: el bundle incluye telemetría INA228 de potencia por placa y límites DVFS certificados (1.000 MHz en prefill y visión, 1.350 MHz en decode), útil para caracterizar el rendimiento del acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente cifras de throughput de servido:

| Metrica | Valor declarado |
|---|---|
| Throughput a 1k, B=1 | 861 t/s |
| Throughput a 8k, B=8 | 641 t/s |
| Throughput a 8k | 219 t/s |
| `mean tau` de DFlash-2 (reasoning `xhigh`) | 4,35–4,86 |
| Latencia de overlay BRISC | 71–152 us |
| Pico de temperatura ASIC | 67,6 °C |
| Consumo pico | 0 picos >= 1.600 W |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips, 480 núcleos Tensix, 128 GiB de GDDR6) y KMD >= 2.11.0.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en GPU de datacenter (A100, H100): el runtime es un binario Linux x86_64 con firmware RISC-V específico de Blackhole.
- VRAM estimada en GPU: no aplica; el bundle no incluye ruta de inferencia CUDA.
- Despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model stop`) o lanzamiento directo con `./run.sh`.
- Perfil de reloj: 1.000 MHz en prefill y visión (límite certificado por PSU de 4 puertas a 1 kHz), 1.350 MHz en decode y DFlash-2; configurable con `--prefill-mhz` o `TT_MG_PREFILL_MHZ`.
- Latencia y throughput: ver tabla de benchmarks; el resto de métricas no está disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción por terceros.
- El bundle está acoplado a un hardware concreto (QuietBox 2 con 2× p300c); no hay ruta de ejecución en GPU ni en CPU.
- El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los pesos se descargan por separado con `--with-weights`; no se detalla el formato de los pesos.
- No se declaran los idiomas soportados ni datos de entrenamiento del modelo base.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K u otros); las cifras disponibles son solo de throughput.
- El modo de precisión por defecto usa BFP4 en las 13 capas globales, lo que puede degradar la calidad frente al modo `--accuracy-mode` (All-BFP8 + BF16-Vision); el impacto no está cuantificado.
- La licencia Apache 2.0 del bundle no necesariamente cubre los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que deben verificarse por separado antes de uso comercial.
- El código fuente incluido corresponde al commit `a13d261c`; no se indica política de mantenimiento ni soporte.
- Riesgo de alucinación y sesgos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/muse-glimmer-1.5-30b-qb2-regen
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Código fuente del bundle: `extra_code/muse_glimmer_1_5_30b_regen/` (dentro del repositorio)
- Imagen de comparativa de rendimiento: `assets/summary_comparison_2x2.png` (dentro del repositorio)
