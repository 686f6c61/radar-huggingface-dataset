# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantización empaquetada del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario hletrd (proyecto comunitario Xylolabs) para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el runtime tensix-runner y la pila tt-metal/ttnn. El modelo no es una nueva arquitectura: es el propio Qwen3.5-9B (unos 9.000 millones de parámetros nominales, pipeline image-text-to-text) con los pesos de atención, DeltaNet y MLP convertidos a formato block-floating-point bfloat4_b o bfloat8_b y almacenados como tiles Tensix.

La relevancia radica en que permite inferir un modelo multimodal de ~9B en hardware no NVIDIA (Blackhole p300c) con 9,374 GB de pesos empaquetados en la variante BFP4 y 12,833 GB en BFP8, manteniendo una divergencia media de KL de 0,03473 y 0,00074 respectivamente frente al modelo original en 16.312 posiciones de texto en inglés y coreano.

La ficha se publica bajo Apache 2.0, heredada del modelo base, y se distribuye en formato safetensors/transformers, con un repositorio de 16,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Qwen3.5-9B, con capas de atención, DeltaNet y MLP; pesos empaquetados en tiles Tensix |
| Parametros totales | ~9B (según denominación del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; resto de capas en BF16/FP32 |
| Idiomas soportados | No disponible (el cálculo de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como Tensix tiles (bfp4-packed/ y bfp8-packed/), descomprimibles a BF16 con tensix_bfp.packed unpack |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con capas de atención, DeltaNet (atención lineal recurrente) y MLP. Esta cuantización no entrena pesos nuevos: aplica un pipeline de cuantización post-entrenamiento (GPTQ-style, según el repositorio tensix-bfp-gptq) que convierte atención, DeltaNet y MLP a block-floating-point bfloat4_b o bfloat8_b y los empaqueta en tiles Tensix para su ejecución nativa en tt-metal/ttnn. El resto de capas permanece en BF16/FP32.

La validación de la cuantización se realiza comparando la salida frente al modelo original en 16.312 posiciones de texto en inglés y coreano (plantilla plana y de chat), obteniendo una KL media de 0,03473 para BFP4 y 0,00074 para BFP8. En Blackhole p300c con decodificación de texto trazada, batch 1 y MTP desactivado, se reporta paridad greedy 32/32 con el modelo de referencia. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline image-text-to-text en Hugging Face).
- Procesamiento multimodal de imagen y texto, heredado del modelo base Qwen3.5-9B.
- Soporte de plantilla de chat (la evaluación KL incluye posiciones con y sin chat template).
- Capacidad multilingüe: la validación cubre inglés y coreano; el resto de idiomas no se detalla.
- Ejecución en aceleradores Tenstorrent Blackhole mediante tensix-runner, con decodificación trazada y opción de tensor paralelismo TP2/TP4.
- No se documenta en la información disponible soporte explícito de tool calling, agentes, thinking mode ni audio.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue del modelo Qwen3.5-9B en TT-QuietBox 2 (Blackhole p300c) usando tensix-runner, aprovechando la variante BFP4 para reducir a 9,374 GB los pesos y operar con 1 chip a 74,3 W.
- Servicio de chat de baja latencia en edge/industrial: con 1 chip Blackhole y bfp4-packed se obtienen 60,48 tok/s en tg128 y 61,19 tok/s en estado estacionario, adecuado para asistentes embebidos con restricciones térmicas.
- Despliegue escalado con tensor paralelismo: la configuración TP4 de bfp4-packed alcanza 5.667 tok/s en pp512 y 124,11 tok/s en tg128, útil para prellenado de prompts largos en entornos de laboratorio o centros de datos con varios chips.
- Evaluación de cuantización de modelos abiertos: investigadores pueden medir el impacto de BFP4 frente a BFP8 (KL 0,03473 vs 0,00074) sobre el mismo modelo base y decidir el equilibrio precisión/eficiencia.
- Prototipado de pipelines imagen-texto sin GPUs NVIDIA: el formato image-text-to-text permite integrar el modelo en aplicaciones de descripción de imágenes o VQA sobre Blackhole.
- Reproducibilidad y benchmarking energético: los datos de J/tok (1,214 en bfp4 a 1 chip hasta 2,315 en bfp8 a TP4) permiten estudios comparativos de eficiencia energética frente a soluciones GPU.
- Integración en herramientas de desarrollo asistido: el flujo "Slowstart for humans" y los prompts para agentes de código facilitan la incorporación del modelo en flujos de CI o demos locales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP/chip, reloj de fábrica, batch 1, decodificación trazada, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| bfp4-packed | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| bfp4-packed | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| bfp8-packed | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| bfp8-packed | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| bfp8-packed | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Métricas de fidelidad de cuantización:

| Variante | Mean KL | Tamaño empaquetado (GB) |
|---|---:|---:|
| bfp4-packed | 0,03473 | 9,374 |
| bfp8-packed | 0,00074 | 12,833 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: BFP4 9,374 GB y BFP8 12,833 GB empaquetados; el repositorio completo ocupa 16,7 GB.
- Runtime de destino: Tenstorrent Blackhole p300c (180 W TDP por chip), documentado con TT-QuietBox 2.
- Configuraciones: 1, 2 (TP2) y 4 chips (TP4) con tensix-runner v0.2.0 o superior y ttnn 0.83.0.
- Compatibilidad con GPUs de consumo (RTX 4090, etc.): no soportada en la información disponible; los pesos están empaquetados como Tensix tiles, no como GGUF o safetensors estándar.
- Opciones de despliegue: tensix-runner; descompresión a BF16 mediante tensix_bfp.packed unpack (tensix-bfp-gptq). No se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 60,48 tok/s (BFP4, 1 chip) hasta 124,11 tok/s (BFP4, TP4); pp512 de 3.038,46 tok/s (1 chip) a 5.667,33 tok/s (TP4).
- Eficiencia: 1,214 J/tok en BFP4 a 1 chip, 2,315 J/tok en BFP8 a TP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware destino |
|---|---|---|---:|---|---|
| Qwen3.5-9B-Tensix-BFP4 | ~9B | No disponible | BFP4/BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | BF16 | Apache 2.0 | GPU NVIDIA/otros |
| Alternativas GGUF del mismo tamaño | ~9B | No disponible | Q4/Q8 | Según base | CPU/GPU |

No se dispone de benchmarks estándar para comparar el rendimiento frente a cuantizaciones GGUF o GPU del mismo modelo base. La comparativa relevante es BFP4 frente a BFP8 dentro del propio repositorio: BFP4 ofrece menor tamaño (9,374 GB vs 12,833 GB), mayor throughput y menor consumo energético por token, a costa de un KL 47 veces superior.

## Limitaciones y advertencias

- El repositorio corresponde a un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de sus propietarios.
- Los pesos no son portables fuera del ecosistema Tensix sin descompresión previa a BF16; requieren tensix-runner y ttnn específicos.
- BFP4 introduce una divergencia KL media de 0,03473 frente al modelo base, lo que puede degradar tareas sensibles a precisión (matemáticas, código extenso).
- Solo se valida paridad greedy 32/32 y KL sobre inglés y coreano; no hay evaluación en otros idiomas.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- La licencia Apache 2.0 se hereda del modelo base; deben respetarse los términos de atribución del original Qwen/Qwen3.5-9B.
- La información de descargas (25) y likes (1) sugiere un modelo reciente (creado el 11-11-2026) con poca validación comunitaria.
- No se garantiza soporte de tool calling, agentes ni thinking mode en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
