# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una version cuantizada del modelo de texto de nvidia/Cosmos3-Nano, adaptada especificamente para su ejecucion en aceleradores Tensix de Tenstorrent (arquitectura Blackhole). La publica el usuario hletrd bajo el paraguas de Xylolabs Inc., y no es un modelo nuevo sino un artefacto de despliegue: los pesos han sido reempaquetados en formato de punto flotante en bloque (block floating point, BFP) con tiles nativos de Tensix, de modo que puedan cargarse directamente en el hardware sin pasar por Transformers.

El repositorio elimina deliberadamente las torres no textuales del modelo base: no incluye el generador, el codificador de vision, el VAE de video ni el tokenizador de audio. Lo que queda es la torre de texto, cuantizada en dos variantes, BFP4 (6,4 GB empaquetados) y BFP8 (9,9 GB empaquetados), con el resto de capas en bf16. La motivacion es practica: permitir inferencia de un modelo de la familia Cosmos sobre NPUs de Tenstorrent con perdida de calidad medida y documentada (KL medio de 0,03028 para BFP4 y 0,00078 para BFP8 frente a bf16).

Es relevante ahora porque ejemplifica una tendencia creciente: artefactos de cuantizacion especificos por acelerador, publicados con metricas de fidelidad y rendimiento en el propio dispositivo, en lugar de checkpoints genericos. El modelo base hereda inicializacion de Qwen3-VL-8B segun la documentacion de NVIDIA, lo que explica en parte su comportamiento linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (torre de texto de Cosmos3-Nano), pesos en tiles Tensix |
| Parametros totales | no disponible (el autor advierte que el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (se evalua a profundidad 4096 en decode) |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | openmdw-1.1 (con herencia Apache 2.0 de Qwen3-VL-8B) |
| Formato de pesos | tensix_pack.json / quant4.json (tiles Tensix empaquetados); convertible a bf16 |
| Tamano del repo | 13,8 GB |
| Modelo base | nvidia/Cosmos3-Nano |
| Hardware objetivo | Tenstorrent Blackhole (TT-QuietBox 2, placa p300c) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una transformacion del checkpoint nvidia/Cosmos3-Nano. La cuantizacion aplica punto flotante en bloque (BFP) con mantisa de 4 o 8 bits (bfloat4_b, bfloat8_b) exclusivamente a las matrices de atencion y MLP, manteniendo el resto de tensores en bf16. Los pesos resultantes se almacenan como bytes de tile Tensix, un formato que el runtime TT-NN consume directamente y que preserva la semantica numerica del grid desempaquetado salvo por el signo del cero (-0.0 se carga como +0.0).

La innovacion tecnica principal es el pipeline de empaquetado y desempaquetado (tensix-bfp-gptq), que permite tanto ejecutar en hardware Tensix con tensix-runner como revertir a un checkpoint bf16 compatible con Transformers. El autor documenta fidelidad numerica: 32 tokens greedy en dispositivo coinciden con Transformers sobre los mismos pesos, y las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99998. La evaluacion KL abarca 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se detallan datos de entrenamiento del modelo base ni procesos de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada de la torre de texto de Cosmos3-Nano.
- Razonamiento y respuesta a preguntas en formato conversacional (plantilla de chat soportada).
- Capacidad multilingue parcial: la evaluacion cubre ingles y coreano; el resto de idiomas no esta documentado.
- Ejecucion en aceleradores Tensix mediante tensix-runner, con decode trazado.
- Conversion a bf16 para uso con Transformers y ecosistema estandar.
- No incluye vision, video ni audio: esas torres fueron eliminadas del repositorio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar text-bfp4-packed con tensix-runner para servir generacion de texto en una NPU Blackhole sin GPU NVIDIA, aprovechando el bajo consumo medido (61,7 W en decode).
- Evaluacion de cuantizacion BFP: comparar la fidelidad de BFP4 frente a BFP8 usando la metrica KL publicada y las condiciones de BENCHMARKS.md para decidir el compromiso tamano-calidad en un pipeline propio.
- Prototipado de inferencia de bajo consumo: usar la variante BFP4 (6,4 GB) en entornos con restricciones energeticas donde el decode a 30,9 tok/s y 61,7 W es suficiente.
- Investigacion en formatos numericos: emplear el par de checkpoints para estudiar el impacto de la mantisa de 4 bits en capas de atencion y MLP sobre tareas de texto en ingles y coreano.
- Generacion de texto conversacional en ingles o coreano: usar la plantilla de chat con contexto de hasta 4096 tokens, profundidad a la que el decode se mantiene en 29,0 tok/s con BFP4.
- Base para experimentos de compresion: desempaquetar a bf16 con tensix_bfp.packed y reutilizar el checkpoint en Transformers para comparar contra otras tecnicas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode trazado sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| text-bfp4-packed | 4.734 | 108,2 | 30,9 | 29,0 | 61,7 |
| text-bfp8-packed | 4.542 | 112,7 | 28,0 | 26,4 | 68,2 |

Fidelidad frente a bf16 (KL medio sobre 16.272 posiciones, ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8-packed | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole; probado en un chip de placa p300c (TT-QuietBox 2).
- Memoria: el repositorio ocupa 13,8 GB; la carpeta BFP4 pesa 6,409 GB y la BFP8 9,881 GB empaquetadas.
- VRAM en GPU: no aplica para el formato Tensix; tras desempaquetar a bf16 el checkpoint requiere el espacio correspondiente al modelo base, no cuantificado en la informacion disponible.
- GPU consumer: no disponible; el artefacto esta pensado para NPUs Tensix, no para CUDA.
- Despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; para Transformers, desempaquetar con tensix_bfp.packed.
- Throughput medido: 4.734 tok/s de prefill y 30,9 tok/s de decode con BFP4 en un solo chip.
- Consumo: 61,7 W (BFP4) y 68,2 W (BFP8) en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Cosmos3-Nano-Text-Tensix-BFP4 | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | openmdw-1.1 | Hugging Face, 134 descargas |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | safetensors bf16 | openmdw-1.1 | Hugging Face (NVIDIA) |
| Qwen3-VL-8B-Instruct (origen de inicializacion) | 8B (aproximado, segun nombre) | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |

La comparativa directa con alternativas cuantizadas para el mismo hardware no esta disponible: no se han identificado otros artefactos BFP para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Solo torre de texto: sin vision, video ni audio, pese a que el modelo base Cosmos3-Nano es multimodal.
- Perdida de calidad no despreciable en BFP4: KL medio de 0,03028 frente a bf16, muy superior al 0,00078 de BFP8; para tareas sensibles a la fidelidad conviene BFP8 o bf16.
- Dependencia de hardware y software muy especificos: requiere Tensix, tensix-runner e4361257 o posterior, TT-NN 0.83.0 y versiones concretas de KMD y firmware.
- El recuento de parametros no esta verificado por el autor; no deben inferirse tamanos de VRAM a partir de el.
- Idiomas documentados solo en la evaluacion (ingles y coreano); cobertura real de otros idiomas no disponible.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Licencia dual: OpenMDW-1.1 de NVIDIA mas la herencia Apache 2.0 de Qwen3-VL-8B; revisar ambas antes de uso comercial.
- El repositorio cambio de nombre y elimino las carpetas desempaquetadas el 2026-12-12; enlaces y rutas antiguas pueden estar rotos.
- Sin soporte documentado de tool calling ni de flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de referencia del autor (Xylolabs): https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de Cosmos 3 (tabla 2, inicializacion desde Qwen3-VL-8B): https://arxiv.org/html/2606.02800v2#S2.T2
- Model card de Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
