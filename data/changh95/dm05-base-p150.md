# changh95/dm05-base-p150

## Resumen
`changh95/dm05-base-p150` es un paquete de inferencia optimizado para hardware Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`) que ejecuta el modelo robótico DM0.5 de Lerobot/Dexmal mediante un megakernel persistente llamado a traves de `ttnn.generic_op`. No es un modelo nuevo: no contiene pesos propios, sino los programas de dispositivo y trazas de Metal que compilan y ejecutan el modelo base `lerobot/dm05_base`, cuyos pesos se descargan de Hugging Face Hub en tiempo de ejecucion. El autor es `changh95` y el repositorio ocupa 1.0 GB.

El modelo subyacente es una politica VLA (vision-language-action) de robótica con arquitectura de flujo (flow matching) sobre un tronco Gemma3 de 4B parametros (34 capas, `H=2560`, `I=10240`, GQA con 8 cabezas de consulta y 4 de clave/valor, `HD=256`), un codificador visual SigLIP-1152 de 27 capas y un action expert de 8x8 que produce trayectorias de accion en espacio continuo. El paquete reparte la ejecucion en tres etapas persistentes (`DM05_VISION`, `DM05_PREFIX` y `DM05_EXPERT`) con pesos y cachés KV en bfp8, multicast KV y un anillo de pesos en profundidad 4.

Su relevancia radica en que lleva una politica VLA de varios miles de millones de parametros a un chip de inferencia dedicado con latencias de 41 a 67 ms por paso de planificacion segun el preset, lo que permite control en bucle cerrado a frecuencia de robot real. La demo incluida en LIBERO-Spatial reporta 20/20 exitos con una latencia mediana de politica de 59,28 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con flow matching: codificador SigLIP-1152 de 27 capas + tronco Gemma3 de 4B (34 capas) + action expert 8x8; megakernel persistente en tres etapas sobre Tenstorrent Blackhole |
| Parametros totales | no disponible (el tronco de texto se describe como Gemma3-4B; no se publica el total agregado de vision, tronco y action expert) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en tokens; el presupuesto de prompt se configura por buckets de 64, 128 y 256 tokens de texto |
| Tipos de cuantizacion | bfp8 para pesos y cachés KV/H-V, bf16 en proyecciones `mm_input_projection`, fp32 en residual L1 del action expert y en ruido/control |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | no se incluyen pesos en el repo; se descargan en tiempo de ejecucion desde `lerobot/dm05_base`; los artefactos propios son trazas de Metal, contenedor OCI (`tt-model/dm05-base-p150:5419a371a1d7`) y manifiestos JSON |

## Arquitectura y entrenamiento
El paquete organiza la inferencia en tres programas de dispositivo persistentes construidos con `ttnn.generic_op` y reproducidos a partir de trazas de Metal. La etapa `DM05_VISION` procesa dos camaras en lote con SigLIP-1152 de 27 capas (1024 parches por camara en una sola pasada), atencion FlashAttn con multicast KV 1D por 96 nucleos, GELU-tanh con polinomio de Horner de grado 4, arenas bfp8 por franjas de banco y streaming de pesos trid en profundidad 8; despues aplica PostLN afin, AvgPool FPU 2x2 (256 tokens por camara), `mm_soft_emb_norm`, la proyeccion de entrada `1152 -> 2560` en bf16 y untilize en el propio dispositivo. La etapa `DM05_PREFIX` intercala embeddings de texto (peso 50.5) y vision (peso 1.0), ejecuta las 34 capas de Gemma3 con fusión de W_VQKV, QK-Norm, RoPE deslizante y completo, PostNorm+RMS, FlashAttn con multicast KV 5x5 de tres alimentadores, GeGLU y cachés bfp8, y consolida 34 cachés KV.

La etapa `DM05_EXPERT` es un action expert unificado de 64 nucleos (`H=1024`, `I=4096`, `H_Q=8`, `H_KV=4`, `HD=256`) sin barrera global, con anillo de pesos trid en profundidad 4 sobre un unico banco, residual fp32 permanente en L1 (`CB_XRES`), FlashAttn paralela en fragmentos con 32 nucleos y prefetch KV bfp8 deduplicado por GQA. Los moduladores AdaRMSNorm residen en L1 y un `ctrl_buf` de 64 B en DRAM permite variar el numero de pasos de Euler (`1..16`) y `dt` sin recapturar la traza. El paquete documenta un digest de kernel `bee8054413d6d5f6`. No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO; el modelo base declarado es `lerobot/dm05_base`.

## Capacidades
- Politica vision-language-action para robotica manipulativa: toma imagenes RGB de hasta dos camaras (frontal y muñeca), una instruccion en lenguaje natural y opcionalmente el estado del robot (`float[<=32]`) y devuelve una trayectoria de accion.
- Generacion de acciones por flow matching con integracion de Euler configurable en tiempo de ejecucion entre 1 y 16 pasos y `dt` ajustable.
- Control en bucle cerrado a frecuencia de robot: latencias de 41 a 67 ms por paso segun preset en un solo chip Blackhole.
- Soporte de dos camaras simultaneas con encodeo visual en lote en una sola pasada.
- Procesamiento de instrucciones en lenguaje natural con presupuesto de tokens por buckets de 64, 128 y 256 tokens de prompt.
- Gestion de estado opcional del sistema (`add_state=True`) para politica reactiva con realimentacion propioceptiva.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas, tool calling, uso de agentes, audio ni modos de razonamiento explicito; el uso previsto es exclusivamente el pipeline de robotica.
- Seleccion de fidelidad numerica en compilacion: `DM05_MM_FID` y `DM05_ATT_FID` en HiFi2 o HiFi3.
- Despliegue mediante contenedor OCI y `tt-model serve`, con reutilizacion de pesos desde la caché de Hugging Face Hub.

## Casos de uso
- Manipulacion robotica de proposito general en laboratorio: usar la politica con instrucciones textuales y dos camaras para ejecutar tareas pick-and-place; la latencia mediana de 59 ms con 10 pasos de Euler permite bucles de control a 10-15 Hz.
- Evaluacion de investigacion en LIBERO-Spatial: la demo incluida se ejecuta en MuJoCo con `MUJOCO_GL=egl` y obtiene 20/20 exitos, por lo que sirve como referencia reproducible frente a politicas en GPU.
- Despliegue en el borde con Tenstorrent Blackhole: un unico chip p150 o QuietBox 2 p300c ejecuta las tres etapas sin GPU ni host de alto consumo, empleando el contenedor OCI con `/dev/tenstorrent/0` y paginas enormes de 1 GB.
- Prototipado rapido de nuevas tareas robóticas: el bucket de prompt (64/128/256) y el numero de pasos de Euler pueden cambiarse por peticion sin recompilar, lo que acelera barridos de hiperparametros de planificacion.
- Integracion en arquitecturas de robot con estado propioceptivo: pasar `state` y `seed` junto con las imagenes permite politicas condicionadas al estado y experimentos de reproducibilidad con ruido fijado.
- Investigacion en inferencia sobre aceleradores especializados: el paquete expone kernels y trazas reutilizables (`tt_kernel_manifest.json`, digest `bee8054413d6d5f6`) para estudiar megakernels, multicast KV y streaming de pesos en bfp8.
- Servicio de politica por HTTP: la prueba de humo reporta 60,64 ms de dispositivo y 86,78 ms de RTT HTTP, adecuado para servir politicas a varios clientes de simulacion en una misma placa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos medidos que si se publican son de evaluacion en bucle cerrado y latencia.

| Metrica | Resultado |
|---|---|
| LIBERO-Spatial, tasa de exito | 20/20 (100,0%), IC de Wilson al 95% [83,9%, 100,0%] |
| Latencia mediana de politica (bucle cerrado) | 59,28 ms (p10 59,06 ms, p90 59,50 ms; 212 llamadas) |
| Latencia extremo a extremo mediana | 61,36 ms (p10 61,08 ms, p90 61,78 ms) |
| Prueba de humo en silicio Blackhole | arranque en frio + captura de traza en 75,24 s; 60,64 ms de dispositivo y 86,78 ms de RTT HTTP |

| Preset (1 chip, malla 11x10) | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `c2_l64_s32_n1` | 41,70 ms | 41,54 ms | 41,78 ms |
| `c2_l128_s32_n1` | 46,69 ms | 46,53 ms | 46,85 ms |
| `c2_l256_s32_n1` | 48,36 ms | 48,22 ms | 48,48 ms |
| `c2_l64_s32_n5` | 49,30 ms | 49,03 ms | 49,44 ms |
| `c2_l128_s32_n5` | 54,55 ms | 54,45 ms | 54,65 ms |
| `c2_l256_s32_n5` | 56,53 ms | 56,37 ms | 56,63 ms |
| `c2_l64_s32_n10` | 59,02 ms | 58,78 ms | 59,14 ms |
| `c2_l128_s32_n10` | 64,41 ms | 64,22 ms | 64,55 ms |
| `c2_l256_s32_n10` | 66,86 ms | 66,74 ms | 66,94 ms |

## Requisitos de hardware
- Acelerador: 1 chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`); no se soporta ejecucion en GPU en este paquete.
- VRAM: no aplica; la memoria es la SRAM L1 y la DRAM del chip Blackhole, con pesos y cachés KV en bfp8 y residuales fp32 en L1.
- Malla de trabajadores compilada: `11x10` escalable (por defecto) o `12x10` para Ethernet.
- Requisitos de host: dispositivo `/dev/tenstorrent/0` expuesto al contenedor, `--ipc host`, montaje de `/dev/hugepages-1G` y variable `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`.
- Almacenamiento: repositorio de 1,0 GB mas los pesos descargados de `lerobot/dm05_base` en la caché local de Hugging Face; el paquete no incluye los pesos.
- Despliegue: contenedor OCI `tt-model/dm05-base-p150:5419a371a1d7` o `tt-model serve changh95/dm05-base-p150`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41,70-66,86 ms por paso segun preset y pasos de Euler; en bucle cerrado, 59,28 ms de mediana con 212 llamadas registradas. El throughput maximo no se publica, aunque a 59 ms por paso corresponde aproximadamente a 16-17 pasos por segundo en una unica llamada secuencial.
- Arranque en frio con captura de traza de Metal: 75,24 s. No cabe en GPU de consumo porque el destino es silicio Tenstorrent; no se documenta ejecucion alternativa en RTX 4090, A100 ni H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/dm05-base-p150` (este paquete) | no disponible (tronco Gemma3-4B + SigLIP-1152 + action expert) | buckets de prompt de 64/128/256 tokens | LIBERO-Spatial 20/20; 41-67 ms por paso en 1 chip Blackhole | gemma | Hugging Face y contenedor OCI para Blackhole p150/p300c |
| `lerobot/dm05_base` (modelo base) | no disponible | no disponible | no disponible en la informacion | gemma (heredada) | Hugging Face |
| `lerobot/dm05_libero` (fine-tune de la demo) | no disponible | no disponible | 20/20 en LIBERO-Spatial segun la model card del paquete | gemma (heredada) | Hugging Face |
| Otras politicas VLA (Pi0, Pi0.5 u OpenVLA) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos: sin acceso a `lerobot/dm05_base` en Hugging Face Hub (y, para la demo, a `lerobot/dm05_libero`) el paquete no puede ejecutarse.
- Dependencia estricta de hardware: solo funciona en Tenstorrent Blackhole `p150` o `p300c`; no hay ruta documentada para GPU, CPU u otros aceleradores.
- Varios parametros quedan fijados en tiempo de compilacion (malla de trabajadores, numero de camaras, buckets de prompt, bucket de filas de accion y fidelidad numerica), por lo que cambiarlos exige recompilar la traza.
- Restriccion de licencia: el modelo hereda la licencia Gemma, que impone condiciones de uso, politica de uso prohibido y obligaciones de atribucion; conviene revisar los terminos antes de un despliegue comercial.
- Numeros en bfp8 en pesos y cachés KV: la cuantizacion de 8 bits puede degradar la precision de la politica en tareas con requisitos de tolerancia estrictos; se ofrecen HiFi2 y HiFi3 como compromiso, pero no se publican comparativas de exactitud entre niveles.
- El rendimiento solo esta medido en LIBERO-Spatial simulado con MuJoCo; la tasa de exito en robot fisico y en otras tareas no se documenta.
- La captura de traza en arranque en frio tarda 75,24 s, lo que afecta a tiempos de reinicio en produccion.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones; al tratarse de una politica de accion no hay texto libre, pero las trayectorias generadas pueden ser invalidas en escenarios fuera de distribucion y provocar movimientos fisicamente inseguros si no se aplican limites de seguridad externos.
- Idiomas soportados no disponibles: no se especifica el rendimiento de instrucciones en castellano ni en idiomas distintos del ingles.
- La documentacion del repositorio esta solo en ingles y los identificadores de prompt, camara y estado estan fuertemente acoplados a direcciones fijas de memoria (`fixed-address`), lo que limita la flexibilidad de integracion.
- No se publican datos de entrenamiento, composicion del dataset ni si los prompts de la demo proceden de instrucciones humanas o sinteticas, lo que dificulta evaluar generalizacion y sesgos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/changh95/dm05-base-p150
- Modelo base: https://huggingface.co/lerobot/dm05_base
- Fine-tune de la demo LIBERO: https://huggingface.co/lerobot/dm05_libero
- Articulo tecnico de Dexmal DM0.5: https://www.dexmal.com/blog/dm0.5/index_en.html
- Port al ecosistema Tenstorrent: https://github.com/changh95/tt-lerobot
- Demo en video LIBERO-Spatial: https://huggingface.co/changh95/dm05-base-p150/resolve/main/demo/dm05_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/dm05-base-p150/resolve/main/demo/dm05_libero_spatial_poster.png
- Manifiesto de la demo: `demo/manifest.json` y `demo/README.md` dentro del repositorio
- Resultados de la prueba de humo: `smoke_result.json` y `tt_kernel_manifest.json` dentro del repositorio
