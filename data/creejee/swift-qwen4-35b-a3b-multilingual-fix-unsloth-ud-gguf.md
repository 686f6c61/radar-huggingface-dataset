# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF es una coleccion de cuantizaciones GGUF dinamicas (formato Unsloth Dynamic) publicada por el usuario CreeJee sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4 con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora capacidad de vision mediante un proyector multimodal separado (mmproj-BF16.gguf).

El repositorio no es un entrenamiento nuevo, sino un merge en un solo paso (single-pass) en FP32 de dos LoRA sobre el modelo base: Baguvics langleak-fix (escala 1.0, 190 modulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, escala 0.80, aplicado a lm_head). El objetivo declarado es corregir fugas de idioma (language leak) y mejorar el soporte multilingue, en particular el coreano, manteniendo los expertos MoE destilados de UkisAI Swift y el modulo MTP (multi-token prediction) blk.40 de la version 1207.

Su relevancia practica radica en que ofrece una matriz completa de cuantizaciones (desde UD-IQ4_XS de 30,21 GiB hasta UD-Q8_K_XL de 56,90 GiB) con verificacion de fidelidad del merge publicada, lo que permite desplegar un modelo MoE multimodal de ~35B en GPUs de consumo (16-24 GB) manteniendo los Per-Layer Embeddings (PLE) en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 / qwen4exp) con atencion/GDN, MTP (blk.40) y proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun el nombre del modelo |
| Parametros activos | ~3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 65536) |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; mmproj en BF16 |
| Idiomas soportados | No disponibles en metadatos; la model card menciona correccion multilingue y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 en variante MoE: un tronco transformer con proyecciones de atencion y GDN (Gated Delta Network, segun las referencias a gdn_index y PERM32 en la model card), expertos dispersos destilados por UkisAI Swift y un modulo de multi-token prediction (MTP) en blk.40 de la version 1207. Incluye Per-Layer Embeddings (PLE) almacenados en un segundo shard, lo que permite mantener esa parte en RAM del host y reducir la huella en VRAM. El pipeline image-text-to-text se materializa mediante un proyector de vision BF16 de 0,84 GiB.

No se trata de un entrenamiento desde cero ni de un fine-tuning nuevo: el autor realiza un merge en FP32 de los LoRA de Baguvics (langleak-fix, escala 1.0 sobre 190 modulos del tronco) y LPFchan (Multilingual-Fix v3.2, rank 37, escala 0.80 sobre lm_head) directamente desde pesos BF16 puros, transformados al layout GGUF qwen4exp y cuantizados una sola vez a Q8_0. La model card publica un informe de fidelidad del merge: coseno medio de 0,999977 (minimo 0,999943) en los 130 tensores del tronco, coseno de 0,999984 en output.weight y coseno por fila medio de 0,999490 en las 223.789 filas activas de la cabeza de salida. No se especifican datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque el repositorio solo redistribuye cuantizaciones de un merge.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo MoE de ~35B con ~3B activos.
- Capacidad multimodal image-text-to-text mediante el proyector mmproj-BF16.gguf (entrada de imagenes junto con texto).
- Soporte multilingue mejorado respecto al base, con correccion explicita de fugas de idioma (language leak) y enfasis en coreano.
- Decodificacion con multi-token prediction (MTP) en blk.40, orientada a reducir latencia de generacion.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Unsloth, lo que implica soporte de chat conversacional y plantillas de mensajes.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en varios idiomas con el LoRA Multilingual-Fix aplicado a la cabeza de salida, reduciendo respuestas en el idioma equivocado, un fallo frecuente en modelos MoE pequenos.
- Asistente con entrada de imagenes: gracias al proyector mmproj-BF16 se pueden enviar capturas de pantalla o fotos junto con preguntas de texto para tareas de descripcion, extraccion de informacion o soporte visual.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante UD-Q4_K_XL (33,87 GiB totales, con el PLE IQ4_NL de 10,73 GiB en RAM) cabe en una RTX 4090 o RTX 3090 si se deja el shard 2 en memoria del host, permitiendo un asistente local de proposito general.
- Generacion de codigo y razonamiento en entornos con 16 GB de VRAM: la guia de hardware recomienda IQ3_S o IQ3_XXS para maximizar codigo y razonamiento bajo ese limite, adecuado para autocompletado y revision de codigo en IDE.
- Servidor de inferencia con llama-server: el ejemplo de arranque con `-ngl 99 -c 65536 -fa on` y cache KV en q8_0 permite servir un modelo de contexto largo (hasta 65.536 tokens en el ejemplo) para resumen de documentos extensos o analisis de repositorios.
- Evaluacion de modelos en investigacion: la publicacion de hashes SHA-256 por tier y de un informe de fidelidad del merge (cosenos > 0,9999) facilita la reproducibilidad en estudios comparativos de cuantizacion dinamica frente a cuantizacion uniforme.
- Uso en sistemas con 64 GB o mas de RAM: la posibilidad de emparejar el shard 2 con PLE en Q8_0 (20,27 GiB) con cualquier shard 1 de 4 o 5 bits permite acercarse a la precision BF16 en la cabeza de salida sin requerir VRAM adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad del merge (coseno de pesos y ratios de proyeccion), no evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la guia del autor):
  - UD-IQ4_XS: 19,49 GiB en shard 1 + 10,73 GiB de PLE (IQ4_NL) en RAM; total 30,21 GiB.
  - UD-Q4_K_M: 22,04 GiB + 10,73 GiB; total 32,77 GiB.
  - UD-Q4_K_XL: 23,14 GiB + 10,73 GiB; total 33,87 GiB.
  - UD-Q5_K_XL: 25,93 GiB + 14,31 GiB (Q5_1); total 40,23 GiB.
  - UD-Q6_K_XL: 28,36 GiB + 20,27 GiB (Q8_0); total 48,63 GiB.
  - UD-Q8_K_XL: 36,63 GiB + 20,27 GiB (Q8_0); total 56,90 GiB.
  - Proyector de vision mmproj-BF16: 0,84 GiB adicionales.
