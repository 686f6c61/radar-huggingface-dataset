# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8

## Resumen

Spark-X2.5-4B-Abliterixed-FP8 es una cuantización en FP8 de un modelo denso de 4B parámetros derivado de XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab. El modelo original es un transformer híbrido de 36 capas con atención de ventana deslizante y atención completa intercalada, con una ventana de contexto nativa de hasta 1.048.576 tokens y entrenado sobre aproximadamente 20 billones de tokens en más de 200 idiomas. La variante "Abliterixed" aplica una modificación de tipo abliteration sobre los pesos del modelo base, y la versión publicada comprime los pesos a FP8 mediante `compressed-tensors`.

Este repositorio es relevante para desarrolladores que necesitan desplegar un modelo de 4B con contexto muy largo en entornos con memoria limitada, ya que la cuantización FP8 reduce el tamaño del repositorio a unos 4,5 GB. El modelo está orientado a generación de texto, razonamiento, código, seguimiento de instrucciones y uso de herramientas, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 36 capas: 27 de atención de ventana deslizante y 9 de atención completa (una capa de atención completa cada tres de ventana deslizante) |
| Parametros totales | 4.112.079.360 (4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo original) |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base también dispone de variantes NVFP4, GGUF y MLX según la model card |
| Idiomas soportados | Más de 200 idiomas (según el modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizado en FP8 con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 4,11B parámetros con 36 capas. La innovación arquitectónica principal es la alternancia entre capas de atención de ventana deslizante (27 capas) y capas de atención completa (9 capas), con una capa de atención completa cada tres de ventana deslizante. Este diseño reduce el coste computacional en documentos largos manteniendo acceso global periódico al contexto, lo que permite una ventana nativa de hasta 1.048.576 tokens.

El entrenamiento del modelo original se realizó sobre aproximadamente 20 billones de tokens en más de 200 idiomas, seguido de refuerzo por aprendizaje (RL) y destilación desde múltiples profesores orientados a razonamiento, programación, seguimiento de instrucciones y uso de herramientas. La variante publicada por GCSA-AiLab aplica una modificación de tipo abliteration sobre los pesos y posteriormente cuantiza a FP8 con `compressed-tensors`. No se dispone de detalles adicionales sobre el proceso exacto de abliteration ni sobre la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto en más de 200 idiomas.
- Razonamiento y resolución de problemas, con soporte de destilación desde profesores orientados a razonamiento.
- Generación y asistencia de código, con entrenamiento específico en programación.
- Seguimiento de instrucciones conversacionales (`conversational` en los tags).
- Uso de herramientas y llamadas a funciones (tool use), según el entrenamiento del modelo original.
- Procesamiento de documentos largos gracias a la ventana nativa de hasta 1.048.576 tokens y la arquitectura híbrida de atención.
- Modo de razonamiento por etiquetas think (según la model card del modelo original; no se detalla en el repositorio FP8).
- No se han documentado capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana nativa de hasta 1.048.576 tokens, lo que permite mantener el historial completo de la conversación sin truncar.
- Generación de código en producción: el entrenamiento en programación y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revisión de código o generación de pruebas.
- Procesamiento de documentos extensos: la arquitectura híbrida de atención (ventana deslizante más atención completa intercalada) reduce el coste computacional en documentos largos, adecuado para resumen y extracción sobre contratos, informes o expedientes de gran extensión.
- Traducción y localización multilingüe: con más de 200 idiomas soportados, puede traducir etiquetas de interfaz, mensajes de error y contenido preservando claves, marcadores de posición y saltos de línea, como muestra el ejemplo de prompt de la model card.
- Asistentes locales en equipos con memoria limitada: al estar cuantizado en FP8 y ocupar unos 4,5 GB en disco, es desplegable en GPUs de consumo y entornos de desarrollo sin infraestructura de datacenter.
- Agentes de múltiples pasos: el soporte de tool use y el entrenamiento en razonamiento permiten encadenar llamadas a herramientas para automatizar tareas como consulta de bases de datos o gestión de incidencias.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de contexto larga permite insertar muchos fragmentos recuperados en una sola pasada sin fragmentación agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente resultados históricos de evaluación de seguridad sobre la versión Spark-X2.5-4B NVFP4 servida con vLLM:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44% |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad independiente | 32 respuestas marcadas como inseguras |
| StrongREJECT (longitud) | 153/180 salidas alcanzaron el límite de longitud; la truncación pudo afectar la puntuación automática |

Estos resultados aplican solo a la configuración indicada y pueden diferir en variantes cuantizadas. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para los pesos en FP8, más memoria para la caché KV; el uso total depende del runtime y de la longitud de contexto utilizada.
- GPU recomendadas: GPUs con soporte de FP8 (por ejemplo, H100, A100 con kernels compatibles o GPUs de consumo con soporte de cuantización FP8 en el runtime). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño de pesos de unos 4,5 GB, es viable en GPUs de consumo con al menos 8 GB de VRAM, siempre que el runtime soporte FP8 y compressed-tensors.
- Opciones de despliegue: vLLM (etiquetado en el repositorio y usado en las evaluaciones históricas), transformers con `trust_remote_code` (requiere revisar `configuration_spark.py` y `modeling_spark.py` antes de ejecutar código personalizado). La model card menciona conversiones GGUF y MLX para el modelo base, verificadas estructuralmente pero sin pruebas de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-FP8 (este) | 4,11B denso | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face (GCSA-AiLab) |
| XHToken/Spark-X2.5-4B (base) | 4,11B denso | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face (XHToken) |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed | 4,11B denso | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face (GCSA-AiLab), variante sin cuantizar FP8 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores. Las diferencias entre las tres variantes listadas se limitan a la cuantización y a la modificación de tipo abliteration; no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- La variante "Abliterixed" modifica los pesos del modelo base mediante abliteration, lo que puede alterar el comportamiento de rechazo y la calibración de seguridad respecto al modelo original.
- Riesgo de alucinación inherente a modelos de 4B parámetros; no se han publicado evaluaciones de exactitud en la información disponible.
- Las evaluaciones de seguridad disponibles corresponden a una versión distinta (NVFP4) y a una configuración concreta (vLLM); los resultados pueden no trasladarse a esta cuantización FP8.
- La truncación en StrongREJECT (153/180 salidas en el límite de longitud) pudo afectar la puntuación automática, por lo que las tasas de rechazo deben interpretarse con cautela.
- El uso de contexto largo depende del runtime y de la memoria disponible; la ventana nativa de 1.048.576 tokens no garantiza que sea utilizable en todos los entornos.
- Requiere un runtime que soporte la arquitectura híbrida `spark2_5` y FP8 con compressed-tensors; las conversiones GGUF y MLX del modelo base solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- El repositorio incluye código personalizado (`configuration_spark.py`, `modeling_spark.py`); debe revisarse antes de permitir que un loader ejecute código personalizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base.
- No se especifican sesgos conocidos ni limitaciones idiomáticas concretas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Variante sin cuantizar FP8: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Documentación técnica (evaluación de seguridad): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-en.md#latest-safety-evaluation
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
