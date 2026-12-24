# Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw es un contenedor cuantizado en formato `affinity` de una variante "abliterated" (sin salvaguardas de rechazo) del modelo DeepSeek-V4.1-Flash. Lo publica el usuario de Hugging Face Muoniolalusta y deriva de dos modelos base: el checkpoint original de DeepSeek y la versión FP8 sin censura de dealignai. El objetivo es ejecutar un modelo MoE de gran tamaño en dos tarjetas AMD Radeon AI PRO R9700 (arquitectura gfx1201, RDNA4) con ROCm, a 2.875 bits por peso.

La cuantización reduce el peso total a unos 191,32 GiB repartidos en cinco ficheros `.aff` que deben reensamblarse, más un head de decodificación especulativa DSpark (5,22 GiB), un sidecar de engramas (506 KiB) y un codebook de 2x1024 entradas. El motor necesario es `affinity`, un motor de inferencia en C++/HIP creado por Yoshi Exeler, con un host en Rust de 19 crates y una imagen Docker con ROCm 10.1.0. No es compatible con llama.cpp, vLLM ni SGLang.

Es relevante porque demuestra la viabilidad de servir un MoE de gran tamaño en GPU de consumo/workstation AMD en un formato por debajo de 3 bpw, con decodificación especulativa y soporte de visión, aunque con restricciones muy estrictas de compatibilidad entre versiones del motor y checkpoints. El repo se creó el 17 de octubre de 2026 y se actualizó el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); framework de inferencia affinity (C++/HIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.875 bpw (formato `q2p875q4` del formato `.aff`); codebook de 2x1024 entradas |
| Idiomas soportados | no disponible |
| Licencia | deepseek-license (etiquetada como `other`) |
| Formato de pesos | `.aff` (formato propietario de affinity), `.dspark.aff`, `.engram`, `.raw` (codebook) |

## Arquitectura y entrenamiento

El modelo es un MoE de DeepSeek-V4.1 (la familia Flash), en su versión finetuneada y "abliterada" por dealignai. La cuantización propietaria `q2p875q4` alcanza 2.875 bpw utilizando un codebook de 2x1024 entradas (`uc-v41cb.raw`). El repositorio incluye un head de decodificación especulativa denominado DSpark (`model-uc.dspark.aff`, 5,22 GiB) y un sidecar de engramas n-gram (`model-uc.engram`, 506 KiB) asociado a las capas 1 y 14.

No se ofrecen detalles de la composición del dataset, número de tokens de entrenamiento ni proceso de alignment (RLHF/DPO) en la información disponible. La model card es explícita: "Nothing here is an official DeepSeek or affinity release; it is a personal quantisation of an abliterated community checkpoint". El checkpoint base DeepSeek-V4.1-Flash incluye vision (ViT) según la documentación de compatibilidad del motor.

## Capacidades

- Generación de texto en el pipeline `text-generation`.
- Modo "uncensored" (abliterated) del checkpoint base, orientado a reducir rechazos.
- Inferencia con decodificación especulativa mediante el head DSpark.
- Soporte de visión (ViT) heredado del checkpoint base, con requisitos específicos de ficheros (paths y shards `00001`/`00002` en 0925/1017, o `vision.safetensors` en 1214).
- En el motor affinity se documentan mejoras como la caché LRU SHA-256 de ViT y soporte multi-imagen con `role == "tool"`.
- Capacidad de tool calling / agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Razonamiento extendido: no disponible (no se documenta mode de thinking).

## Casos de uso

- Inferencia privada local en workstation AMD: modelo MoE cuantizado a 2.875 bpw en dos R9700 con ROCm, para entornos con requisitos de soberanía de datos y sin GPU NVIDIA.
- Investigación en cuantización extrema sub-3-bit: el container sirve como banco de pruebas para estudiar el impacto de 2.875 bpw con codebook y su compensación mediante decodificación especulativa DSpark.
- Evaluación de alineamiento y "uncensoring": la variante abliterated permite estudiar el efecto de la eliminación de salvaguardas en modelo base DeepSeek-V4.1-Flash sin depender del checkpoint oficial.
- Experimentos multimodales con visión: al soportar ViT y caché LRU de imágenes, es adecuado para prototipos de descripción de imágenes y VQA en local sobre GPU RDNA4.
- Desarrollo y pruebas del motor affinity: la matriz de compatibilidad entre versiones (`v6.12.0`, `v6.11.x`, `v6.6.0`–`v6.10.0`, etc.) y sus checkpoints asociados permite al equipo de investigación reproducir regresiones del motor HIP.
- Prototipado de decodificación especulativa: la presencia del head DSpark hace del checkpoint un caso práctico para medir throughput de speculation con distintos parámetros de sampling en motores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en cuanto a tareas (MMLU, HumanEval, GSM8K, etc.). La model card menciona una única métrica interna de perplejidad para el checkpoint sucesor 1214 (`1.9636` PPL), sin publicar comparativa tabulada para este 0925.

## Requisitos de hardware

- VRAM estimada: el contenedor reensamblado ocupa 191,32 GiB, más 5,22 GiB de DSpark, es decir, en torno a 196 GiB de pesos. En dos AMD Radeon AI PRO R9700 (32 GiB cada una, gfx1201) no cabe sin offloading; el autor indica que el motor soporta `--host-pool-mib 240000` para pool de host, lo que implica offload a RAM del sistema.
- GPUs recomendadas: dos AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con ROCm 10.1.0. No se documenta soporte de NVIDIA en la información disponible.
- GPU consumer: diseñado específicamente para RDNA4, no para RTX.
- Despliegue: exclusivamente motor `affinity` (host Rust + HIP C ABI). Imagen Docker `ghcr.io/drwolfen/deepseek-v4.1-flash-r9700-affinity:v6.12.0`. No es compatible con llama.cpp, vLLM ni SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Formato | Licencia | Compatibilidad de motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw (0925) | 2.875 bpw | no disponible | `.aff` | deepseek-license | affinity `v6.12.0` (retrocompatible) |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-aff | 2.875 bpw + vision.safetensors | no disponible | `.aff` | deepseek-license | affinity `v6.11.0+` (recomendado) |
| DeepSeek-V4.1-Flash-1017-MoonMath-aff | 2.875 bpw + mxfp4mix | no disponible | `.aff` | deepseek-license | affinity `v6.6.0+` |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | FP8 | no disponible | safetensors | no disponible | base para este container |

## Limitaciones y advertencias

- Riesgo de alucinación: propio de cualquier modelo cuantizado a 2.875 bpw sin evaluación publicada; no hay benchmarks que permitan cuantificarlo.
- La variante "uncensored" reduce las salvaguardas del modelo base; su uso en producción expone a los usuarios a respuestas sin filtro ético.
- Restricciones de compatibilidad muy estrictas: cada revisión del motor (`v6.12.0`, `v6.11.x`, `v6.6.0`–`v6.10.0`, `v5.0.0`–`v6.5.0`) soporta un subconjunto distinto de checkpoints; mezclar shards, engramas o ViT entre revisiones (`1214` vs `1017-MoonMath` vs `1017-UNCENSORED` vs `0925`) corrompe la carga.
- Requiere ficheros base de FP8 ajenos al repo (`tokenizer.json`, `model-00047`, `model-00048`) obtenidos de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`.
- No es un release oficial de DeepSeek ni de affinity; es una cuantización personal publicada como "5 parts" en Hugging Face.
- Licencia `deepseek-license` con la etiqueta `other`: conviene revisar las cláusulas del modelo base antes de uso comercial.
- Compatibilidad de hardware limitada: instrucciones RDNA4/gfx1201 y ROCm 10.1.0. No hay soporte documentado en NVIDIA ni en otras arquitecturas AMD.
- No está indicado el contexto, la lengua de entrenamiento ni los parámetros activos, lo que dificulta evaluar el coste por token en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw
- Checkpoints sucesores:
  - https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1214-UNCENSORED-aff
  - https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
  - https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Modelo base FP8: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Repositorio de despliegue: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Release del motor v6.12.0: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity/releases/tag/v6.12.0
- Motor affinity (C++/HIP): https://codeberg.org/StillDeadcode/affinity