- GPU recomendadas segun la tabla del autor:
  - 8-12 GB de VRAM + 32 GB de RAM: GSQ-RCO-IQ2_S o Q2_K_XL (13,2-14,1 GiB + 10,7 GiB de PLE).
  - 16 GB (RTX 4060 Ti, 4080, 5070 Ti): GSQ-RCO-IQ3_XXS o IQ3_S (15,1-16,0 GiB + 10,7 GiB).
  - 20-24 GB (RTX 3090, 4090, 5090 laptop): UD-IQ4_XS o UD-Q4_K_XL.
  - 32 GB (RTX 5090): UD-Q5_K_XL o UD-Q4_K_XL con PLE Q8_0.
  - 48 GB o mas (o 64-128 GB de memoria unificada, EPYC): UD-Q6_K_XL o UD-Q8_K_XL.
- Cabe en GPU de consumo en cuantizaciones de 2 a 5 bits si se mantiene el shard del PLE en RAM del host; las variantes Q6 y Q8 requieren GPU de 48 GB o sistemas con memoria unificada amplia.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y Unsloth; los tags incluyen tambien endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo activa ~3B parametros por token, lo que en la practica reduce el coste por token frente a un modelo denso de 35B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix (este) | ~35B totales, ~3B activos (MoE) | No disponible (ejemplo con 65.536) | Apache 2.0 | GGUF (UD-IQ4_XS a UD-Q8_K_XL) + mmproj BF16 | Merge de dos LoRA sobre Swift-Qwen4-35B-A3B; vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B | ~35B totales, ~3B activos (MoE) | No disponible | No disponible | Safetensors y GGUF | Modelo base sin los LoRA de correccion multilingue y langleak |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | ~35B totales, ~3B activos (MoE) | No disponible | No disponible | GGUF | Cuantizaciones del base; este repo preserva sus expertos destilados y blk.40 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es un merge de LoRA sobre un modelo base de terceros; la calidad final depende de la fidelidad de esos LoRA y no se acompana de evaluaciones de benchmark que la cuantifiquen.
- Los datos de fidelidad del merge (cosenos > 0,9999) miden la proximidad a los pesos objetivo, no la calidad funcional en tareas reales.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo conversacional de ~35B con ~3B activos, el riesgo de alucinacion en tareas factuales debe asumirse como el de la familia base.
- La lista de idiomas soportados no esta publicada en metadatos; aunque el nombre indica correccion multilingue y la model card menciona coreano, no hay una enumeracion oficial de idiomas.
- La longitud de contexto no se declara en la ficha; el ejemplo de llama-server usa 65.536 tokens, pero no se confirma si es el maximo soportado.
- La licencia Apache 2.0 figura en los metadatos del repo, pero conviene verificar que los modelos base y los LoRA de origen (ukisai, Baguvics, LPFchan) mantengan condiciones compatibles antes de uso comercial.
- El despliegue requiere gestionar dos shards y, en configuraciones de poca VRAM, mantener el PLE en RAM del host; una configuracion incorrecta de los shards provoca fallos de carga.
- La cuantizacion a 2-4 bits puede degradar tareas sensibles como razonamiento matematico o codigo; el autor recomienda IQ3_S o superior para esos usos.
- El repositorio ocupa 216,6 GB por incluir toda la matriz de cuantizaciones; la descarga completa no es necesaria si solo se quiere un tier.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad del merge: ./verification/fidelity_report.json (dentro del repositorio)
- Auditorias y hashes SHA-256 por tier: ./verification (dentro del repositorio)
