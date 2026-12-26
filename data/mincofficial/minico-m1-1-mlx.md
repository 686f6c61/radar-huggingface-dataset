# Mincofficial/Minico-M1.1-MLX

## Resumen

Minico M1.1 MLX es la cuantización de 8 bits, publicada en formato MLX (safetensors), del modelo Minico-M1.1 del autor Mincofficial, pensada para ejecutarse en Apple silicon. La model card indica que el modelo base es un derivado modificado de LiquidAI/LFM2.5-350M, adaptado a través de Minico-M1-1105, con la familia LFM2 como referencia a nivel arquitectónico según los tags del repositorio. El repositorio pesa 0,4 GB, lo que lo sitúa en el rango de modelos pequeños aptos para portátiles con memoria unificada.

El modelo está orientado a generación de texto conversacional en inglés y soporta modo de razonamiento configurable: la model card muestra una llamada con `enable_thinking` desactivado, además de etiquetas de tipo reasoning y thinking en los metadatos. Está licenciado bajo LFM Open License v1.0 (etiquetada como "other" en Hugging Face), que permite uso comercial a organizaciones por debajo del umbral de ingresos estipulado.

Es relevante ahora porque facilita pruebas locales de razonamiento en Apple silicon con un único comando de `mlx-lm`, sin necesidad de GPUs dedicadas. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye benchmarks propios: remite al repositorio principal para métricas, límites y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia LFM2 (tag `lfm2`), derivada de LiquidAI/LFM2.5-350M vía Minico-M1-1105 |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX), según tag `8-bit` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; etiqueta `other` en Hugging Face), con `MODIFICATIONS.md` |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `safetensors`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2 y se describe como una versión modificada de LiquidAI/LFM2.5-350M, transitando por Minico-M1-1105. La información disponible no detalla el número de capas, la dimensión oculta, la naturaleza híbrida o estándar del bloque transformer ni el régimen de atención empleado, por lo que esos datos quedan como no disponibles.

Respecto al entrenamiento, la model card no documenta el volumen de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco detalla innovaciones técnicas específicas más allá de la existencia de un modo de razonamiento (thinking) y de la cuantización a 8 bits. Las métricas y detalles de entrenamiento se remiten al repositorio Minico-M1.1, donde se habrían medido con pesos de precisión completa.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento/thinking configurable mediante la opción `enable_thinking` del chat template.
- Razonamiento aritmético básico y problemas aritméticos de palabras, ilustrados en los ejemplos de la model card (descuentos porcentuales y expresiones aritméticas).
- Ejecución local en Apple silicon mediante la librería `mlx-lm`.
- Compatibilidad con el pipeline `text-generation` de Hugging Face.
- Soporte de cuantización 8-bit para reducir huella de memoria en memoria unificada.
- No se informa de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con `mlx_lm.generate` en Apple silicon y puede gestionar diálogos de texto en inglés sin conexión a servicios externos.
- Cálculo y explicación de problemas aritméticos sencillos: los ejemplos de la model card (descuentos porcentuales, orden de operaciones) muestran su uso como asistente para resolver y explicar operaciones básicas.
- Prototipado de aplicaciones de razonamiento en memoria unificada: con 0,4 GB de repositorio, cabe en portátiles Apple y permite iterar sobre prompts y chat templates sin preparar infraestructura GPU.
- Experimentación con modos de thinking: el parámetro `enable_thinking` permite comparar respuestas con y sin cadena de razonamiento en tareas educativas o de resolución de problemas.
- Fine-tuning y derivaciones sobre el modelo base: al ser una cuantización de Minico-M1.1, sirve como punto de partida cuantizado para pruebas de adaptación con técnicas compatibles con MLX.
- Evaluación comparativa de cuantizaciones: útil para medir diferencias de calidad entre los pesos de precisión completa y la versión 8-bit antes de decidir despliegues.
- Demos educativas de modelos pequeños en Apple silicon: adecuado para talleres y ejemplos de ejecución local con `mlx-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explícitamente al repositorio principal (Minico-M1.1) para las métricas, que se midieron con pesos de precisión completa y no con esta cuantización de 8 bits.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma directa; el repositorio ocupa 0,4 GB, por lo que el peso de los pesos en memoria será del orden de ese tamaño, más la memoria adicional para KV cache y activaciones según la longitud de contexto.
- Plataforma objetivo: Apple silicon (tags `apple-silicon`, `mlx`).
- GPU recomendadas: no disponible; no se indican modelos concretos de Apple.
- Compatibilidad con GPU de consumo: diseñado para ejecutarse en Apple silicon con memoria unificada; no se informa de compatibilidad con RTX u otras GPU en esta versión MLX.
- Opciones de despliegue: `mlx-lm` (instalación con `pip install mlx-lm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico-M1.1-MLX | no disponible | no disponible | Sin benchmarks propios; remite al repositorio principal | LFM Open License v1.0 | Hugging Face, formato MLX 8-bit |
| Minico-M1.1 (base) | no disponible | no disponible | Metodología de métricas en el repositorio principal; sin datos publicados aquí | LFM Open License v1.0 | Hugging Face, pesos de precisión completa |
| LiquidAI/LFM2.5-350M | No disponible en la información proporcionada | no disponible | no disponible | No disponible en la información proporcionada | Hugging Face |
| Minico-M1-1105 | no disponible | no disponible | no disponible | No disponible en la información proporcionada | Hugging Face |

La información disponible solo permite confirmar la relación de derivación entre estas versiones; no hay datos suficientes para una comparación cuantitativa de rendimiento entre ellas.

## Limitaciones y advertencias

- Idioma: el modelo está declarado únicamente para inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Benchmarks ausentes: no hay métricas publicadas para esta cuantización de 8 bits; las del modelo base se midieron con pesos de precisión completa y no son trasladables sin verificación.
- Riesgo de alucinación: no se documenta evaluación de fidelidad, por lo que las respuestas en razonamiento aritmético o factual deben validarse.
- Licencia: LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos estipulado; conviene revisar `LICENSE` y `MODIFICATIONS.md` antes de uso comercial.
- Adopción: 0 descargas y 0 likes en el momento de la consulta; el repositorio se creó y actualizó el mismo día, sin señales de validación por parte de la comunidad.
- Especificaciones incompletas: no se informan contexto máximo, número de parámetros, detalles de arquitectura ni límites de entrenamiento.
- Plataforma: la variante MLX está restringida a Apple silicon; para otros entornos debe usarse el repositorio principal Minico-M1.1.
- Sin evidencia de soporte de tool calling, agentes o multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mincofficial/Minico-M1.1-MLX
- Modelo base: https://huggingface.co/Mincofficial/Minico-M1.1
- Derivación intermedia: https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia: archivo `LICENSE` y `MODIFICATIONS.md` en el repositorio
