# Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de tipo imagen-texto a texto, desarrollado originalmente por Mistral AI y publicado como checkpoint abierto bajo la familia de licencias Mistral 5. La variante que nos ocupa es una conversión a formato MLX realizada por el usuario Hygaard, diseñada específicamente para ejecutarse en Apple Silicon, en concreto en equipos Mac Studio con 256 GB de memoria unificada.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, lo que permite un equilibrio entre capacidad de razonamiento y coste computacional por inferencia. Incluye capacidades de visión, decodificación especulativa mediante MTP (multi-token prediction) y una ventana de contexto amplia, orientada a tareas complejas de razonamiento y procesamiento de documentos.

Esta conversión concreta aplica cuantización mixta: convierte selectivamente los expertos enrutados del formato original MXFP4 a 3 bits, reduciendo el tamaño del checkpoint de 240,5 GiB a 219,9 GiB para dejar espacio a la caché KV en un Mac Studio de 256 GB. El resto de componentes, incluidos visión y MTP, permanecen en su precisión original. Es una versión experimental que requiere un cargador MLX personalizado no incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia Mistral 5 |
| Parametros totales | 422B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 24B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta: expertos enrutados MXFP4 convertidos a 3 bits; resto en precisión original |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (mixed-precision) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE de la familia Mistral 5, con 422.000 millones de parámetros totales y 24.000 millones activos por token. La arquitectura incorpora capacidades de visión (pipeline image-text-to-text) y decodificación especulativa mediante MTP (multi-token prediction), una técnica que permite predecir varios tokens por paso de inferencia para acelerar la generación.

Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. La conversión MLX realizada por Hygaard no modifica la arquitectura, sino únicamente la precisión de los pesos: los expertos enrutados en formato MXFP4 se convierten selectivamente a 3 bits, mientras que el resto de componentes (visión, MTP y demás capas) mantienen su precisión original. Esta cuantización mixta requiere un cargador MLX personalizado que no se incluye en el repositorio.

## Capacidades

- Generación de texto y razonamiento complejo con 24B parámetros activos por token.
- Procesamiento multimodal de imágenes y texto (pipeline image-text-to-text).
- Decodificación especulativa mediante MTP para acelerar la generación.
- Capacidades multilingües: no detalladas en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de alta gama: el modelo está diseñado para ejecutarse en un Mac Studio de 256 GB de memoria unificada, permitiendo despliegue local sin GPU dedicada para equipos con esta configuración.
- Análisis de documentos con imágenes: gracias a su pipeline image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extracción de información y resumen.
- Razonamiento de largo contexto en local: la ventana de contexto amplia (valor no disponible) permite mantener conversaciones extensas o analizar documentos largos sin salir del entorno local.
- Prototipado de aplicaciones multimodales: investigadores que necesiten evaluar un modelo MoE de gran escala en Apple Silicon pueden usar esta conversión para experimentar sin infraestructura en la nube.
- Generación asistida con decodificación especulativa: el soporte de MTP permite acelerar la generación en escenarios de latencia crítica, como asistentes interactivos.
- Investigación en cuantización mixta: esta conversión sirve como referencia experimental para estudiar el impacto de cuantizar selectivamente expertos MoE a 3 bits en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 219,9 GiB en disco; se requiere un equipo con al menos 256 GB de memoria unificada para dejar espacio a la caché KV.
- GPU recomendadas: Apple Silicon de gama alta, específicamente Mac Studio con 256 GB de memoria unificada; el autor menciona pruebas en un M5 Ultra.
- Cabe en consumer GPU: no; 219,9 GiB excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: MLX (librería mlx) con un cargador personalizado no incluido en el repositorio. El autor recomienda alternativamente la versión oQ4e con MTP de mlx-community junto con el parche de oMLX PR #6626.
- Latencia y throughput: no disponibles. El autor reporta que el parche de oMLX reduce el footprint en memoria de 227,47 GiB a 197,06 GiB en un M5 Ultra, dejando más espacio para la caché KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-256GB (esta ficha) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, checkpoint original |
| mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX oQ4e |

## Limitaciones y advertencias

- Pesos experimentales: el autor indica explícitamente que son pesos experimentales y requieren un motor MLX personalizado con su propio cargador, que no se incluye en el repositorio.
- El autor recomienda no usar esta conversión en un Mac Studio de 256 GB y optar por la versión oQ4e de mlx-community con el parche de oMLX PR #6626, que reduce el footprint a 197,06 GiB.
- La cuantización selectiva de expertos a 3 bits puede degradar la calidad de salida; no se han publicado evaluaciones de calidad en la información disponible.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar los términos del archivo LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.

## Enlaces

- [Hugging Face: Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB](https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB)
- [Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- [Checkpoint original de Mistral (revisión 9f04c09)](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a)
- [mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp](https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp)
- [oMLX PR #6626](https://github.com/jundot/omlx/pull/6626)
- [Licencia (LICENSE.md)](./LICENSE.md)
