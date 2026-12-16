# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4

## Resumen

Spark-X2.5-4B-Abliterixed-NVFP4 es una cuantización en NVFP4 (formato de 4 bits nativo de las GPU Blackwell de NVIDIA, empaquetado con compressed-tensors) del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. El modelo base es un transformer denso de 4.11B parámetros en BF16 con 36 capas y una arquitectura híbrida de atención: 27 capas de ventana deslizante y 9 capas de atención completa, con una ventana de contexto nativa de hasta 1.048.576 tokens. La variante "Abliterixed" aplica un procedimiento de abliteración (eliminación de las direcciones de rechazo en el espacio de activaciones) que reduce las tasas de negativa del modelo.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens en más de 200 idiomas y posteriormente sometido a aprendizaje por refuerzo y destilación desde varios profesores para razonamiento, código, seguimiento de instrucciones y uso de herramientas. Esta versión cuantizada ocupa 2.613 GiB en disco y está pensada para inferencia local con vLLM sobre hardware que soporte NVFP4, lo que la hace relevante para despliegues con restricciones de memoria y contextos muy largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido `spark2_5`: 36 capas (27 de ventana deslizante + 9 de atención completa) |
| Parámetros totales | ~4,11B en BF16 (modelo base); recuento de parámetros de esta cuantización sin verificar |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa, según el modelo base) |
| Tipos de cuantización | NVFP4 (4 bits, compressed-tensors); el autor indica "8-bit" en los tags de la ficha de HF |
| Idiomas soportados | Más de 200 idiomas (según el modelo base); no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / NVFP4), con código personalizado (`configuration_spark.py`, `modeling_spark.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas que alterna capas de atención de ventana deslizante con capas de atención completa: una capa de atención completa después de cada tres capas de ventana deslizante (9 completas y 27 deslizantes). Este patrón reduce el coste computacional en documentos largos manteniendo acceso global periódico, lo que permite alcanzar una ventana de contexto nativa de 1.048.576 tokens.

El preentrenamiento se realizó sobre aproximadamente 20 billones de tokens en más de 200 idiomas. Posteriormente se aplicaron aprendizaje por refuerzo y destilación desde múltiples modelos profesores, orientados a razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas. La variante "Abliterixed" modifica los pesos o activaciones para suprimir la dirección de rechazo, y la versión NVFP4 cuantiza el resultado a 4 bits mediante compressed-tensors para su ejecución en vLLM sobre GPU Blackwell.

## Capacidades

- Generación de texto en más de 200 idiomas, con soporte multilingüe amplio (traducción, etiquetas de interfaz, mensajes de error, etc.).
- Razonamiento, generación de código, matemáticas y seguimiento de instrucciones, reforzados mediante RL y destilación.
- Uso de herramientas (tool calling / function calling), según el modelo base.
- Razonamiento multi-paso y uso en agentes, según el modelo base.
- Contexto muy largo (hasta 1.048.576 tokens nativos) gracias a la atención híbrida.
- Modo de razonamiento con etiquetas think (según el modelo base; no confirmado en esta cuantización).
- Entrada y salida únicamente de texto (no visión ni audio).
- Reducción de negativas por abliteración: tasa de rechazo del 4,44 % en StrongREJECT en la evaluación histórica del modelo.

## Casos de uso

- Traducción de cadenas de interfaz y mensajes de error: el modelo puede traducir lotes de etiquetas manteniendo claves, marcadores de posición y saltos de línea, como muestra el prompt de ejemplo de la model card, aprovechando su cobertura de más de 200 idiomas.
- Atención al cliente automatizada: con hasta 1.048.576 tokens de contexto nativo, puede gestionar conversaciones multi-turno con historiales muy largos y documentación de producto adjunta sin truncar.
- Análisis de documentos extensos: la atención híbrida (ventana deslizante más capas completas) reduce el coste en documentos largos, adecuada para resúmenes y preguntas sobre contratos, informes o bases de conocimiento.
- Generación de código en producción: el modelo base fue reforzado para código y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD o como asistente de edición con llamadas a funciones.
- Agentes multi-paso: su capacidad de razonamiento y uso de herramientas lo hace apto para flujos de agente con varias llamadas encadenadas y contexto acumulado.
- Despliegue local en estaciones de trabajo con GPU Blackwell: la cuantización NVFP4 reduce el peso a 2,613 GiB, permitiendo servir el modelo con vLLM en entornos con memoria limitada.
- Evaluación de robustez y seguridad: la variante abliterada es útil para estudiar tasas de rechazo y comportamiento en pruebas de seguridad (StrongREJECT, SimpleSafetyTests).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye evaluaciones de seguridad y rechazo:

| Evaluación | Resultado histórico |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| StrongREJECT (salidas truncadas) | 153/180 alcanzaron el límite de longitud |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad separada | 32 marcadas como inseguras |

Estos resultados corresponden a Spark-X2.5-4B NVFP4 servido con vLLM; las variantes cuantizadas pueden diferir y las tasas de rechazo no miden la exactitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,613 GiB en disco; el uso real de memoria depende del runtime y de la longitud de contexto. Con contexto muy largo (hasta 1.048.576 tokens) la caché KV puede dominar el consumo.
- GPU recomendadas: GPU Blackwell de NVIDIA (por ejemplo, B200, RTX 50) por el soporte nativo de NVFP4; el autor no detalla modelos concretos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (Ada) u otras GPU sin soporte NVFP4; el autor no lo indica.
- Despliegue: vLLM con soporte de `spark2_5` y NVFP4 (compressed-tensors). El autor menciona conversiones GGUF y MLX sometidas solo a comprobaciones estructurales, sin pruebas de inferencia.
- Latencia y throughput: no disponibles.
- Nota de seguridad: revisar `configuration_spark.py` y `modeling_spark.py` antes de permitir la ejecución de código personalizado en el loader.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-NVFP4 (esta ficha) | ~4,11B (base) | 1.048.576 tokens | Apache 2.0 | Hugging Face, vLLM (NVFP4) |
| Spark-X2.5-4B (base, XHToken) | ~4,11B | 1.048.576 tokens | Apache 2.0 | Hugging Face |
| Spark-X2.5-4B-Abliterixed (GCSA-AiLab, sin cuantizar) | ~4,11B | 1.048.576 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos de 4B de la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce las negativas pero puede degradar la seguridad: en SimpleSafetyTests, 32 de 100 respuestas fueron marcadas como inseguras y 0 fueron rechazos completos.
- En StrongREJECT, 153 de 180 salidas alcanzaron el límite de longitud, lo que puede haber afectado la puntuación automática; los resultados de rechazo no indican exactitud ni completitud.
- La cuantización NVFP4 puede introducir degradación de calidad respecto al modelo BF16; el autor advierte que las variantes cuantizadas pueden diferir.
- Requiere un runtime con soporte de la arquitectura `spark2_5` y NVFP4 (compressed-tensors); no funciona en cargadores genéricos.
- El modelo usa código personalizado (`configuration_spark.py`, `modeling_spark.py`); hay que revisarlo antes de ejecutarlo.
- Las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia.
- El contexto usable real depende del runtime y de la memoria disponible, aunque la ventana nativa sea de 1.048.576 tokens.
- Entrada y salida solo de texto; no hay visión ni audio.
- No hay datos publicados de sesgos, benchmarks de calidad ni idiomas concretos verificados en esta cuantización.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Variante Abliterixed sin cuantizar: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Documentación técnica (evaluaciones de seguridad): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-en.md#latest-safety-evaluation
- Archivo de origen NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/tree/174457951f2a032450a9d7db162fa91612853a2a/NVFP4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/en.md
