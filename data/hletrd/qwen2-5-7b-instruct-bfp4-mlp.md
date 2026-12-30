# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantización en punto flotante de bloques (block floating point, BFP) de Qwen/Qwen2.5-7B-Instruct, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El artefacto publica pesos en formato `safetensors` con tiles Tensix empaquetados, con una carpeta por precisión: BFP4 (MLP en `bfloat4_b`), BFP8 y desempaquetado a BF16 mediante la herramienta `tensix-bfp-gptq`. Se dirige a investigadores y desarrolladores que ejecutan modelos 7B en hardware de Tensix y en la pila `tt-metal`/`ttnn`/`tt-forge`.

El modelo hereda las capacidades del base Qwen2.5-7B-Instruct (generación de texto, razonamiento, código y matemáticas), orientado principalmente a inglés, aunque la evaluación del KL de cuantización se realizó sobre texto en inglés y coreano. La relevancia principal de esta ficha es documentar la cuantización y el rendimiento de despliegue; el autor no publica una tarjeta de modelo completa de arquitectura ni datos de entrenamiento, por lo que la información de arquitectura se limita al base model y a los resultados medidos de precisión y throughput.

Las mediciones del autor muestran un coste muy bajo de fidelidad en BFP8 (KL medio de 0,00158 a BF16) y algo más elevado en BFP4-MLP (KL medio de 0,0470) a cambio de un ahorro de tamaño de 9,121 GB a 6,269 GB empaquetados. En Blackhole p300c con 1 chip, BFP4 alcanza 4.277,98 tok/s en prefill pp512 y 57,32 tok/s en decode tg128 con 75,6 W de potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only) del modelo base Qwen2.5-7B-Instruct; no se detalla en la informacion disponible |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no se infiere del tamano) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (MLP/attention); el resto en BF16; BFP4 y BFP8 empaquetados con tiles Tensix; opcion de desempaquetado a BF16 |
| Idiomas soportados | No disponible (la model card declara `en`; la evaluacion de KL usa ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en tiles Tensix empaquetados (`bfp4-packed`, `bfp8-packed`); desempaquetado a BF16 con `tensix-bfp-gptq` |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (relacion: cuantizado) |
| Libreria | transformers |

## Arquitectura y entrenamiento

La ficha debe tratarse como un artefacto de cuantización, no como un modelo entrenado desde cero. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-7B-Instruct; la model card no incluye especificaciones sobre número de capas, dimensiones de atención, ventana de contexto, número de tokens de entrenamiento ni composición del dataset.

La innovación técnica está en la cuantización en punto flotante de bloques y su empaquetado en tiles para las NPU Tensix. En la variante BFP4-MLP, el MLP usa `bfloat4_b`, la atención usa `bfloat8_b` y el resto de parámetros permanecen en BF16. En la variante BFP8, tanto atención como MLP usan `bfloat8_b` y el resto queda en BF16. El autor evalúa la fidelidad frente a BF16 con una divergencia KL media sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana). Además, el flujo de `tensix-runner` y `tensix-kernels` permite ejecutar kernels trazados en Tensix y comparar salidas greedy-32 con transformers, con coincidencia de 31/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8, y un PCC mínimo de capa mayor o igual a 0,999813.

## Capacidades

