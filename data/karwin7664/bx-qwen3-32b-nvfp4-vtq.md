# karwin7664/BX-Qwen3-32B-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-NVFP4-VTQ es una cuantización nativa en formato GGUF del modelo denso Qwen/Qwen3-32B, publicada por el usuario karwin7664 dentro del ecosistema de motores de inferencia BlackwellXceed/CUDAXceed. El paquete incluye los pesos del modelo principal en precisión NVFP4 (FP4 E2M1) y una variante híbrida "Win16G" que combina atención y cabeza en NVFP4 con el bloque FFN cuantizado mediante VTQ_T3, además de dos modelos borrador (drafter) para decodificación especulativa: un DFlash NVFP4 de 5 capas y un Qwen3-0.6B de acompañamiento.

El problema que resuelve es ejecutar un modelo de 32.000 millones de parámetros completamente en VRAM en GPUs consumer Blackwell (RTX 50, RTX PRO 6000, B200/B300, DGX Spark), algo inviable con pesos en BF16 (unos 64 GB). Gracias a la cuantización NVFP4 el peso principal baja a 17,17 GiB, y la variante Win16G a 13,14 GiB, lo que permite cargarlo íntegro en tarjetas de 16 GB como la RTX 5070 Ti o la RTX 5080.

Su relevancia radica en que combina tres técnicas poco habituales en cuantizaciones GGUF públicas: empaquetado nativo FP4 para Tensor Cores Blackwell, cuantización vectorial VTQ sin calibración y decodificación especulativa con un drafter DFlash incluido en el propio repositorio. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B Dense), pesos en GGUF cuantizado NVFP4 |
| Parametros totales | 32B (modelo base Qwen3-32B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1) y NVFP4-VTQ híbrido (atención/cabeza NVFP4 + FFN VTQ_T3); borradores en NVFP4 y companion Qwen3-0.6B en NVFP4 |
| Idiomas soportados | No disponibles (la model card menciona generación coherente en inglés y coreano en las pruebas de integridad) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, con cuantización vectorial/lattice VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B en configuración densa (no MoE), desarrollado por Qwen. Sobre él, el autor aplica una conversión directa a GGUF mediante el cuantizador VTQ 1.0, descrito como "calibration-free" (sin fase de calibración). El artefacto principal `qwen3_32b_nvfp4.gguf` emplea NVFP4 nativo (FP4 E2M1, 17,17 GiB); la variante `qwen3_32b_win16g_nvfp4_vtq.gguf` (13,14 GiB) mantiene atención y cabeza en NVFP4 pero cuantiza el bloque FFN con VTQ_T3, reduciendo el tamaño lo suficiente para caber en GPUs de 16 GB.

El paquete incorpora además dos borradores para decodificación especulativa: un DFlash NVFP4 de 5 capas con B=16 (`qwen3_32b_dflash_nvfp4.gguf`, 1,35 GiB, procedente de AICP-Labs/qwen3-32b-dflash-en-zh) y un companion autorregresivo Qwen3-0.6B en NVFP4 (326 MiB). No se detallan en la información proporcionada los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), ni detalles adicionales del pipeline de conversión más allá de la verificación de integridad end-to-end con checksums SHA-256 sobre hardware físico.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, según las pruebas de integridad publicadas por el autor.
- Decodificación especulativa nativa mediante los borradores DFlash NVFP4 y Qwen3-0.6B incluidos en el repositorio.
- Ejecución compatible con múltiples motores de la familia Xceed: CUDAXceed (hub unificado, sm_61..sm_121a), BlackwellXceed-Dense (Blackwell nativo), AdaXceed-Dense (Ada Lovelace con puente NVFP4→FP8 QMMA), HopperXceed-Dense (Hopper con W4A8-FP8 WGMMA).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de vision, audio, tool calling, agentes o modo de razonamiento; deben considerarse no verificadas en este artefacto concreto.

## Casos de uso

- Inferencia local de 32B en GPU consumer de 16 GB: la variante Win16G (13,14 GiB) permite cargar el modelo completo en VRAM en una RTX 5070 Ti o RTX 5080, evitando el offloading a RAM y manteniendo el modelo en el dispositivo.
- Servicio de generación de texto en RTX 5090 de 32 GB: el artefacto NVFP4 principal (17,17 GiB) deja margen suficiente para el drafter DFlash y la caché KV, habilitando decodificación especulativa a plena velocidad de Tensor Core.
- Despliegue en Blackwell de datacenter (B200, B300 Ultra, RTX PRO 6000, DGX Spark): el repositorio BlackwellXceed-Dense está diseñado para sm_100a/103a/120a/121a, por lo que este artefacto es el objetivo nativo para esas arquitecturas.
- Evaluación de técnicas de cuantización FP4: el paquete permite comparar directamente NVFP4 puro frente a NVFP4-VTQ híbrido en el mismo modelo base y con los mismos borradores, útil para investigar el impacto de cuantizar el FFN en VTQ_T3.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica que el modelo puede servirse a través de infraestructura estándar de inferencia gestionada.
- Pruebas de decodificación especulativa con borradores ligeros: el DFlash de 5 capas (1,35 GiB) y el companion Qwen3-0.6B (326 MiB) permiten estudiar la relación entre tamaño del drafter, tasa de aceptación y throughput.
- Portabilidad entre familias de GPU: gracias a los forks AdaXceed y HopperXceed (puentes NVFP4→FP8), el mismo artefacto puede ejecutarse en RTX 40, L40S, H100 y H200, facilitando entornos heterogéneos.

