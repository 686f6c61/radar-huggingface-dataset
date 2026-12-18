# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI con 95,2B parámetros totales y 6,7B activos. El checkpoint ha sido producido por mlx-community mediante la herramienta oQ de oMLX, aplicando cuantización de precisión mixta directamente desde el checkpoint original de Mistral.

El modelo combina capas de atención lineal con compuerta (gated linear attention) y atención multi-query dispersa, enruta 512 expertos por capa MoE y acepta entradas de texto e imagen. Incluye el modelo de lenguaje, el codificador de visión y una cabeza de predicción multi-token (MTP). El checkpoint cuantizado ocupa 58,5 GB en disco, con una media efectiva de 4,667 bits por peso.

Su relevancia radica en que permite ejecutar un MoE multimodal de ~95B parámetros en hardware Apple Silicon mediante MLX, manteniendo los expertos enrutados en su formato nativo MXFP4 y cuantizando el resto de proyecciones según sensibilidad medida por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas de gated linear attention y sparse multi-query attention, más codificador de visión y cabeza MTP |
| Parametros totales | 95,2B (modelo base); 100,162B lógicos en el checkpoint cuantizado (incluye visión y MTP) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (93,264% de pesos), affine 8-bit grupo 64 (4,989%), BF16 (1,747%); media efectiva 4,667 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), cuantización oQ4e con MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos que combina dos tipos de atención: capas de atención lineal con compuerta y capas de atención multi-query dispersa. Cada capa MoE enruta 512 expertos, con 6,7B parámetros activos sobre 95,2B totales. El checkpoint incluye además un codificador de visión de 1,670B parámetros lógicos y una cabeza de predicción multi-token (MTP) de 3,300B parámetros lógicos, que permite decodificación especulativa.

La cuantización oQ4e, aplicada por mlx-community, mantiene los expertos enrutados en el formato nativo MXFP4 del release original (grupo 32), cuantiza el resto de proyecciones según sensibilidad medida por capa y redondea cada grupo con una matriz de importancia (128 muestras). El desglose de almacenamiento es: modelo de lenguaje 49,623 GiB, visión 3,110 GiB y cabeza MTP 1,690 GiB, para un total de 54,423 GiB (58,436 GB). No se han publicado datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales.
- Predicción multi-token (MTP) para decodificación especulativa, lo que puede acelerar la inferencia.
- Enrutamiento MoE con 512 expertos por capa, lo que permite activar solo 6,7B parámetros por token.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización oQ4e permiten ejecutar un MoE de ~95B parámetros en equipos con memoria unificada de 64 GB o superior, usando oMLX como runtime.
- Asistente multimodal conversacional: el modelo acepta imágenes y texto, por lo que puede gestionar consultas sobre capturas de pantalla, diagramas o documentos escaneados en un flujo de chat.
- Generación de código asistida con decodificación especulativa: la cabeza MTP incluida en el checkpoint permite acelerar la generación de tokens en tareas de código, reduciendo la latencia frente a decodificación autoregresiva estándar.
- Prototipado de investigación en MoE y cuantización: el checkpoint expone una mezcla de precisión (MXFP4, affine 8-bit, BF16) que sirve para estudiar el impacto de la cuantización selectiva por capa en modelos de gran escala.
- Evaluación de modelos multimodales en entornos sin GPU: al ejecutarse sobre MLX en Apple Silicon, permite realizar pruebas de calidad de visión y lenguaje sin depender de infraestructura CUDA.
- Despliegue de chat de contexto largo en local: aunque la longitud de contexto no está documentada, el modelo base está orientado a conversación y el checkpoint conserva la cabeza MTP, adecuado para aplicaciones de asistencia personal en escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 54,423 GiB (58,436 GB) en disco; para inferencia se necesita al menos esa cantidad de memoria más el overhead de activaciones, por lo que se recomienda un equipo con 64 GB de memoria unificada o más.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible con GPUs NVIDIA/AMD mediante MLX.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (RTX 4090 con 24 GB no es suficiente). En Apple Silicon de gama alta sí es viable.
- Opciones de despliegue: oMLX (requiere main en commit 89611ae o posterior; v0.8.6rc2 y anteriores no pueden cargarlo). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | MLX safetensors (oQ4e) | Hugging Face (mlx-community) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors original | Hugging Face (Mistral AI) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el checkpoint original de Mistral AI, del que este es una cuantización. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere oMLX main en el commit 89611ae o posterior; las versiones estables hasta v0.8.6rc2 no pueden cargar el modelo. Esto limita su uso en producción hasta que se publique una release compatible.
- Solo funciona con el runtime MLX, orientado a Apple Silicon; no es desplegable en GPUs NVIDIA ni en entornos CUDA estándar.
- La cuantización a 4,667 bits/peso media implica pérdida de precisión frente al checkpoint BF16 original; el impacto exacto en calidad no está documentado.
- No hay datos publicados de benchmarks, longitud de contexto, idiomas soportados ni sesgos conocidos.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y puede imponer restricciones de uso comercial; es necesario revisar LICENSE.md antes de desplegar en producción.
- Riesgo de alucinación: no evaluado en la información disponible.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- oQ / oMLX: https://github.com/jundot/omlx
- PR de soporte Mistral 5 en oMLX: https://github.com/jundot/omlx/pull/6567
- Commit mínimo de oMLX: https://github.com/jundot/omlx/commit/89611ae6
