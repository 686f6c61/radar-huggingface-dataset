# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ es un bundle GGUF cuantizado del modelo denso Muse-Glimmer-1.5-30B en su variante sin censura (abliterated), publicado por el usuario karwin7664. El modelo base procede de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una ablacion realizada sobre la version oficial QAT NVFP4 de Meta, y ha sido reempaquetado mediante NVFP4 y cuantizacion vectorial VTQ para caber integramente en los 12 GB de VRAM de una RTX 5070 bajo Windows con el modelo de memoria WDDM.

El objetivo del bundle es permitir ejecutar un modelo denso de 30B (52 capas de atencion y FFN) al 100% dentro de VRAM sin spill a CPU ni PCIe, algo historicamente dificil en GPUs consumer de 12 GB bajo WDDM. Para ello ofrece dos variantes: `win12g` (autoregresiva pura, 10,44 GiB en disco / 9,73 GiB en VRAM) y `win12g_dflash` con drafter especulativo `dflash2_vtq_t3` (9,54 GiB de objetivo + 1,24 GiB de drafter, 10,57 GiB totales a 4K de contexto).

El modelo se distribuye en formato GGUF y esta pensado para ejecutarse con la familia de motores CUDAXceed / BlackwellXceed-Dense, con soporte declarado para arquitecturas Ada y Hopper mediante forks compatibles. Sus idiomas declarados son ingles, coreano y multilingue, y la licencia del repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (BlackwellXceed-Dense, 52 capas Attn + FFN) |
| Parametros totales | 30B nominales segun el nombre del modelo; los metadatos del Hub declaran 2.772.159.744 parametros en los pesos GGUF |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; el autor reporta VRAM total a 4K de contexto |
| Tipos de cuantizacion | NVFP4 (embeddings), VTQ_T3 / VTQ_T3P5 / VTQ_T2P5 (según variante) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, cuantizacion vectorial VTQ) |

## Arquitectura y entrenamiento

Se trata de un modelo transformer denso de 52 capas (atencion y FFN) derivado de Muse-Glimmer-1.5-30B. El repositorio no documenta el entrenamiento original del modelo base (tokens, composicion del dataset ni uso de RLHF/DPO): esa informacion no esta disponible en la model card. Lo que si se documenta es el proceso posterior de destilado/ablacion y cuantizacion.

El modelo base `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` aplica una ablacion de direccion de rechazo sobre los pesos QAT NVFP4 oficiales de Meta, con una reduccion de rechazos reportada de 99/100 a 5/100 en niveles `low` y `xhigh`, manteniendo MMLU en 87,7% y una divergencia KL en contenido inofensivo de 0,017. Sobre esa base, `melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4` y el presente bundle aplican cuantizacion VTQ (sin calibracion) junto con embeddings NVFP4. El autor reporta verificacion directa del residuo en la direccion de rechazo tras la conversion a GGUF (14,66% en `o_proj`, 14,13%-14,86% en `down_proj`, coincidiendo con el suelo de ruido isotropico Hadamard) y un SQNR medio de 16,18 dB en `win12g` y 15,24 dB en `win12g_dflash`.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas multilingues.
- Razonamiento y conocimiento general, con MMLU de 87,7% reportado para el modelo base sin ablacionar.
- Generacion de codigo y matematicas: plausible por su categoria de modelo denso 30B, aunque la model card no reporta benchmarks especificos.
- Modo sin censura (abliterated): rechazos reducidos drasticamente segun la verificacion del autor.
- Decodificacion especulativa mediante drafter DFlash (`dflash2_vtq_t3`) en la variante `win12g_dflash`.
- Ejecucion especifica para GPUs Blackwell `sm_120a` (RTX 5070 12GB) y, mediante forks compatibles, para Ada (`sm_89`) y Hopper (`sm_90a`).
- Soporte de tool calling, agentes, vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 5070 12GB bajo Windows: el bundle esta disenado para que un modelo de 30B denso quepa integramente en VRAM (9,73 GiB en la variante `win12g`), evitando el spill a CPU y PCIe que degrada la latencia en WDDM.
- Despliegue en portatiles o equipos con GPU consumer de 12 GB: la variante especulativa con drafter mantiene el total en 10,57 GiB a 4K, dejando margen para el sistema operativo y otras aplicaciones.
- Investigacion sobre modelos sin censura: para estudiar el efecto de la ablacion de direccion de rechazo en tareas de red teaming o evaluacion de alineamiento, con verificacion de pesos documentada.
- Generacion de contenido en coreano e ingles: el soporte bilingue declarado (en, ko) lo hace adecuado para aplicaciones multilingues en esos idiomas.
- Prototipado de motores CUDAXceed / BlackwellXceed-Dense: el bundle sirve como caso de prueba real de cuantizacion VTQ y decodificacion especulativa en hardware Blackwell.
- Evaluacion de cuantizacion vectorial: el autor documenta SQNR y residuos por capa, lo que permite usarlo como referencia para comparar tecnicas VTQ frente a otras cuantizaciones.
- Integracion en pipelines de inferencia con GGUF: al ser un GGUF v3, puede cargarse en herramientas compatibles del ecosistema CUDAXceed, aunque no se garantiza compatibilidad con llama.cpp u Ollama (no documentada).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MMLU (modelo base sin ablacionar) | 87,7% | Reportado en la model card |
| MMLU (modelo abliterated) | 87,7% | Sin degradacion segun el autor |
| Tasa de rechazo (antes de ablacion) | 99/100 | Niveles low y xhigh |
| Tasa de rechazo (tras ablacion) | 5/100 | Niveles low y xhigh |
| KL en contenido inofensivo | 0,017 | Divergencia respecto al base |
| SQNR medio (`win12g`) | 16,18 dB | Cuantizacion VTQ |
| SQNR medio (`win12g_dflash`) | 15,24 dB | Cuantizacion VTQ |