## Benchmarks y rendimiento

La model card publica una tabla de benchmarks "real-silicon" con la suite `sparkDash` (inglés) y `sparkDash-KO` (coreano), best-of-3, a temperaturas 0,0 y 0,7. Sin embargo, los valores numéricos de throughput no aparecen en la información proporcionada (la celda muestra la etiqueta "Full-VRAM Native FP4 + VTQ" en lugar de una cifra) y el único dato de aceptación es el objetivo E[τ]=7 del drafter.

No se han publicado resultados de benchmarks en la informacion disponible para métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para el modelo principal: 17,17 GiB en NVFP4 puro; 13,14 GiB en la variante Win16G NVFP4-VTQ. A ello hay que sumar el drafter elegido (1,35 GiB para DFlash o 326 MiB para Qwen3-0.6B) y la caché KV.
- GPUs objetivo nativas: Blackwell consumer y profesional (RTX 5090 32 GB con DFlash; RTX 5070 Ti y RTX 5080 de 16 GB con la variante Win16G), RTX PRO 6000, B200, B300 Ultra y DGX Spark.
- GPUs compatibles mediante puentes: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Hopper (H100 SXM5/PCIe/NVL, H200, GH200) a través de los forks AdaXceed y HopperXceed.
- Cabe en GPU consumer: sí, en RTX 5090 (variante principal) y en RTX 5070 Ti / RTX 5080 de 16 GB (variante Win16G).
- Opciones de despliegue: CUDAXceed (hub unificado) y los forks de arquitectura BlackwellXceed-Dense, AdaXceed-Dense y HopperXceed-Dense. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible; la librería declarada es `blackwellxceed-dense`.
- Latencia y throughput: no disponibles (la model card solo publica el objetivo E[τ]=7 del drafter); el autor menciona despliegue en 1 clic en Vast.ai y RunPod con una "5-Sec GPU Gate" de verificación de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Qwen3-32B-NVFP4-VTQ | 32B denso | No disponible | NVFP4 y NVFP4-VTQ híbrido, GGUF | Apache 2.0 | Hugging Face, 3616 descargas |
| Qwen/Qwen3-32B (base oficial) | 32B denso | No disponible | BF16 original | Apache 2.0 | Hugging Face (oficial) |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter DFlash de 5 capas | No disponible | NVFP4 | No disponible | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B denso | No disponible | BF16 original | Apache 2.0 | Hugging Face (oficial) |

No se han proporcionado datos de otros modelos comparables de terceros (por ejemplo, cuantizaciones GGUF mainstream del mismo Qwen3-32B) en la información disponible.

## Limitaciones y advertencias

- La cuantización a NVFP4 (4 bits) implica pérdida de precisión frente al modelo base en BF16; la variante Win16G cuantiza además el FFN con VTQ_T3, por lo que la degradación es presumiblemente mayor. No se publican métricas de calidad que cuantifiquen esta pérdida.
- Los requisitos de hardware están fuertemente ligados al ecosistema Xceed: el artefacto declara la librería `blackwellxceed-dense` y no se documenta compatibilidad con vLLM, llama.cpp u Ollama, lo que reduce su portabilidad fuera de esos motores.
- La model card incluye enlaces promocionales a servicios de cloud GPU con `ref_id`, que no forman parte del modelo ni de su licencia.
- Es un repositorio de terceros (karwin7664), no oficial de Qwen; el recuento de parámetros figura como "sin verificar".
- Idiomas: la información disponible solo acredita inglés y coreano en las pruebas de integridad; el soporte multilingüe completo del modelo base no está verificado para este artefacto.
- Riesgo de alucinación: no se han publicado evaluaciones de seguridad, factualidad o toxicidad para esta cuantización; rigen los riesgos generales del modelo base Qwen3-32B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y la licencia de los artefactos de terceros incluidos (drafter DFlash de AICP-Labs, cuya licencia no se indica).
- No se especifica la longitud de contexto soportada por los pesos cuantizados; no deben asumirse las cotas del modelo base sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-NVFP4-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Plantilla cloud RunPod: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (template con referral): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Qwen3-32B-NVFP4-VTQ
- RunPod (referral): https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
