# mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp es una cuantización mixta en formato MLX del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), un modelo de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos. Lo publica la comunidad mlx-community y está pensado para ejecutarse en Apple Silicon mediante MLX y oMLX, no en GPUs NVIDIA convencionales.

El checkpoint resultante ocupa 242,9 GB en disco (226,2 GiB) con una media efectiva de 4,462 bits por peso. Mantiene los expertos enrutados en el formato nativo MXFP4 del lanzamiento original, cuantiza el resto de proyecciones con precisión mixta guiada por sensibilidad de capa y redondeo con matriz de importancia, e incluye el modelo de lenguaje, el codificador de visión y la cabeza de predicción multi-token (MTP).

Es relevante porque permite probar un modelo multimodal de 422B en hardware de escritorio Apple con memoria unificada grande, algo imposible con cuantizaciones estándar de 8 o 16 bits. Requiere una versión de oMLX main posterior al commit 89611ae (v0.8.6 aún no publicada como estable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención lineal con compuerta (gated linear attention) y atención multi-query dispersa; 512 expertos por capa MoE |
| Parametros totales | 422,1B (modelo base); 435,472B lógicos en el checkpoint cuantizado (incluye visión y cabeza MTP) |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (95,792% de pesos), afín 8-bit grupo 64 (3,767%), BF16 (0,441%); media efectiva 4,462 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (cuantización oQ4e) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 422,1B de parámetros totales y 24,1B activos, que combina capas de atención lineal con compuerta y capas de atención multi-query dispersa. Cada capa MoE enruta entre 512 expertos. El checkpoint incluye tres componentes: el modelo de lenguaje (422,235B lógicos, 217,137 GiB), el codificador de visión (1,697B lógicos, 3,161 GiB) y la cabeza de predicción multi-token MTP (11,540B lógicos, 5,900 GiB).

La cuantización oQ4e se aplicó directamente desde el checkpoint original de Mistral. Los expertos enrutados se conservan en el formato nativo MXFP4 (grupo 32, 4,25 bits/peso efectivos, 206,391 GiB), mientras que las demás proyecciones se cuantizan a 8-bit afín con grupo 64 (8,50 bits/peso, 16,233 GiB) según la sensibilidad medida por capa, con redondeo basado en matriz de importancia calculada sobre 128 muestras. Una fracción mínima (1,919B lógicos, 0,441%) permanece en BF16. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala con 24,1B de parámetros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Predicción multi-token (MTP) para decodificación especulativa, lo que puede reducir la latencia de generación.
- Conversación multi-turno según la etiqueta conversational del repositorio.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo acepta texto e imágenes y puede ejecutarse en un Mac con memoria unificada suficiente (más de 256 GB), útil para prototipos de análisis de documentos o capturas sin depender de la nube.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia reproducible de oQ4e con MXFP4 nativo en expertos, permitiendo comparar calidad frente a otras cuantizaciones del mismo modelo base.
- Evaluación de decodificación especulativa con MTP: la cabeza MTP incluida permite medir ganancias de throughput en MLX frente a decodificación autoregresiva estándar.
- Generación de código asistida en entornos aislados: con 24,1B activos y contexto largo (no confirmado), puede integrarse en flujos de autocompletado o revisión de código en local, aunque la licencia debe revisarse antes de uso comercial.
- Análisis de imágenes técnicas: el codificador de visión permite describir diagramas, capturas o gráficos en pipelines internos de documentación.
- Experimentación con arquitecturas híbridas de atención: las capas de atención lineal con compuerta y la atención multi-query dispersa hacen del modelo un banco de pruebas para estudiar eficiencia de atención a gran escala.
- Servicio de chat conversacional en estación de trabajo: mediante oMLX se puede exponer una API local para aplicaciones internas con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 226,2 GiB en disco (242,9 GB); en ejecución se necesita al menos esa cantidad más overhead de KV cache y activaciones, por lo que se recomienda memoria unificada de 256 GB o superior.
- GPU recomendadas: Apple Silicon con memoria unificada grande (Mac Studio M3 Ultra de 256 GB o 512 GB). No está pensado para GPUs NVIDIA con MLX.
- Cabe en GPU de consumo: no en tarjetas convencionales de 24 GB o 48 GB; solo en configuraciones Apple de gama alta con memoria unificada.
- Opciones de despliegue: oMLX main en el commit 89611ae o posterior (v0.8.6rc2 y anteriores no pueden cargarlo); MLX como librería subyacente. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la inclusión de la cabeza MTP sugiere soporte de decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 422,1B / 24,1B (435,5B lógicos cuantizados) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | MLX, requiere oMLX main |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral |
| Otras cuantizaciones MLX del mismo modelo | 422,1B / 24,1B | no disponible | no disponible | igual que el base | no disponibles en la información |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere oMLX main en el commit 89611ae o posterior; las versiones v0.8.6rc2 y anteriores no pueden cargar el modelo.
- Tamaño muy elevado (226,2 GiB en disco): inviable en la mayoría de equipos; solo apto para Apple Silicon con memoria unificada de 256 GB o más.
- La cuantización a 4,462 bits/peso puede degradar la calidad respecto al checkpoint original, especialmente en tareas sensibles a precisión numérica.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no hay datos publicados de evaluación que permitan acotarlo.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificarlo.
- Al ser una cuantización comunitaria (mlx-community), no cuenta con el respaldo oficial de Mistral.
- El recuento de parámetros del repositorio no está verificado; las cifras de tamaño se basan en la model card del autor de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- oMLX (repositorio): https://github.com/jundot/omlx
- Pull request de soporte Mistral 5 en oMLX: https://github.com/jundot/omlx/pull/6567
- Commit mínimo requerido: https://github.com/jundot/omlx/commit/89611ae6