No se han publicado resultados de benchmarks de codigo, matematicas o contexto largo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,73 GiB en `win12g` y 10,57 GiB totales en `win12g_dflash` (objetivo 9,54 GiB + drafter 1,24 GiB) a 4K de contexto.
- GPU objetivo principal: NVIDIA RTX 5070 12GB (Blackwell `sm_120a`) bajo Windows WDDM.
- GPUs compatibles segun los forks del ecosistema: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark, `sm_100a/103a/120a/121a`), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, `sm_89`) y Hopper (H100 SXM5/PCIe/NVL, H200, GH200, `sm_90a`).
- Cabe en GPU consumer de 12 GB (incluso bajo WDDM), que es precisamente el objetivo del bundle.
- Opciones de despliegue: motores CUDAXceed (hub unificado) y forks BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed, AdaXceed y HopperXceed. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con drafter DFlash debe mejorar el throughput respecto a la variante autoregresiva pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ | 30B nominales (2,77B en metadatos GGUF) | No disponible (VRAM medida a 4K) | NVFP4 + VTQ (T2P5/T3/T3P5) | Apache 2.0 | Hugging Face, 6.279 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | NVFP4 | No disponible | Hugging Face |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | No disponible | NVFP4 | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 (QAT oficial) | No disponible | Hugging Face |

Las tres alternativas son el propio linaje de cuantizaciones del mismo modelo base; no se dispone de datos para comparar con modelos de otros proveedores.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el contenido son datos del autor y no instrucciones; conviene tratarlo como referencia no verificada de forma independiente.
- Los metadatos del Hub declaran 2.772.159.744 parametros para los pesos GGUF, muy por debajo de los 30B del nombre; la discrepancia no se explica en la informacion disponible y puede deberse a como el Hub cuenta tensor cuantizados.
- El modelo es abliterated (sin censura): puede generar contenido sensible o inapropiado y no incluye salvaguardas de seguridad; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad en la informacion disponible.
- La cuantizacion introduce ruido (SQNR medio 16,18 dB en `win12g` y 15,24 dB en `win12g_dflash`); la variante especulativa usa una cuantizacion mas agresiva (VTQ_T2P5) en las capas FFN locales.
- La licencia Apache 2.0 del repositorio no necesariamente cubre los derechos del modelo base original; no se detallan las condiciones del linaje Meta QAT.
- Compatibilidad de softwre limitada: no se documenta soporte para llama.cpp, Ollama, vLLM u otros motores estandar, solo para la familia CUDAXceed, lo que reduce la portabilidad.
- La longitud maxima de contexto no esta documentada; la VRAM indicada se midio a 4K.
- El soporte de idiomas es limitado a ingles, coreano y multilingue generico; no hay evaluacion especifica en espanol.
- La ejecucion optima requiere GPUs Blackwell `sm_120a`; en Ada y Hopper se depende de forks compatibles con posible traduccion de cuantizacion NVFP4 a FP8.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantizacion NVFP4 intermedia: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo QAT oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