- Generación de texto a partir del base Qwen2.5-7B-Instruct, con instrucciones y conversación.
- Razonamiento, código y matemáticas heredados del base; el artefacto no aporta evaluaciones propias de estas tareas en la información disponible.
- No se indica soporte de tool calling o function calling en la información proporcionada.
- No se indican capacidades de agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think) en la información proporcionada.
- Capacidades multilingües: no disponibles en la model card; el tag de idioma es `en`, mientras que la medición de KL cubre inglés y coreano.
- Ejecución específica en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`/`tt-forge` y `tensix-runner`.
- Desempaquetado a BF16 para inspección o uso con herramientas del ecosistema transformadores.

## Casos de uso

- Evaluación de cuantización en NPU Tensix: comparar BFP4-MLP y BFP8 frente a BF16 midiendo KL media y salida greedy en WikiText-2 y textos coreanos, para decidir la precisión óptima por caso de despliegue.
- Inferencia local en Tenstorrent Blackhole (TT-QuietBox 2): ejecutar Qwen2.5-7B-Instruct en 1, 2 o 4 chips con `tensix-runner`, aprovechando el prefill pp512 de 4.277,98 tok/s en BFP4 con un chip y 9.213,78 tok/s con cuatro chips.
- Despliegue con presupuesto de energía ajustado: usar BFP4 en un chip Blackhole p300c, con 75,6 W y 1,305 J/token medidos, para servidores o puestos con límite térmico y eléctrico estricto.
- Investigación en máquinas Wormhole: validar el empaquetado de tiles Tensix y los kernels en una plataforma distinta a Blackhole, comprobando la correspondencia greedy-32 con transformers (31/32 en BFP4 y 32/32 en BFP8).
- Integración en flujos de agentes de código: indicar al agente de programación la URL del repositorio para que use `tensix-runner` y siga el «Slowstart for humans» de la tarjeta del modelo en la máquina Tensix.
- Análisis de precisión y desempaquetado: extraer BF16 con `python -m tensix_bfp.packed unpack` para estudiar el impacto de `bfloat4_b` en el MLP y `bfloat8_b` en la atención sobre capas concretas, con PCC mínimo de capa de 0,999813.
- Uso en oTensix: desplegar el modelo con el nombre corto `qwen2.5:7b` dentro de la pila de ejecución de oTensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica fidelidad de cuantización y rendimiento en Tensix.

| Metrica | BFP4 (MLP `bfloat4_b`) | BFP8 (attention y MLP `bfloat8_b`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL media a BF16 (16.104 posiciones, ingles y coreano) | 0,0470 | 0,00158 |

Rendimiento en Blackhole p300c (batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Las cifras se obtuvieron con tensix-runner del 15 al 18 de diciembre de 2026 y tensix-kernels del 14 al 17 de diciembre de 2026 sobre TT-NN 0.83.0. La coincidencia greedy-32 con transformers fue de 31/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8 (1, 2 y 4 chips), con un PCC mínimo de capa de 0,999813.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c (180 W TDP) en TT-QuietBox 2.
- VRAM o memoria de dispositivo: no disponible; el tamaño empaquetado es de 6,269 GB en BFP4 y 9,121 GB en BFP8, y el repositorio ocupar 13,2 GB.
- GPU recomendadas: no aplica para este artefacto; el modelo no está empaquetado para GPU NVIDIA, AMD ni ROCm en la información disponible.
- Uso en GPU de consumo: no disponible; no se documenta un flujo de ejecución en GPUs de consumo.
- Opciones de despliegue: `tensix-runner` (v0.4.0 y posteriores en el ejemplo), `tensix-kernels`, `tensix-bfp-gptq` para desempaquetar, y `oTensix` con el nombre `qwen2.5:7b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Blackhole p300c con un chip y BFP4, 4.277,98 tok/s en prefill pp512, 57,32 tok/s en decode tg128 y 1,305 J/token; con cuatro chips, 9.213,78 tok/s en pp512 y 99,10 tok/s en tg128. La primera ejecución compila los kernels y tarda más.
- Almacenamiento: 13,2 GB para el repositorio completo; 6,269 GB o 9,121 GB para una sola carpeta empaquetada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen2.5-7B-Instruct-BFP4-MLP | No disponible (base Qwen2.5-7B-Instruct) | No disponible | KL 0,0470 a BF16; 4.277,98 tok/s pp512 y 57,32 tok/s tg128 en 1 chip Blackhole (BFP4) | Apache 2.0 | Hugging Face, 11 descargas, 0 likes; requiere hardware Tensix |
| Qwen2.5-7B-Instruct-BFP8 (misma familia, `bfp8-packed`) | No disponible | No disponible | KL 0,00158 a BF16; 6,269 frente a 9,121 GB empaquetados | Apache 2.0 | Misma pila Tensix |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B segun el nombre del modelo | No disponible | Referencia BF16 frente a la que se mide la KL | Apache 2.0 | Hugging Face |
| Alternativas en GPU de consumo | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El artefacto está empaquetado para Tenstorrent Tensix (Wormhole y Blackhole); no se documenta ejecución en GPU NVIDIA, AMD ni en CPU.
- La cuantización BFP4-MLP introduce una divergencia media de KL de 0,0470 frente a BF16, aproximadamente 30 veces mayor que BFP8 (0,00158); la salida greedy-32 difiere en 1 de 32 posiciones en BFP4.
- La información disponible no incluye datos de sesgos, alucinación, idiomas ni contexto del modelo base; no se debe asumir un comportamiento distinto del de Qwen2.5-7B-Instruct sin evaluarlo.
- El tag de idioma de la model card es solo `en`, aunque la evaluación de KL incluye texto coreano; el soporte multilingüe no está declarado.
- La longitud de contexto no está disponible en la información proporcionada; no se puede garantizar el comportamiento con ventanas largas.
- Licencia Apache 2.0, con modificaciones anotadas en `NOTICE`; es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- El autor advierte que la primera ejecución compila kernels y tiene mayor latencia.
- Las mediciones de rendimiento corresponden a versiones concretas de software (tensix-runner del 15 al 18 de diciembre de 2026, tensix-kernels del 14 al 17 de diciembre de 2026, TT-NN 0.83.0); los resultados pueden variar con otras versiones.
- El alcance del recuento de parámetros no está verificado; no se infieren tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio referenciado en la model card (variante Tenstorrent Tensix): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
