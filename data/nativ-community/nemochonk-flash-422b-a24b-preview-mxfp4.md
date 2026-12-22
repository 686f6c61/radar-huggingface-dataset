# nativ-community/NemoChonk-Flash-422B-A24B-Preview-mxfp4

## Resumen

NemoChonk Flash 422B A24B Preview · MXFP4 es una conversión de precisión mixta del modelo multimodal NemoChonk Flash 422B A24B Preview de Mistral, publicada por la comunidad Nativ en Hugging Face. Está orientada a la inferencia de texto e imagen en Apple Silicon mediante MLX y MLX-VLM, y combina proyecciones del modelo de lenguaje en MXFP4 (grupos de 32) con expertos enrutados en su formato MXFP4 original, mientras preserva el codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones a precisión nativa.

El checkpoint incluye un drafter MTP (multi-token prediction) empaquetado en `mtp-native.safetensors`, lo que permite decodificación especulativa automática en MLX-VLM sin repositorios adicionales. Los tensores objetivo ocupan 232,37 GB y el archivo MTP añade 6,52 GB, con un tamaño total de repositorio de 238,9 GB. La licencia es la Mistral 5 Ecosystem Open-Weight License, de tipo "other" y con restricciones específicas.

Por su tamaño y su enfoque en Apple Silicon, es relevante para desarrolladores que necesitan ejecutar localmente un modelo multimodal de gran escala en hardware Apple con memoria unificada amplia, y para quienes quieren evaluar el impacto de la cuantización MXFP4 en modelos MoE de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE), conversión MLX; familia Mistral 5 |
| Parametros totales | 422B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 24B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (grupos de 32) en 320 proyecciones del modelo de lenguaje y expertos enrutados; visión, embeddings, cabeza de salida, routers y normalizaciones a precisión nativa; 4-bit |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (formato MLX), más `mtp-native.safetensors` para el drafter MTP |

## Arquitectura y entrenamiento

El modelo base es NemoChonk Flash 422B A24B Preview de Mistral, un transformer multimodal con mezcla de expertos (422B parámetros totales y 24B activos según la nomenclatura) que acepta texto e imagen como entrada. Esta versión de Nativ Community es una conversión de precisión mixta para MLX: 320 proyecciones del modelo de lenguaje (incluidas atención y capas feed-forward) se almacenan en MXFP4 con grupos de 32, los expertos enrutados conservan su MXFP4 original con grupos de 32, y el codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen a precisión nativa del modelo.

El checkpoint incorpora un drafter de predicción multi-token (MTP) en `mtp-native.safetensors`, con los tensores originales de Mistral, incluidos expertos MXFP4. Este drafter habilita decodificación especulativa automática en la revisión de MLX-VLM indicada (commit ff87dd13), sin código personalizado ni repositorios adicionales; con `--no-mtp` se vuelve a decodificación autorregresiva ordinaria. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con control de esfuerzo de razonamiento mediante el parámetro `--reasoning-effort` (por ejemplo, `low`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text): respuesta a preguntas visuales mediante `--image`.
- Decodificación especulativa con el drafter MTP empaquetado, que acelera la generación en Apple Silicon.
- Decodificación autorregresiva estándar como alternativa (`--no-mtp`).
- Ejecución local en Apple Silicon mediante MLX y MLX-VLM.
- Soporte de tool calling, agentes, capacidades multilingües y otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Preguntas y respuestas visuales en local: el modelo acepta una imagen con `--image` y un prompt de texto, lo que permite analizar capturas, documentos o fotografías sin enviar datos a la nube, usando MLX-VLM en un Mac con memoria unificada suficiente.
- Asistente de razonamiento con control de coste: el parámetro `--reasoning-effort` permite ajustar el esfuerzo de razonamiento (por ejemplo, `low` para consultas simples), útil en flujos interactivos donde se prioriza la latencia.
- Generación de texto acelerada en Apple Silicon: el drafter MTP incluido activa decodificación especulativa automática en la revisión de MLX-VLM indicada, reduciendo el tiempo por token en comparación con la decodificación autorregresiva.
- Evaluación de cuantización MXFP4: investigadores pueden comparar esta conversión con el checkpoint original de Mistral para medir el impacto de MXFP4 en calidad y memoria, ya que la model card enlaza una colección de comparación de formatos de cuantización.
- Prototipado de aplicaciones multimodales offline: equipos que desarrollan prototipos de visión-lenguaje en entornos sin conectividad pueden ejecutar el modelo localmente con MLX-VLM y el prompt de ejemplo de la model card.
- Integración en pipelines de investigación con hardware Apple: el checkpoint se instala como paquete Python (`mlx-vlm` desde el commit ff87dd13) y se invoca con `python -m mlx_vlm generate`, lo que facilita su inclusión en scripts de evaluación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los tensores objetivo ocupan 232,37 GB y el archivo MTP añade 6,52 GB (total de repositorio 238,9 GB); la memoria en tiempo de ejecución depende además de la longitud de contexto y de la configuración de caché.
- GPU recomendadas: no disponible; el checkpoint está orientado a Apple Silicon mediante MLX, no a GPU NVIDIA.
- Cabe en GPU consumer: no disponible para GPU consumer; por el volumen de pesos (más de 230 GB) requiere un sistema Apple con memoria unificada muy amplia.
- Opciones de despliegue: MLX-VLM (revisión ff87dd13 de Neywa-Labs, con MTP automático); en versiones anteriores de MLX-VLM con soporte de Mistral 5 se puede usar `--draft-model` apuntando al mismo repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview · MXFP4 (este) | 422B totales / 24B activos (sin verificar) | no disponible | MLX safetensors, MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, 48 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B totales / 24B activos (sin verificar) | no disponible | safetensors originales | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (422B totales, 24B activos) procede del nombre del modelo y está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El tamaño real en disco (238,9 GB) es elevado y exige hardware con memoria unificada muy grande; el requisito real depende del contexto y de la caché.
- La licencia Mistral 5 Ecosystem Open-Weight License ("other") impone condiciones específicas; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- La model card remite a la del modelo base para detalles y limitaciones; no se documentan sesgos, riesgo de alucinación ni cobertura de idiomas en la información disponible.
- El soporte de MTP automático requiere una revisión concreta de MLX-VLM (commit ff87dd13); en versiones anteriores hay que pasar `--draft-model` manualmente.
- Es una conversión comunitaria, no oficial de Mistral; la fidelidad respecto al checkpoint original no está cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-mxfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión del modelo base usada en la conversión: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Colección de comparación de formatos de cuantización: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revisión con soporte MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Nativ (plataforma): https://runnativ.ai/
- Licencia: LICENSE.md en el repositorio de Hugging Face
