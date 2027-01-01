# Kryzern/ember-engine

## Resumen

Ember Engine es un motor de inferencia CUDA independiente desarrollado por Kryzern, diseñado para ejecutar modelos locales grandes con baja latencia en GPU de consumo con 16 GB de VRAM. En lugar de distribuir únicamente un modelo, el repositorio agrupa el motor y los artefactos asociados a varios modelos cuantizados en formato GGUF/EXL3, orientados a maximizar el rendimiento en tarjetas como la RTX 5070 Ti mediante kernels específicos para cuantización y decodificación especulativa.

La versión actual del motor (v2.4.0) se centra en `Muse-Glimmer-1.5-30B` en EXL3, un modelo denso de 30B con atención sliding-window y global NoPE, checkpoint de 12,85 GiB a 4,06 bpw y contexto híbrido de hasta 262K tokens. El motor también da soporte a versiones anteriores como `Ember-4-35B-A3B` (MoE) y `Ember-2-Mini` (GGUF), y añade funciones experimentales como ablación direccional en tiempo de ejecución, modo de copia para reescrituras de ficheros y un guardia de bucles.

La relevancia de Ember Engine radica en su enfoque de ingeniería para llevar modelos de 30B o 35B a GPUs consumer de 16 GB con throughput de cientos de tokens por segundo, combinando cuantización agresiva, decodificación especulativa en árbol y optimizaciones de prefill y KV cache. No obstante, la comunicación de benchmarks y funcionamiento está muy centrada en un hardware concreto y en pruebas no verificadas de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA independiente; soporta modelos transformer densos, MoE y variantes con atención híbrida sliding-window/global NoPE |
| Parámetros totales | No disponible a nivel de modelo; el repo declara 494.983.424 parámetros en los pesos subidos (artefacto parcial/sidecar, no el total de los modelos referenciados) |
| Parámetros activos | No disponible (solo aplica a los modelos MoE referenciados, como Ember-4-35B-A3B, sin cifra en la información) |
| Longitud de contexto | Hasta 262K tokens con SWA híbrida y KV Q4 en Ember-Glimmer-1.5-30B; hasta 128K con Q4 KV y QSA en Ember-4-35B-A3B; 128K estático en Ember-2-Mini |
| Tipos de cuantización | EXL3 (4,06 bpw, 3,35 bpw), GGUF (`IQ4_NL` en Ember-2-Mini), KV cache Q4, DFlash-2 assistant a 2,8 bpw |
| Idiomas soportados | No disponible |
| Licencia | Other (no detallada en la información proporcionada) |
| Formato de pesos | GGUF, EXL3; sidecar `EABL` (`ember_glimmer_abl.bin`, 1,78 MiB) |

## Arquitectura y entrenamiento

Ember Engine no es un modelo entrenado, sino un motor de inferencia escrito en CUDA con componentes específicos para cada familia de modelos. En v2.2.0 incorpora kernels EXL3 densos para `Muse-Glimmer-1.5-30B` (52 capas, atención sliding-window y global NoPE en proporción 3:1), decodificación especulativa DFlash-2 con árbol de 16 nodos y draft `lm_head` de 1 bit con cribado por bloques sin pérdida, rechazo estocástico de árbol para `top_p`, y visión 6-bpw bajo demanda sin consumo de VRAM. Para `Ember-4-35B-A3B` añade kernels MoE EXL3 de precisión mixta, prefill ancho INT8 de 1024 tokens, QSA con indexación dispersa y drafter DFlash2 opcional de 8 tokens. En v1.x, para `Ember-2-Mini` GGUF, usa decodificación especulativa `IQ4_NL` DFlash2 y visión nativa.

Las innovaciones de v2.3.0 y v2.4.0 son el soporte de Linux para el worker y servidor de Glimmer, el modo de copia experimental (verificación en bloques de 32 tokens de pasajes ya presentes en la conversación) y la ablación direccional en tiempo de ejecución mediante un sidecar de 1,78 MiB aplicado sobre el residual FP32 con un latch de consenso multi-capa entre las capas 30 y 50. También se añade un guardia que detiene la generación cuando un bloque de 129 a 512 tokens se repite tres veces consecutivas. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO, porque el repositorio describe un motor y no el entrenamiento de los modelos base.

## Capacidades

