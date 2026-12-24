# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (denominado Mistral 5 Nano Preview), publicada por la comunidad mlx-community. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token, que combina capas de gated linear attention con atención multi-query dispersa y enruta 512 expertos por capa MoE. Acepta entradas de texto e imagen, e incluye un cabezal de predicción multi-token (MTP).

La relevancia de esta versión concreta está en la cuantización: mantiene los expertos enrutados en el formato MXFP4 original del lanzamiento de Mistral y cuantiza el resto de proyecciones en 8 bits afines según la sensibilidad medida de cada capa, con una media efectiva de 4,667 bits por peso. El checkpoint ocupa 58,436 GB (54,423 GiB) en disco para 100,162 mil millones de pesos lógicos repartidos entre modelo de lenguaje, codificador visual y cabezal MTP.

Al ser una conversión comunitaria en MLX, requiere un runtime específico (oMLX v0.8.6 o superior) y no está pensada para vLLM, llama.cpp ni infraestructura CUDA; su público objetivo son equipos con Apple Silicon que quieran ejecutar en local un modelo MoE multimodal de gran tamaño a baja precisión.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: gated linear attention + atención multi-query dispersa; 512 expertos enrutados por capa MoE; incluye codificador visual y cabezal de predicción multi-token (MTP) |
| Parámetros totales | 95,2B en el modelo base; 100,162B lógicos en el checkpoint cuantizado (95,192B LM + 1,670B visión + 3,300B cabezal MTP) |
| Parámetros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ4e mixta: MXFP4 grupo 32 (93,416B pesos), afín 8 bit grupo 64 (4,997B), BF16 (1,750B); media efectiva 4,667 bits/peso |
| Idiomas soportados | no disponible (hay evaluación multilingüe con el conjunto aya, 304 prompts) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 95,2B parámetros totales y 6,7B activos que combina capas de gated linear attention con atención multi-query dispersa, un patrón que reduce el coste de atención en secuencias largas frente a la atención completa tradicional. Cada capa MoE enruta entre 512 expertos. El checkpoint incluye tres componentes con desglose de almacenamiento documentado: modelo de lenguaje (95,192B pesos lógicos, 53,282 GB), codificador de visión (1,670B, 3,339 GB) y cabezal MTP (3,300B, 1,815 GB).

La cuantización la realiza la herramienta oQ de oMLX directamente sobre el checkpoint original de Mistral. Los expertos enrutados conservan el MXFP4 nativo (grupo 32, 4,25 bits/peso) —el 93,264% de los pesos—; el resto de proyecciones se cuantiza en afín de 8 bits (grupo 64) según la sensibilidad medida por capa, y un pequeño residuo queda en BF16. El redondeo por grupo emplea una matriz de importancia calculada con 128 muestras.

La actualización del 22 de diciembre de 2026 redondea los pesos del tronco a FP8 antes de cuantizar, igual que el lanzamiento oficial, lo que mejora la divergencia KL frente al original redondeado a FP8: de 0,20 (86,3% top-1) a 0,14 (89,0%) en multilingüe (304 prompts de aya) y de 0,0027 (99,65%) a 0,0026 (99,84%) en código (64 prompts). No hay información disponible sobre el dataset de entrenamiento, número de tokens ni uso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional en pipeline image-text-to-text.
- Comprensión de imágenes: el checkpoint incluye el codificador visual del modelo base.
- Razonamiento sobre entradas multimodales (texto e imagen combinados).
- Capacidad multilingüe, validada parcialmente mediante evaluación con el conjunto aya (304 prompts).
- Predicción multi-token (MTP), cabezal incluido en el checkpoint e implementado en el tag `mtp`, orientado a acelerar la decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el checkpoint puede cargarse con oMLX v0.8.6+ en un Mac con memoria unificada suficiente (54,4 GiB de pesos) para conversaciones de texto e imagen sin salida a la nube.
- Análisis de documentos con imágenes: transcripción y razonamiento sobre capturas, diagramas o páginas escaneadas, aprovechando el codificador visual y una ventana de contexto cuya longitud exacta no está documentada.
- Prototipado de agentes con decodificación especulativa: el cabezal MTP incluido permite al runtime aplicar predicción multi-token para reducir la latencia de generación en tareas de texto largo.
- Evaluación de calidad de cuantización: investigadores que quieran medir el impacto de la cuantización oQ4e frente al checkpoint original de Mistral pueden usar el modelo como referencia reproducible en tareas de código (64 prompts) y multilingües (304 prompts de aya).
- Generación de código asistida con validación local: el informe de la cuantización reporta un 99,84% de coincidencia top-1 con el original FP8 en el conjunto de código, lo que lo hace viable para completado de código en entornos sin conexión.
- Sustitución de modelos densos de mayor coste en tareas de razonamiento multimodal: con solo 6,7B parámetros activos por token, es adecuado para servicio interactivo en un único equipo donde un modelo denso equivalente no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento documentados son métricas de fidelidad de la cuantización frente al original redondeado a FP8:

