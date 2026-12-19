# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4

## Resumen

Spark-X2.5-4B-Abliterixed-NVFP4 es una variante cuantizada en NVFP4 del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. Se trata de un modelo denso de unos 4.110 millones de parámetros en BF16, con 36 capas que combinan atención deslizante (27 capas) y atención completa (9 capas), y una ventana de contexto nativa de hasta 1.048.576 tokens. La versión aquí descrita aplica cuantización NVFP4 mediante `compressed-tensors` y una modificación de tipo "abliterix" sobre el modelo base.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente refinado con aprendizaje por refuerzo y destilación de varios profesores, orientado a razonamiento, programación, seguimiento de instrucciones y uso de herramientas. El interés de esta ficha radica en que combina una huella de memoria reducida (repositorio de 2,8 GB) con un contexto muy largo, lo que lo hace atractivo para despliegue local y en entornos con VRAM limitada.

La variante "Abliterixed" modifica el comportamiento de rechazo del modelo original, lo que implica implicaciones de seguridad que deben evaluarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido `spark2_5`: 36 capas (27 de atención deslizante y 9 de atención completa) |
| Parametros totales | ~4,11 B (en BF16, según el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa, según el modelo base) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors); 8-bit según las etiquetas del repositorio |
| Idiomas soportados | Más de 200 idiomas según el modelo base; no disponibles en los metadatos de esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado `configuration_spark.py` y `modeling_spark.py`) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B emplea una arquitectura transformer densa de 36 capas en la que se intercala una capa de atención completa cada tres capas de atención deslizante (27 + 9). Este diseño reduce el coste computacional en documentos largos manteniendo la capacidad de recuperar información a larga distancia, lo que permite una ventana de contexto nativa de 1.048.576 tokens.

El preentrenamiento se realizó sobre aproximadamente 20 billones de tokens. Posteriormente se aplicaron técnicas de aprendizaje por refuerzo y destilación desde múltiples modelos profesores, con foco en razonamiento, programación, seguimiento de instrucciones y uso de herramientas. Esta variante concreta añade una cuantización NVFP4 mediante `compressed-tensors` y una modificación "abliterix" que altera el comportamiento de rechazo del modelo original. No se dispone de detalles adicionales sobre el proceso de cuantización ni sobre los datos exactos empleados en la modificación.

## Capacidades

- Generación de texto en más de 200 idiomas según el modelo base.
- Razonamiento y resolución de problemas, reforzados mediante RL y destilación.
- Generación y comprensión de código.
- Seguimiento de instrucciones conversacionales.
- Uso de herramientas (tool calling / function calling) según el modelo base.
- Procesamiento de documentos largos gracias a la ventana de contexto de hasta 1.048.576 tokens.
- Capacidad multilingüe amplia (más de 200 idiomas declarados en el modelo base).
- Comportamiento de rechazo reducido por la modificación "abliterix" (implicaciones de seguridad a considerar).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) y en más de 200 idiomas, adecuado para soporte multilingüe con historiales extensos.
- Generación de código en producción: el soporte de tool calling del modelo base permite integrarlo en pipelines de CI/CD para sugerencias de código, revisión automática y generación de tests.
- Procesamiento de documentos extensos: la combinación de atención deslizante y completa permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de conocimiento de gran tamaño.
- Despliegue local en hardware limitado: la cuantización NVFP4 reduce la huella de memoria (repositorio de 2,8 GB), lo que facilita su ejecución en GPUs de consumo o entornos con VRAM restringida.
- Traducción y localización: el modelo base cubre más de 200 idiomas, útil para traducir etiquetas de interfaz, mensajes de error y contenidos manteniendo claves y marcadores de posición.
- Agentes multi-paso: el soporte de tool calling y razonamiento permite construir agentes que encadenen llamadas a herramientas y pasos intermedios.
- Asistentes de investigación: el contexto largo permite analizar artículos, patentes o documentación técnica completa en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye evaluaciones de seguridad del modelo original:

| Evaluación | Resultado |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad separada | 32 respuestas marcadas como inseguras |
| StrongREJECT (longitud) | 153/180 salidas alcanzaron el límite de longitud |

Estos resultados corresponden a la versión Spark-X2.5-4B NVFP4 servida con vLLM y pueden no ser representativos de esta variante "abliterix". La truncación pudo afectar la puntuación automática.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,8 GB en disco, por lo que la memoria en ejecución será del orden de pocos GB más overhead del runtime y de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada. La cuantización NVFP4 y el soporte de `compressed-tensors` sugieren GPUs con soporte para formatos de 4 bits (por ejemplo, arquitecturas Blackwell para NVFP4 nativo), pero no se confirma.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero depende del runtime y del contexto usado; no confirmado.
- Opciones de despliegue: vLLM (mencionado en la model card como runtime probado para NVFP4), transformers con código personalizado (`spark2_5`), y conversiones GGUF y MLX que solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-NVFP4 | ~4,11 B (denso, cuantizado NVFP4) | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face (41 descargas) | Variante abliterix + NVFP4 |
| Spark-X2.5-4B (base) | ~4,11 B (BF16) | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face | Modelo original sin modificar |
| Alternativas de ~4B denso | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La modificación "abliterix" reduce el comportamiento de rechazo del modelo original; la evaluación de seguridad registró 32 respuestas marcadas como inseguras en SimpleSafetyTests, lo que supone un riesgo relevante para despliegues en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks de precisión publicados para esta variante.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo en BF16; no se han publicado comparativas.
- Requiere un runtime que soporte la arquitectura híbrida `spark2_5` y NVFP4 (`compressed-tensors`); las conversiones GGUF y MLX no se probaron con inferencia.
- El modelo incluye código personalizado (`configuration_spark.py`, `modeling_spark.py`); debe revisarse antes de permitir que un loader ejecute código no confiable.
- Los resultados de seguridad corresponden a una configuración concreta (vLLM, NVFP4) y pueden no transferirse a esta variante.
- La truncación en StrongREJECT (153/180 salidas al límite de longitud) pudo afectar las puntuaciones automáticas.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse sus condiciones de atribución y aviso.
- Idiomas soportados no confirmados en los metadatos de esta variante; se heredan del modelo base (más de 200).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio de archivos fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/174457951f2a032450a9d7db162fa91612853a2a/NVFP4
- Evaluaciones técnicas: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/zh-CN.md
