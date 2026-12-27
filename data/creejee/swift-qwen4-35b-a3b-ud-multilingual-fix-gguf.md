# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es un repositorio de cuantizaciones GGUF dinámicas de Unsloth (Unsloth Dynamic, UD) construido por el usuario CreeJee a partir del modelo MoE ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). Sobre esa base se han fusionado dos LoRA correctivas: langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan, orientadas a mitigar problemas de fuga entre idiomas y de precisión multilingüe (con énfasis en coreano).

El resultado es una matriz de cuantizaciones de 4, 5, 6 y 8 bits (UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q5_K_M, UD-Q6_K_XL y UD-Q8_K_XL) pensada para inferencia local con llama.cpp, LM Studio y Ollama, además de un proyector de visión (mmproj-BF16.gguf) que habilita el pipeline image-text-to-text. La fusión se realizó en una sola pasada en FP32 desde pesos BF16 puros y se cuantizó directamente a Q8_0, con informes de fidelidad publicados en el repositorio.

Su relevancia actual reside en que ofrece un modelo MoE multimodal de 35B con ventana de contexto amplia (los tags mencionan MTP y decodificación especulativa con drafters DFlash2) ejecutable en GPUs de consumo de 16 a 32 GB mediante cuantización agresiva y descarga de las capas de embedding por capa (PLE) a RAM del sistema. La licencia Apache 2.0 y la disponibilidad de pesos GGUF listos para usar lo hacen atractivo para despliegues en producción sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y capas GDN (qwen4exp), más MTP en blk.40 y proyector de visión |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (según la denominación A3B del nombre; no se detalla en la información disponible) |
| Longitud de contexto | No disponible (los tags mencionan MTP y decodificación especulativa, sin cifra explícita) |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; mmproj en BF16 |
| Idiomas soportados | No disponibles en la model card; los tags indican corrección multilingüe con foco en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con proyecciones de atención y capas GDN (gated delta network) que el repositorio transforma al layout GGUF específico de qwen4exp mediante permutaciones PERM32 e índices gdn_index. El modelo incluye un módulo MTP (multi-token prediction) en blk.40 que permite decodificación especulativa, y el repositorio empaqueta además drafters DFlash2 en Q8_0 (431 MB) y Q4_K_M (240 MB) bajo la carpeta MTP/ para acelerar la generación.

