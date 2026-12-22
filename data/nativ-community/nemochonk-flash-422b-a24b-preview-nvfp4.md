# nativ-community/NemoChonk-Flash-422B-A24B-Preview-nvfp4

## Resumen

NemoChonk Flash 422B A24B Preview en formato NVFP4 es una conversión de precisión mixta del modelo multimodal de Mistral, publicada por la comunidad Nativ en Hugging Face y orientada a ejecución en Apple Silicon mediante MLX. El checkpoint procesa entradas de texto e imagen (pipeline `image-text-to-text`) y deriva del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, etiquetado como familia Mistral 5.

La conversión aplica NVFP4 (grupos de 16) a 320 proyecciones del modelo de lenguaje —atención y capas feed-forward—, mantiene los expertos enrutados en su formato original MXFP4 (grupos de 32) y preserva en precisión nativa el codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones. Incluye además un drafter MTP (multi-token prediction) empaquetado en `mtp-native.safetensors` para decodificación especulativa automática en MLX-VLM.

El interés práctico reside en que permite ejecutar en Mac un modelo de escala 422B con expertos (A24B activos) con un peso total de 239,3 GB en el repositorio (232,78 GB de tensores objetivo más 6,52 GB del MTP), algo inviable en precisión completa en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); el nombre indica 422B totales y A24B activos; detalles de capas no disponibles |
| Parámetros totales | 422B (según nomenclatura; recuento sin verificar por el autor) |
| Parámetros activos | 24B (según nomenclatura A24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (grupos de 16) en 320 proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precisión nativa en visión, embeddings, cabeza, routers y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (formato MLX), 4-bit; incluye `mtp-native.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Mistral con arquitectura MoE: de los 422B parámetros totales, 24B están activos por token. La conversión de Nativ no reentrena el modelo, sino que reempaqueta pesos: las 320 proyecciones de atención y feed-forward pasan a NVFP4 con grupos de 16, mientras que los expertos enrutados —que concentran la mayor parte de los parámetros— conservan su MXFP4 original con grupos de 32. El codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en precisión nativa para preservar calidad.

El checkpoint incorpora un drafter MTP original de Mistral (`mtp-native.safetensors`, 6,52 GB) que habilita decodificación especulativa multi-token en MLX-VLM a partir de la revisión `ff87dd13` de Neywa-Labs. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo upstream.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo de razonamiento (`--reasoning-effort`, valores como `low`).
- Comprensión de imágenes y respuesta a preguntas visuales (entrada texto + imagen).
- Decodificación especulativa mediante cabeza MTP integrada, activable o desactivable (`--no-mtp`).
- Conversación multi-turno (soporte de chat no detallado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual local en Mac: el modelo puede recibir una imagen y una pregunta (`--image`) para tareas de VQA, descripción o extracción de información, ejecutándose íntegramente en Apple Silicon sin depender de la nube.
- Prototipado de aplicaciones multimodales con MLX-VLM: desarrolladores que quieran integrar un modelo de 422B MoE en pipelines de investigación en Mac pueden usar la CLI de `mlx_vlm generate` con temperatura 0 para resultados reproducibles.
- Evaluación de cuantización NVFP4 frente a MXFP4: el repositorio forma parte de una colección de comparación de formatos de cuantización de Mistral 5, útil para medir el impacto de la precisión mixta en calidad y tamaño.
- Investigación sobre decodificación especulativa: el drafter MTP empaquetado permite estudiar el rendimiento de multi-token prediction en modelos MoE de gran escala sin infraestructura adicional.
- Generación de texto con control de razonamiento: el parámetro `--reasoning-effort` permite ajustar el coste computacional en tareas de razonamiento, útil para experimentos de latencia versus calidad.
- Benchmarking de inferencia local en Apple Silicon: con 232,78 GB de tensores objetivo, el checkpoint sirve para caracterizar memoria y throughput de modelos de esta escala en hardware de consumo de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los tensores objetivo ocupan 232,78 GB y el MTP añade 6,52 GB; la memoria en tiempo de ejecución depende además de la longitud de contexto y de la configuración de caché. No se dispone de cifras de VRAM estimada para inferencia completa.
- GPU recomendadas: no disponibles en la información proporcionada; el formato está orientado a Apple Silicon mediante MLX.
- GPU de consumo: no se indica compatibilidad con GPU NVIDIA o AMD; el pipeline declarado es MLX, específico de Apple Silicon.
- Despliegue: MLX-VLM (revisión `ff87dd13` de Neywa-Labs para MTP automático). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview NVFP4 (este) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, precisión original |
| Otras conversiones de la colección Nativ de Mistral 5 | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- La cuantización NVFP4 en proyecciones de lenguaje puede degradar la calidad respecto al checkpoint original; no se publican evaluaciones comparativas.
- El formato está ligado a MLX y Apple Silicon; no hay soporte documentado para otros runtimes.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` para conocer restricciones de uso comercial y redistribución.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se remite a la model card del modelo upstream.
- Idiomas soportados no especificados.
- La longitud de contexto no está indicada, lo que dificulta planificar despliegues con ventanas largas.
- El repositorio tiene solo 38 descargas y 0 likes en el momento de la consulta; es una conversión comunitaria reciente (diciembre de 2026) sin validación amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-nvfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión del modelo base usada: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Colección de comparación de cuantizaciones: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork con soporte MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Nativ: https://runnativ.ai/
