# arnomatic/Qwen4-35B-A3B-Uncensored-Ungarbled-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Ungarbled-Q8_0-GGUF es una fusión GGUF en cuantización Q8_0 publicada por el usuario arnomatic sobre el modelo base Qwen/Qwen4-35B-A3B. Combina el tronco cuantizado de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF con tres adaptadores LoRA de la comunidad (Ungarbled v1 JP-DE-FR-PL, German Fix y Uncensored Repair) integrados directamente en los pesos Q8_0, de modo que no es necesario apilar LoRA en tiempo de ejecución.

El modelo está pensado para ejecutarse en llama.cpp y en el motor Gufo con contexto nativo de 1M tokens, MTP (multi-token prediction) integrado y visión en BF16 mediante un proyector multimodal separado. Su propuesta principal es ofrecer un Qwen4 MoE de 35B totales y 3B activos con menor censura y con correcciones de calidad lingüística en alemán, japonés, francés y polaco, manteniendo la licencia Apache 2.0 del modelo original.

Es relevante porque demuestra un flujo de fusión reproducible (con script `merge_lora_q8.py` y verificación matemática por tensor en `merge-report.json`) para adaptar modelos MoE grandes a hardware de memoria unificada de 96-128 GB, sin necesidad de reentrenar ni de servir adaptadores adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del repo: `moe`, `mtp`), con torre de visión BF16 vía mmproj |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); etiqueta comercial 35B-A3B |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) en Gufo; 65.536 en el ejemplo de llama.cpp |
| Tipos de cuantización | Q8_0 (pesos principales); mmproj en BF16; LoRA originales en F16 |
| Idiomas soportados | de, fr, ja, pl, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded, 2 shards), más `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B, con aproximadamente 56,4 mil millones de parámetros totales según los metadatos del Hub y unos 3B activos por token según la nomenclatura del modelo base. Incluye una cabeza MTP (multi-token prediction) en `blk.40` para decodificación especulativa nativa en Gufo, y una torre de visión servida como proyector multimodal BF16 independiente (`mmproj-BF16.gguf`), lo que habilita la pipeline `image-text-to-text`.

El entrenamiento del modelo base no está detallado en la información disponible. Lo que sí se documenta es el proceso de fusión: los tres LoRA se integraron linealmente con `scale = 1.0` usando la fórmula de llama.cpp (`W' = W + sum(scale * alpha / rank * (B @ A))`). Se dequantizaron a F32 251 tensores del shard 1, se sumaron los deltas y se recuantizaron a Q8_0; los 660 tensores restantes (expertos enrutados, cabeza MTP, embeddings, normas, `hc_*`, `indexer.*`) se copiaron byte a byte. La verificación reporta que los 251 tensores fusionados pasaron la cota de redondeo por bloque de Q8_0 (peor margen 3,82e-08) y que `output.weight` alcanza `delta_corr = 0.9931`. El autor advierte de que fusionar directamente sobre Q8_0 introduce ruido de recuantización que limita la correlación en tensores con deltas LoRA muy pequeños.

## Capacidades

- Generación de texto conversacional multilingüe en alemán, francés, japonés, polaco, inglés y chino.
- Razonamiento y matemáticas (se reporta una prueba aritmética con resultado 126 y una trampa lógica resuelta con 0,575 CHF).
- Generación y depuración de código (se reporta detección de 2/2 errores en Python).
- Modo thinking del Qwen4 original, con parámetros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0).
- Capacidad multimodal image-text-to-text mediante `mmproj-BF16.gguf`.
- Decodificación especulativa vía MTP integrado en Gufo.
- Contexto largo de hasta 1M tokens en Gufo.
- Resistencia a inyección de prompt directa e indirecta según las comprobaciones del autor.
- Reducción de censura ("uncensored") y corrección de fugas de tokens CJK en prosa alemana ("ungarbled").

## Casos de uso

