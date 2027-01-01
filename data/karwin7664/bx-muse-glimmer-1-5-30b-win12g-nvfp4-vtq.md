# karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ es un paquete de cuantizaciones GGUF del modelo denso Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario karwin7664 en Hugging Face. Su objetivo es permitir la ejecucion de un modelo denso de aproximadamente 27.850 millones de parametros dentro de una GPU de consumo NVIDIA Blackwell de 12 GB (RTX 5070 12GB) bajo Windows WDDM, donde el espacio de VRAM realmente utilizable ronda los 10,5-10,8 GiB.

El paquete incluye tres ficheros: dos variantes de 12 GB (`win12g` en modo auto-regresivo puro y `win12g_dflash` pensada para decodificacion especulativa) y un drafter DFlash-2 comprimido de 5 capas. La cuantizacion combina NVFP4 para los embeddings con esquemas VTQ (T2P5/T3/T3P5) propios de la herramienta VTQ, logrando entre 2,94 y 3,22 bits efectivos por peso. El modelo resultante esta pensado para ejecutarse con los motores CUDAXceed y BlackwellXceed-Dense, un ecosistema de inferencia tambien del mismo autor.

La relevancia actual radica en que demuestra que un modelo dense de ~28B puede caber en VRAM de 12 GB con esquemas de cuantizacion agresivos y decodificacion especulativa, aunque a costa de depender de un stack de inferencia muy especifico (Blackwell `sm_120a`) y poco extendido fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso presumiblemente de 52 capas (modelo base Muse-Glimmer-1.5-30B-NVFP4); arquitectura exacta no disponible en detalle |
| Parametros totales | 27.854.794.241 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (embeddings), VTQ_T3, VTQ_T3P5, VTQ_T2P5 (VTQ 1.0 GGUF v3, calibracion gratuita) |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (bundle de 3 ficheros) |
| Tamano del repositorio | 22,8 GB totales; ficheros individuales de 10,44 GiB, 9,54 GiB y 1,24 GiB |
| Bits efectivos por peso | 3,22 bpw (variante `win12g`), 2,94 bpw (variante `win12g_dflash`) |
| SQNR reportado | 16,18 dB (`win12g`), 15,24 dB (`win12g_dflash`) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo denso de aproximadamente 27,85B de parametros segun los metadatos del Hub. La model card de esta derivada indica que la variante `win12g` comprime a VTQ_T3 las 52 capas de atencion y FFN, cuantiza la Head a VTQ_T3P5 y mantiene los embeddings en NVFP4. La variante `win12g_dflash` baja las capas FFN "locales" a VTQ_T2P5 para dejar margen al drafter de decodificacion especulativa, que es un modelo auxiliar comprimido de 5 capas (`dflash2_vtq_t3`, `B=16`).

No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, composicion, ni si hubo etapas de RLHF/DPO. Tampoco se detalla la arquitectura del modelo base mas alla de las referencias a "52L Attn & FFN" que indica el autor en la receta de cuantizacion.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue (idiomas declarados en la model card).
- Razonamiento y conversacion multi-turno (capacidad generica de un LLM denso de ~28B; no se documentan benchmarks).
- Decodificacion especulativa compatible con el drafter DFlash-2 incluido, orientada a acelerar la generacion auto-regresiva.
- Inferencia 100% en VRAM en GPUs Blackwell consumer de 12 GB bajo Windows WDDM, sin spill a CPU/PCIe segun el autor.
- Ejecucion bajo los motores CUDAXceed y sus forks (BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed, AdaXceed, HopperXceed).
- Soporte de tool calling, function calling, agentes y thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 5070 12GB bajo Windows: gracias a los 9,73 GiB de VRAM de la variante `win12g`, el modelo cabe integro en la GPU con 0% de spill a CPU, permitiendo desplegar un modelo de ~28B en un equipo de escritorio sin servidor dedicado.
- Generacion de texto acelerada con decodificacion especulativa: usando `win12g_dflash` + `dflash2_vtq_t3` (10,53 GiB totales), el autor reporta hasta 295,9 tok/s sin perdida de calidad en un presupuesto de 12 GB, utiles para aplicaciones interactivas de chat o autocompletado donde la latencia importa.
- Prototipado de pipelines multilingues ingles-coreano: el modelo declara soporte para ambos idiomas, siendo util para evaluar aplicaciones bilingues antes de invertir en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion extrema (VTQ + NVFP4): investigadores interesados en compresion de modelos de 30B a 2,94-3,22 bpw con metricas SQNR reportadas para comparar tecnicas.
- Despliegue experimental con CUDAXceed en GPUs Blackwell: desarrolladores que ya usan los motores del autor pueden integrar este bundle como modelo dense de referencia.
- Estudios de inferencia en VRAM ajustada: el bundle sirve como caso de estudio sobre los limites practicos de un modelo 30B en 12 GB y las compensaciones (bpw vs calidad) reflejadas en los SQNR de 16,18 dB frente a 15,24 dB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion y una cifra de rendimiento de inferencia:

