# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es un empaquetado de pesos cuantizados del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, preparado por el usuario hletrd (proyecto comunitario asociado a Xylolabs) para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una conversión de formato orientada a NPUs de Tenstorrent, con cuantización en bloque de tipo block-floating-point (bfloat4_b y bfloat8_b) sobre el decoder de texto, omitiendo la parte de visión del modelo base.

La variante BFP4-MLP cuantiza las capas MLP en `bfloat4_b`, mantiene la atención en `bfloat8_b` y el resto en BF16, con un tamaño empaquetado de 10,593 GB. Frente a la variante BFP8 (15,627 GB), sacrifica algo de fidelidad (KL medio de 0,01849 frente a 0,00046 sobre 12.104 posiciones de texto en inglés y coreano) a cambio de menor huella de memoria y menor consumo energético por token.

Es relevante para desarrolladores que despliegan LLMs sobre hardware no-GPU de Tenstorrent, ya que permite ejecutar un modelo de 14B en 1, 2 o 4 chips Blackhole p300c con decodificación trazada y sin MTP, alcanzando entre 23 y 29 tok/s en generación según el número de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Ministral-3-14B-Instruct-2512); solo decoder de texto, visión omitida |
| Parametros totales | 14B (según el nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP) y `bfloat8_b` (atención); resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral-3-14B-Instruct-2512 en BF16, un transformer decoder-only de 14B parámetros de Mistral AI. Esta ficha corresponde a una conversión posterior: el autor empaqueta los pesos para el stack de Tenstorrent (tt-metal, ttnn, tt-forge) aplicando cuantización en bloque de tipo block-floating-point con GPTQ, de ahí el repositorio `tensix-bfp-gptq`. En la carpeta `text-bfp4-packed/` las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto permanece en BF16; en `text-bfp8-packed/` tanto atención como MLP usan `bfloat8_b`.

No se dispone de datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La conversión cuantizada reporta un KL medio de 0,01849 (BFP4-MLP) y 0,00046 (BFP8) medido sobre 12.104 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat. Las mediciones en Blackhole p300c indican coincidencia con la referencia FP32 en 32/32 pasos greedy y un PCC mínimo por capa de 0,999968.

## Capacidades

- Generación de texto en 11 idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Razonamiento y generación de código heredados del modelo base Instruct.
- Instrucciones conversacionales mediante plantilla de chat (el modelo base es Instruct).
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Decodificación trazada (traced decode) con batch 1 y paralelismo tensorial TP4 sobre `FABRIC_1D_RING`.
- No incluye capacidades de visión: la parte multimodal del modelo base se ha omitido en este empaquetado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: desplegar un modelo Instruct de 14B en 1, 2 o 4 chips Blackhole p300c usando `tensix-runner`, con throughput medido de 23,32 tok/s (1 chip) a 28,86 tok/s (4 chips) en `text-bfp4-packed/` a d=0.
- Servicio de chat multilingüe en entornos con restricciones energéticas: el consumo medido es de 74,8 W (1 chip) a 200,6 W (4 chips) con 3,222-6,997 J/token, adecuado para despliegues con presupuesto térmico o eléctrico ajustado.
- Evaluación de cuantización BFP4 frente a BFP8: usar las dos carpetas del repositorio para comparar fidelidad (KL 0,01849 vs 0,00046) y rendimiento en el mismo hardware antes de fijar una configuración de producción.
- Prototipado de pipelines de generación de texto en entornos de investigación con acceso a TT-QuietBox 2, aprovechando el prefill de 3.173-4.238 tok/s (pp512) para prompts largos.
- Integración en flujos de trabajo con `transformers`: el repositorio declara la librería transformers y pesos safetensors, lo que permite inspeccionar o desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` para depuración.
- Benchmarking de eficiencia energética: comparar J/token entre configuraciones de 1, 2 y 4 chips para dimensionar clústeres de inferencia.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0, tensix-runner 2b70968):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp8-packed | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| text-bfp8-packed | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| text-bfp8-packed | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| text-bfp4-packed | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| text-bfp4-packed | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| text-bfp4-packed | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Fidelidad de cuantización (KL medio sobre 12.104 posiciones de WikiText-2 y Wikipedia coreana):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio |
|---|---|---:|---:|
| text-bfp4-packed | MLP bfloat4_b, atención bfloat8_b, resto BF16 | 10,593 | 0,01849 |
| text-bfp8-packed | Atención y MLP bfloat8_b, resto BF16 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (mediciones en Blackhole p300c, TT-QuietBox 2).
- Tamaño empaquetado: 10,593 GB para `text-bfp4-packed/` y 15,627 GB para `text-bfp8-packed/`.
- Configuraciones medidas: 1, 2 y 4 chips; TP4 usa `FABRIC_1D_RING`.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución con llama.cpp, Ollama, vLLM o TGI según la información disponible.
- Despliegue: `tensix-runner` (versión 2b70968 o posterior) y `tensix-bfp-gptq` para desempaquetar a BF16.
- Throughput medido: prefill pp512 de 3.173 a 4.238 tok/s; generación de 20,77 a 28,86 tok/s según carpeta y número de chips.
- Consumo: 70,6-203,3 W según configuración; 3,222-7,123 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP | 14B (base) | No disponible | 23,32-28,86 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face, 97 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | No disponible (referencia BF16) | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (BFP8) | 14B (base) | No disponible | 20,77-28,72 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros ecosistemas (por ejemplo, otros Instruct de 14B en GPU) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el decoder de texto: la capacidad de visión del modelo base está omitida.
- La cuantización BFP4-MLP introduce una degradación medible (KL 0,01849 frente a 0,00046 en BFP8); para tareas sensibles a la fidelidad conviene usar `text-bfp8-packed/`.
- Requiere hardware Tenstorrent específico y el stack `tensix-runner`; no es ejecutable directamente en GPU o CPU con las herramientas habituales.
- El recuento de parámetros no está verificado en esta ficha; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada (heredados del modelo base).
- Licencia Apache 2.0, con la restricción adicional del modelo base: no usar de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Longitud de contexto no disponible; no asumir ventanas largas sin verificar la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