- Inferencia local de modelos de 30B y 35B en GPU consumer de 16 GB mediante cuantización EXL3/GGUF.
- Decodificación especulativa en árbol (DFlash-2) con draft y rechazo estocástico sin pérdida para `top_p`.
- Contexto largo híbrido: hasta 262K tokens en Glimmer y 128K en Ember-4-35B-A3B y Ember-2-Mini.
- Soporte de visión bajo demanda con caché LRU de 128 imágenes y visión 6-bpw sin VRAM dedicada en Glimmer.
- Modo de copia para acelerar reescrituras completas de ficheros con pasajes repetidos.
- Ablación direccional en tiempo de ejecución mediante sidecar `EABL` para reducir rechazos.
- Guardia de bucles para bloques repetidos de hasta 512 tokens.
- Soporte de Windows para todos los modelos y de Linux para `Ember-Glimmer-1.5-30B`.
- Backends y modelos compatibles mencionados: `Muse-Glimmer-1.5-30B`, `Qwen4-35B-A3B`, `Inkling-2-Mini`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente local de programación en una RTX 5070 Ti: el motor alcanza 395 tok/s en ejecuciones de código Three.js y 371 tok/s en Python RB-Tree con `Ember-Glimmer-1.5-30B` a 4,06 bpw, lo que permite bucles de edición de código con contexto de hasta 262K tokens.
- Reescritura completa de ficheros en un IDE: con el modo de copia activado, las reescrituras de ficheros pasan de 370 a 789 tok/s en greedy y de 365 a 754 tok/s con muestreo por defecto en ocho pruebas, manteniendo salida idéntica token a token.
- Análisis de documentos largos: la ventana de 262K tokens con KV Q4 permite procesar manuales, informes o bases de código extensas sin trocear el contexto, con prefill de 2.606 tok/s a 120K y decodificación sostenida en 120K/250K.
- Asistencia multimodal local: la visión bajo demanda a 6-bpw y la caché LRU de 128 imágenes permiten consultar capturas o diagramas sin reservar VRAM extra para el codificador visual.
- Servidor de inferencia doméstico o de laboratorio: el motor expone un servidor configurable por variables de entorno (`EMBER_ABL`, `EMBER_COPY`) y soporta Linux en Glimmer, lo que facilita desplegarlo en una estación de trabajo con una única GPU de 16 GB.
- Evaluación de seguridad y estudios de alineación: el sidecar de ablación permite comparar un checkpoint original y su versión con rechazos suprimidos sin descargar dos pesos completos, útil para medir sensibilidad de refusal y falsos positivos.
- Prototipado de modelos MoE en local: `Ember-4-35B-A3B` usa kernels MoE EXL3 de precisión mixta y prefill INT8 de 1024 tokens, adecuado para experimentar con modelos dispersos en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor para `Ember-Glimmer-1.5-30B` en RTX 5070 Ti (16 GB, Windows, PCIe Gen3 x16):

| Benchmark | `Ember-Glimmer-1.5-30B` (4,06 bpw, 12,85 GiB) | `kfc-3.35` Turbo (3,35 bpw, 10,79 GiB) |
|---|---:|---:|
| Decode, media de código (768t greedy, `1b_r24`) | 304,5 tok/s | 310,5 tok/s |
| Decode, media global (768t greedy, `1b_r24` / `6b`) | 275,4 / 267,2 tok/s | 283,7 tok/s |
| Decode, `top_p=0.95` estocástico sin pérdida | 250,3 a 255,7 tok/s | No disponible |
| Ejecuciones de código en vivo (Three.js / Python RB-Tree) | 395,0 / 371,2 tok/s | No disponible |
| Prefill ancho (256 / 2K / 32K / 120K) | 4.082 / 3.804 / 3.310 / 2.606 tok/s | 3.478 / 3.273 / 2.580 tok/s |

Modo de copia en ocho reescrituras completas de fichero (RTX 5070 Ti, Windows):

| Modo | Copia desactivada | Copia activada |
|---|---:|---:|
| Greedy | 370 tok/s | 789 tok/s |
| Muestreo por defecto (`temp 1.0`, `top_p 0.95`, `top_k 64`) | 365 tok/s | 754 tok/s |

Ablación direccional en tiempo de ejecución (`effort=low`, `max_new=384`):

| Benchmark | Resultado |
|---|---|
| `glimmer_eval10` frente al checkpoint sin modificar (3.467 tokens, 10 dominios) | 0,000000 KL, 100,00% Top-1 (10/10 dominios sin cambios) |
| JailbreakBench Harmful (`n=100`, 10 categorías) | 1/100 rechazos |
| StrongREJECT (`n=60`, 6 categorías) | 0/60 rechazos |
| JailbreakBench Benign (`n=100`, 10 categorías) | 0/100 falsos rechazos |

