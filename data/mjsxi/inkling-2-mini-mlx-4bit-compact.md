# mjsxi/Inkling-2-Mini-MLX-4bit-Compact

## Resumen

Inkling 2 Mini MLX 4-bit Compact es una conversión comunitaria del modelo Thinking Machines Inkling 2 Mini, cuantizada a 4 bits en formato mixto y optimizada para inferencia local en Apple Silicon mediante MLX-Serve. El modelo base es un MoE con arquitectura "looped" y capacidades multimodales (image-text-to-text), con 26.400 millones de parámetros totales y 3.400 millones activos según los datos del autor del modelo original.

La conversión, realizada por el usuario mjsxi, aplica una estrategia de cuantización heterogénea: preserva los expertos NVFP4 originales en las capas 0-19, recuantiza los expertos MXFP8 de las capas 20-23 a 4 bits afines con grupo de 64, y mantiene embeddings y cabeza de salida en 8 bits. El objetivo es reducir el uso de memoria sin degradar innecesariamente los pesos expertos originales. El resultado son 14,77 GiB de pesos principales (un 18,8 % menos que la versión original) y una tasa de acuerdo top-1 del 93,6 % con el modelo de referencia.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de ~26B con decodificación especulativa nativa en hardware Apple, ya que reporta 124,1 tokens/s de decodificación en un M5 Max con 128 GB de memoria unificada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE looped (transformer con rutas de expertos y arquitectura "inkling2_loop") |
| Parametros totales | 26.400 millones (según model card); 9.826.388.480 tensores reales en safetensors |
| Parametros activos | 3.400 millones (según model card) |
| Longitud de contexto | no disponible (el ejemplo de MLX-Serve usa --ctx-size 16384, valor configurable) |
| Tipos de cuantizacion | 4-bit mixto: NVFP4 nativo (capas 0-19), affine 4-bit grupo 64 (capas 20-23, atención), affine 8-bit grupo 64 (embeddings y cabeza de salida); torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 1.567 tensores en el índice principal |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con diseño "looped", en la que los expertos enrutados se distribuyen en capas con distintos formatos de precisión originales (NVFP4 en capas 0-19 y MXFP8 en capas 20-23). La conversión conserva la arquitectura, el tokenizador y la plantilla de chat del modelo original. Incluye una torre de visión en BF16 para entrada de imágenes y una cabeza de borrador nativa DSpark para decodificación especulativa, que se mantiene sin cambios y se verificó byte a byte idéntica a la del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Esta ficha es una conversión de pesos post-entrenamiento, no un fine-tune: los pesos NVFP4 se conservan literalmente y solo se recuantizan los bancos de expertos MXFP8 y las proyecciones de atención. La evaluación de fidelidad se realizó con el script oficial de KLD de MLX-Serve sobre 14.438 posiciones con teacher forcing y probabilidades top-20.

## Capacidades

- Generación de texto y razonamiento analítico, con soporte de etiquetas think según la arquitectura del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Ejecución de herramientas (tool calling) en escenarios analíticos: la evaluación del autor incluye 15 ensayos de ejecución analítica asistida por herramientas.
- Razonamiento multi-paso e interpretación de evidencia estadística precalculada.
- Descubrimiento abierto de mecanismos estadísticos (evaluado en 8 mecanismos sintéticos).
- Decodificación especulativa mediante la cabeza DSpark nativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de datos asistido por herramientas en local: el modelo puede ejecutar pipelines de análisis estadístico con llamadas a funciones, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Procesamiento de documentos con imágenes en Apple Silicon: al ser image-text-to-text, permite extraer y razonar sobre capturas, gráficos o formularios en un portátil o estación Mac.
- Asistente de investigación estadística: interpretación de evidencia precalculada y generación de conclusiones de negocio, con la advertencia de verificar cálculos de forma independiente.
- Prototipado de agentes multi-paso: la ventana de contexto configurable (16.384 tokens en el ejemplo) y el tool calling permiten cadenas de razonamiento con varias llamadas.
- Inferencia local de bajo coste: con 14,77 GiB de pesos principales cabe en equipos Apple con memoria unificada de 32 GB o más, útil para desarrollo sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización mixta frente al modelo original en tareas de razonamiento analítico.
- Despliegue de servicio local con MLX-Serve: el comando de ejemplo permite levantar un endpoint HTTP en 127.0.0.1 para integrarlo en herramientas internas.

