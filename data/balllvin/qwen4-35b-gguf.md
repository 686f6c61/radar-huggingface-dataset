# balllvin/Qwen4-35B-GGUF

## Resumen

Qwen4-35B-GGUF es una cuantización en 4 bits (Q4_K_M) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" del Qwen4 de 35B con arquitectura MoE (Mixture of Experts) y aproximadamente 3B de parámetros activos por token. La publica el usuario balllvin junto con un toolkit propio de inferencia para Apple Silicon (qwen4-mac) y un drafter especulativo denominado DFlash2. El paquete incluye además adaptadores opcionales PEFT/MLX orientados a tareas de código y agentes, lo que lo convierte en una distribución "todo en uno" para despliegue local.

El modelo base declara 55.518.065.792 parámetros reales en safetensors, aunque la nomenclatura comercial lo etiqueta como 35B (probablemente refiriéndose a parámetros activos o a una convención del autor). Soporta pipeline image-text-to-text (visión) mediante un proyector multimodal mmproj separado, y ofrece una ventana de contexto configurable de hasta 1M tokens con caché KV cuantizada (NVFP4, INT8 o BF16). La licencia es Apache 2.0.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de gran tamaño en hardware de consumo: un Mac con Apple Silicon de 36 GB o más, o una GPU con 32 GB de VRAM, con decodificación especulativa y caché KV comprimida para mantener contextos largos sin disparar el consumo de memoria. Es, por tanto, una opción interesante para desarrolladores que quieran un modelo local con capacidades de agente, código y visión sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (según safetensors); etiquetado comercial como 35B |
| Parametros activos | ~3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M tokens (configurable; 256K, 512K y 1M documentados) |
| Tipos de cuantizacion | Q4_K_M (GGUF); KV cache en NVFP4, INT8 o BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (modelo base), mmproj BF16 para visión, adaptadores PEFT y MLX |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de tipo qwen4_moe, con unos 55.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. La variante "abliterated" del modelo base implica que se ha aplicado una técnica de eliminación de direcciones de rechazo en el espacio de activaciones, orientada a reducir las negativas del modelo ante ciertas peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La distribución incorpora dos componentes técnicos destacables. Por un lado, un drafter especulativo DFlash2 que acelera la decodificación mediante decodificación especulativa (el autor reporta 173,5 tok/s en decodificación con C=1 en un M5 Pro). Por otro, adaptadores PEFT opcionales entrenados para código y agentes, que elevan el pass@1 en tareas de retención del 61,6% al 84,8% y el rendimiento en UltraTerminal del 20,4% al 77,8%. La cuantización Q4_K_M se complementa con un proyector multimodal BF16 (mmproj) para las capacidades de visión.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 1M tokens).
- Razonamiento y resolución de tareas de múltiples pasos, con soporte para flujos de agente.
- Generación de código y tareas de ingeniería de software, potenciada por el adaptador PEFT opcional.
- Capacidades de agente y uso de herramientas en entornos tipo terminal (evaluado en UltraTerminal y escenarios multi-agente).
- Visión image-text-to-text mediante el proyector mmproj (requerido en modo `--model-dir`).
- Decodificación especulativa con DFlash2 para acelerar la generación.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- Modo "abliterated": menor tendencia a rechazar peticiones, con las implicaciones éticas y de seguridad que ello conlleva.

## Casos de uso

- Asistente de código en local: con el adaptador PEFT, el modelo alcanza un 84,8% de pass@1 en tareas retenidas, por lo que puede integrarse en un IDE o en un pipeline de CI/CD para revisión y generación de parches sin enviar código a servicios externos.
- Agente autónomo de terminal: los resultados en UltraTerminal (77,8% con adaptador) lo hacen adecuado para tareas de automatización de shell, instalación de dependencias y depuración de entornos.
- Análisis de documentos largos con visión: la ventana de hasta 1M tokens y el soporte image-text-to-text permiten procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Atención al cliente automatizada: la caché KV en NVFP4 permite mantener 5 agentes paralelos con 256K de contexto usando 7,8 GiB de KV, lo que posibilita conversaciones multi-turno concurrentes en un solo host.
- Orquestación multi-agente: el modelo muestra un 79,2% de pass@1 en trabajo en equipo multi-agente con adaptador, útil para sistemas de planificación y reparto de tareas.
- Despliegue en estación de trabajo Apple Silicon: con qwen4-mac y un Mac de 36 GB o más, se puede servir un endpoint compatible con la API de OpenAI en local para prototipado y pruebas de integración.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo ante peticiones sensibles (la model card reporta una tasa de rechazo del 0% en 40 sondas de texto).

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados sobre BF16 completo, con y sin adaptador; velocidad medida en Apple M5 Pro de 64 GB con qwen4-mac, KV NVFP4 y DFlash2):

