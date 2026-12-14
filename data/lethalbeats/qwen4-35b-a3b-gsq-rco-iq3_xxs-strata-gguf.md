# lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF de tipo mixto del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica su nomenclatura. La cuantización original (`GSQ-RCO`, IQ3_XXS) fue producida por ISTA-DASLab y este repositorio, publicado por el usuario lethalbeats, aplica un parche quirúrgico de 8 tensores para garantizar compatibilidad con el motor Strata, manteniendo compatibilidad total con llama.cpp y LM Studio.

El paquete se distribuye en dos shards (36,30 GiB en total) e incluye la tabla de engramas en Q8_0 (20,27 GiB, mapeada con `mmap` y sin consumo de VRAM) junto con herramientas auxiliares (`extract_mtp_rt.py`, `install_cvec.py`). Su relevancia radica en que permite ejecutar un MoE de 35B con calidad cercana a BF16 en GPUs de 12 GB de VRAM, gracias a la cuantización agresiva de los expertos y a la caché de expertos activos.

La licencia es Apache 2.0 y el pipeline es text-generation. No se especifican idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la denominación del modelo |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS mixto (GSQ-RCO) con 8 tensores promovidos a Q8_0; tabla de engramas en Q8_0 (opcionalmente BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, split.count = 2, 912 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) en las capas FFN, con 35B parámetros totales y 3B activos por token. La cuantización GSQ-RCO de ISTA-DASLab asigna tipos de cuantización mixtos por capa (IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, entre otros) para lograr un 100,2 % de recuperación de calidad medida con su tabla de engramas BF16. Incluye una capa MTP (`blk.40`) con pesos actualizados el 7 de diciembre de 2026 (30/30 tensores verificados).

El parche de este repositorio afecta únicamente a 8 tensores de expertos MoE cuyos tipos mixtos no tienen kernels CUDA en `strata-q4-lite` (IQ1_M en `gate`/`up`; IQ2_XXS, IQ2_XS, IQ2_S en `down`), que se promueven a Q8_0 con un error relativo RMSE de 0,0032 a 0,0054 frente a los pesos cuantizados originales. Los 903 tensores restantes del shard 1 se copian bit a bit. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento y matemáticas: capacidad esperable de un modelo Qwen4, aunque no se documenta explícitamente en la información disponible.
- Generación de código: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capa MTP (multi-token prediction) incluida en `blk.40`, utilizable para decodificación especulativa en Strata.
- Soporte de vectores de control mediante `install_cvec.py` (vector `qwen4-35b-a3b-cvec-nht.gguf` de alesha-pro).

## Casos de uso

- Inferencia local en GPU de 12 GB: el modelo cabe en GPUs consumer de gama media gracias a la cuantización IQ3_XXS de los expertos y a la tabla de engramas mapeada con `mmap` (0 VRAM), lo que permite ejecutar un MoE de 35B en equipos domésticos.
- Despliegue con llama.cpp o LM Studio: el paquete es compatible al 100 % con ambos motores, por lo que se puede usar como servidor local de generación de texto sin necesidad de Strata.
- Servidor con Strata: para usuarios de Strata 0.1.77+ (incluido DFlash2) o versiones anteriores a 0.1.74, el repositorio incluye configuración de ejemplo (`strata_example_config.json`) y las dos shards emparejadas automáticamente.
- Decodificación especulativa: la capa MTP `blk.40` puede extraerse con `extract_mtp_rt.py` al formato `mtp-rt` de Strata para acelerar la generación.
- Control de estilo o comportamiento: mediante `install_cvec.py` se puede instalar el vector de control de alesha-pro para modular la generación sin reentrenar.
- Evaluación de cuantizaciones: investigadores que comparen el impacto de la cuantización mixta GSQ-RCO frente a BF16 pueden sustituir el shard 2 por la tabla de engramas BF16 (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`, 40,96 GB) para obtener paridad exacta con el benchmark de ISTA-DASLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita un 100,2 % de recuperación de calidad en el benchmark de ISTA-DASLab usando su tabla de engramas BF16, pero no se detallan las tareas ni las métricas concretas.

## Requisitos de hardware

- VRAM estimada: el shard 1 ocupa 16,03 GiB y el shard 2 (tabla de engramas) 20,27 GiB mapeados con `mmap` (0 VRAM). Con caché de expertos activos, el modelo está diseñado para GPUs de 12 GB.
- GPU recomendadas: RTX 4090, A100, H100 para inferencia completa sin offload; GPUs de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) para inferencia con caché de expertos.
- Cabe en GPU consumer: sí, en GPUs de 12 GB o superiores según la model card.
- Opciones de despliegue: Strata (0.1.77+ con DFlash2, o <= 0.1.74 con el parche Q8_0), llama.cpp, LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF (2 shards) | Parche de 8 tensores para Strata |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Cuantización original GSQ-RCO |
| Qwen4-35B-A3B-ngram-BF16 (ISTA-DASLab) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Tabla de engramas BF16, 40,96 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ3_XXS introduce pérdida de calidad frente a BF16; la model card reporta un 100,2 % de recuperación solo con la tabla de engramas BF16, no con la Q8_0 incluida.
- El parche de 8 tensores a Q8_0 añade 1,56 GiB al shard 1 (+10,8 %) respecto a la cuantización original.
- Los kernels CUDA de `strata-q4-lite` v0.2.26 no aceptan IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS ni IQ2_S en ciertos tensores de expertos; fuera de Strata 0.1.77+ o llama.cpp/LM Studio puede haber incompatibilidades.
- Riesgo de alucinación: no documentado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles en los metadatos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La capa MTP `blk.40` requiere extracción manual con `extract_mtp_rt.py` para usarse en Strata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF
- Modelo base (cuantización original): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Release Strata v0.2.29: https://github.com/Niko1221/Strata/releases/tag/v0.2.29
