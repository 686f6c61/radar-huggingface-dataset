# IHaBiS/MAGI-2-preview-FITQ

## Resumen

MAGI-2-preview FITQ 2.0 es una cuantizacion del modelo generativo multimodal `sand-ai/MAGI-2-preview`, publicado por el usuario IHaBiS. El modelo base es un sistema de generacion conjunta de video y audio compuesto por un DiT (Diffusion Transformer) de 114.000 millones de parametros y un Refiner de 20.000 millones. La cuantizacion emplea la tecnica FITQ 2.0 (Sequential Block LDLQ), un esquema de cuantizacion por bloques secuenciales orientado a reducir drasticamente el peso en disco y en memoria.

Su relevancia radica en que hace viable la inferencia de un modelo de 114B en hardware de consumo: segun la model card, el perfil `nvme_streaming` con offload de activaciones y de capas permite ejecutar el DiT completo con un pico de VRAM de 0,53 GiB (545 MiB) y unos 1,7 GiB de RAM de host, a costa de leer pesos desde NVMe. Los checkpoints se distribuyen tanto en directorios fragmentados por capas (`preview-ultra/` de ~33 GB y `refiner-ultra/` de ~7,8 GB) como en ficheros `.safetensors` unicos del mismo tamano.

El repositorio tiene 87,5 GB y se publica bajo licencia Apache 2.0, heredada del modelo base. La integracion se realiza mediante nodos personalizados de ComfyUI (`ComfyUI-MAGI2-FITQ` y `ComfyUI-FITQ`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 114B + Refiner de 20B; generacion conjunta de video y audio |
| Parametros totales | 114.000 millones (DiT) + 20.000 millones (Refiner) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (Sequential Block LDLQ), preset `ultra` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico y directorios fragmentados por capas) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 87,5 GB |
| Tamano de `preview-ultra` (DiT 114B) | ~33 GB |
| Tamano de `refiner-ultra` (Refiner 20B) | ~7,8 GB |
| Modelo base | `sand-ai/MAGI-2-preview` |
| Libreria | `comfyui-magi2-fitq` |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un sistema de difusion para generacion de video con audio sincronizado, estructurado en dos componentes: un DiT principal de 114.000 millones de parametros y un Refiner de 20.000 millones que refina la salida. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion no reside en la arquitectura del modelo generativo, sino en el esquema de cuantizacion FITQ 2.0 (Sequential Block LDLQ), que cuantiza los pesos por bloques secuenciales. Combinado con el cargador de ComfyUI, habilita tres mecanismos de ahorro de memoria: streaming de pesos del core desde NVMe, offload de activaciones a CPU y offload por capas. La model card reporta que el perfil de 4 GB de VRAM alcanza un pico de 0,53 GiB con un tiempo de carga de 0,67 s y ~1,7 GiB de RAM de host, mientras que el modo `ram_cached` con `core_offload=layer` (ruta rapida para 12+ GB de VRAM) usa 9,90 GiB de VRAM, ~5 s de carga y ~34 GiB de RAM de host. Las mediciones corresponden a una salida de video+audio de 896x512 y 5,0 s.

## Capacidades

- Generacion de video a partir de texto (pipeline de difusion con DiT de 114B).
- Generacion de audio sincronizado con el video, mediante un VAE de audio estereo a 44,1 kHz (`ear_vae_44k.pyt`).
- Refinamiento de la salida generada mediante el modulo Refiner de 20B.
- Codificacion de prompts de texto con el codificador `Qwen3.5-27B` (usa `hidden_states[-3]` con `skip_layer=2`).
- Decodificacion de video con el VAE de 48 canales `Wan2.2_VAE.pth`.
- Inferencia de bajo consumo de VRAM mediante streaming de pesos desde NVMe, offload de activaciones y offload por capas.
- Integracion con ComfyUI mediante nodos personalizados (`MAGI2FITQLoader` y nodos asociados).
- Soporte de cuantizacion adicional del text encoder (Qwen3.5-27B FITQ 2.0) para sistemas con 30 GB de RAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Generacion de video corto en equipos de consumo: con el perfil `nvme_streaming` y `activation_offload=cpu`, el DiT de 114B puede ejecutarse en GPUs con 4 GB de VRAM, lo que permite prototipar clips de 896x512 y 5 s en portatiles o estaciones sin GPU de datacenter.
- Produccion de video con audio integrado: el pipeline genera video y audio estereo a 44,1 kHz de forma conjunta, adecuado para clips musicales, piezas de redes sociales o material de animacion con sonido sincronizado.
- Refinado de clips generados: el modulo Refiner de 20B (~7,8 GB cuantizado) permite mejorar la calidad de una salida ya generada por el DiT sin volver a ejecutar el modelo principal.
- Flujos de trabajo en ComfyUI: los nodos `ComfyUI-MAGI2-FITQ` permiten encadenar carga, cuantizacion e inferencia dentro de grafos de ComfyUI, util para artistas tecnicos y pipelines de postproduccion.
- Prototipado en entornos con RAM limitada: el text encoder Qwen3.5-27B cuantizado en FITQ 2.0 esta pensado para sistemas con 30 GB de RAM, lo que reduce el requisito de memoria del pipeline completo.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia practica para investigar el impacto de Sequential Block LDLQ en un DiT de gran escala, con telemetria de VRAM y tiempos de carga publicada.
- Despliegue en estaciones de trabajo con NVMe rapido: el modo `ram_cached` con `core_offload=layer` (9,90 GiB de VRAM, ~34 GiB de RAM) ofrece una ruta de mayor rendimiento para equipos con 12+ GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, metricas de audio, etc.) en la informacion disponible. La model card solo incluye telemetria de hardware para una salida de 896x512 y 5,0 s:

