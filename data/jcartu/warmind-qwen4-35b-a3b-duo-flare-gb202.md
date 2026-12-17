# jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 es un checkpoint derivado de la familia Qwen4-35B-A3B, publicado por el usuario jcartu bajo el stack WARMIND DUO y empaquetado en formato HyperFlare (Flare) para GPU NVIDIA Blackwell SM120 (arquitectura GB202). No es un modelo entrenado desde cero: se construye a partir de `JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`, e incorpora un borrador causal DFlash2 de 7 drafts (`RadixArk/Qwen4-35B-A3B-Dflash2`) y un sidecar de steering de rango 2 de 598,1 KiB (612.500 bytes) aplicado por peticion.

El modelo es multimodal (pipeline `image-text-to-text`), con cuantizacion NVFP4/MXFP8 y kernels fusionados para SM120, y esta marcado como "abliterated" (eliminacion de rechazos). Su relevancia es de nicho: no es un modelo generalista para produccion en cualquier hardware, sino un core optimizado para inferencia local de alto rendimiento en RTX PRO 6000 y RTX 5090, con variantes de tensor parallelism TP1, TP2 y TP4 y decodificacion especulativa integrada.

El repositorio ocupa 197,1 GB y la model card reporta metricas de rendimiento medidas en hardware concreto (hasta 473,7 tok/s en C1 con TP2 en 2x RTX PRO 6000), pero no publica evaluaciones de calidad tipo MMLU o HumanEval. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con decodificacion especulativa DFlash2 de 7 drafts y sidecar de steering DUO de rango 2 |
| Parametros totales | 35B nominales segun el nombre del modelo; el recuento no esta verificado en la informacion disponible |
| Parametros activos | A3B nominales segun el nombre del modelo; no verificado |
| Longitud de contexto | No disponible como valor oficial; la model card reporta 6,98M-6,99M de KV en configuraciones TP1 y 14,69M en TP2, y pruebas con 128k y 184.320 tokens de KV con `--memory-limit=-512M` |
| Tipos de cuantizacion | NVFP4 y MXFP8 (cuantizacion opt-in de `lm_head` a MXFP8 en exportacion); 8-bit declarado en tags |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, empaquetado en formato HyperFlare (Flare) con kernels SM120 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE de la familia Qwen4, y pasa por el checkpoint intermedio `JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid`. Sobre esa base, jcartu aplica el stack HyperFlare (Flare) de NVIDIA/LiL para SM120: kernels fusionados, PDL (programmatic dependent launch) para `M<=64`, prefill especifico de Qwen4, CSF inline, deduplicacion de cubins en exportacion y cuantizacion MXFP8 del `lm_head`. La model card afirma explicitamente que no hay reescrituras de pesos base inducidas por el steering.

La innovacion principal es el mecanismo DUO: un sidecar de steering de rango 2 de 598,1 KiB (612.500 bytes) que se aplica por peticion, permitiendo modular el comportamiento del modelo sin modificar los pesos. Se combina con un drafter causal DFlash2 de 7 drafts para decodificacion especulativa, con verificacion empaquetada en la revision v3. El modelo esta marcado como "abliterated", es decir, con los comportamientos de rechazo suprimidos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las etapas de entrenamiento de la base Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B nominales con 3B activos.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante drafter DFlash2 de 7 drafts, con verificacion empaquetada en v3.
- Steering por peticion mediante sidecar DUO de rango 2, que permite ajustar el comportamiento sin reentrenar.
- Modo "abliterated": supresion de rechazos, orientado a usos sin filtros de seguridad por defecto.
- Soporte de tensor parallelism TP1, TP2 y TP4 segun la revision.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Inferencia local de alto rendimiento en RTX PRO 6000: la revision `main` (v2, TP1) esta optimizada para una sola GPU con 22,89 GiB cargados y 383,1 tok/s en C1, adecuada para despliegues de un solo nodo con requisitos de latencia baja.
- Servicio multi-GPU con TP2: la revision `gb202-tp2` (v3) alcanza 473,7 tok/s en C1 y 3.298,5 tok/s en C16 con 2x RTX PRO 6000, pensada para servir peticiones concurrentes en entornos de laboratorio o investigacion.
- Investigacion sobre steering y control de comportamiento: el sidecar DUO de 598,1 KiB permite experimentar con modificaciones de comportamiento por peticion sin reentrenar, util para estudiar alineacion y control de modelos.
- Evaluacion de decodificacion especulativa: la integracion de DFlash2 con 7 drafts y verificacion empaquetada sirve como banco de pruebas para medir ganancias de throughput en SM120.
- Prototipado multimodal en local: el pipeline `image-text-to-text` permite procesar imagenes y texto en hardware Blackwell consumer o profesional sin depender de APIs externas.
- Benchmarking de kernels SM120: las revisiones v1.0, v1.1, v2 y v3 documentan metricas comparadas (C1, C8, C16, prefill 32k, Tetris HTML5) utiles para validar stacks de inferencia HyperFlare frente a llama.cpp o vLLM.
- Entornos de investigacion sin restricciones de contenido: el marcado "abliterated" lo orienta a experimentos donde se requiere supresion de rechazos, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de throughput medidas con `lil-bench` y `llm_decode_bench`:

| Revision | Hardware | C1 @ 0K | C8/C16 @ 0K | Prefill 32k | Pico Tetris |
|---|---|---|---|---|---|
| v3 TP2 (`gb202-tp2`) | 2x RTX PRO 6000 | 473,7 tok/s | 3.298,5 (C16) | 54.193 | 1.019,7 tok/s |
| v1.1 TP2 | 2x RTX PRO 6000 | 421,1 tok/s | 2.881,7 (C16) | no disponible | no disponible |
| v1.1 TP4 | 4x GPU | 447,4 tok/s | no disponible | no disponible | no disponible |
| v2 TP1 (`main`) | 1x RTX PRO 6000 | 383,1 tok/s | 1.582,6 (C8) | no disponible | no disponible |
| v3 TP1 (`v3-tp1`) | 1x RTX 5090 | 350,2 tok/s | 1.435,5 (C8) | no disponible | 816,3 tok/s |
| v3 TP1 (`v3-tp1`) | 1x RTX PRO 6000 | 320,5 tok/s | no disponible | no disponible | 804,8-813,2 tok/s |

## Requisitos de hardware

- VRAM estimada: 22,89 GiB cargados en TP1 (v2) y 22,70 GiB en v3 TP1; 14,75 GiB por GPU en TP2 (v3). El repositorio completo ocupa 197,1 GB en disco.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GiB) para TP1 y TP2; RTX 5090 para v3-tp1; configuraciones TP4 para cuatro GPU.
- Compatibilidad: exclusivamente arquitectura Blackwell SM120 (GB202). No hay soporte documentado para Ampere, Hopper ni consumer anterior.
- Opciones de despliegue: stack HyperFlare (`flare-cli-v0.6.2-20560244`) con `flashinfer@ac91d92a` y `recipes@ad28697`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks anterior; el pico de generacion en Tetris HTML5 alcanza 1.019,7 tok/s en TP2 y 816,3 tok/s en RTX 5090.
- Gestion de KV: 6,98M-6,99M en TP1, 14,69M en TP2; se reporta 184.320 tokens de KV con `--memory-limit=-512M` en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 | 35B nominales (A3B) | No disponible; KV de 6,98M-14,69M | 473,7 tok/s C1 en TP2 (2x RTX PRO 6000) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (A3B) | No disponible | No disponible | No disponible | Hugging Face |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | 35B nominales (A3B) | No disponible | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de 7 drafts | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos de la cadena de derivacion, ya que no hay datos de benchmarks de calidad ni de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta marcado como "abliterated": los rechazos de contenido estan suprimidos, lo que supone un riesgo relevante para despliegues en produccion con requisitos de seguridad o cumplimiento normativo.
- No hay evaluaciones de calidad publicadas (MMLU, HumanEval, GSM8K); no se puede verificar su rendimiento frente a la base Qwen4-35B-A3B.
- Compatibilidad restringida a GPU Blackwell SM120 (GB202); no funciona en Ampere, Hopper ni hardware consumer anterior.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no se debe inferir VRAM a partir de el.
- El repositorio ocupa 197,1 GB, lo que exige almacenamiento significativo y descarga lenta.
- El modelo tiene 0 descargas y 1 like, lo que indica ausencia de validacion por parte de la comunidad.
- La longitud de contexto oficial no esta documentada; las cifras de KV reportadas dependen de la configuracion de memoria y no equivalen a una ventana de contexto garantizada.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines de automatizacion.
- Los idiomas soportados no estan disponibles; no se puede asumir un rendimiento multilingue.
- El sidecar DUO aplica steering por peticion, lo que introduce variabilidad de comportamiento que debe validarse antes de usar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el estado "abliterated" puede entrar en conflicto con politicas de uso aceptable de plataformas y proveedores.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Revision v1.1: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202/tree/v1.1
- Revision v1.0-mtp5: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202/tree/v1.0-mtp5
- Modelo base intermedio: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Coleccion SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord LiL: https://discord.gg/localinferencelab
