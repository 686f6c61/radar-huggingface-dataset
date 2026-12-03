# keptn/hy4-flash-iqr

## Resumen

Hy4-flash IQR-V4 es una familia de cuantizaciones del modelo multimodal `tencent/Hy4-flash`, empaquetada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA 4. No se trata de un modelo nuevo, sino de una distribución de pesos cuantizados en formato propietario `.rad` que combina cuantización GPTQ con trellis (`u3`/`u4`), tablas Engram en FP8, una torre de visión y vídeo en BF16 completa y un drafter DFly2 para decodificación especulativa. El objetivo es hacer viable la inferencia de un MoE de gran tamano en hardware consumer-profesional de AMD (Radeon AI PRO R9700 de 32 GB), un ecosistema tradicionalmente desatendido frente a CUDA.

El modelo base es un transformer con mezcla de expertos (MoE) de 41 capas enrutadas y 512 expertos por capa, según los metadatos del repositorio. El pipeline declarado es `image-text-to-text`, por lo que conserva capacidad multimodal de imagen y vídeo. La relevancia actual radica en que demuestra un flujo completo de cuantización, calibración y despliegue multi-GPU en ROCm con métricas de calidad (KL, PPL ratio, top-1) y de rendimiento (tok/s) publicadas de forma transparente.

Se ofrecen dos variantes: `u3` (128,61 GiB, 3,39 bits por peso en expertos), optimizada para 2 GPUs de 32 GB, y `np`/`u4` (140,11 GiB, 4,10 bits por peso), con menor divergencia respecto a la referencia BF16 y recomendada para 4 GPUs. La licencia es la Tencent Hy License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (41 capas enrutadas, 512 expertos por capa) con torre de vision y video; tablas Engram; drafter DFly2 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de prueba reportada) |
| Tipos de cuantizacion | GPTQ con trellis `u3`/`u4` para expertos `gate_up`; `w4nl` group-64 para expertos `down`; `u5` trellis / `i8` para el tronco compartido; Engram en `fp8_e4m3` con escala BF16 por fila; drafter `IQ8R` (i8, group-256, fwht128); vision y video en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (`tencent-hy-license`) |
| Formato de pesos | `.rad` (formato propietario del motor radiance) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer con mezcla de expertos: 41 capas MoE con 512 expertos enrutados por capa, según la descripcion del repositorio. Incluye ademas tablas Engram (memoria asociativa con normalizacion RMSNorm y epsilon configurable), una torre de vision y video en BF16 y un mecanismo de decodificacion especulativa DFly2 con borradores acoplados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Tencent, no incluida en la informacion proporcionada.

La innovacion principal de esta distribucion es el pipeline de cuantizacion IQR-V4: GPTQ calibrado con gramos por tensor, trellis para los pesos de los expertos, precision mixta por tipo de tensor (expertos en 3-4 bits, tronco en 5 bits o int8, Engram en FP8, visión en BF16) y un perfil de expertos (`expert-profile.json`) que permite fijar en VRAM los expertos mas solicitados en configuraciones de 2 GPUs. La calidad se mide con `radiance --kld-ref` frente a la referencia BF16 en transformers con FP32 en CPU, sobre 160 documentos y 40.443 posiciones puntuadas.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Hy4-flash.
- Procesamiento multimodal imagen-texto y video-texto (pipeline `image-text-to-text`, torre de vision y video en BF16).
- Decodificacion especulativa mediante el drafter DFly2 incluido, con profundidades configurables (2, 3, 5) y aceptacion variable segun el dominio (hasta 92% en codigo con profundidad 3).
- Inferencia multi-GPU con paralelismo tensorial (TP2 y TP4 documentados) y fijacion de expertos calientes en VRAM.
- Soporte de contexto largo: la configuracion de prueba emplea 262.144 tokens con cache KV en BF16.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de gran tamano en clústeres AMD: el formato `.rad` y el motor radiance permiten ejecutar el modelo en 2 o 4 Radeon AI PRO R9700 con ROCm, evitando la dependencia de CUDA para equipos con hardware RDNA 4.
- Generacion de codigo asistida con baja latencia: con DFly2 a profundidad 3 se alcanzan 143,3 tok/s en codigo con un 92% de borradores aceptados, adecuado para autocompletado en IDE o agentes de refactorizacion.
- Procesamiento de documentos largos con contexto de 262.144 tokens: analisis de contratos, informes o bases de codigo completas en una sola pasada, con cache KV en BF16 y prefill de 2.280 tok/s en la variante `u3`.
- Analisis de imagenes y video: la torre de vision y video se mantiene en BF16, por lo que tareas de captioning, VQA o inspeccion visual conservan la precision del modelo original.
- Servicio de chat multi-stream: la variante `u3` sostiene 155,9 tok/s agregados con 4 streams en TP2, suficiente para atencion al cliente o asistentes internos con concurrencia moderada.
- Investigacion en cuantizacion: el repositorio publica recetas (`.recipe`), metricas KL por percentil y comparativas entre variantes, lo que lo convierte en una referencia para estudiar el impacto de trellis, GPTQ y precision mixta en MoE.
- Evaluacion comparativa de motores de inferencia: al estar atado a radiance, sirve para medir el rendimiento de ROCm frente a alternativas en el mismo hardware.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (FP32 en CPU), medida con `radiance --kld-ref` en Radeon AI PRO R9700, 160 documentos y 40.443 posiciones (PPL de referencia 1,9761):