| Metrica | Variante | Valor |
|---|---|---|
| Bits efectivos por peso | `win12g` | 3,22 bpw |
| SQNR | `win12g` | 16,18 dB |
| Bits efectivos por peso | `win12g_dflash` | 2,94 bpw |
| SQNR | `win12g_dflash` | 15,24 dB |
| VRAM target | `win12g` | 9,73 GiB |
| VRAM target | `win12g_dflash` + drafter | 10,53 GiB |
| Throughput maximo | `win12g_dflash` (con DFlash-2) | Hasta 295,9 tok/s (autor) |

## Requisitos de hardware

- VRAM estimada:
  - Variante `win12g`: 9,73 GiB de VRAM (fichero de 10,44 GiB).
  - Variante `win12g_dflash` + drafter: 10,53 GiB totales (8,82 GiB target + ~1,15 GiB drafter).
- GPU objetivo principal: NVIDIA RTX 5070 12GB (Blackwell, `sm_120a`) bajo Windows WDDM.
- GPUs compatibles segun la model card: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada con puente `NVFP4 -> FP8` QMMA), Hopper (H100, H200, GH200).
- Cabe en GPU de consumo de 12 GB: si, es el proposito explicitamente documentado.
- Opciones de despliegue: motores CUDAXceed y forks (BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y sus equivalentes MoE). No se menciona compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia/throughput: hasta 295,9 tok/s reportado por el autor con `win12g_dflash` + drafter DFlash-2.
- Existe una variante hermanada `BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ` para GPUs de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ | ~27,85B densos | No disponible | GGUF VTQ/NVFP4 (2,94-3,22 bpw) | Apache-2.0 | Hugging Face |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | ~27,85B densos | No disponible | GGUF NVFP4/VTQ para 16 GB | Apache-2.0 (presumible) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | ~27,85B densos | No disponible | NVFP4 puro (~14,61 GiB) | No disponible | Hugging Face |
| Alternativas open-source de ~30B densos | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de informacion suficiente para comparar el rendimiento con otros modelos de tamano o tarea similares, mas alla de las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- El bundle depende de motores muy especificos del autor (CUDAXceed, BlackwellXceed-Dense y forks); no se documenta compatibilidad con runtimes mainstream (llama.cpp, Ollama, vLLM, TGI), lo que reduce la portabilidad.
- La cuantizacion es muy agresiva (2,94-3,22 bpw), con SQNR de 15-16 dB; es esperable una degradacion apreciable de calidad frente al modelo original NVFP4 (14,61 GiB), aunque no se cuantifica en benchmarks de capacidades.
- El rendimiento de 295,9 tok/s se reporta en condiciones especificas de la RTX 5070 12GB y Windows WDDM; no debe generalizarse a otras configuraciones.
- El autor es un usuario individual; se desconoce si el proceso de cuantizacion ha sido auditado.
- El modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, del que no se dispone informacion detallada de entrenamiento, sesgos o riesgos de alucinacion; los hereda sin evaluar.
- Soporte idiomatico limitado (ingles y coreano); no se documenta un rendimiento fiable en castellano u otros idiomas.
- No hay informacion sobre restricciones de licencia especificas del modelo base mas alla de la licencia Apache-2.0 declarada en el bundle; conviene verificar compatibilidad antes de uso comercial.
- El repositorio tiene muy poca validacion comunitaria (1 like, ~3.900 descargas); requiere escepticismo ante las metricas publicadas por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ
- Variante para 16 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ
- Repositorio cloud RunPod: https://github.com/wjsghk7664/cudaxceed-cloud
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ/README.ko.md
- Perfil X del autor: https://x.com/CudaXceed
