# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es una distribución de pesos GGUF cuantizados con el método Unsloth Dynamic (UD) sobre el modelo Swift-Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face y su interés radica en que fusiona, en una sola pasada en FP32 desde BF16 puro, dos LoRA correctivas: langleak-fix de Baguvics (escala 1.0, 190 módulos del tronco) y Multilingual-Fix v3.2 de LPFchan (rango 37, escala 0.80, sobre `lm_head`), y después cuantiza el resultado a Q8_0 antes de generar la matriz de cuantizaciones.

El paquete cubre seis niveles UD (IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_XL, Q5_K_M, Q6_K_XL y Q8_K_XL), con shards separados para el tronco y los expertos frente a los Per-Layer Embeddings (PLE), además de un proyector de visión `mmproj-BF16.gguf` y borradores de decodificación especulativa MTP/DFlash2 incluidos en la carpeta `MTP/`. El repositorio ocupa 244,5 GB y acumula 16.948 descargas, lo que indica un uso activo en el ecosistema llama.cpp, LM Studio y Ollama. Es relevante ahora porque permite ejecutar un MoE multimodal de 35B con contexto largo en GPUs de consumo de 16 a 32 GB mediante cuantización selectiva y descarga de los PLE a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, layout `qwen4exp` con `PERM32` / `gdn_index`), con proyector de visión y cabezales MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (según la nomenclatura A3B; no se detalla en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; proyector de visión en BF16; borradores MTP en Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible (incluye etiqueta `korean` y una corrección multilingüe específica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con expertos destilados de alta eficiencia de tokens (según la model card, "token-efficient distilled MoE experts") y un bloque MTP `blk.40` fechado el 7 de diciembre. El pipeline declarado es `image-text-to-text`, de modo que el modelo integra un proyector de visión (`mmproj-BF16.gguf`, 0,84 GiB) que permite entrada de imagen junto con texto. La arquitectura incluye Per-Layer Embeddings (PLE) separados del tronco, lo que explica que los shards se dividan en `00001-of-00002` (tronco, expertos y MTP) y `00002-of-00002` (PLE).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable de esta distribución es el proceso de fusión: los 190 módulos modificados del tronco (130 tensores GGUF) y `lm_head.weight` se obtuvieron en BF16 puro, las deltas LoRA se fusionaron en FP32 y se transformaron de forma bit-exacta al layout `qwen4exp` antes de cuantizar una sola vez a Q8_0. El informe de fidelidad publicado en `verification/fidelity_report.json` reporta un coseno de pesos medio de 0,999977 (mínimo 0,999943) en los 130 tensores del tronco, una ratio de proyección direccional media de 1,000207 y un coseno de pesos de 0,999984 en `output.weight`. Además, el repo incluye borradores de decodificación especulativa DFlash2 (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `Q4_K_M` de 240 MB) para acelerar la generación.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta `conversational` en el Hub.
- Razonamiento y código: la propia model card recomienda `IQ3_S` para "maximizar coding y reasoning" en 16 GB, lo que implica soporte de tareas de programación y razonamiento.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Decodificación especulativa con borradores MTP/DFlash2 integrados en la carpeta `MTP/`.
- Corrección multilingüe aplicada mediante LoRA (Multilingual-Fix v3.2 sobre `lm_head`) y corrección de fuga de idioma (langleak-fix).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con `UD-Q4_K_XL` (33,87 GiB totales, de los cuales 10,73 GiB de PLE pueden residir en RAM) cabe en una RTX 4090 o 3090 de 24 GB con 32 GB de RAM del sistema, gestionando diálogos multi-turno sin depender de la nube.
- Análisis de documentos e imágenes: el proyector de visión de 0,84 GiB permite pasar capturas, diagramas o páginas escaneadas junto a texto, útil para extracción de información en flujos internos.
- Generación de código asistida en estaciones de trabajo: la guía del autor sitúa `IQ3_S` como la opción que maximiza código y razonamiento por debajo de 16 GB, adecuada para autocompletado y refactorización en IDE con llama.cpp o LM Studio.
- Despliegue en servidores con RAM abundante y GPU modesta: la combinación de un shard 1 de 4 o 5 bits con el shard 2 `Q8_0` de PLE (20,27 GiB en RAM) permite aprovechar 64 GB o más de memoria del sistema para mantener precisión alta en los embeddings por capa.
- Traducción y atención multilingüe: las LoRA de corrección multilingüe y de fuga de idioma están pensadas para reducir mezclas de idioma en respuestas; el tag `korean` sugiere cobertura específica de coreano, aunque no se detallan los idiomas exactos.
- Aceleración de inferencia en producción con decodificación especulativa: los borradores DFlash2 incluidos permiten reducir la latencia por token en llama.cpp sin entrenar un draft model propio.
- Evaluación comparativa de cuantizaciones: el repo publica SHA-256 por nivel y un informe de fidelidad, lo que facilita auditar la pérdida de precisión entre `UD-IQ4_XS` y `UD-Q8_K_XL` antes de fijar un tier en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es el informe de fidelidad de la fusión:

| Ámbito | Métrica | Valor |
|---|---|---|
| 130 tensores del tronco | Coseno de pesos (vs objetivo FP32) | medio 0,999977 / mínimo 0,999943 |
| 130 tensores del tronco | Ratio de proyección direccional | medio 1,000207 / mínimo 0,985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno del subespacio de entrada LoRA (`delta @ A.T`) | mínimo 0,970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / ratio de proyección | 0,999984 / 0,999999 |
| `output.weight`, filas activas (223.789) | Coseno de delta por fila | medio 0,999490 |

## Requisitos de hardware

- VRAM estimada por tier (según la tabla del autor): `UD-IQ4_XS` 19,49 GiB de tronco + 10,73 GiB de PLE; `UD-Q4_K_M` 22,04 + 10,73 GiB; `UD-Q4_K_XL` 23,14 + 10,73 GiB; `UD-Q5_K_XL` 25,93 + 14,31 GiB; `UD-Q6_K_XL` 28,36 + 20,27 GiB; `UD-Q8_K_XL` 36,63 + 20,27 GiB. El proyector de visión añade 0,84 GiB.
- GPU recomendadas por escenario: 8-12 GB de VRAM con 32 GB de RAM para `GSQ-RCO-IQ2_S` o `Q2_K_XL` (13,2-14,1 GiB + 10,7 GiB de PLE en RAM); 16 GB (RTX 4060 Ti, 4080, 5070 Ti) para `GSQ-RCO-IQ3_XXS` o `IQ3_S` (15,1-16,0 GiB + 10,7 GiB); 20-24 GB (RTX 3090, 4090, 5090 laptop) para `UD-IQ4_XS` o `UD-Q4_K_XL`; 32 GB (RTX 5090) para `UD-Q5_K_XL` o `UD-Q4_K_XL` con PLE `Q8_0`; 48 GB o más, o 64-128 GB de memoria unificada o EPYC, para `UD-Q6_K_XL` y `UD-Q8_K_XL`.
- Cabe en GPU de consumo: sí, desde 8-12 GB con los tiers de 2-3 bits, y de forma cómoda en 16 GB con `IQ3_S` o en 24 GB con `UD-Q4_K_XL`.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Unsloth; los tags incluyen también `strata` y `endpoints_compatible`. Los borradores MTP/DFlash2 se cargan desde `MTP/` para decodificación especulativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF | 56,38B totales (metadatos), ~3B activos | No disponible | Sin benchmarks publicados; fidelidad de fusión documentada | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B-A3B | No disponible | No disponible | No disponible | Hugging Face (BF16 y GGUF) |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | ~35B-A3B | No disponible | No disponible | No disponible | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los repositorios de la cadena de fusión porque no se han proporcionado datos de modelos alternativos de la misma categoría. No se dispone de cifras de contexto ni de benchmarks para ninguno de ellos.

## Limitaciones y advertencias

- No hay benchmarks publicados (MMLU, HumanEval, GSM8K u otros), por lo que el rendimiento real frente al modelo base o a otras alternativas no está verificado.
- El tamaño del repositorio (244,5 GB) exige planificar el almacenamiento; conviene descargar solo el tier y el shard necesarios.
- Los PLE de los tiers `UD-Q6_K_XL` y `UD-Q8_K_XL` (20,27 GiB) están pensados para residir en RAM del sistema; con menos de 64 GB de RAM el emparejamiento con shards de 4-5 bits puede no ser viable.
- La fusión de LoRA y la cuantización introducen una pérdida medible: el coseno mínimo del subespacio de entrada LoRA en capas muestreadas baja a 0,970685 y la ratio de proyección direccional mínima a 0,985433.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas exactos soportados: no disponible; la corrección multilingüe indica que el modelo base presentaba problemas de mezcla de idiomas, por lo que conviene validar el comportamiento en el idioma objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los borradores DFlash2 tienen sus propios `DFLASH_LICENSE` y `DFLASH_NOTICE` en la carpeta `MTP/`, que deben revisarse por separado.
- La longitud de contexto no está documentada, lo que impide dimensionar despliegues con ventanas largas sin pruebas previas.
- El pipeline `image-text-to-text` requiere cargar el proyector `mmproj-BF16.gguf`; sin él, las capacidades de visión no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF/tree/main/verification
- Carpeta de borradores MTP: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF/tree/main/MTP
