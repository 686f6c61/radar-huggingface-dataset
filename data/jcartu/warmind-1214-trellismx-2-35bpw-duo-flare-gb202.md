# jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202

## Resumen

WARMIND-1214 TrellisMX 2.35 bpw DUO v2.0 es un checkpoint cuantizado de DeepSeek-V4.1-Flash-1214 publicado por el autor jcartu bajo el identificador `jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202`. Se distribuye como un paquete unificado de 370,03 GiB con 163 payloads y cero divergencias de átomo, destinado al runtime Flare v0.7.5 de NVIDIA (hiperinferencia, con megakernel persistente CuTe para decodificación) sobre GPU Blackwell SM120.

La propuesta del paquete es empaquetar tres despliegues en una única distribución deduplicada: `gb202-tp2` (dos RTX PRO 6000 Blackwell de 96 GB en modo residente), `gb202-tp2-pool` (las mismas dos GPU con pool de offload en RAM) y `gb202-tp1-pool` (una sola GPU con pool en RAM). Todos sirven, por petición HTTP, tanto el modelo base sin deriva (`steering_scale = 0.0`) como la variante WARMIND-1214 (`steering_scale = 1.0`), con soporte multimodal de visión.

El checkpoint integra cuantización TrellisMX a 2,35 bits por peso, una variante abliterated/uncensored y un mecanismo de steering por petición con sidecar de 668 KiB. Es relevante porque permite ejecutar un modelo de la familia DeepSeek-V4.1-Flash con capacidades image-text-to-text en hardware Blackwell de gama profesional, ajustando el perfil de censura y el despliegue sin cambiar de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia DeepSeek-V4.1-Flash; el paquete usa runtime Flare v0.7.5) |
| Parametros totales | No disponible (el recuento de parametros del repositorio figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 10,30 M de tokens de cache KV en `gb202-tp2`, 24,77 M en `gb202-tp2-pool` y 11,33 M en `gb202-tp1-pool` (capacidad de cache, no longitud de contexto nominal del modelo) |
| Tipos de cuantizacion | TrellisMX 2,35 bpw (2,35 bits por peso); etiqueta adicional "8-bit" en los metadatos de Hugging Face |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors, con runtime propietario Flare (`library_name: flare`) |
| Tamano del repositorio | 398,9 GB (paquete unificado de 370,03 GiB con 163 payloads) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y jcartu/WARMIND-1214 |
| Relacion con el modelo base | Cuantizado |
| Tipo de pipeline | image-text-to-text |
| Hardware objetivo | SM120 (Blackwell), etiquetas gb202 y sm120 |
| Modos de paralelismo | TP=2 + TP=1 unificado (LCM=2) |
| Firma de integridad | jcartu Ed25519 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO: la model card proporcionada se centra en el empaquetado de inferencia y no documenta el entrenamiento.

Las innovaciones destacadas del checkpoint son de inferencia y de control de comportamiento. El paquete reexporta el mismo stack DUO TrellisMX de 2,35 bpw sobre Flare v0.7.5, que incorpora un megakernel persistente CuTe para decodificación, y soporta decodificación con predictor de expertos aprendido en los perfiles con offload en RAM. El steering DUO permite conmutar por petición entre el modelo base sin modificaciones y la variante WARMIND-1214 mediante un sidecar de 668 KiB y el parámetro `steering_scale`. El checkpoint está marcado como abliterated y uncensored, lo que implica pesos modificados para reducir rechazos.

## Capacidades

- Generación de texto y razonamiento conversacional, con soporte multimodal de imagen y texto (pipeline image-text-to-text).
- Servicio dual por petición HTTP: modelo base sin deriva con `steering_scale = 0.0` y variante WARMIND-1214 con `steering_scale = 1.0`.
- Control de comportamiento por petición mediante steering DUO y sidecar, sin recargar pesos.
- Despliegue en configuraciones tensor-parallel de 2 GPU o de 1 GPU con pool de offload en memoria del sistema.
- Decodificación batching con escalado medido hasta `C=16` peticiones concurrentes.
- Capacidad de cache KV de hasta 24,77 M de tokens en el perfil `gb202-tp2-pool`.
- No se documentan en la información disponible capacidades explícitas de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido ni audio.

## Casos de uso

- Asistencia multimodal en local: el modelo procesa imagen y texto, por lo que sirve para descripción de capturas, extracción de información de documentos escaneados o revisión de interfaces, con la ventaja de ejecutarse íntegramente en dos GPU Blackwell de 96 GB sin salida a la nube.
- Servicio de chat de alto rendimiento con contexto masivo: con 10,30 M de tokens de cache KV en `gb202-tp2`, se pueden mantener muchas sesiones concurrentes de contexto largo y 16 peticiones simultáneas con una decodificación de hasta 1.247 tok/s a `C=16` y 32K de contexto.
- Investigación de comportamiento de modelos: la conmutación por petición entre el modelo base y la variante abliterated permite comparar respuestas con y sin steering sobre el mismo checkpoint, útil para estudiar sesgos, censura y alineamiento sin duplicar pesos.
- Evaluación comparativa de cuantización: el paquete permite medir el impacto real de TrellisMX a 2,35 bpw frente al modelo DeepSeek-V4.1-Flash-1214 original, con el mismo runtime y el mismo harness.
- Despliegue en un solo nodo de gama profesional: el perfil `gb202-tp1-pool` requiere una única RTX PRO 6000 y RAM del sistema, con 11,33 M de tokens de cache KV, adecuado para entornos donde el coste de dos GPU no está justificado.
- Inferencia de segundo nivel con offload: cuando la latencia no es el criterio prioritario pero se necesita máxima capacidad de contexto, `gb202-tp2-pool` ofrece 24,77 M de tokens de cache KV con 866,1 tok/s pico de decodificación.
- Integración en pipelines internos de generación de código o análisis documental sin depender de API externas, aprovechando la licencia MIT y el control total de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son métricas de inferencia del Author, comparando Flare v0.7.4 con Flare v0.7.5:

| Metrica | v1.0 (Flare v0.7.4) | v2.0 (Flare v0.7.5) | Delta |
|---|---:|---:|---:|
| Cache KV en `gb202-tp2` | 6,50 M | 10,30 M | +58,4 % |
| Cache KV en `gb202-tp2-pool` | 21,82 M | 24,77 M | +13,5 % |
| Cache KV en `gb202-tp1-pool` | 8,51 M | 11,33 M | +33,1 % |
| Prefill en frio 32K `gb202-tp2` (tok/s) | 31.994 | 30.801 | -3,7 % |
| Prefill en frio 128K `gb202-tp2` (tok/s) | 32.306 | 31.844 | -1,4 % |
| Prefill en frio 32K `gb202-tp2-pool` (tok/s) | 10.273 | 9.973 | -2,9 % |
| Prefill en frio 128K `gb202-tp2-pool` (tok/s) | 11.647 | 11.336 | -2,7 % |
| Prefill en frio 32K `gb202-tp1-pool` (tok/s) | 7.686 | 7.553 | -1,7 % |
| Prefill en frio 128K `gb202-tp1-pool` (tok/s) | 8.684 | 8.194 | -5,6 % |
| Decode `C=1` / `C=16` a 128K `gb202-tp2` (tok/s) | 273,6 / 1.289,5 | 290,7 / 1.215,3 | +6,2 % / -5,8 % |
| Decode `C=1` / `C=16` a 128K `gb202-tp2-pool` (tok/s) | 194,8 / 784,2 | 178,8 / 840,6 | -8,2 % / +7,2 % |
| Decode `C=1` / `C=16` a 128K `gb202-tp1-pool` (tok/s) | 90,6 / 246,6 | 77,9 / 241,0 | -14,0 % / -2,3 % |

Rendimiento por despliegue en v2.0:

| Despliegue | Hardware | Cache KV | Prefill 32K / 128K (tok/s) | TTFT 32K / 128K | Decode C=1 (32K / 128K) | Decode pico |
|---|---|---:|---:|---:|---:|---:|
| `gb202-tp2` | 2x RTX PRO 6000 (96 GB) | 10,30 M | 30.801 / 31.844 | 1,047 s / 4,036 s | 271,3 / 290,7 | 1.247,0 (`C=16 @ 32K`) |
| `gb202-tp2-pool` | 2x RTX PRO 6000 + RAM | 24,77 M | 9.973 / 11.336 | 3,234 s / 11,338 s | 174,6 / 178,8 | 866,1 (`C=16 @ 32K`) |
| `gb202-tp1-pool` | 1x RTX PRO 6000 + RAM | 11,33 M | 7.553 / 8.194 | 4,271 s / 15,685 s | 77,3 / 77,9 | 269,6 (`C=16 @ 32K`) |

## Requisitos de hardware

- VRAM: el paquete ocupa 398,9 GB en disco y el core unificado pesa 370,03 GiB, por lo que no cabe en GPU de consumo. Los perfiles documentados usan dos RTX PRO 6000 Blackwell de 96 GB en residencia, o una o dos de ellas con pool de offload en RAM del sistema.
- GPU objetivo: Blackwell SM120 (etiqueta `gb202`), en concreto RTX PRO 6000 de 96 GB. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el tamaño del core y la orientación a SM120 lo descartan en la información proporcionada.
- Opciones de despliegue: runtime Flare v0.7.5 (hiperinferencia). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos safetensors se consume a través del runtime Flare.
- Paralelismo: `TP=2 + TP=1` unificado con `LCM=2`, con opción `--row-shard-prefill` en el perfil `gb202-tp2`.
- Latencia y throughput: TTFT de 1,047 s a 32K y 4,036 s a 128K en `gb202-tp2`; prefill en frío de 30.801 tok/s (32K) y 31.844 tok/s (128K); decodificación de 271,3 tok/s a `C=1` en 32K y pico de 1.247 tok/s a `C=16` en 32K.
- Requisito adicional de RAM: los perfiles `-pool` descargan pesos a memoria del sistema, por lo que necesitan RAM host suficiente no cuantificada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cache KV | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 TrellisMX 2.35bpw DUO FLARE gb202 (este) | No disponible | Hasta 24,77 M tokens de cache KV | 30.801-31.844 tok/s prefill; 1.247 tok/s pico decode | MIT | Hugging Face, 0 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, referenciado como base |
| jcartu/WARMIND-1214 (safetensors) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, referenciado como base |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 (TP4+TP3 CSF core) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, referenciado en la model card |

No se dispone de datos objetivos para comparar con alternativas de terceros de la misma categoría; la información proporcionada solo cubre checkpoints de la propia familia WARMIND.

## Limitaciones y advertencias

- El checkpoint está marcado como abliterated y uncensored: los pesos han sido modificados para reducir rechazos, lo que puede degradar la fiabilidad en dominios sensibles y aumentar respuestas inseguras en producción.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks de calidad en la información disponible.
- Limitación de hardware severa: el runtime Flare v0.7.5 y el empaquetado están orientados a SM120 (Blackwell). No hay constancia de soporte para GPU Ampere, Ada o Hopper, ni para CUDA consumer.
- Tamaño de despliegue elevado: 398,9 GB de repo y 370,03 GiB de core unificado exigen nodos de gama profesional y, en los perfiles `-pool`, una cantidad de RAM del sistema no especificada.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe verificada.
- El recuento de parámetros del repositorio figura como no verificado, por lo que no debe inferirse tamaño de modelo ni VRAM a partir de él.
- Licencia MIT declarada en los metadatos, pero la model card no detalla restricciones adicionales derivadas del modelo base DeepSeek-V4.1-Flash-1214; conviene verificar la licencia del modelo base antes de uso comercial.
- El checkpoint tiene 0 descargas y 1 like, con creación el 15 de diciembre de 2026 y actualización el 17 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.
- El steering lateral (sidecar de 668 KiB) introduce un parámetro adicional de comportamiento que debe fijarse explícitamente por petición; un valor intermedio entre 0.0 y 1.0 no está caracterizado en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202
- Colección de checkpoints locales y núcleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- WARMIND-1214 (safetensors): https://huggingface.co/jcartu/WARMIND-1214
- WARMIND-1214-DUO-FLARE-gb202 (núcleo CSF TP4+TP3): https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- WARMIND-1214 Steering Sidecar (668 KiB): https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Comunidad LiL Discord: https://discord.gg/localinferencelab