| Modo | Pico de VRAM | Tiempo de carga | RAM de host del DiT |
|---|---:|---:|---:|
| `nvme_streaming` + `core_offload=layer` + `activation_offload=cpu` + `core_streaming=nvme_streaming` (perfil 4 GB VRAM) | 0,53 GiB (545 MiB) | 0,67 s | ~1,7 GiB |
| `ram_cached` + `core_offload=layer` (ruta rapida 12+ GB VRAM) | 9,90 GiB | ~5 s | ~34 GiB |

No se proporcionan datos de latencia por paso de difusion ni de throughput (clips por minuto).

## Requisitos de hardware

- VRAM minima: 4 GB para el perfil `nvme_streaming` con offload de activaciones y de capas (pico medido de 0,53 GiB en el DiT).
- VRAM recomendada: 12+ GB para el modo `ram_cached` con `core_offload=layer` (9,90 GiB medidos).
- RAM de host: ~1,7 GiB en modo streaming; ~34 GiB en modo `ram_cached`. El text encoder Qwen3.5-27B cuantizado esta pensado para sistemas con 30 GB de RAM.
- Almacenamiento: ~33 GB para el DiT `preview-ultra` y ~7,8 GB para el Refiner `refiner-ultra`; el repositorio completo ocupa 87,5 GB. Se recomienda NVMe para el modo streaming.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El perfil de 4 GB es compatible con GPUs de consumo de gama media; el modo `ram_cached` encaja en GPUs de 12 GB o mas.
- Opciones de despliegue: ComfyUI con los nodos `ComfyUI-MAGI2-FITQ` y los kernels CUDA de `ComfyUI-FITQ`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles; solo se publican tiempos de carga (0,67 s y ~5 s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base sin cuantizar:

| Modelo | Parametros | Cuantizacion | VRAM minima documentada | Licencia |
|---|---|---|---|---|
| MAGI-2-preview FITQ 2.0 (este) | 114B DiT + 20B Refiner | FITQ 2.0, preset `ultra` | 0,53 GiB (streaming NVMe) | Apache 2.0 |
| `sand-ai/MAGI-2-preview` (base) | 114B DiT + 20B Refiner | no disponible | no disponible | Apache 2.0 |

No hay datos suficientes para comparar con otros modelos de generacion de video y audio de la misma categoria.

## Limitaciones y advertencias

- El modelo es una cuantizacion: la perdida de calidad frente al modelo base no esta cuantificada en la informacion disponible.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de video y audio, hereda los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- Riesgo de alucinacion visual y de artefactos propios de la difusion; no hay metricas publicadas de fidelidad.
- El modo de 4 GB de VRAM depende de streaming desde NVMe: el rendimiento estara limitado por la velocidad del disco y por el ancho de banda de PCIe.
- Requiere modelos companeros externos (`Qwen3.5-27B`, `Wan2.2_VAE.pth`, `ear_vae_44k.pyt`) que deben obtenerse del repositorio `sand-ai/MAGI-2-preview`; sin ellos el pipeline no funciona.
- La libreria `comfyui-magi2-fitq` y los nodos asociados son proyectos de terceros (IHaBiS02) y no forman parte del ecosistema oficial de ComfyUI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `LICENSE` y las condiciones del modelo base `sand-ai/MAGI-2-preview`.
- No se especifican idiomas soportados; el comportamiento multilingue del text encoder no esta documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IHaBiS/MAGI-2-preview-FITQ
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Nodos ComfyUI (cargador, nodos y cuantizador): https://github.com/IHaBiS02/ComfyUI-MAGI2-FITQ
- Kernels CUDA y encoder FITQ 2.0: https://github.com/IHaBiS02/ComfyUI-FITQ
