# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una distribución en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35B de parámetros totales y 3B activos, publicada por el usuario CreeJee. El paquete combina el modelo base `ukisai/Swift-Qwen4-35B-A3B` con las cuantizaciones calibradas GSQ-RCO de `ISTA-DASLab` y dos LoRA de corrección fusionadas: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (corrección de fugas entre idiomas) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (mejora multilingüe).

La relevancia de esta ficha radica en que ofrece una matriz completa de cuantizaciones de 2 a 3,5 bits por peso (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) que permiten ejecutar un modelo de 35B en GPUs de consumo, algo imposible con el modelo en BF16. La fusión de los LoRA se realizó en una sola pasada en FP32 desde tensores BF16 puros y se almacenó uniformemente en Q8_0, lo que evita la doble cuantización y preserva la fidelidad de los pesos (coseno medio de 0,999977 en los 130 tensores del tronco). El modelo soporta entrada de imagen y texto (pipeline `image-text-to-text`) e incluye bloques de decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención/GDN híbrida (formato `qwen4exp`), bloques MTP de decodificación especulativa |
| Parametros totales | 35B (56.376.690.560 pesos según metadatos del Hub) |
| Parametros activos | 3B (según el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (tronco); IQ4_NL y Q8_0 (PLE); BF16 (mmproj de visión); Q8_0 y Q4_K_M (drafters DFlash) |
| Idiomas soportados | no disponible (incluye correcciones multilingües y etiqueta `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharding en 2 archivos por variante) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 35B de parámetros totales con 3B activos por token, construida sobre la arquitectura `qwen4exp` con proyecciones de atención y GDN (gated delta network) híbridas, además de un bloque MTP (`blk.40`) para decodificación especulativa. Incluye un módulo de visión separado (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,84 GiB) que habilita la entrada de imágenes.

Esta distribución concreta no es un entrenamiento nuevo, sino una fusión y cuantización: parte de `ukisai/Swift-Qwen4-35B-A3B` en BF16, aplica las deltas de los LoRA `Baguvics langleak-fix` (escala 1,0, 190 módulos del tronco) y `LPFchan Multilingual-Fix v3.2` (rango 37, escala 0,80, sobre `lm_head`) en FP32, y cuantiza una sola vez a Q8_0. La cuantización de expertos GSQ-RCO se tomó de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, con asignación por niveles de precisión para expertos críticos. Los detalles de entrenamiento original del modelo base (tokens, dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Entrada multimodal imagen-texto: el archivo `mmproj` en BF16 permite procesar imágenes junto con texto.
- Razonamiento multi-paso y soporte de agentes, con bloques MTP para decodificación especulativa.
- Decodificación especulativa mediante drafters DFlash2 incluidos (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `Q4_K_M` de 240 MB).
- Capacidades multilingües mejoradas mediante los LoRA de corrección de fugas entre idiomas y multilingüe.
- Compatibilidad con tool calling y function calling: no disponible explícitamente en la información, aunque el pipeline y los tags de agentes son compatibles con el ecosistema llama.cpp.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en GPU de consumo: con las variantes IQ2_S (23,91 GiB totales) o Q2_K_XL (24,85 GiB), el modelo cabe en hosts con 8-12 GB de VRAM y 32 GB de RAM manteniendo el PLE en RAM del sistema, permitiendo inferencia de un MoE de 35B en equipos domésticos.
- Asistente multimodal de escritorio: el `mmproj` BF16 permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas dentro de aplicaciones tipo LM Studio u Ollama.
- Atención al cliente multilingüe: los LoRA de corrección multilingüe y de fugas entre idiomas reducen la mezcla de idiomas en conversaciones multi-turno, útil para soporte en varios idiomas con un solo modelo.
- Generación de código asistida en local: el formato GGUF es compatible con llama.cpp, LM Studio, Ollama y Strata, lo que permite integrarlo en flujos de autocompletado o revisión de código sin depender de la nube.
- Despliegue en servidores con 64 GB+ de RAM: la actualización opcional del PLE a Q8_0 (20,27 GiB) mejora la fidelidad de las representaciones por capa en hosts con memoria abundante, adecuada para investigación de calidad de cuantización.
- Evaluación de técnicas de cuantización: la matriz de cuatro niveles GSQ-RCO con informes de fidelidad (`verification/fidelity_report.json`) sirve para estudiar el compromiso entre tamaño y precisión en modelos MoE.
- Aceleración de inferencia con decodificación especulativa: los drafters DFlash2 incluidos permiten reducir la latencia en despliegues con llama.cpp o Strata.

## Benchmarks y rendimiento

La model card incluye una gráfica de benchmarks upstream (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) procedente de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, pero no se proporcionan valores numéricos en la información disponible. Los únicos datos cuantitativos son de fidelidad de la fusión:

| Ámbito | Métrica | Valor |
|---|---|---|
| 130 tensores GGUF del tronco | Coseno de pesos (vs objetivo FP32) | media 0,999977 / mínimo 0,999943 |
| 130 tensores GGUF del tronco | Ratio de proyección direccional | media 1,000207 / mínimo 0,985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno del subespacio de entrada LoRA | mínimo 0,970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / ratio de proyección | 0,999984 / 0,999999 |
| Filas activas de `output.weight` (223.789) | Coseno de delta por fila | media 0,999490 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 13,2 y 16,0 GiB para el shard 1 según variante (IQ2_S a IQ3_S), más 10,7 GiB del PLE IQ4_NL (o 20,27 GiB si se usa el PLE Q8_0 opcional), más 0,84 GiB del `mmproj` de visión.
- GPU recomendadas: no disponible explícitamente; la guía de la model card apunta a escenarios de 8-12 GB de VRAM con 32 GB de RAM del sistema para las variantes de 2 bits, y a hosts de 64 GB+ de RAM para el PLE Q8_0.
- Cabe en GPU de consumo: sí, con las variantes IQ2_S y Q2_K_XL en GPUs de 8-12 GB manteniendo el PLE en RAM del host.
- Opciones de despliegue: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- Latencia y throughput: no disponible; se incluyen drafters DFlash2 para decodificación especulativa que deberían reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (2 shards) | LoRA de corrección multilingüe y langleak fusionados; matriz de 2 a 3,5 bpw |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | BF16 (base) | Modelo base sin las correcciones LoRA |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | GGUF | Cuantizaciones GSQ-RCO sin fusiones multilingües |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA | no disponible | no disponible | LoRA | Corrección de fugas entre idiomas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, pero no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; la etiqueta `korean` sugiere que la corrección multilingüe se centra en coreano, sin garantías para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los componentes fusionados (LoRA de Baguvics y LPFchan, drafters DFlash con sus propios `DFLASH_LICENSE` y `DFLASH_NOTICE`) pueden tener condiciones adicionales que conviene revisar.
- Caveats de producción: las variantes de 2 bits (IQ2_S, Q2_K_XL) sacrifican precisión; la model card recomienda IQ3_S como la de mayor precisión GSQ. El PLE se almacena aparte y debe emparejarse correctamente con el shard 1 (renombrando el archivo si se usa el PLE Q8_0 opcional). El modelo requiere un `mmproj` separado para visión y los drafters DFlash para decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
