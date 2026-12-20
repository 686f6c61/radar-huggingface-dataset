# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un modelo derivado de Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, según nomenclatura) publicado por CreeJee. Se trata de un merge en una sola pasada en FP32 de cinco modelos base: la línea Swift-Qwen4-35B-A3B de ukisai, la variante Uncensored-Heretic de OS-Software, la variante Basalt de ukisai y dos LoRA de corrección (langleak-fix de Baguvics y Multilingual-Fix de LPFchan).

El modelo combina tres modificaciones principales: ortogonalización de rechazos (Heretic v3) aplicada sobre 44 tensores de proyección en las capas 18 a 39 sin tocar ninguno de los 40 expertos enrutados, un parche de fuga de idioma (langleak-fix, scale=1.0) y una corrección multilingüe (rank=37, scale=0.80 sobre lm_head). El resultado es un modelo con las salvaguardas estándar sustancialmente reducidas o eliminadas, orientado a investigación, evaluación de alineamiento y escritura creativa.

Su relevancia actual radica en la distribución en formato Basalt con cinco niveles de cuantización específicos para NVIDIA Blackwell (sm_120), incluyendo NVFP4, MXFP8 nativo y variantes GSQ-RCO, con decodificación especulativa DFlash2, MTP y visión (mmproj) integrados. El repositorio acumula 86.071 descargas y 7 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | Hasta 65.536 tokens (flag `--max-context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3.25 bpw), GSQ-RCO IQ3_S (3.50 bpw), NVFP4 (GPTQ calibrado), NVFP4-Q8PLE, MXFP8 (8-bit nativo Blackwell); PLE en IQ4_NL (10.73 GiB) o Q8_0 (20.27 GiB) |
| Idiomas soportados | No disponible explícitamente; el nombre indica corrección multilingüe y hay tag `korean` |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (5 packs de 29.09 a 57.65 GiB); también disponibles variantes MLX/Splash (oQ3e-mtp, oQ4e, oQ5e-mtp, oQ6e-mtp) en repositorios separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite un coste de inferencia cercano a un modelo de 3B manteniendo la capacidad de uno de 35B. Sobre esta base se aplica una cadena de merges: primero la ortogonalización Heretic v3 de OS-Software (44 tensores de proyección BF16 en capas 18 a 39, sin afectar a los 40 expertos enrutados), después el parche langleak-fix de Baguvics (scale=1.0) y finalmente el Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80 sobre lm_head). Todo el merge se realiza en una sola pasada en FP32 desde BF16 puro.

La innovación técnica destacable está en el empaquetado Basalt para Blackwell: cuantización GSQ-RCO con expertos en Q2_0 (3.25 bpw) o Q2_0 extendido (3.50 bpw), GPTQ calibrado para NVFP4, MXFP8 nativo de 8 bits, y separación del módulo PLE (probablemente "Per-Layer Embeddings" o similar) en IQ4_NL o Q8_0 con opción de residir en RAM del host (`--ple-io ram`). Incorpora decodificación especulativa mediante DFlash2 y MTP con 1207 tokens, además de proyector multimodal mmproj para visión. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en las etapas base.

## Capacidades

- Generación de texto y razonamiento en modo conversacional y multi-turno.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, con mmproj integrado).
- Razonamiento multi-paso y soporte de agentes (la línea base Swift-Qwen4 está orientada a agentes y coding según la matriz de repositorios).
- Generación de código y tareas de programación (track "General, Coding & Agents").
- Capacidades multilingües reforzadas mediante el parche Multilingual-Fix v3.2 y el langleak-fix; hay tag específico `korean`.
- Modo de pensamiento extendido (MTP con 1207 tokens y decodificación especulativa DFlash2).
- Comportamiento "uncensored": las negativas de seguridad integradas están sustancialmente reducidas o eliminadas.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación de alineamiento y evaluación de rechazos: el modelo permite estudiar cómo la ortogonalización Heretic v3 en 44 tensores de proyección afecta a la tasa de negativas sin modificar los expertos enrutados, útil para comparar contra el modelo base.
- Escritura creativa sin restricciones: para generar ficción, guiones o contenido narrativo donde los modelos alineados rechazan temas sensibles, aprovechando la ausencia de salvaguardas.
- Evaluación multilingüe comparativa: el parche Multilingual-Fix v3.2 y el langleak-fix permiten medir mejoras en coreano y otros idiomas frente a la versión base, con contexto de hasta 65.536 tokens.
- Despliegue en hardware Blackwell de gama consumer: el pack GSQ-RCO-IQ3_XXS (29.09 GiB) cabe en 12-16 GB de VRAM con PLE en IQ4_NL, permitiendo ejecutar un MoE de 35B en RTX 5070/5080.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text con mmproj permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas.
- Experimentación local controlada con decodificación especulativa: los flags `--drafter dflash` y `--drafter mtp --spec 4` permiten medir aceleración de inferencia en entornos de investigación.
- Generación de código en pipelines internos: la línea base está orientada a coding y agentes, adecuada para tareas de autocompletado o generación de scripts en entornos controlados.

## Benchmarks y rendimiento

La model card referencia una imagen de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no incluye los valores numéricos en el texto proporcionado. Tampoco se detallan resultados de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según pack (datos del autor):
  - GSQ-RCO-IQ3_XXS: 12-16 GB VRAM (PLE IQ4_NL, 10.73 GiB).
  - GSQ-RCO-IQ3_S: 16-24 GB VRAM (PLE IQ4_NL).
  - NVFP4: 24-32 GB VRAM (PLE IQ4_NL).
  - NVFP4-Q8PLE: 24-32 GB VRAM + 64 GB RAM (PLE Q8_0 en RAM del host, 20.27 GiB).
  - MXFP8: 48 GB+ VRAM, multi-GPU o descarga al host (PLE Q8_0).
- GPU recomendadas: RTX 5070 / 5070 Ti / 5080 para los packs IQ3; RTX 5090 para NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8.
- Cabe en GPU consumer: sí, en RTX 5070/5080 con los packs IQ3_XXS o IQ3_S, y en RTX 5090 con NVFP4-Q8PLE.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con flags `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp --spec 4`, `--checkpoint-pool-mib 512`, `--max-context 65536`. También hay variantes MLX/Splash para Apple Silicon (oQ3e-mtp, oQ4e, oQ5e-mtp, oQ6e-mtp) en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt (este) | 35B totales / 3B activos | Hasta 65.536 | Apache 2.0 | HF, formato Basalt y MLX | Merge de 5 modelos, uncensored, visión, Blackwell sm_120 |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | HF | Modelo base del merge |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | No disponible | HF | Aporta la ortogonalización Heretic v3 |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B / 3B | No disponible | No disponible | HF | Variante Basalt base |
| Qwen4-35B-A3B (modelo original) | 35B / 3B | No disponible | No disponible | HF | Referencia de arquitectura y rendimiento base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": las negativas de seguridad están sustancialmente reducidas o eliminadas; el autor lo declara estrictamente para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada, con responsabilidad total del usuario sobre las salidas.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual; al ser un merge con modificaciones en lm_head (Multilingual-Fix) y proyecciones (Heretic), puede degradar la coherencia en dominios sensibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: el parche Multilingual-Fix sugiere problemas previos de fuga de idioma; no se detalla la lista completa de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a investigación y responsabiliza al usuario; conviene revisar las licencias de los modelos base del merge.
- Caveat de producción: el formato Basalt y los flags específicos (`--ple-io ram`, `--drafter dflash`) requieren el motor Basalt y GPUs Blackwell sm_120; no es un despliegue estándar en vLLM, llama.cpp u Ollama según la información disponible.
- La verificación del autor reporta PASS en todas las secciones (20/20 en NVFP4 y NVFP4-Q8PLE, 19/19 en MXFP8, 18/18 en GSQ-RCO), pero no se detallan métricas de calidad end-to-end más allá de similitud coseno en T1 (0.993792 a 0.999457).
- El tamaño del repositorio (204.4 GB) implica descargas muy pesadas si se quieren todos los packs.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante MLX oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante MLX oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelos base adicionales referenciados: ukisai/Swift-Qwen4-35B-A3B, ukisai/Swift-Qwen4-35B-A3B-Basalt, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (todos en Hugging Face bajo sus respectivos autores).