| Métrica (divergencia KL, menor es mejor; coincidencia top-1) | Antes | Ahora |
|---|---|---|
| Multilingüe (aya, 304 prompts) | 0,20 (86,3%) | 0,14 (89,0%) |
| Código (64 prompts) | 0,0027 (99,65%) | 0,0026 (99,84%) |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos del checkpoint suman 54,423 GiB (58,436 GB); con el estado KV y overhead del runtime, se necesita prever por encima de esa cifra. No hay estimaciones oficiales de VRAM adicional publicadas.
- GPU recomendadas: el modelo es un checkpoint MLX, por lo que está orientado a Apple Silicon (chips Apple M) con memoria unificada. No se publican requisitos para GPU NVIDIA (A100, H100, RTX 4090).
- Cabida en GPU de consumo: no aplica directamente; en un Mac de consumo solo cabría en configuraciones de memoria unificada de 64 GiB o superior, dado el tamaño de 54,4 GiB de pesos.
- Opciones de despliegue: oMLX v0.8.6 o superior (primer lanzamiento con soporte de Mistral 5, PR jundot/omlx#6567); versiones anteriores no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Multimodal | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95,2B / 6,7B (100,162B lógicos en cuantizado) | no disponible | Sí (texto e imagen) | MLX, 4,667 bits medias | Mistral 5 Ecosystem Open-Weight License |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | no disponible | Sí | Checkpoint original de Mistral | Mistral 5 Ecosystem Open-Weight License |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el checkpoint original del que deriva: misma arquitectura y licencia, pero la versión de mlx-community reduce el almacenamiento a 54,423 GiB con una media de 4,667 bits/peso y una divergencia KL de 0,14 en multilingüe y 0,0026 en código frente a la referencia redondeada a FP8.

## Limitaciones y advertencias

- Requiere oMLX v0.8.6 o superior; versiones anteriores fallan al cargar el checkpoint, lo que restringe el despliegue a ese ecosistema.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia "other" con términos propios; es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- El repositorio tiene 69,0 GB, frente a los 58,436 GB de pesos reportados, por lo que la descarga y el almacenamiento reales son mayores.
- La actualización del 22 de diciembre de 2026 cambia dos archivos (unos 10,5 GB): las descargas anteriores deben repetirse para obtener la mejora de divergencia KL.
- La cuantización introduce pérdida: la coincidencia top-1 multilingüe es del 89,0%, es decir, aproximadamente un 11% de discrepancias frente al original FP8 en ese conjunto; en tareas sensibles a matices lingüísticos conviene validar antes de producción.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni de seguridad del modelo base en la información disponible.
- Idiomas y longitud de contexto no documentados en la ficha; la evaluación multilingüe con aya sugiere cobertura multilingüe, pero no se enumeran idiomas concretos.
- Tamaño de 54,4 GiB de pesos: queda fuera de equipos con menos de 64 GiB de memoria unificada sin cuantización adicional.
- No hay datos de benchmarks estándar ni de rendimiento (latencia, throughput) que permitan comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Último lanzamiento de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de soporte de Mistral 5 en oMLX: https://github.com/jundot/omlx/pull/6567
- PR de redondeo a FP8: https://github.com/jundot/omlx/pull/6837
- Commit de referencia de oMLX: https://github.com/jundot/omlx/commit/a1df4a17
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