| Fichero | bpw expertos | Tamano | Mean KL | Mediana | p99 | Top-1 | PPL ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| `hy4-flash-iqr-v4-u3.rad` (con `ENGRAM_EPS=f32`) | 3,39 | 128,61 GiB | 0,01777 | 0,000491 | 0,2608 | 96,37% | 1,0049 |
| `hy4-flash-exl3-v3-m350.rad` (referencia externa) | 3,50 | 129,54 GiB | 0,01278 | 0,000390 | 0,1783 | 96,67% | 1,0050 |
| `hy4-flash-iqr-v4-np.rad` (`u4`, eps BF16 por defecto) | 4,10 | 140,11 GiB | 0,03096 | 0,001183 | 0,4160 | 95,09% | 1,0090 |
| `hy4-flash-iqr-v4-u3.rad` (`u3`, eps BF16 por defecto) | 3,39 | 128,61 GiB | 0,03838 | 0,001413 | 0,5187 | 94,53% | 1,0133 |

Rendimiento en TP2 (2x Radeon AI PRO R9700, 262.144 de contexto, cache KV BF16, expertos calientes fijados, DFly2 desactivado):

| Fichero | Decode 1 stream | Decode 4 streams | Prefill | Expertos en VRAM |
|---|---:|---:|---:|---:|
| `hy4-flash-iqr-v4-u3.rad` | 62,2 tok/s | 155,9 tok/s | 2.280 tok/s | 66% |
| `hy4-flash-iqr-v4-np.rad` | 53,4 tok/s | 106,8 tok/s | 1.573 tok/s | 55% |

Decodificacion especulativa DFly2 sobre `u3` (1 stream, TP2):

| Profundidad DFly2 | Codigo | Prosa | Borradores aceptados (codigo / prosa) |
|---|---:|---:|---|
| off | 61,9 tok/s | 62,7 tok/s | - |
| 2 | 115,6 tok/s | 75,9 tok/s | 87% / 33% |
| 3 | 143,3 tok/s | 69,9 tok/s | 92% / 22% |
| 5 | 151,0 tok/s | 67,2 tok/s | 77% / 17% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 128,61 GiB para `u3` y 140,11 GiB para `u4` en pesos; a ello se suma la cache KV en BF16 para el contexto configurado y las tablas Engram, que pueden residir en RAM del host.
- GPUs probadas: 2x y 4x Radeon AI PRO R9700 de 32 GB (RDNA 4). El autor indica 2 GPUs de 32 GB como minimo para `u3` y 4 GPUs para `u4` en modo `all_vram`.
- No cabe en GPUs consumer de 24 GB o menos; requiere al menos 64 GB de VRAM agregada para la variante `u3` con fijacion parcial de expertos.
- Motor de inferencia: radiance 2.4.1 con `radiance-exl3-oot` (`exl3-2.4.1-r3` o superior) o el fork `Code000-211/RadianceHy4Flash` (commit `aaf09ff7` o superior para DFly2).
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI: el formato `.rad` es especifico de radiance.
- Rendimiento medido: 62,2 tok/s en un stream y 2.280 tok/s de prefill en TP2 para `u3`; hasta 151,0 tok/s en codigo con DFly2 a profundidad 5.
- Variable de entorno recomendada: `RADIANCE_HY4_ENGRAM_EPS=f32` para igualar la referencia FP32 de Hugging Face; el valor por defecto BF16 introduce un suelo de KL de aproximadamente 0,0226.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Hardware |
|---|---|---|---|---|---|
| `keptn/hy4-flash-iqr` (u3/u4) | MoE, 41 capas x 512 expertos (total no disponible) | 262.144 | `.rad` / radiance | Tencent Hy License 1.0 | AMD RDNA 4, 2-4x 32 GB |
| `keptn/hy4-flash-exl3` (v3-m350) | Mismo modelo base | 262.144 | `.rad` / radiance | Tencent Hy License 1.0 | AMD RDNA 4 |
| `tencent/Hy4-flash` (BF16) | Mismo modelo base | no disponible | safetensors / transformers | Tencent Hy License 1.0 | Multi-GPU de alta capacidad |

Frente a la variante EXL3-V3 del mismo autor, IQR-V4 `u3` ocupa 128,61 GiB y presenta un KL medio de 0,01777, mientras que EXL3-V3 ocupa 129,54 GiB con un KL de 0,01278 (un 28,1% inferior a igual tamano). La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Tencent Hy License 1.0 no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El formato `.rad` solo es compatible con el motor radiance, lo que limita la portabilidad y ata el despliegue a una version concreta del software y a hardware AMD RDNA 4.
- El uso del epsilon BF16 por defecto en Engram degrada la fidelidad respecto a la referencia FP32 (suelo de KL de ~0,0226); hay que configurar `RADIANCE_HY4_ENGRAM_EPS=f32` para evitarlo.
- La variante `u3` presenta mayor divergencia que `u4` (KL medio de 0,03838 frente a 0,03096 con epsilon BF16), con un top-1 del 94,53% frente al 95,09%.
- El rendimiento en prosa con DFly2 apenas mejora o incluso empeora a partir de profundidad 2 (75,9 tok/s a profundidad 2 frente a 62,7 tok/s sin especulacion, y 67,2 tok/s a profundidad 5), por lo que la especulacion conviene reservarla a codigo.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- El repositorio tiene un volumen de descargas muy bajo (50) y una sola interaccion, lo que reduce la validacion comunitaria del empaquetado.
- La configuracion de referencia exige 2 o 4 GPUs profesionales; no es desplegable en estaciones de trabajo convencionales con una sola GPU.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/hy4-flash-iqr
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante EXL3 del mismo autor: https://huggingface.co/keptn/hy4-flash-exl3
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin de cuantizacion: https://codeberg.org/keptn42/radiance-exl3-oot/releases
- Fork con soporte Hy4-flash y DFly2: https://github.com/Code000-211/RadianceHy4Flash
- Perfil del autor: https://huggingface.co/keptn
