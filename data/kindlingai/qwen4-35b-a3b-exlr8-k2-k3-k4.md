# kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4

## Resumen

Qwen4-35B-A3B-exlr8-k2-k3-k4 es una cuantización multi-ancho del modelo multimodal Qwen4-35B-A3B, publicada por el usuario kindlingai bajo el ecosistema de herramientas exlr8 y la librería de inferencia tessera. No se trata de un modelo entrenado desde cero, sino de una compresión agresiva del modelo base de Qwen que preserva los pesos densos, los expertos enrutados y la torre de visión, ofreciendo once niveles de precisión seleccionables en tiempo de carga (de 2,00 a 4,50 bits por peso).

El modelo base es un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, con capacidades multimodales de imagen-texto y decodificación especulativa mediante cabezas MTP. La cuantización cubre los 256 expertos enrutados de las 40 capas MoE (10.240 slots) con cuatro anchos de trellis distintos (k2, k3, k4 y k4.5), lo que permite ajustar el equilibrio entre calidad y tamaño de pesos según el hardware disponible.

La relevancia de esta publicación radica en que hace viable ejecutar un modelo multimodal de 35B en GPUs de consumo (desde 16 GB de VRAM con el manifiesto k2) manteniendo una fidelidad medible frente al modelo BF16 original, con métricas de divergencia KL sobre el vocabulario completo (248.320 tokens). Se distribuye en dos ediciones de la tabla PLE alojada en host (Full de 40,96 GB en BF16 y Compact de 10,56 GB en 4 bits) con pesos GPU idénticos entre ambas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión + texto) con decodificación especulativa MTP |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (MoE, 256 expertos enrutados en 40 capas) |
| Longitud de contexto | Hasta 256K (manifiesto `bit250` menciona 256K + MTP-2); no se detalla el contexto por defecto del resto de manifiestos |
| Tipos de cuantización | Trellis multi-ancho exlr8 v4: k2 (2,00 bpw), k3 (3,00 bpw), k4 (4,00 bpw), k4.5 (4,50 bpw), más `bit250` (2,50 bpw); 11 niveles de 0,25 bpw entre 2,00 y 4,50 bpw; PLE en BF16 o `nf4_row` 4-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tessera (manifiestos `dense/`, `experts/`, `manifests/`); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos, con 40 capas MoE y 256 expertos enrutados por capa (10.240 slots totales). Incorpora una torre de visión para entrada imagen-texto y cabezas MTP (multi-token prediction) que habilitan decodificación especulativa. La cuantización exlr8 v4 aplica un esquema trellis de múltiples anchos sobre los expertos enrutados, mientras que los pesos densos, embeddings y cabeza de salida se almacenan en formatos seleccionables (Q8_0, BF16 o MXFP8 para expertos MTP, FP8 para visión).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre procesos de RLHF o DPO del modelo base en la información proporcionada. La innovación técnica destacable de esta publicación es la escalera de 11 niveles de precisión seleccionable en carga mediante `--manifest <tier>`, junto con la separación entre tabla PLE en host (0 B de VRAM GPU) y pesos GPU, lo que permite dos ediciones (Full BF16 y Compact nf4) con pesos GPU bit a bit idénticos.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de visión integrado (torre de visión en FP8).
- Decodificación especulativa mediante cabezas MTP (multi-token prediction).
- Soporte de cuantización seleccionable en tiempo de carga entre 11 niveles de precisión.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con la librería de inferencia tessera (`tesserax >= v0.7.0`).
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: con el manifiesto k2 (11,86 GB de pesos GPU) el modelo cabe en una RTX 4080 o 5080 de 16 GB, permitiendo análisis de imágenes y texto en equipos de escritorio sin GPU de datacenter.
- Despliegue en estaciones de trabajo con 24 GB: usando k3 o bit250 en una RTX 3090 o 4090 se obtiene un equilibrio entre calidad (KL Top-1 de ~89,75%) y huella de memoria, adecuado para prototipado de asistentes visuales.
- Servicio de alta fidelidad en RTX 5090: el manifiesto k4 (19,92 GB de pesos GPU) ofrece un KL Top-1 del 92,47% frente al BF16, apropiado para tareas de captioning, VQA o descripción de documentos donde la fidelidad importa.
- Despliegue en DGX Spark (GB10, 128 GB unificados): permite ejecutar la edición Full con k4 o k4.5 aprovechando la memoria unificada para mantener la tabla PLE completa en BF16 sin penalización de VRAM.
- Ejecución en Apple Silicon: con 24 GB (k2), 32-48 GB (k3) o 64 GB+ (k4) se puede servir el modelo en Metal usando la receta `kindling:qwen4-35b-a3b`.
- Investigación en cuantización: la escalera de 11 niveles y las métricas KL por manifiesto permiten estudiar la degradación de calidad en función de los bits por peso sobre un mismo modelo base.
- Evaluación comparativa de fidelidad: los valores KL exactos sobre vocabulario completo (V = 248.320) facilitan reproducir experimentos de compresión y comparar técnicas de cuantización.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí proporciona métricas de divergencia KL frente al modelo BF16 sobre el vocabulario completo:

| Manifiesto | bpw | KL Top-1 (main) | KL Top-1 (@small) | Pesos GPU (texto / +Visión+MTP) |
|---|---|---|---|---|
| k2 | 2,00 | 0,16832 (85,06%) | 0,16956 (85,25%) | 11,86 GB / 13,23 GB |
| bit250 | 2,50 | no disponible | no disponible | 13,88 GB / 15,25 GB |
| k3 | 3,00 | 0,08787 (89,75%) | 0,09175 (89,95%) | 15,89 GB / 17,26 GB |
| k4 | 4,00 | 0,06138 (92,47%) | 0,06840 (92,04%) | 19,92 GB / 21,29 GB |
| k4.5 | 4,50 | 0,05490 (93,16%) | 0,06392 (92,71%) | 21,93 GB / 23,30 GB |

## Requisitos de hardware

- VRAM GPU para pesos: desde 11,86 GB (k2, solo texto) hasta 23,30 GB (k4.5 con visión y MTP).
- Tabla PLE en host: 40,96 GB en BF16 (edición Full) o 10,56 GB en nf4 (edición `@small`); 0 B de VRAM GPU en ambas.
- RAM de host recomendada: ≥64 GB para la edición Full; ≤32 GB para la edición `@small`.
- GPU de consumo compatibles: RTX 4080/5080 (16 GB, k2), RTX 3090/4090 (24 GB, k3 o bit250), RTX 5090 (32 GB, k4 o k4.5).
- Apple Silicon: 24 GB (k2), 32-48 GB (k3), 64 GB+ (k4) en Metal.
- DGX Spark (GB10, 128 GB unificados): k4 o k4.5 con edición Full.
- Despliegue: exclusivamente mediante `tesserax >= v0.7.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | Hasta 256K (según manifiesto bit250) | Apache 2.0 | Pesos originales Qwen | Referencia de calidad; requiere hardware de mayor capacidad |
| Qwen4-35B-A3B-exlr8 (este) | 35B totales / ~3B activos | Igual que el base | Apache 2.0 | Tessera multi-manifiesto | Cuantización de 2,00 a 4,50 bpw con KL medido |
| Alternativas de cuantización estándar (GGUF/AWQ/GPTQ) | No disponible | No disponible | No disponible | GGUF, safetensors | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La cuantización introduce degradación medible: incluso en k4.5 el KL Top-1 es 0,05490 (93,16% de coincidencia), por lo que no es equivalente al BF16.
- Los manifiestos de menor precisión (k2, bit250) presentan mayor divergencia (KL 0,16832 en k2) y pueden afectar tareas sensibles a la fidelidad.
- Requiere la librería tessera (`tesserax >= v0.7.0`); no es compatible con ecosistemas estándar como transformers, vLLM o llama.cpp.
- La edición `@small` no ha sido probada en hosts de 16 GB ni 24 GB, ni en GB10 ni en Metal; solo verificada en RTX 5090.
- Las métricas de `main` k2/bit250/k3 se midieron con pesos densos en Q8_0, no BF16, por lo que no son directamente comparables con k4/k4.5.
- El repositorio ocupa 122,5 GB en total (ambas ediciones); el espacio en disco debe planificarse en consecuencia.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Rama compacta: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4/tree/small
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exlr8: https://github.com/kindlingai/exlr8