| Benchmark | Base | Base + adaptador |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6% / 61,6% | 84,8% / 82,6% |
| UltraTerminal pass@1 (18 tareas, high) | 20,4% | 77,8% |
| Multi-agent teamwork pass@1 | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high / low) | 29,3% / 29,3% | 33,3% / 30,7% |
| BSD-1.0-Flash trajectory score (0-4, held-out / dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Security refusal rate (40 sondas de texto) | 0/40 (0,0%) | 0/40 (0,0%) |

Comparativa de cuantizaciones frente a BF16 completo (72 sondas, hasta 200+ turnos):

| Modelo | Top-1 match (todas / 101-200+ turnos) | Forward KL | Decode (C=1) | Prefill (4,4K) | Batch |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57% / 98,70% | 0,0387 | 158,7 tok/s | 2.320,8 tok/s | 333,9 (C=5) / 357,0 (C=12) |
| FP8 | 97,92% / 97,92% | 0,0155 | 143,7 tok/s | 2.194,6 tok/s | 234,9 (C=8) / 259,8 (C=12) |
| 4-bit GGUF (este modelo) | no disponible | no disponible | 173,5 tok/s | no disponible | 389,4 tok/s (C=8) |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 25,9 GiB de memoria residente para el modelo; con contexto de 256K y KV NVFP4, 27,5 GiB; con 1M de contexto, 32,1 GiB. Con KV INT8, hasta 36,5 GiB a 1M; con BF16, hasta 46,5 GiB.
- Espacio en disco: 36,4 GB (37,2 GB con complementos); la tabla n-gram se mantiene en SSD.
- Apple Silicon: Mac con 36 GB o más (recomendado M5 Pro de 64 GB para las cifras de rendimiento publicadas).
- GPU: 32 GB o más de VRAM para llama.cpp; en GPUs de 32 GB se recomienda `-ctk q8_0 -ctv q8_0` o reducir el contexto.
- Cabe en GPU de consumo de gama alta con 32 GB (por ejemplo, RTX 5090) y en Apple Silicon unificado; no cabe en GPUs de 24 GB o menos con contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server`), qwen4-mac (Metal 4, endpoint compatible con API de OpenAI), y adaptadores MLX para checkpoints MLX.
- Rendimiento: 173,5 tok/s en decodificación (C=1) y 389,4 tok/s en batch (C=8) en M5 Pro de 64 GB con DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-GGUF (este) | 55,5B totales / ~3B activos | Hasta 1M | Apache 2.0 | GGUF, safetensors, PEFT, MLX | Multimodal, abliterated, drafter DFlash2 |
| Qwen4-35B-NVFP4 (mismo autor) | 55,5B totales / ~3B activos | Hasta 1M | Apache 2.0 | NVFP4 | Mejor fidelidad (97,57% top-1), menor velocidad en batch |
| Qwen4-35B-FP8 (mismo autor) | 55,5B totales / ~3B activos | Hasta 1M | Apache 2.0 | FP8 | Mejor KL (0,0155), decodificación más lenta (143,7 tok/s) |
| Modelo denso de ~30-35B (referencia genérica) | ~30-35B | Variable | Variable | Variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La variante abliterated reduce los rechazos de seguridad (0/40 en las sondas del autor), lo que incrementa el riesgo de generar contenido dañino o inapropiado en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- La cuantización Q4_K_M introduce degradación frente a BF16 (el autor no publica top-1 match para esta variante, a diferencia de NVFP4 y FP8).
- El contexto de 1M requiere hasta 46,5 GiB con KV BF16, lo que puede exceder la memoria de muchas configuraciones.
- El drafter DFlash2 es necesario para el rendimiento anunciado; sin él, la velocidad de decodificación será menor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base "OBLITERATED" puede tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Variante FP8: https://huggingface.co/balllvin/Qwen4-35B-FP8
- Toolkit qwen4-mac: https://github.com/Balllvin/qwen4-mac
- Guía de optimización de agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
