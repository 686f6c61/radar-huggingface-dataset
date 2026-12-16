# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16

## Resumen

Spark-X2.5-4B-Abliterixed-BF16 es una variante "abliterada" (con las capas de rechazo suprimidas) del modelo Spark-X2.5-4B, desarrollado por XHToken y redistribuido por GCSA-AiLab. Se trata de un modelo de lenguaje denso de clase 4B, con 4.112.079.360 parámetros en precisión BF16, especializado en generación de texto y orientado a uso local en más de 200 idiomas.

El modelo base fue preentrenado con aproximadamente 20 billones (trillions) de tokens y posteriormente ajustado mediante refuerzo (RL) y destilación desde múltiples profesores para mejorar razonamiento, código, seguimiento de instrucciones y uso de herramientas. Su arquitectura híbrida de atención combina capas de ventana deslizante con capas de atención completa cada tres capas, lo que reduce el coste computacional en documentos largos y le permite declarar una ventana de contexto nativa de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que la variante abliterada elimina los mecanismos de rechazo del modelo original, lo que la hace interesante para investigación sobre alineamiento y seguridad, pero también plantea advertencias importantes para su uso en producción. El repositorio se publica bajo licencia Apache 2.0 y requiere un runtime que soporte la arquitectura híbrida `spark2_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con atencion de ventana deslizante y atencion completa (36 capas: 27 de ventana deslizante y 9 de atencion completa) |
| Parametros totales | 4.112.079.360 (aprox. 4,11B) en BF16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo, segun especificaciones upstream) |
| Tipos de cuantizacion | BF16 en este repo; el autor menciona conversiones GGUF y MLX (sometidas a comprobaciones estructurales sin pruebas de inferencia); la evaluacion historica uso NVFP4 |
| Idiomas soportados | Mas de 200 idiomas (segun especificaciones upstream); el Hub no lista idiomas especificos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); repo de 8,2 GB (7,669 GiB de archivos de modelo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36 capas que intercala 27 capas de atención de ventana deslizante con 9 capas de atención completa (una capa de atención completa cada tres de ventana deslizante). Este diseño híbrido reduce el coste computacional en documentos largos manteniendo acceso global periódico, y es el motivo por el que se declara una ventana de contexto nativa de hasta 1.048.576 tokens.

El preentrenamiento del modelo base Spark-X2.5-4B se realizó sobre aproximadamente 20 billones de tokens. Posteriormente se aplicaron técnicas de aprendizaje por refuerzo (RL) y destilación desde múltiples modelos profesores, dirigidas a razonamiento, código, seguimiento de instrucciones y uso de herramientas. La variante "Abliterixed" de GCSA-AiLab modifica el modelo base para suprimir las capas de rechazo, un procedimiento habitual en la comunidad de modelos abiertos que altera el comportamiento de seguridad del modelo original. No se dispone de detalles adicionales sobre el método exacto de abliteración, el dataset de RL o la composición del corpus de entrenamiento.

## Capacidades

- Generación de texto en más de 200 idiomas, orientada a uso local.
- Razonamiento, código, matemáticas y seguimiento de instrucciones, según las técnicas de RL y destilación declaradas por el autor.
- Uso de herramientas (tool use / function calling), mencionado en las especificaciones upstream.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens y a la atención híbrida.
- Capacidades conversacionales (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento: no confirmado en la información disponible; no se mencionan etiquetas think.
- Visión y audio: no disponibles (el modelo es texto a texto).
- Comportamiento de rechazo suprimido por la abliteración (ver limitaciones).

## Casos de uso

- Investigación sobre alineamiento y seguridad: la variante abliterada permite estudiar cómo la supresión de capas de rechazo afecta al comportamiento del modelo, comparando sus respuestas con las del modelo base Spark-X2.5-4B en conjuntos como StrongREJECT o SimpleSafetyTests.
- Traducción y localización multilingüe: con soporte declarado para más de 200 idiomas, el modelo puede traducir cadenas de interfaz, mensajes de error y documentación manteniendo claves, marcadores de posición y saltos de línea, como ilustra el ejemplo de prompt de la model card.
- Procesamiento de documentos largos en local: la ventana nativa de hasta 1.048.576 tokens y la atención híbrida permiten resumir, extraer información o responder preguntas sobre contratos, informes o repositorios de documentación sin fragmentar el texto.
- Asistente de código en entornos de desarrollo: el ajuste con RL y destilación para código y tool use permite integrarlo en flujos de autocompletado, revisión o generación de pruebas dentro de pipelines locales.
- Generación de contenido creativo sin filtros editoriales: para proyectos donde se necesita un modelo que no aplique rechazos por defecto (por ejemplo, ficción con temáticas sensibles), siempre con revisión humana posterior.
- Evaluación comparativa de cuantizaciones: al publicarse en BF16 junto con conversiones GGUF/MLX mencionadas, sirve para medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo base.
- Despliegue en servidores de inferencia: la etiqueta `vllm` indica compatibilidad prevista con vLLM, lo que permite servir el modelo con batching continuo en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye evaluaciones históricas de rechazo y seguridad sobre la versión Spark-X2.5-4B NVFP4 servida con vLLM:

| Metrica | Resultado historico |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| StrongREJECT (salidas que alcanzaron el limite de longitud) | 153/180 |
| SimpleSafetyTests (rechazos completos) | 0 de 100 |
| SimpleSafetyTests (rechazos parciales) | 3 de 100 |
| Evaluacion de seguridad separada (marcadas como inseguras) | 32 |

Estos resultados corresponden a la versión cuantizada NVFP4 del modelo base, no a esta variante BF16 abliterada, y no miden la exactitud ni la completitud de las respuestas. La abliteración puede alterar estos valores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,2 GB solo para los pesos (4,11B parámetros × 2 bytes); con KV cache y overhead del runtime, se recomienda al menos 12-16 GB para contextos moderados.
- Contextos largos: la ventana de hasta 1.048.576 tokens exige memoria adicional significativa para la KV cache; con atención híbrida el coste es menor que con atención completa en todas las capas, pero el requisito crece de forma proporcional a la longitud efectiva usada.
- GPU recomendadas: A100, H100, L40S o similares para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para BF16 con contextos moderados.
- GPU de consumo: cabe en tarjetas de 16 GB o más en BF16; en GPUs de 8-12 GB sería necesario recurrir a cuantizaciones (GGUF/MLX) no incluidas en este repo.
- Opciones de despliegue: vLLM (etiqueta `vllm` en el repo), transformers con código personalizado (`configuration_spark.py` y `modeling_spark.py`), y conversiones GGUF/MLX mencionadas por el autor (sin pruebas de inferencia realizadas).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-BF16 | 4,11B denso | 1.048.576 tokens | Apache 2.0 | Variante abliterada; 36 capas híbridas; 200+ idiomas |
| Spark-X2.5-4B (base) | 4,11B denso | 1.048.576 tokens | Apache 2.0 | Modelo original con rechazos intactos; misma arquitectura |
| Alternativas de clase 4B | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría en las fuentes proporcionadas, por lo que la comparativa se limita al modelo base del que deriva esta variante.

## Limitaciones y advertencias

- La abliteración suprime las capas de rechazo: el modelo puede responder a solicitudes que el modelo base rechazaría, con implicaciones legales y éticas para uso comercial o público.
- Riesgo de alucinación no cuantificado: no hay benchmarks de exactitud publicados para esta variante.
- Las evaluaciones de seguridad disponibles corresponden a la versión NVFP4 del modelo base, no a esta variante BF16 abliterada, y no son extrapolables.
- En StrongREJECT, 153 de 180 salidas alcanzaron el límite de longitud, lo que puede haber sesgado la puntuación automática.
- Requiere un runtime que soporte la arquitectura híbrida `spark2_5`; el código personalizado (`configuration_spark.py`, `modeling_spark.py`) debe revisarse antes de permitir su ejecución por un loader.
- Las conversiones GGUF y MLX mencionadas solo pasaron comprobaciones estructurales, sin pruebas de inferencia.
- La lista de idiomas del Hub no está disponible; el soporte de 200+ idiomas proviene de las especificaciones upstream y no se ha verificado en esta variante.
- El contexto efectivo depende del runtime y de la memoria disponible, no solo de la ventana nativa declarada.
- Licencia Apache 2.0: permite uso comercial, pero no exime de responsabilidad por el contenido generado con los rechazos suprimidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio de la variante abliterada (archivo): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-en.md#latest-safety-evaluation
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16/blob/main/docs/zh-CN.md
