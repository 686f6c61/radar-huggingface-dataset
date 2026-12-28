# LUOXIAO92/Muse-Glimmer-1.5-30B-NoPE-Indexer

## Resumen

Muse-Glimmer-1.5-30B-NoPE-Indexer es un conjunto de pesos de atención dispersa (sparse attention) publicado por LUOXIAO92 para el modelo multimodal Muse-Glimmer-1.5-30B, de Meta. No es un modelo completo, sino un indexador de 13 capas denominado NoPE-Indexer que se acopla sobre un backbone congelado de 30,5B de parámetros (39 capas locales SWA-2048) y un codificador visual ViT-G/14 de 1,8B, ambos sin modificar (ni LoRA ni ajuste fino).

El objetivo del proyecto es habilitar decodificación con presupuesto de contexto controlado (top-k de tokens) sobre contextos muy largos (hasta 256k) sin degradar el comportamiento en secuencias cortas: cuando `seq_len <= budget`, el mecanismo disperso no introduce deriva. Los pesos se transfieren en cero pasos de reentrenamiento (zero-shot) a modelos cuantizados en NVFP4 (vLLM) y GGUF v3 de la comunidad, pensados para ejecutarse en una única GPU de 32 GB.

Es relevante porque propone una alternativa práctica a la atención completa en contextos extensos: reduce el TTFT a 256k hasta 2,2× con NVFP4 en vLLM y mantiene una paridad estadística del 98,5–99,0% frente a atención completa BF16 en RULER (16k–128k), operando sobre un backbone 100% congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexador de atencion dispersa NoPE de 13 capas sobre backbone congelado (39 capas SWA-2048 + ViT-G/14) |
| Parametros totales | 13 capas NoPE-Indexer; backbone base de 30,5B y encoder visual ViT-G/14 de 1,8B congelados |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | Hasta 256k en las pruebas publicadas; SWA local de 2048 tokens por capa |
| Tipos de cuantizacion | FP8 (safetensors), F16 (GGUF), Q8_0 (GGUF); se aplica sobre backbones NVFP4, IQ3_S, UD-Q4_K_XL, IQ4_XS, Q4_K_M, MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE License) |
| Formato de pesos | safetensors (FP8) y GGUF v3 (F16 y Q8_0) |

## Arquitectura y entrenamiento

El componente publicado es un indexador de 13 capas NoPE que se inserta en las capas globales NoPE del backbone (índices `[3, 7, ..., 51]`). Selecciona un subconjunto de tokens (top-k, con presupuesto por defecto de 4.096) para la atención de esas capas globales, mientras las 39 capas locales SWA-2048 permanecen sin cambios. El backbone de 30,5B y el encoder ViT-G/14 de 1,8B se mantienen estrictamente congelados: no se emplea LoRA ni se modifica ninguna otra capa.

La transferencia es zero-shot, con 0 pasos de reentrenamiento, y funciona tanto sobre modelos NVFP4 en vLLM como sobre GGUF v3 cuantizados por la comunidad. El mecanismo incluye un Background Summary con Online-LSE conmutable, que resume los tokens descartados por el indexador y puede activarse o desactivarse mediante configuración. La caché de índices es de 4 bits por vector (72 B/vec), con 58,5 MiB a 128k y 117,0 MiB a 256k en las 13 capas, mientras la caché KV principal permanece en BF16 sin modificar. Se ofrecen utilidades para combinar los pesos con backbones pre-cuantizados preservando los tensores base bit a bit.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO).

## Capacidades

- Atención dispersa sobre contextos largos (hasta 256k) con presupuesto top-k configurable.
- Compatibilidad multimodales: pipeline image-text-to-text heredado del backbone Muse-Glimmer-1.5-30B.
- Paridad estadística frente a atención completa BF16 en tareas de aguja (RULER 16k–128k) y evaluaciones multimodal (MMMU Pro, ScreenSpot-Pro, MLCR 94.4k).
- Background Summary conmutable para resumir tokens descartados mediante Online-LSE.
- Zero-shot sobre backbones cuantizados (NVFP4 en vLLM y GGUF v3 de la comunidad), sin reentrenamiento.
- Compatibilidad con vLLM V1 con CUDAGraph completo y con despliegue Docker con API compatible con OpenAI (`/v1/chat/completions`).
- Utilidades de fusión e inyección en GGUF (stream-fuse con RAM de host inferior a 128 MiB) y exportación BF16/GGUF.
- Modo sin deriva en secuencias cortas: si `seq_len <= budget`, no hay divergencia respecto a laatención completa.
- Capacidad de tool calling no documentada explícitamente en la información disponible.
- No se documentan capacidades de audio, voz ni thinking mode.

