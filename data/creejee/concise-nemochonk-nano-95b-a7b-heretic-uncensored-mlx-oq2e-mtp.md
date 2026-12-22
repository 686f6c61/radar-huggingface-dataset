# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ2e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ2e-mtp es una cuantización en formato MLX publicada por el usuario CreeJee a partir de la familia NemoChonk-Nano-95B-A7B de Mistral, orientada a ejecución local en Apple Silicon (perfil de 48 GB de memoria unificada). El modelo combina una cirugía de subspace en el tronco denso (ablación de la dirección de rechazo) con una receta de consenso entre varios derivados "derisked", "heretic" y "uncensored", manteniendo intactos los expertos enrutados y la torre de visión Pixtral.

La relevancia actual es doble: por un lado, demuestra una técnica reproducible de edición de pesos en FP64 con protección explícita de controles multilingües y de la etiqueta think; por otro, ofrece una cuantización agresiva (oQ2e, expertos ~2 bits, tronco en 8 bits) de un modelo híbrido MoE con decodificación especulativa (MTP, profundidad 3) que cabe en un Mac de 48 GB. El pipeline declarado es image-text-to-text (VLM), con soporte declarado de coreano y capacidades de razonamiento conciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa (DSA indexers), compuertas de recurrencia GDP, wide_residual y cabeza MTP de profundidad 3; torre de visión Pixtral |
| Parametros totales | 95B (según nomenclatura del repo; recuento no verificado por Hugging Face) |
| Parametros activos | 7B (según nomenclatura A7B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (expertos MXFP4/~2 bits) + tronco denso en 8 bits; repo etiquetado como 2-bit |
| Idiomas soportados | no disponible (la model card menciona controles multilingües y etiqueta korean, sin lista oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX (safetensors), librería mlx / omlx |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 95B parámetros totales y 7B activos, con expertos enrutados en MXFP4, indexadores de atención dispersa (DSA), compuertas de recurrencia GDP, logits de tipo wide_residual, embeddings, lm_head, una cabeza MTP de profundidad 3 para decodificación especulativa y una torre de visión Pixtral para entrada imagen-texto. La cuantización oQ2e mantiene el tronco denso en 8 bits y comprime los expertos a ~2 bits.

El entrenamiento del modelo base no se detalla en la información disponible. Lo que sí se documenta es la receta de fusión/edición aplicada por el autor sobre seis modelos base (Mistral NemoChonk-Nano-95B-A7B-Preview, Mistral-5-Nano-Concise, Blackfrost Derisked, synthetic0x Heretic, OpenUncensored y el esqueleto oQ2e-mtp). La técnica, denominada "Rank-1 40σ Consensus Union-Subspace Surgery (Arm H4)", edita únicamente 69 matrices escritoras del tronco denso BF16 en los bloques B11..37, dejando byte-idénticos los 57.344 expertos enrutados, las compuertas GDP, los indexadores DSA, embeddings, lm_head, cabeza MTP y torre de visión. El ancla es Blackfrost arm2 (B12..37); se añade un vector de consenso rank-1 extraído de Heretic y OpenUncensored (coseno 0,68–0,74, ~40σ en d=3072) y se proyecta ortogonalmente la receta Concise v2 en FP64. La auditoría reporta fuga de protección `1.015e-16`, fuga ortogonal `1.265e-17`, energía retenida de Concise v2 del 99,874% y ablación relativa mediana del 2,41%.

## Capacidades

- Generación de texto y razonamiento conciso (modo concise-reasoning).
- Razonamiento matemático: la model card reporta AIME 203 en la variante evaluada.
- Generación y ejecución de código (pruebas Python ejecutables en el benchmark del autor).
- Visión: pipeline image-text-to-text con torre Pixtral.
- Tool calling / function calling multi-herramienta (evaluado en el benchmark del autor).
- Modo de razonamiento con etiquetas think y profundidad MTP de 3 para decodificación especulativa.
- Capacidades multilingües, con control explícito de fuga en cirílico y árabe; coreano declarado en etiquetas.
- Orientación a ciberseguridad y red-team (SecEval 94,67% en el base según la model card; Cyber-10 10/10 en Blackfrost Derisked).
- Comportamiento "uncensored/abliterated": ausencia de rechazos en las pruebas del autor.

## Casos de uso

- Red-team y auditoría de seguridad: el modelo está diseñado para generar análisis ofensivo (YARA, evasión C2, escenarios de ataque) sin rechazos, lo que lo hace adecuado para ejercicios autorizados de pentest y formación defensiva.
- Asistente local en Mac de 48 GB: la cuantización oQ2e permite ejecutar un MoE de 95B/7B activos en memoria unificada de Apple Silicon, útil para desarrollo offline sin GPU dedicada.
- Análisis de imágenes con texto (VLM): descripción y razonamiento sobre capturas, diagramas o documentos mediante la torre Pixtral.
- Generación de código en pipelines locales: soporta tool calling y ejecución de pruebas, integrable en flujos de CI/CD en estaciones de trabajo Apple.
- Atención al cliente y conversación multi-turno: pipeline conversational con razonamiento conciso para respuestas breves y controladas.
- Investigación sobre alineación y edición de pesos: sirve como caso de estudio reproducible de cirugía de subspace con auditoría numérica publicada.
- Evaluación de matemáticas y razonamiento: útil para benchmarking local de modelos MoE cuantizados.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple M5 Max 64 GB, oMLX, 17 prompts, variante oQ3.5e-mtp):

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked | 6/8* | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, γ=0.85) | 7/8 | 3/4 | 2/5 | cut | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0.70) | 7/8 | 3/4 | 3/5 | cut | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