- Asistente multilingüe europeo en producción: el modelo cubre alemán, francés y polaco con adaptadores específicos de corrección lingüística, útil para atención al cliente o documentación interna en esos idiomas sin fugas de tokens de otros alfabetos.
- Análisis de documentos largos: con 1M tokens de contexto en Gufo, permite resumir, extraer y razonar sobre contratos, informes o bases de código completas en una sola pasada.
- Generación y revisión de código: soporta razonamiento multi-paso y depuración; puede integrarse en pipelines de CI/CD para revisión automática de parches en Python y otros lenguajes.
- Procesamiento de imágenes con texto (OCR, descripción, VQA): la torre de visión BF16 vía mmproj permite extraer información de capturas, diagramas o documentos escaneados.
- Investigación en seguridad y red-teaming: la variante "uncensored" con "repair" del output permite estudiar comportamientos sin rechazos sistemáticos en entornos controlados.
- Despliegue on-premise en hardware de memoria unificada: encaja en equipos de 96-128 GB (AMD Strix Halo, Apple Silicon Mac Studio, NVIDIA DGX Spark) con llama.cpp o Gufo, sin GPU dedicada de gran VRAM.
- Evaluación de técnicas de fusión LoRA: el repo incluye script y reporte por tensor, útil como referencia reproducible para ingeniería de merges en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones de velocidad y comprobaciones cualitativas en AMD Strix Halo `gfx1151` con 128 GB de memoria unificada:

| Motor | Contexto / modo | Velocidad de decodificación | Comprobaciones |
|---|---|---:|---|
| Gufo v0.42.0 | 1M ctx, MTP + visión BF16 | 77-90 tok/s | 0 fugas CJK en alemán; matemáticas, lógica, Python y resistencia a inyección superadas |
| llama.cpp (Unsloth llama-server) | Carga GGUF estándar | 45,6 tok/s | Carga limpia, 0 fugas CJK, matemáticas y prosa alemana correctas |

Huella de memoria: ~57 GiB de pesos (~60 GiB residentes con KV cache).

## Requisitos de hardware

- VRAM/memoria estimada: ~57 GiB para los pesos Q8_0; ~60 GiB residentes incluyendo KV cache. No cabe en GPU de consumo de 24 GB.
- GPU recomendadas: sistemas con 96-128 GB de memoria unificada (AMD Strix Halo, Apple Silicon Mac Studio, NVIDIA DGX Spark) o GPUs de datacenter con 80 GB o más (A100 80GB, H100) para contexto reducido.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en Q8_0; requeriría cuantizaciones menores no publicadas en este repo.
- Despliegue: Gufo v0.41.0+/v0.42.0+ (con MTP y visión) y llama.cpp / llama-server con `-ngl 99 -fa on --jinja`.
- Latencia y throughput: 77-90 tok/s en Gufo con MTP y 1M de contexto; 45,6 tok/s en llama.cpp estándar (medido en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arnomatic/Qwen4-35B-A3B-Uncensored-Ungarbled-Q8_0-GGUF | 56,4B totales / 3B activos | 1M (Gufo) | Apache 2.0 | GGUF Q8_0 + mmproj BF16 | Fusión de 3 LoRA sobre Q8_0 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | No disponible | Apache 2.0 (según base) | GGUF | Tronco base sin los LoRA de idioma |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | Apache 2.0 | Pesos originales | Modelo oficial sin modificaciones |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA | LoRA | N/A | No disponible | LoRA F16 | Adaptador de idiomas, requiere apilado en runtime |

## Limitaciones y advertencias

- La fusión directa sobre Q8_0 introduce ruido de recuantización; el propio autor indica que la correlación de deltas (`delta_corr`) es menor en tensores con deltas LoRA pequeños.
- El modelo está marcado como "uncensored": puede producir contenido sensible o inapropiado; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación no evaluado con benchmarks formales; las comprobaciones del autor son cualitativas y de conjunto reducido.
- Sensibilidad a parámetros de muestreo: con `presence_penalty > 0` pueden aparecer fugas de tokens extranjeros o CJK, según la model card.
- El contexto de 1M solo está verificado en Gufo; en llama.cpp el ejemplo usa 65.536 tokens.
- La torre de visión depende de un `mmproj-BF16.gguf` separado; sin él, el modelo es solo texto.
- El repo pesa 60,9 GB y requiere hardware de memoria unificada o GPU de datacenter; no es viable en GPU de consumo estándar.
- Licencia Apache 2.0 heredada del base; conviene revisar las condiciones de los LoRA de terceros antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/arnomatic/Qwen4-35B-A3B-Uncensored-Ungarbled-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tronco uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- LoRA Ungarbled: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- LoRA German Fix: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- LoRA Uncensored Repair: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Motor Gufo: https://github.com/gufo-org/gufo