## Casos de uso

- Atención al cliente con documentos largos: con hasta 256k tokens de contexto y un presupuesto disperso de 4k, el modelo puede mantener el historial completo de conversaciones multi-turno e incorporar manuales extensos sin reducir el contexto activo.
- Análisis de repositorios de código e incidencias: el indexador selecciona pasajes relevantes de ficheros grandes mientras las 39 capas SWA-2048 mantienen el detalle local, útil en búsqueda de fallos en codebases de decenas de miles de tokens.
- Evaluación de documentación legal o científica: la paridad estadística del 98,5–99,0% frente a atención completa BF16 permite procesar contratos o papers extensos en una sola pasada sin perder precisión.
- Búsqueda multimodal de aguja en imágenes y texto: el pipeline image-text-to-text junto a las evaluaciones en MMMU Pro y ScreenSpot-Pro lo hace adecuado para aplicaciones sobre capturas y documentos escaneados.
- Verificación de cumplimiento de normas extensas: el Background Summary conmutable permite equilibrar memoria y cobertura de contexto según la tolerancia a olvidos en cada caso.
- Despliegue en una única GPU de 32 GB: la combinación de backbone NVFP4 o GGUF Q4_K_M con el indexador permite servir contextos de 256k con 21,66 GiB de VRAM pico en GGUF Q4_K_M, lo que encaja en estaciones de trabajo con RTX 5090 o A6000-class.
- Prototipado rápido de agentes de contexto largo: el repositorio ofrece contenedor Docker con API compatible con OpenAI y scripts de verificación (needle test y multimodal test) para validar despliegue en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Sí se aportan métricas comparativas de latencia y paridad en contextos largos:

| Escenario | Metrica | Resultado |
|---|---|---|
| vLLM V1 + FULL CUDAGraph (NVFP4, 1×32 GB), TTFT a 256k | Presupuesto 4k (default) | 33,8 ± 0,08 s frente a 65,9 ± 0,10 s de base (1,95×) |
| Idem | Presupuesto 4k, BG OFF | 30,9 ± 0,06 s (2,13×) |
| Idem | Presupuesto 1k, BG OFF | 29,9 ± 0,13 s (2,20×) |
| Idem | Decode TPS a 256k | 58,3 → 63,8–64,8 tok/s (+9,4% a +11,1%) |
| GGUF Q4_K_M + INT4 Index Cache (pico 21,66 GiB VRAM a 256k) | TTFT a 256k | 77,8–79,5 s frente a 107,2 ± 0,06 s de base (1,35×–1,38×) |
| Idem | Decode TPS a 256k | 49,1 → 51,8–52,2 tok/s (+5,5% a +6,3%) |
| RULER 16k–128k (presupuesto 4.096, compresión 32× a 128k) | Paridad con BF16 full attention | 99,0 ± 0,8% (NVFP4); 98,5 ± 1,1% (GGUF Q4_K_M); 99,4 ± 0,6% (BG OFF) |
| Caché de índices 4 bits (72 B/vec) | Memoria | 58,5 MiB a 128k; 117,0 MiB a 256k |
| MLCR 94.4k, MMMU Pro, ScreenSpot-Pro | Paridad con BF16 full attention | Dentro de ±1–1,5σ (no se detallan cifras por tarea) |

## Requisitos de hardware

