# McG-221/Swift-Qwen4-35B-A3B-LiberShift-oQ8e-fp16-mtp

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-oQ8e-fp16-mtp es una conversión a MLX, para Apple Silicon, del modelo `akumaburn/Swift-Qwen4-35B-A3B-LiberShift`, una variante afinada de la familia Qwen4 en configuración MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token (según la nomenclatura 35B-A3B). El autor de esta ficha, McG-221, publica el modelo en formato `oQ8e` con pesos en safetensors y cabecera MTP (multi-token prediction), pensado para ejecutarse con `mlx-vlm` en equipos con chips de Apple.

El aspecto más relevante de esta publicación es su enfoque en el modo de razonamiento: el modelo está entrenado con `reasoning_effort="xhigh"` y, según la model card, los pesos anteriores dejaban de funcionar en ese modo, con 29 rechazos reales por cada 100 peticiones frente a 2 en esta versión. Es decir, se trata de un ajuste orientado a reducir las negativas del modelo cuando se activa el razonamiento extendido.

La ficha se basa exclusivamente en los metadatos y el README públicos del repositorio. La información sobre arquitectura interna, datos de entrenamiento, benchmarks y licencia no está publicada, por lo que se indica como "no disponible" en cada apartado correspondiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`); detalles internos no disponibles |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit, formato `oQ8e` (según tags y README) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, librería `mlx`) |
| Tamaño del repositorio | 30,4 GB |
| Modelo base | `akumaburn/Swift-Qwen4-35B-A3B-LiberShift` |
| Cabecera adicional | MTP (multi-token prediction, según el nombre) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del nombre del repositorio. Esta configuración permite una inferencia mucho más barata que un modelo denso del mismo tamaño, a costa de una huella de memoria cercana al total de parámetros en cuantización de 8 bits.

La conversión a MLX está documentada por el autor: se ha generado una versión cuantizada en `oQ8e` que funciona con `mlx-vlm` en Apple Silicon. El nombre incluye `fp16`, lo que sugiere que algunas capas o componentes (probablemente los de mayor sensibilidad) se mantienen en precisión de 16 bits. También incorpora una cabecera MTP, técnica de predicción multi-token que puede acelerar la decodificación especulativa.

El ajuste de razonamiento es la innovación declarada: el modelo base fue entrenado con `reasoning_effort="xhigh"` y esta versión "refit" (reajustada) corrige un comportamiento de los pesos anteriores, que fallaban en ese modo. La model card cuantifica la mejora: 29 rechazos reales por cada 100 con razonamiento activado, frente a 2 con esta versión. No se publican detalles sobre el conjunto de datos, el número de tokens de entrenamiento, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento extendido, con un modo `reasoning_effort="xhigh"` específicamente entrenado y reajustado.
- Razonamiento multi-paso y resolución de problemas complejos, gracias al modo de razonamiento de alto esfuerzo.
- Decodificación especulativa mediante la cabecera MTP incluida en el nombre del modelo.
- Ejecución nativa en Apple Silicon mediante MLX y la librería `mlx-vlm`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no documentado en la información disponible.
- Capacidades de visión, audio o multimodal: no documentadas; `mlx-vlm` sugiere soporte potencial de visión, pero no se confirma.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo puede ejecutarse en un Apple Silicon con `mlx-vlm` y la cuantización `oQ8e`, ofreciendo un asistente de razonamiento de 35B totales y 3B activos sin depender de la nube. Es adecuado porque el tamaño activo reduce la latencia y la memoria de trabajo.
- Tareas de análisis y resolución de problemas complejos en local: el modo `reasoning_effort="xhigh"` está entrenado y reajustado para este escenario, con una tasa de rechazo declarada de 2 por cada 100 frente a 29 en la versión anterior.
- Prototipado de aplicaciones de IA en Mac sin GPU NVIDIA: al estar en formato MLX, permite a desarrolladores en macOS integrar el modelo en aplicaciones con `mlx-vlm`, algo no posible con pesos solo CUDA.
- Evaluación de modelos MoE en entornos de investigación con recursos limitados: la relación 35B/3B activos permite estudiar el comportamiento MoE y el razonamiento extendido en una máquina de escritorio.
- Generación de texto con memoria de contexto larga si el modelo base lo soporta: conviene verificar la longitud de contexto del modelo base, no disponible en esta ficha.
- Uso como base para re-cuantizaciones o conversiones a otros formatos: los pesos safetensors y la estructura MLX permiten derivar versiones GGUF u otras si el licenciamiento lo permite (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es la tasa de rechazo en modo razonamiento: 2 por cada 100 peticiones con esta versión frente a 29 por cada 100 con los pesos anteriores.

| Métrica | Valor |
|---|---|
| Rechazos reales en modo razonamiento (versión actual) | 2 por cada 100 |
| Rechazos reales en modo razonamiento (pesos anteriores) | 29 por cada 100 |
| MMLU, HumanEval, GSM8K y similares | No disponibles |

## Requisitos de hardware

- VRAM/VRAM unificada estimada para inferencia: el repositorio ocupa 30,4 GB, por lo que se necesitan al menos ~32 GB de memoria unificada en Apple Silicon para cargar los pesos completos en `oQ8e` con `mlx-vlm`; la memoria de trabajo efectiva es menor que un modelo denso gracias a los 3B activos.
- GPU recomendadas: Apple Silicon de la gama M2/M3/M4 Pro, Max o Ultra; no aplica para GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? En Apple Silicon con 32 GB o más de memoria unificada, sí; en GPU NVIDIA de consumo no se ha documentado soporte con este formato.
- Opciones de despliegue: `mlx-vlm` es la opción indicada por el autor; vLLM, llama.cpp, Ollama o TGI no están documentados para estos pesos.
- Latencia y throughput: no disponibles. La inclusión de cabecera MTP sugiere uso de decodificación especulativa para mejorar el throughput, aunque no se publican cifras.

## Comparativa con modelos similares

No hay información suficiente para comparar con profundidad. Se compara con alternativas de la misma familia y tamaño, basándose solo en los datos disponibles (nomenclatura y formato), no en benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-oQ8e-fp16-mtp (este) | 35B totales / 3B activos | No disponible | No disponible | MLX, safetensors, oQ8e | Reajuste de razonamiento; 2 rechazos por 100 |
| `akumaburn/Swift-Qwen4-35B-A3B-LiberShift` | 35B totales / 3B activos (según nombre) | No disponible | No disponible | No disponible | Modelo base; 29 rechazos por 100 según el README |
| Otros Qwen4 MoE de 35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo afinado a partir de Qwen4, hereda los sesgos del modelo base, que no se documentan.
- Riesgo de alucinación: no cuantificado; el modo de razonamiento extendido no elimina el riesgo de alucinación en un modelo de 35B totales.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas no están documentados, lo que impide garantizar el comportamiento en tareas con ventanas largas o en castellano.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `akumaburn/Swift-Qwen4-35B-A3B-LiberShift` antes de usarlo en producción.
- Popularidad y soporte: 0 descargas y 0 likes; el repo es muy reciente (creado el 2026-12-26), por lo que la validación por parte de la comunidad es mínima.
- Compatibilidad restringida a Apple Silicon: el formato `oQ8e` de MLX no se puede cargar directamente en llama.cpp, vLLM o TGI; habría que reconvertir.
- El nombre incluye `mtp`; si la cabecera MTP no se usa correctamente en `mlx-vlm`, puede haber degradación de rendimiento o errores de carga.
- El aviso de la model card sobre los "29 rechazos reales por 100" sugiere que el comportamiento en modo razonamiento fue inestable en versiones previas; conviene validar su tasa de rechazo en el uso real.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Swift-Qwen4-35B-A3B-LiberShift-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Librería MLX: https://github.com/ml-explore/mlx
- `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
