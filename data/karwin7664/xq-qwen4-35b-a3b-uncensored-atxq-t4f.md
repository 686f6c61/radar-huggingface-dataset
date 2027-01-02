# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-T4F

## Resumen

XQ-Qwen4-35B-A3B-Uncensored-ATXQ-T4F es un checkpoint GGUF v3 cuantizado con el codec XQ v4.0 (variante ATXQ_T4F) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario karwin7664. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35B de parametros nominales y unos 3B activos por token, pensado para ejecucion en GPUs NVIDIA de 24 GB o mas (Turing hasta Blackwell) mediante el motor CUDAXceed y sus forks por arquitectura.

La cuantizacion ATXQ_T4F emplea 4,125 bits por peso (Trellis IMMA de 4 bits con cabezal y embeddings en Q8_0) para lograr una perdida cercana a cero respecto al modelo base, con un nucleo de 18,54 GiB y un sidecar PLE IQ4_NL de 10,74 GiB en RAM de host. El modelo es una variante "uncensored" del base y soporta conversacion, generacion de texto y razonamiento en ingles, coreano, chino y japones bajo licencia Apache-2.0.

Su relevancia actual radica en que permite ejecutar un MoE de 35B en GPUs consumer de gama alta (RTX 3090/4090/5090) o profesionales de 24 GB o mas sin degradar sustancialmente la calidad del original, desacoplando parte de los pesos a RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) del modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub; nombre comercial 35B) |
| Parametros activos | 3B (A3B, segun la nomenclatura y los tags `moe`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | XQ v4.0 ATXQ_T4F (4,125 bpw, IMMA de 4 bits Trellis), cabezal y embeddings en Q8_0, sidecar PLE en IQ4_NL |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (libreria `cudaxceed`) |
| Tamano del repositorio | 31,4 GB (nucleo GGUF 18,54 GiB + sidecar PLE 10,74 GiB; total 29,268 GiB) |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Relacion con el base | Cuantizado |
| Hardware objetivo | NVIDIA Turing, Ampere, Ada, Hopper y Blackwell de 24 GB o mas |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 con arquitectura Mixture-of-Experts: 55.518.065.792 parametros almacenados y un subconjunto de aproximadamente 3B activos por token, lo que permite un coste de computo de inferencia muy inferior al que corresponderia a un modelo denso de su tamano.

La cuantizacion la realiza la herramienta XQ v4.0 mediante el codec ATXQ_T4F, basado en trellis y microescalado ("Trellis IMMA de 4 bits, Q2 1-IMAD AdaPair-S8"), con 4,125 bits por peso en el cuerpo del modelo y Q8_0 en el cabezal y los embeddings. Parte de la carga (10,74 GiB del sidecar PLE IQ4_NL) reside en RAM de host. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF o DPO en el modelo original; la model card no incluye esos detalles.

## Capacidades

- Generacion de texto conversacional en ingles, coreano, chino y japones.
- Razonamiento y respuestas de multiples turnos (la model card indica conversacion, tag `conversational`).
- Ejecucion como MoE sobre GPUs NVIDIA de Turing a Blackwell con el motor CUDAXceed y sus forks (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed).
- Compatible con endpoints (tag `endpoints_compatible`).
- Variante "uncensored": el modelo base elimina o reduce las capas de rechazo y alineacion restrictivas.
- No consta soporte de vision, audio, tool calling ni agentes en la informacion disponible (no disponoble si el base los soporta, pero no se documenta aqui).

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 3090/4090/5090 de 24 GB: el nucleo de 18,54 GiB cabe junto al sidecar en RAM de host, permitiendo ejecutar un MoE de 35B sin GPU profesional.
- Investigacion sobre modelos "uncensored": estudio de sesgos y comportamiento de modelos sin rechazo en prompts sensibles, en entornos controlados.
- Generacion de texto en coreano, chino o japones: despliegue de assistants conversacionales para esos idiomas usando un unico checkpoint cuantizado.
- Despliegue en servidores A100/H100 o L40S mediante HopperXceed/AmpereXceed/AdaXceed, para experimentos de escalado y comparativas de cuantizacion frente a versiones en FP16.
- Pruebas comparativas de cuantizacion (ATXQ_T4F frente a GGUF Q4_K_M, etc.): evaluar el impacto de 4,125 bpw en tareas de razonamiento y generacion frente al base sin cuantizar.
- Escenarios de despliegue en cloud (Vast.ai, RunPod) siguiendo las plantillas de CUDAXceed, para correr el modelo en una GPU alquilada y benchmarks de latencia.
- Filtrado y generacion de contenido generativo de gran volumen en batches offline, aprovechando que solo 3B de los 55,5B de parametros estan activos por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona verificacion en silicio ("live silicon verification") y remite a Discussions & Benchmarks en el repositorio de GitHub de CUDAXceed, sin cifras en la ficha.

## Requisitos de hardware

- VRAM estimada: nucleo de 18,54 GiB en VRAM mas 10,74 GiB de sidecar PLE IQ4_NL en RAM de host; se recomienda un minimo de 24 GB de VRAM disponibles.
- GPUs recomendadas por arquitectura (segun la tabla de forks): Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100/H200/GH200), Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) y Volta (V100/Titan V, compatible).
- GPUs consumer compatibles: RTX 3090, RTX 4090, RTX 5090 (24 GB o mas); no cabe en GPUs de menos de 24 GB segun el requisito del autor.
- Opciones de despliegue: CUDAXceed (hub) y sus forks por arquitectura; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la model card; el formato es GGUF v3 gestionado por el motor CUDAXceed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-ATXQ-T4F | 55,5B totales / 3B activos | No disponible | Apache-2.0 | GGUF v3 (CUDAXceed) | Cuantizacion 4,125 bpw, uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55,5B / 3B activos | No disponible | Apache-2.0 | Safetensors (base) | Version sin cuantizar |
| Otros GGUF Qwen4-35B-A3B en el Hub | No disponible | No disponible | Apache-2.0 (segun base) | GGUF (llama.cpp) | No verificados en esta ficha |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros y rechazos de alineacion, lo que aumenta el riesgo de generar contenido sensible, ofensivo o inseguro; requiere uso responsable y revision.
- Riesgo de alucinacion presente como en cualquier LLM; no se han publicado evaluaciones especificas de este checkpoint cuantizado.
- Idiomas soportados limitados a ingles, coreano, chino y japones; no se documenta soporte de espanol.
- La cuantizacion a 4,125 bpw implica una ligera perdida frente al base aunque el autor la describe como "near-lossless"; no hay datos publicos que lo confirmen.
- Requiere el motor CUDAXceed o sus forks y GPUs NVIDIA; no hay evidencia de compatibilidad con otros runtimes (llama.cpp, vLLM, Ollama, TGI).
- La licencia Apache-2.0 del base se mantiene, pero conviene revisar las condiciones del modelo original antes de uso comercial en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe comunidad significativa que valide su calidad ni incidencias de ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-ATXQ-T4F
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CUDAXceed (motor principal): https://github.com/wjsghk7664/CUDAXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Herramienta de cuantizacion XQ: https://github.com/wjsghk7664/XQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