## Benchmarks y rendimiento

| Metrica | Modelo original | Esta conversion |
|---|---:|---:|
| Pesos principales (GiB) | 18,18 | 14,77 |
| KLD medio vs. release | — | 0,0199 |
| Acuerdo top-1 | — | 93,6 % |
| Perplejidad | 5,509 | 5,589 |
| Cambio de PPL | — | +1,5 % |
| Decodificacion (tok/s, M5 Max) | 89,9 | 124,1 |
| Prefill (tok/s, M5 Max) | 640,0 | 714,5 |
| Ensayos analiticos completados | 65/75 (86,7 %) | 62/75 (82,7 %) |

Los datos de decodificación y prefill se midieron en un Apple M5 Max con 128 GB de memoria unificada y MLX-Serve v26.12.2, con media de tres prompts y mejor de tres ejecuciones por prompt. La diferencia en ensayos analíticos (4 puntos porcentuales) no es estadísticamente significativa (p = 0,4966). En el escenario de confusión, el original obtuvo 63,3 % frente al 16,7 % de esta conversión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 15,39 GiB para el directorio completo del modelo, incluyendo la cabeza de borrador y archivos auxiliares; 14,77 GiB de pesos principales.
- Cabe en equipos Apple Silicon con memoria unificada de 32 GB o superior, dejando margen para el contexto y el runtime.
- Hardware probado: Apple M5 Max con 128 GB de memoria unificada.
- GPUs dedicadas (A100, H100, RTX 4090): no validadas para este formato MLX; el modelo está orientado a Apple Silicon.
- Despliegue: MLX-Serve v26.12.2 (comando `mlx-serve --model ./Inkling-2-Mini-MLX-4bit-Compact --serve --host 127.0.0.1 --port 11234 --ctx-size 16384`) o la app de macOS de MLX-Serve.
- Latencia y throughput: 124,1 tok/s de decodificación y 714,5 tok/s de prefill en M5 Max con decodificación especulativa.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no validados para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini (original) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | safetensors BF16/NVFP4/MXFP8 | Referencia de fidelidad; 18,18 GiB de pesos principales |
| Inkling 2 Mini MLX 4-bit Compact (este) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | safetensors MLX 4-bit mixto | 14,77 GiB, 93,6 % de acuerdo top-1, 124,1 tok/s |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: KLD de 0,0199, perplejidad +1,5 % y 6,4 % de pérdida de acuerdo top-1 frente al original.
- El escenario de confusión estadística cae del 63,3 % al 16,7 %; el modelo no recupera de forma fiable relaciones retardadas o no lineales.
- Los cálculos estadísticos y las conclusiones de negocio deben verificarse de forma independiente.
- La evaluación analítica es un benchmark sintético pequeño y personalizado, no un leaderboard estandarizado.
- La calidad con entrada de imagen no ha sido validada de forma independiente para este pack.
- Solo se ha probado con MLX-Serve v26.12.2; la compatibilidad con otros motores es desconocida.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El rendimiento depende del hardware, la longitud de contexto y el comportamiento de la decodificación especulativa.
- Los ajustes recomendados (temperatura 1,0, top-p 1,0) difieren de los usados en las mediciones de fidelidad (temperatura 0,2, top-p 0,95), por lo que los resultados pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/Inkling-2-Mini-MLX-4bit-Compact
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Script de evaluación KLD: https://github.com/ddalcu/mlx-serve/blob/v26.12.2/tests/inkling2_kld.py