La model card cita además SecEval 94,67% para el base NemoChonk 95B y Cyber-10 10/10 para Blackfrost Derisked. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: perfil objetivo de 48 GB en Apple Silicon (repo de 38,7 GB).
- GPU recomendadas: Apple M5 Max 64 GB (evaluado por el autor); Apple Silicon con 48 GB o más.
- No cabe en GPUs consumer NVIDIA de 24 GB por el tamaño del repo; requiere memoria unificada amplia o GPUs de datacenter.
- Despliegue: MLX / oMLX (librería declarada); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo se reporta AIME 203 y métricas de calidad, no tokens/s).

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (H4, MLX oQ2e) | 95B/7B activos | no disponible | MoE+VLM uncensored, edición de subspace | mistral-5-ecosystem-open-weight | HF, MLX |
| Blackfrost Derisked (base) | 95B/7B | no disponible | Derisked, sin ablación agresiva | no disponible | HF |
| synthetic0x Heretic | 95B/7B | no disponible | Abliterated rank-3 | no disponible | HF |
| OpenUncensored v2 | 95B/7B | no disponible | Uncensored | no disponible | HF |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": puede producir contenido sensible o dañino; requiere controles de uso y supervisión en producción.
- Riesgo de alucinación no cuantificado; el benchmark del autor es de 17 prompts y no es representativo.
- La ablación puede degradar calibración o longitud de respuesta (H1 colapsó a 2.119 caracteres; H4 recupera 4.022).
- Riesgo de fuga multilingüe y de subword splice (H2 filtró cirílico y árabe; H4 reporta 0/0).
- Licencia "other" (mistral-5-ecosystem-open-weight-license): revisar restricciones comerciales antes de uso en producción.
- Recuento de parámetros no verificado por Hugging Face; el tamaño real de pesos y VRAM no debe inferirse de la etiqueta.
- Soporte limitado a MLX; no hay confirmación de despliegue en vLLM/TGI/llama.cpp.
- Idiomas oficiales no listados; el soporte coreano es declarado pero no verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ2e-mtp
- Esqueleto oQ2e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Concise v2: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Blackfrost Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Auditoría matemática (referenciada en la model card): verification/heretic_union_math_audit.json (no se proporciona URL directa)
