# mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp es una cuantización mixta en formato MLX del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), publicada por la comunidad mlx-community. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B parámetros totales y 24,1B activos por token, que combina capas de atención lineal con compuertas (gated linear attention) y atención multi-query dispersa, enruta 512 expertos por capa MoE y acepta entradas de texto e imagen.

La relevancia de este checkpoint reside en que reduce el almacenamiento del modelo original a 242,9 GB (226,2 GiB) con una media efectiva de 4,462 bits por peso, manteniendo los expertos enrutados en el formato nativo MXFP4 del release original y aplicando cuantización de precisión mixta al resto de proyecciones según su sensibilidad medida. Incluye el modelo de lenguaje, el codificador de visión y la cabeza de predicción multi-token (MTP), lo que permite decodificación especulativa.

Requiere oMLX v0.8.6 o superior, la primera versión con soporte para Mistral 5; versiones anteriores no pueden cargarlo. Está pensado para ejecución en hardware Apple mediante el framework MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con gated linear attention y sparse multi-query attention; incluye vision encoder y cabeza MTP |
| Parametros totales | 422,1B (modelo base); 435,472B lógicos en el checkpoint cuantizado (incluye visión y MTP) |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (precisión mixta: MXFP4 grupo 32, affine 8-bit grupo 64, BF16); media efectiva 4,462 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos que alterna capas de atención lineal con compuertas y capas de atención multi-query dispersa. Cada capa MoE enruta 512 expertos, de los cuales 24,1B parámetros permanecen activos por token. El checkpoint incluye tres componentes: el modelo de lenguaje (422,235B parámetros lógicos, 217,137 GiB), el codificador de visión (1,697B parámetros, 3,161 GiB) y la cabeza de predicción multi-token MTP (11,540B parámetros, 5,900 GiB), que habilita decodificación especulativa.

La cuantización oQ4e se aplicó directamente desde el checkpoint original de Mistral mediante la herramienta oQ de oMLX (commit 89611ae). Los expertos enrutados se mantienen en el formato nativo MXFP4 del release (grupo 32, 4,25 bits/peso efectivos, 95,792% de los pesos lógicos), mientras que el resto de proyecciones se cuantizan a 8 bits afines (grupo 64) según la sensibilidad medida por capa, con redondeo por grupos usando una matriz de importancia calculada sobre 128 muestras. Un 0,441% de los pesos permanece en BF16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Procesamiento de imágenes: el checkpoint incluye el codificador de visión (1,697B parámetros).
- Decodificación especulativa mediante la cabeza de predicción multi-token (MTP) incluida en el checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está en formato MLX y requiere oMLX v0.8.6+, lo que permite ejecutar un MoE de 422B parámetros totales en hardware Apple con 242,9 GB de almacenamiento, aprovechando que solo 24,1B parámetros están activos por token.
- Asistentes multimodales de imagen y texto: al incluir el codificador de visión, el modelo puede procesar consultas que combinen imágenes y texto en un mismo flujo conversacional.
- Decodificación acelerada en producción: la cabeza MTP integrada permite generar varios tokens por paso de verificación, reduciendo la latencia en despliegues con oMLX.
- Evaluación de modelos frontier en investigación: el checkpoint cuantizado a 4,462 bits/peso efectivos facilita probar un MoE de 422B en entornos con menos memoria que el release original.
- Desarrollo de aplicaciones conversacionales multi-turno: la etiqueta conversational y la arquitectura MoE con 24,1B parámetros activos lo hacen adecuado para diálogos con requisitos de throughput moderados.
- Prototipado de pipelines de visión-lenguaje: el pipeline image-text-to-text permite construir demos de descripción de imágenes, VQA o extracción de información de documentos.
- Benchmarking de cuantización: útil para comparar la degradación de calidad de oQ4e frente al checkpoint BF16 original en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 242,9 GB / 226,2 GiB para el checkpoint completo (modelo de lenguaje 217,137 GiB, visión 3,161 GiB, MTP 5,900 GiB).
- VRAM/memoria unificada estimada: no disponible de forma explícita; el tamaño de pesos es 226,2 GiB, por lo que la memoria necesaria para inferencia será al menos de ese orden, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips de la serie M con memoria unificada); no se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el tamaño de pesos (226,2 GiB) excede la memoria de cualquier GPU de consumo convencional.
- Opciones de despliegue: oMLX v0.8.6 o superior (requisito obligatorio, con soporte Mistral 5 añadido en el PR jundot/omlx#6567). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp (este) | 422,1B / 24,1B | no disponible | MLX safetensors, 4,462 bits/peso | mistral-5-ecosystem-open-weight-license | Hugging Face (mlx-community) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | no disponible | checkpoint original Mistral | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere oMLX v0.8.6 o superior; versiones anteriores no pueden cargar el checkpoint.
- El formato MLX limita el despliegue a entornos Apple; no se indica compatibilidad con ecosistemas CUDA.
- La cuantización a 4,462 bits/peso efectivos puede introducir degradación de calidad frente al checkpoint BF16 original, aunque no se han publicado evaluaciones que lo cuantifiquen.
- El tamaño de pesos (226,2 GiB) exige hardware con memoria unificada de gran capacidad; no es ejecutable en GPU de consumo.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md para conocer las restricciones de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El recuento de parámetros del repo aparece marcado como no verificado en los metadatos de Hugging Face.
- No se han publicado benchmarks que permitan validar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Organización mlx-community: https://huggingface.co/mlx-community
- oMLX (repositorio): https://github.com/jundot/omlx
- oMLX releases: https://github.com/jundot/omlx/releases/latest
- PR de soporte Mistral 5: https://github.com/jundot/omlx/pull/6567
- Commit de cuantización oQ: https://github.com/jundot/omlx/commit/89611ae6