El proceso de construcción parte de los pesos BF16 puros de ukisai/Swift-Qwen4-35B-A3B, sobre los que se aplican dos deltas LoRA: langleak-fix de Baguvics con escala 1.0 sobre 190 módulos del tronco, y Multilingual-Fix v3.2 de LPFchan con rango 37 y escala 0.80 sobre lm_head. La fusión se hace en una sola pasada en FP32 y se cuantiza inmediatamente a Q8_0, eliminando tensores BF16 en las capas de atención/GDN de blk.0 a blk.39 y en output.weight. El repositorio publica un informe de fidelidad con coseno de pesos medio de 0,999977 (mínimo 0,999943) sobre los 130 tensores del tronco y un coseno de proyección direccional medio de 1,000207. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas previas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con el formato de chat del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-BF16.gguf.
- Capacidades multilingües reforzadas por la fusión de la LoRA Multilingual-Fix v3.2, con corrección de fuga entre idiomas (langleak-fix) y énfasis declarado en coreano.
- Decodificación especulativa mediante los drafters DFlash2 incluidos en MTP/ y el módulo MTP de blk.40.
- Ejecución en llama.cpp, LM Studio, Ollama y Unsloth, con estructura de dos shards que separa tronco/expertos/PLE para permitir descarga parcial a RAM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking) y capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local multilingüe: el modelo puede mantener diálogos en varios idiomas con correcciones específicas de fuga entre lenguas, adecuado para usuarios que necesitan un chatbot privado sin enviar datos a la nube y con licencia Apache 2.0.
- Análisis de documentos con imágenes: gracias al proyector mmproj-BF16 y al pipeline image-text-to-text, puede extraer información de capturas, formularios o diagramas combinados con texto en una única conversación.
- Generación de código en entornos con VRAM limitada: las variantes UD-IQ4_XS y UD-Q4_K_XL (19,5 a 23,1 GiB de tronco) caben en GPUs de 24 GB como la RTX 4090 y permiten ejecutar un MoE de 35B con calidad de 4 bits para autocompletado y revisión de código.
- Inferencia en estaciones de trabajo con 64 GB o más de RAM: la separación de la PLE en el segundo shard permite cargar el tronco en GPU y mantener los embeddings por capa en RAM del sistema, habilitando modelos de 6 u 8 bits en GPUs de 32 GB.
- Servicio de traducción y localización: la combinación de Multilingual-Fix y langleak-fix está orientada a reducir mezclas de idioma en salidas, útil en pipelines de traducción automática con verificación humana.
- Despliegue en CI/CD para pruebas de regresión de prompts: al soportar llama.cpp y Ollama, puede integrarse en contenedores para evaluar cambios de prompts o de cuantización contra un conjunto de referencia sin depender de APIs externas.
- Aceleración de generación con decodificación especulativa: los drafters DFlash2 incluidos permiten reducir la latencia en escenarios de generación larga, relevante para asistentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye únicamente métricas de fidelidad de la fusión (coseno de pesos y ratios de proyección) recogidas en la sección de arquitectura, no evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia (tronco en GPU, PLE en RAM): UD-IQ4_XS 19,49 GiB; UD-Q4_K_M 22,04 GiB; UD-Q4_K_XL 23,14 GiB; UD-Q5_K_XL 25,93 GiB; UD-Q6_K_XL 28,36 GiB; UD-Q8_K_XL 36,63 GiB. La PLE ocupa 10,73 GiB (IQ4_NL), 14,31 GiB (Q5_1) o 20,27 GiB (Q8_0) adicionales en RAM del sistema.
- GPU recomendadas según la guía del autor: 16 GB (RTX 4060 Ti, 4080, 5070 Ti) con variantes IQ3_XXS o IQ3_S; 20-24 GB (RTX 3090, 4090, 5090 laptop) con UD-IQ4_XS o UD-Q4_K_XL; 32 GB (RTX 5090) con UD-Q5_K_XL o UD-Q4_K_XL más PLE Q8_0; 48 GB o más o sistemas con 64-128 GB de memoria unificada con UD-Q6_K_XL o UD-Q8_K_XL.
- Cabe en GPU de consumo: sí, desde 16 GB con cuantizaciones de 3 bits y desde 24 GB con cuantizaciones de 4 bits, siempre que se disponga de al menos 32 GB de RAM para la PLE.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Unsloth; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor menciona el uso de drafters DFlash2 para decodificación especulativa sin cifras de rendimiento.
- Tamaño total del repositorio: 244,5 GB, incluyendo todas las variantes y el proyector de visión de 0,84 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF | 56,4B totales (A3B activos) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B-A3B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre base Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre base Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos base y LoRA que componen esta ficha, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas independientes de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo fusionado de una base Qwen4, hereda los sesgos del modelo original, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones de fidelidad factual publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; la corrección multilingüe está orientada al coreano y no se detalla cobertura de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las LoRA fusionadas (Baguvics y LPFchan) y los drafters DFlash2 tienen sus propias licencias y avisos (DFLASH_LICENSE, DFLASH_NOTICE) que deben revisarse antes de producción.
- Caveats de producción: el repositorio pesa 244,5 GB por la multiplicidad de cuantizaciones; la PLE debe residir en RAM del sistema, por lo que sistemas con menos de 32 GB de RAM no podrán ejecutar las variantes de 4 bits completas. La fidelidad de la fusión se midió con cosenos superiores a 0,9999 en el tronco, pero no se han validado capacidades funcionales tras la fusión.
- El nombre comercial indica 35B-A3B mientras que los metadatos del Hub registran 56,4B parámetros totales; conviene verificar el tamaño real antes de dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad: ./verification/fidelity_report.json (dentro del repositorio)
- Drafters DFlash2: carpeta MTP/ del repositorio (dflash-Qwen4-35B-A3B-Q8_0.gguf y dflash-Qwen4-35B-A3B-Q4_K_M.gguf)
