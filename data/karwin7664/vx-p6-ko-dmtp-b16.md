# karwin7664/vx-p6-ko-dmtp-b16

## Resumen

`vx-p6-ko-dmtp-b16` es un drafter (modelo borrador) de decodificación especulativa de 5 capas y 616 millones de parámetros, desarrollado por el usuario `karwin7664`, pensado para acelerar la inferencia de Qwen3.8-Flash-Next, un modelo base de tipo MoE de 125,7B parámetros. No es un modelo generativo completo: es un componente auxiliar que propone tokens en paralelo que después verifica el modelo grande, reduciendo el número de pasos de decodificación autoregresiva.

La innovación principal es su bloque de tamaño B=16 (18 predicciones en total por pasada: A, T1 y 14 máscaras) con condicionamiento en los estados ocultos T1 y `h_MTP` generados por el modelo base, lo que le permite proponer hasta 15 tokens de continuación en una sola pasada. Incluye vocabularios compactos en inglés y coreano (128K y 64K entradas) y viene empaquetado para el ecosistema de motores de inferencia Xceed (AmpereXceed, HopperXceed, BlackwellXceed y portes para Volta y Turing).

Su relevancia radica en que la decodificación especulativa es hoy la técnica más eficaz para reducir la latencia de modelos grandes en producción. Un drafter especializado que consume 1,23 GB en BF16 y que se acopla a un modelo MoE de 125B permite multiplicar el throughput sin cambiar el modelo verificador ni precisar una GPU adicional de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (DMTP, drafter de decodificacion especulativa); H=2560, intermediate=7680, 32 cabezas de atencion, 8 cabezas KV |
| Parametros totales | 616.177.920 |
| Parametros activos | No es MoE (el modelo verificador, Qwen3.8-Flash-Next, si es MoE de 125,7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (84 tensores); el modelo base objetivo se distribuye en FITQ entre 2,2 y 5,1 bpw |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors; los recursos auxiliares (vocabularios) en `.txt` |

Capas objetivo del modelo base: `target_layer_ids = [5, 15, 25, 35, 45]`. Prefijo de condicionamiento: `mtp_prefix_conditioner`. Tamano del repo: 1,2 GB.

## Arquitectura y entrenamiento

El drafter sigue un esquema DMTP (Diffusion-MTP) con `block_size = 16`. En cada paso, recibe el prefijo condicionante `mtp_prefix_conditioner` y fusiona las propuestas T1 generadas por el modulo `mtp.vxd` del modelo base junto con sus estados ocultos `h_MTP`. A partir de ahi, genera de forma paralela las posiciones T2 a T15 dentro del bloque de 16. La arquitectura interna es un transformer de 5 capas con dimension oculta 2560, capa intermedia 7680, 32 cabezas de atencion y 8 cabezas KV (ratio GQA de 4:1).

La destilacion procede de `Qwen/Qwen3.8-Flash-Next` y del iterado `karwin7664/vx-p6-ko-dmtp`, que operaba con `block_size = 8`. El autor describe el procedimiento como "custom-distilled", sin detallar el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion, y tampoco se aportan detalles sobre la funcion de perdida o el esquema de teacher-forcing empleado en la destilacion. Los vocabularios compactos (`qwen38fn_enko_vocab128k_ids.txt` y `vocab64k_ko_en.txt`) se distribuyen con el modelo para seleccion automatica del cabezal segun el modo de idioma configurado en AmpereXceed.

## Capacidades

- Generacion de tokens borrador en paralelo para decodificacion especulativa: hasta 15 tokens de continuacion por pasada (`A`, `T1` y `14 x MASK`).
- Condicionamiento explicito en `T1` y en `h_MTP` del modelo verificador, con seleccion de caracteristicas de las capas 5, 15, 25, 35 y 45.
- Soporte de dos modos de vocabulario compacto: 128K EN+KO y 64K KO+EN.
- Compatibilidad con configuraciones de despliegue Zero-Copy en la misma GPU, GPU auxiliar dedicada, tensor parallelism/experts parallelism sobre NVLink y Auto-TP sobre Pure-PCIe (AmpereXceed v0.3.0 o superior).
- Integracion con el ecosistema Xceed: CUDAXceed (hub unificado), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed, con soporte para `sm_61..sm_121a`.
- No es un modelo de proposito general: no ejecuta razonamiento, tool calling, generacion de codigo ni vision por si mismo. Sus capacidades se limitan a producir propuestas rapidas que el modelo verificador acepta o rechaza.

## Casos de uso

- Servicio de alto throughput sobre Qwen3.8-Flash-Next: cargando el drafter junto con el MoE de 125,7B mediante `--drafter ./models/flash-4.2bpw/mtp.vxd`, cada paso de verificacion cubre hasta 16 posiciones en vez de 1, reduciendo el coste por token generado.
- Despliegue en cluster con NVLink TP/EP: el drafter ocupa apenas 1,23 GB en BF16 y puede residir en una GPU dedicada o convivir con el modelo verificador en Zero-Copy, lo que permite planificar particiones segun el hardware disponible.
- Servicios en produccion con presupuesto de latencia estricto para coreano e ingles: el reparto de vocabularios 128K y 64K permite trabajar un modo bilingue sin penalizar el tamano del cabezal.
- Prototipado de pipelines de decodificacion especulativa: util para investigar aceptacion de bloques (acceptance rate) y ajustar el tamano de bloque B, ya que el mismo modelo permite comparar B=8 (version anterior `vx-p6-ko-dmtp`) y B=16.
- Integracion en motores de investigacion sobre arquitecturas CUDA antiguas: soporte explicito en sm_61 (Pascal), sm_70 (Volta) y sm_75 (Turing), poco frecuentes en drafter oficiales.
- Inferencia local en tarjetas de gama media con MoE cuantizado FITQ: combinando el modelo base en 4,2 bpw y el drafter en BF16, el conjunto cabe en GPUs consumer con 24 GB si el MoE se coloca con llama.cpp/AmpereXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor referencia "Discussions & Benchmarks" en el repositorio de CUDAXceed, pero no se aportan cifras de aceptacion, throughput ni comparativas en la ficha del modelo.

## Requisitos de hardware

- VRAM para el drafter: 1,23 GB en BF16 (84 tensores), independientemente del tamano del modelo verificador.
- VRAM total: la restriccion real la impone Qwen3.8-Flash-Next (125,7B MoE). Segun la compresion FITQ (2,2 a 5,1 bpw), el modelo base puede ocupar entre aproximadamente 35 y 80 GB, no disponible un dato oficial.
- GPU recomendadas para el drafter: practicamente cualquier NVIDIA compatible con el ecosistema Xceed (`sm_61..sm_121a`). Para el verificador se recomiendan A100 80 GB, H100/H200, B200, RTX PRO 6000 o configuraciones multi-GPU.
- Cabida en consumer GPU: el drafter cabe en cualquier GPU consumer desde Pascal; el verificador MoE solo cabe en consumer si se sirve en bpw muy bajos y con tamano de contexto reducido.
- Opciones de despliegue: AmpereXceed v0.3.0 o superior, con `vx pull` y `vx serve`; compatibles CUDAXceed, VoltaXceed, TuringXceed, AdaXceed, HopperXceed y BlackwellXceed.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vx-p6-ko-dmtp-b16` | Drafter DMTP B=16 para Qwen3.8-Flash-Next | 616M | no disponible | qwen-community-1.0 | Hugging Face, motores Xceed |
| `vx-p6-ko-dmtp` | Drafter DMTP B=8 (version anterior del mismo linaje) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Borradores MTP nativos en el ecosistema Qwen | Drafter MTP integrado | no disponible | no disponible | segun Qwen | modulos `mtp.vxd` / Qwen |
| Drafters tipo EAGLE o Medusa para Llama/Qwen | Drafter generico | del orden de cientos de millones | no disponible | segun autor | amplia comunidad |

No se dispone de cifras comparativas de aceptacion ni de throughput entre estos modelos en la informacion proporcionada. La diferencia principal frente a `vx-p6-ko-dmtp` es el tamano de bloque (16 frente a 8), que incrementa las posiciones propuestas por pasada. Frente a un MTP nativo de Qwen, este drafter aplica destilacion adicional y condicionamiento explicito en cinco capas concretas del verificador.

## Limitaciones y advertencias

- El modelo no genera texto autonomamente: si se usa sin el modelo verificador Qwen3.8-Flash-Next y el modulo `mtp.vxd`, no produce salidas utiles.
- La calidad dependera del ratio de aceptacion por bloque. Bloques mas grandes (B=16) suelen implicar tasas de aceptacion menores en los ultimos tokens, aunque el autor no publica datos al respecto.
- Solo cubre coreano e ingles; otros idiomas pueden obtener tasas de aceptacion reducidas.
- No se proporciona informacion sobre contexto maximo ni sobre el comportamiento en ventanas de contexto extremadamente largas.
- Licencia `qwen-community-1.0`: es una licencia comunitaria derivada de Qwen y puede contener restricciones de uso comercial. Hay que leer el archivo `LICENSE` antes de desplegar en produccion.
- El ecosistema Xceed y la ficha describen el modelo como orientado a inferencia rapida en Tensor Cores; no se detallan pruebas de estres, errores conocidos ni garantia de estabilidad en todas las arquitecturas listadas.
- No se describen sesgos, riesgos de alucinacion ni filtros de contenido en la model card; los riesgos subyacentes son los del modelo verificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp-b16
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinadores del autor: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo predecesor: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