- VRAM: 21,66 GiB en el pico a 256k con GGUF Q4_K_M + INT4 Index Cache. El despliegue de referencia en vLLM usa NVFP4 sobre una sola GPU de 32 GB.
- GPUs recomendadas: una GPU de 32 GB para NVFP4 en vLLM; arquitecturas Blackwell habilitadas para NVFP4. Con GGUF Q4_K_M cabe en GPUs de 24 GB respetando el pico declarado de 21,66 GiB, aunque el margen es ajustado.
- Cabe en GPU de consumo: sí, en modelos de 24–32 GB con contexto largo; no se especifican modelos concretos como RTX 4090 o RTX 5090 en la información disponible.
- Opciones de despliegue: vLLM V1 con CUDAGraph completo mediante Docker Compose; llama.cpp/GGUF v3 mediante fusion con `inject-gguf`; exportación BF16 (`merge-bf16`) y GGUF (`export-gguf`) para otros runtimes.
- Memoria de host para la fusión GGUF: menos de 128 MiB con preservación tensorial bit a bit.
- Latencia y throughput: TTFT de 29,9–33,8 s y decode de 63,8–64,8 tok/s a 256k en NVFP4; TTFT de 77,8–79,5 s y decode de 51,8–52,2 tok/s a 256k en GGUF Q4_K_M.
- Parámetros de configuración relevantes: `MUSE_SPARSE_BUDGET` (p. ej., 1024 o 4096) y `MUSE_SPARSE_BACKGROUND_SUMMARY` (0/1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NoPE-Indexer (este) | Indexador de 13 capas; backbone 30,5B + ViT-G/14 1,8B congelados | Hasta 256k probados | Atención dispersa con top-k sobre capas NoPE | MITNC-1.0 | Hugging Face + repo GitHub |
| Muse-Glimmer-1.5-30B (base) | 30,5B + ViT-G/14 1,8B | Hasta 256k por la configuración SWA + capas NoPE | Atención completa/SWA-2048 | No disponible | Según el autor original (Meta) |
| Backbone equivalente en NVFP4 | 30,5B | Hasta 256k | Atención estándar | No disponible | Cuantizaciones comunitarias |
| Backbones GGUF Q4_K_M / IQ3_S / UD-Q4_K_XL de la comunidad | 30,5B | Hasta 256k | Atención estándar | No disponible | Repositorios comunitarios |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar el indexador con otros modelos de la misma categoría; la única comparación disponible es la paridad frente a atención completa BF16 en la familia RULER y en tareas multimodales.

## Limitaciones y advertencias

- Es un complemento, no un modelo autónomo: requiere el backbone Muse-Glimmer-1.5-30B y herramientas del repositorio GitHub para su uso.
- Sin datos de idiomas: no se especifican los idiomas soportados ni la calidad multilingüe.
- Licencia MITNC-1.0: la cláusula NO CLAUDE añade una restricción adicional al uso con herramientas de Anthropic; conviene revisar `LICENSE` antes de integrarlo en productos comerciales o en pipelines automatizados.
- No se documentan datos de entrenamiento (tokens, composición, alineamiento), lo que impide evaluar sesgos, calidad del dataset y comportamiento en dominios específicos.
- El presupuesto top-k introduce un compromiso: presupuestos muy bajos (1k) reducen el TTFT, pero pueden descartar información relevante en contextos con múltiples agujas simultáneas; el Background Summary y su modo OFF modifican la cobertura.
- Las cifras de VRAM pico (21,66 GiB a 256k) dejan poco margen en GPUs de 24 GB: la calidad de la fusión GGUF y la versión del runtime influyen en el rendimiento real.
- Riesgo de alucinación: no se publican evaluaciones de alucinación ni de calibración; el modelo hereda el comportamiento de su backbone.
- La paridad frente a atención completa BF16 se expresa con intervalos ±1–1,5σ; en cargas muy largas o búsquedas de múltiples agujas puede no ser exacta.
- No se detallan requisitos de compatibilidad de versiones de vLLM, CUDA o llama.cpp, lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LUOXIAO92/Muse-Glimmer-1.5-30B-NoPE-Indexer
- Repositorio GitHub (runtime, Docker serving, herramientas GGUF): https://github.com/LUOXIAO92/Muse-Glimmer-1.5-30B-sparse-attention
- Licencia: `LICENSE` en el repositorio y en el modelo (MITNC-1.0)
