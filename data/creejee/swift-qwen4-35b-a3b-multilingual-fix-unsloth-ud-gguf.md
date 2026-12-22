# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix es una familia de cuantizaciones GGUF dinámicas (Unsloth Dynamic, UD) publicada por el usuario CreeJee sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo MoE de Qwen4 con 35B de parámetros totales y 3B activos. La build integra dos LoRA adicionales: Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA (corrección de fugas entre idiomas) y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 (corrección multilingüe, con foco en coreano), fusionadas en FP32 y cuantizadas una sola vez a Q8_0 sobre los tensores del tronco.

El objetivo es ofrecer variantes listas para llama.cpp, LM Studio y Ollama con distintos niveles de precisión (desde UD-IQ4_XS de ~30 GiB hasta UD-Q8_K_XL de ~57 GiB) manteniendo la fidelidad del merge, con informes de verificación publicados (coseno de pesos medio 0,999977 en los 130 tensores del tronco). Incluye también el proyector de visión mmproj-BF16 y borradores de decodificación especulativa MTP/DFlash2 empaquetados en el repositorio.

Es relevante porque cubre un hueco práctico: modelos MoE grandes con capacidad de visión y correcciones multilingües aplicadas, distribuidos en cuantizaciones calibradas para GPUs de consumo (16-32 GB) mediante la separación entre tronco y Per-Layer Embedding (PLE), que puede residir en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4exp, con atencion GDN; MTP blk.40) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0 segun variante; mmproj-BF16 |
| Idiomas soportados | no disponibles (incluye correcciones multilingues con foco en coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros y 3B activos por token, etiquetado internamente como qwen4exp. La model card menciona proyecciones de atencion y GDN en el tronco, expertos compartidos en BF16 en la variante de maxima precision, y un bloque MTP (blk.40, version 1207) para decodificacion especulativa. El pipeline declarado es image-text-to-text, con proyector de vision separado (mmproj-BF16.gguf, 0,84 GiB).

Sobre esa base, CreeJee aplica un merge de dos LoRA: langleak-fix (escala 1,0, 190 modulos del tronco) y Multilingual-Fix v3.2 (rank 37, escala 0,80, sobre lm_head). El proceso se hace en una sola pasada desde BF16 puro hacia Q8_0, con transformacion bit-exacta al layout qwen4exp (PERM32 / gdn_index) y verificacion publicada: coseno de pesos medio 0,999977 y minimo 0,999943 en los 130 tensores del tronco; coseno 0,999984 en output.weight. La model card no detalla el dataset de entrenamiento original ni si hubo RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional y razonamiento, con expertos MoE destilados orientados a eficiencia de tokens.
- Comprension de imagen y texto (pipeline image-text-to-text mediante el proyector mmproj-BF16).
- Capacidad multilingue reforzada por las LoRA de correccion de fuga entre idiomas y multilingue (con enfasis en coreano).
- Decodificacion especulativa mediante drafters DFlash2 empaquetados (dflash-Qwen4-35B-A3B-Q8_0.gguf de 431 MB y Q4_K_M de 240 MB) y bloque MTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card menciona capacidad de codigo y razonamiento en la guia de seleccion por hardware.
- Modo think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 16-24 GB: usar UD-IQ4_XS o UD-Q4_K_XL con el PLE en RAM del host permite ejecutar un MoE de 35B en una RTX 4090 o 3090 manteniendo calidad 4-bit.
- Asistente multilingue en produccion: las LoRA de langleak-fix y Multilingual-Fix reducen fugas de idioma, lo que lo hace adecuado para atencion al cliente o soporte en varios idiomas, incluido coreano.
- Analisis de imagenes y documentos: con mmproj-BF16 se puede usar para extraer informacion de capturas, formularios o diagramas en pipelines de image-text-to-text.
- Generacion de codigo asistida en local: la guia de hardware recomienda IQ3_S o UD-Q4_K_XL para maximizar codificacion y razonamiento bajo 16-24 GB de VRAM, integrable en editores o agentes locales via llama.cpp.
- Servidor de inferencia de alto rendimiento: con UD-Q6_K_XL o UD-Q8_K_XL en GPU de 48 GB+ (A6000, H100, EPYC con RAM unificada) se obtiene precision casi BF16; los drafters DFlash2 aceleran la generacion mediante decodificacion especulativa.
- Investigacion sobre fusion de LoRA y cuantizacion: el repositorio publica informes de fidelidad (verification/fidelity_report.json) y auditorias de tensores, util como referencia metodologica para merges reproducibles.
- Evaluacion comparativa de cuantizaciones: la matriz de 7 variantes con tamanos y SHA-256 permite medir el impacto de la precision en tareas concretas antes de fijar una version en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la guia del autor (tronco en GPU, PLE en RAM del host):
  - 8-12 GB GPU + 32 GB RAM: GSQ-RCO-IQ2_S o Q2_K_XL (~13,2-14,1 GiB + 10,7 GiB PLE).
  - 16 GB GPU (RTX 4060 Ti, 4080, 5070 Ti): GSQ-RCO-IQ3_XXS o IQ3_S (~15,1-16,0 GiB + 10,7 GiB PLE).
  - 20-24 GB GPU (RTX 3090, 4090, 5090 laptop): UD-IQ4_XS o UD-Q4_K_XL (~19,5-23,1 GiB + 10,7 GiB PLE).
  - 32 GB GPU (RTX 5090): UD-Q5_K_XL (~25,9 GiB + 14,3 GiB Q5_1 PLE) o UD-Q4_K_XL con PLE Q8_0 (~23,1 + 20,3 GiB).
  - 48 GB+ GPU o 64-128 GB+ RAM unificada / EPYC: UD-Q6_K_XL o UD-Q8_K_XL (~28,4-36,6 GiB + 20,3 GiB PLE Q8_0).
- Cabe en GPU de consumo: si, desde ~12 GB con cuantizaciones de 2-3 bits y PLE en RAM; optimo en 24-32 GB con 4-5 bits.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Unsloth (mencionados en la model card); vLLM y TGI no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles; la decodificacion especulativa con drafters DFlash2 y MTP puede reducir la latencia de generacion.
- Nota: el repositorio ocupa 244,5 GB en total; descargar solo la variante deseada (dos shards + mmproj).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix UD GGUF (este) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF (7 variantes) | Merge con 2 LoRA de correccion multilingue, vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | no disponible | GGUF | Modelo base sin las LoRA de correccion |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | LoRA (safetensors) | Solo correccion de fuga entre idiomas |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | LoRA (safetensors) | Correccion multilingue v3.2, foco coreano |

No hay datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Es una cuantizacion GGUF de terceros (CreeJee) sobre un modelo base tambien de terceros (ukisai); no procede de un lanzamiento oficial de Qwen, por lo que la calidad del merge depende de la verificacion publicada por el autor.
- La cuantizacion introduce perdida respecto a BF16; las variantes de 2-3 bits (IQ2_S, IQ3_XXS) son las mas degradadas y no se recomiendan para tareas sensibles.
- La fidelidad del merge se reporta como coseno de pesos (0,999977 medio), no como evaluacion de tareas; no hay benchmarks publicados que confirmen mejoras funcionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican los riesgos habituales de los modelos de lenguaje.
- Los datos de idiomas soportados no estan disponibles; aunque hay correcciones multilingues, no se documenta la cobertura completa.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base y las LoRA tienen licencias no disponibles en esta ficha; conviene verificar los terminos de cada componente antes de uso comercial.
- El PLE (Per-Layer Embedding) debe residir en RAM del host en configuraciones con poca VRAM; requiere al menos 32-64 GB de RAM segun la variante elegida.
- Los drafters DFlash2 incluidos tienen licencia propia (DFLASH_LICENSE, DFLASH_NOTICE) que debe revisarse por separado.
- El repositorio completo ocupa 244,5 GB; es necesario descargar selectivamente los shards de la variante elegida.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad del merge: verification/fidelity_report.json (dentro del repositorio)