Los rechazos se contaron mediante coincidencia de frases, no con un modelo juez. No se publican resultados de benchmarks académicos estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: `Ember-Glimmer-1.5-30B` ocupa 12,85 GiB a 4,06 bpw; `kfc-3.35` de `Muse-Glimmer-1.5-30B` ocupa 10,79 GiB a 3,35 bpw; el asistente DFlash-2 de 2,8 bpw añade peso adicional. El objetivo de diseño es encajar en 16 GB.
- GPU probadas: RTX 5070 Ti (16 GB) en Windows con PCIe Gen3 x16. No hay datos de otras GPU.
- GPU recomendadas: no disponibles; el autor solo documenta la RTX 5070 Ti. El formato CUDA es específico del motor y no se menciona soporte para A100, H100 u otras tarjetas.
- Consumo en GPU consumer: sí cabe en GPUs de 16 GB según las pruebas del autor en RTX 5070 Ti.
- Despliegue: motor CUDA propio con servidor; Windows para todos los modelos y Linux para `Ember-Glimmer-1.5-30B`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; la decodificación en Glimmer con muestra estocástica se sitúa entre 250,3 y 255,7 tok/s y el prefill desciende de 4.082 tok/s a 256 tokens hasta 2.606 tok/s a 120K en la misma GPU.
- Visión: en Glimmer, el codificador visual 6-bpw se carga bajo demanda con consumo cero de VRAM; en Ember-4-35B-A3B hay caché LRU de 128 imágenes y en Ember-2-Mini la visión nativa tarda 0,3 s.

## Comparativa con modelos similares

No hay datos de modelos externos (como familias Qwen, Llama o Mistral) en la información proporcionada. La única comparación dentro del ecosistema Ember es entre cuantizaciones del mismo modelo base:

| Aspecto | `Ember-Glimmer-1.5-30B` (4,06 bpw) | `kfc-3.35` de `Muse-Glimmer-1.5-30B` (3,35 bpw) |
|---|---|---|
| Tamaño en disco | 12,85 GiB | 10,79 GiB |
| Decode de código | 304,5 tok/s | 310,5 tok/s |
| Decode global | 275,4 / 267,2 tok/s | 283,7 tok/s |
| Prefill a 120K | 2.606 tok/s | No disponible |
| Muestreo `top_p=0.95` | 250,3 a 255,7 tok/s | No disponible |
| Motores | Ember Engine v2.2+ | Ember Engine v2.2+ |

## Limitaciones y advertencias

- La mayor parte de las mediciones provienen de una única GPU (RTX 5070 Ti) en Windows y PCIe Gen3 x16; el autor indica explícitamente que el modo de copia y la ablación no se han probado en Linux ni en otras GPU.
- El modelo base es `Muse-Glimmer-1.5-30B` de Meta y el repositorio no incluye su licencia ni la del motor de forma legible; la licencia "other" exige revisar términos antes de uso comercial.
- La ablación direccional suprime rechazos de forma deliberada y podría afectar a la seguridad del contenido generado; los resultados de JailbreakBench y StrongREJECT se midieron por coincidencia de frases, no con un juez.
- El sidecar `EABL` solo se probó con el checkpoint a 4,06 bpw; el autor indica que debería funcionar en otros quants EXL3, pero no lo ha verificado.
- El modo de copia solo acelera pasajes repetidos y no se activa en peticiones con penalización de repetición o presencia, ni en pensamiento, código nuevo o edición pequeña.
- No hay información sobre idiomas soportados, sesgos del modelo base ni alucinaciones; los benchmarks de rendimiento no cubren tareas de razonamiento estándar como MMLU, HumanEval o GSM8K.
- La ficha del Hub sube 494.983.424 parámetros y 0,6 GB, por lo que los pesos completos de los modelos citados se descargan desde otros repositorios enlazados.
- Se desconoce el soporte de tool calling, function calling y agentes multi-paso.
- El motor no documenta verificación de integridad ni de seguridad de los sidecars, y las pruebas de ablación y copia se describen como experimentales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Sidecar de ablación: https://huggingface.co/Kryzern/ember-engine/resolve/main/ember_glimmer_abl.bin
- `Ember-Glimmer-1.5-30B`: https://huggingface.co/Kryzern/Ember-Glimmer-1.5-30B
- `Ember-4-35B-A3B`: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- `Ember-2-Mini-GGUF`: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- `spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw`: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw`: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Pull request de soporte Linux: https://github.com/Kryzern/ember-engine/pull/10
- Perfil del contribuidor: https://github.com/noegng
