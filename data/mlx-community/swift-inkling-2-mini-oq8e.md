# mlx-community/Swift-Inkling-2-Mini-oQ8e

## Resumen

Swift-Inkling-2-Mini-oQ8e es una versión cuantizada del modelo Inkling-2-Mini, publicada por la comunidad mlx-community para su ejecución en el framework MLX de Apple (Apple Silicon). El checkpoint contiene 26.388 millones de parámetros en el modelo de lenguaje y 318 millones adicionales en un módulo de visión, lo que sitúa el total lógico en 26.707 millones de parámetros. La cuantización emplea la técnica oQ (oMLX v0.8.5), que aplica precisión mixta por tensor en lugar de un único esquema uniforme.

El resultado es un checkpoint de 18,8 GB con una media efectiva de 5,619 bits por peso, muy por debajo de los 16 bits de un modelo BF16 completo. La distribución combina NVFP4 de grupo 16 para el 76,3 % de los pesos, MXFP8 de grupo 32 para el 15,3 %, affine 8-bit de grupo 64 para el 5,9 % y una pequeña fracción en BF16 y FP32. Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~26B en hardware Apple con memoria unificada, sin renunciar a una calidad cercana a la del modelo original.

La información pública es escasa: no se especifican licencia, idiomas ni pipeline, y el repositorio no incluye model card del modelo base. Esta ficha se limita a los datos verificables del checkpoint cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tag `inkling2_loop`; detalles no disponibles) |
| Parámetros totales | 26.707.000.000 (26,388B LM + 0,318B visión) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ mixta: NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupo 64, BF16, FP32 (media 5,619 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo multimodal con un tronco de lenguaje de 26.388B parámetros y un codificador de visión de 0,318B. El tag `inkling2_loop` sugiere algún tipo de mecanismo recurrente o de bucle en la arquitectura, pero no se dispone de documentación que lo confirme. No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable de esta publicación es la cuantización oQ de oMLX v0.8.5, que asigna formatos de precisión distintos según la sensibilidad de cada tensor: los pesos más tolerantes van en NVFP4 (4,50 bits efectivos), mientras que capas críticas se mantienen en MXFP8 (8,25 bits), affine 8-bit (8,50 bits) o incluso BF16/FP32. El modelo fue re-cuantizado el 2026-12-06; el autor recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento de propósito general, a partir de un tronco de 26B parámetros.
- Procesamiento de imágenes mediante el módulo de visión de 0,318B parámetros (multimodalidad imagen-texto).
- Posible soporte de tool calling y flujos agénticos: no confirmado en la documentación disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 18,8 GB cabe en equipos con 32 GB o más de RAM unificada, lo que permite ejecutar un modelo multimodal de ~26B sin GPU dedicada.
- Asistentes de escritorio con entrada visual: el módulo de visión permite procesar capturas de pantalla o documentos escaneados junto con texto en una sola pasada.
- Prototipado rápido de aplicaciones MLX: al estar en formato safetensors nativo de MLX, se integra directamente en proyectos Swift o Python sobre el framework de Apple.
- Investigación sobre cuantización mixta: sirve como referencia práctica para comparar la calidad de oQ frente a cuantizaciones uniformes de 4 y 8 bits.
- Procesamiento de documentos con contexto largo: adecuado si el modelo base soporta ventanas amplias (dato no confirmado), para resumir o extraer información de PDFs e imágenes.
- Evaluación comparativa de checkpoints: útil para medir el impacto de la precisión mixta en tareas de razonamiento y visión frente al modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 18,8 GB solo para los pesos; con overhead de ejecución y KV cache, se recomienda un mínimo de 24-32 GB de memoria unificada.
- Hardware recomendado: chips Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con 32 GB o más.
- No está pensado para GPU NVIDIA o AMD: el formato es MLX, no GGUF ni CUDA.
- Despliegue: framework MLX (mlx-lm / mlx-swift); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-oQ8e | 26,7B | no disponible | oQ mixta 5,619 bits | no disponible | safetensors MLX |
| Modelo base Inkling-2-Mini (BF16) | ~26,7B | no disponible | 16 bits | no disponible | no disponible |
| Cuantizaciones MLX uniformes 4-bit de la familia | ~26,7B | no disponible | 4 bits | no disponible | safetensors MLX |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización a 5,619 bits medios introduce pérdida de calidad respecto al modelo BF16, especialmente en tareas de precisión numérica o razonamiento largo.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no puede acotarse.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor del modelo base.
- Idiomas soportados desconocidos; no se recomienda asumir un rendimiento óptimo en castellano.
- Exclusivo para MLX: no ejecutable en CUDA, ROCm ni CPU convencional sin conversión previa.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes de calidad independientes.
- El autor advierte de que versiones anteriores a la re-cuantización del 2026-12-06 deben descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Swift-Inkling-2-Mini-oQ8e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
