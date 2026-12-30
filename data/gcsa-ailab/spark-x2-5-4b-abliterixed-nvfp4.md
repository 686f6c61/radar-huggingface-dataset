# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4

## Resumen

Spark-X2.5-4B-Abliterixed-NVFP4 es una variante cuantizada en NVFP4 y con el filtrado de seguridad reducido (mediante la técnica con nombre "abliterix") del modelo denso Spark-X2.5-4B, publicado por GCSA-AiLab (con el modelo base original de XHToken). El modelo de partida es un transformer denso de 4.11B parámetros en BF16 con 36 capas, que combina 27 capas de atención de ventana deslizante y 9 capas de atención completa, y que declara una ventana de contexto nativa de hasta 1.048.576 tokens.

El upstream fue preentrenado con unos 20 billones de tokens para uso local en más de 200 idiomas, y posteriormente se sometió a aprendizaje por refuerzo y destilación de varios profesores con el objetivo de mejorar razonamiento, código, seguimiento de instrucciones y uso de herramientas. Esta versión publicada por GCSA-AiLab aplica cuantización NVFP4 con el formato `compressed-tensors` para su despliegue en vLLM y elimina parcialmente las capacidades de rechazo del modelo original, lo que lo hace relevante para investigaciones sobre alineación, seguridad y evaluación de modelos abliterados.

El repositorio ocupa 2.613 GiB en disco (los ficheros de pesos más dependencias) y se distribuye bajo licencia Apache 2.0. La model card advierte explícitamente de que el filtrado de seguridad ha sido reducido y recomienda su uso únicamente en entornos de investigación, pruebas o controlados, nunca en producción o aplicaciones comerciales de cara al público. Conviene revisar `configuration_spark.py` y `modeling_spark.py` antes de permitir la carga de código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido de atención (27 capas sliding-window + 9 capas de atención completa, 36 capas totales) |
| Parametros totales | Aproximadamente 4.11B en BF16 (upstream); el recuento exacto de esta versión cuantizada no está verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens nativa en el modelo upstream (el contexto usable en esta versión depende del runtime y de la memoria disponible) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors); tags del repo indican 8-bit |
| Idiomas soportados | Más de 200 idiomas según el modelo base upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors NVFP4) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas e 4.11B parámetros en BF16. Su principal particularidad arquitectónica es la intercalación de capas de atención: cada tres capas de atención de ventana deslizante (sliding window) se interpone una capa de atención completa, lo que reduce el coste computacional en documentos largos y permite alcanzar una ventana de contexto nativa de hasta 1.048.576 tokens. Según la model card upstream, el preentrenamiento se realizó sobre unos 20 billones (20T) de tokens con cobertura de más de 200 idiomas. Posteriormente se aplicó aprendizaje por refuerzo y destilación desde múltiples profesores para mejorar razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas (tool calling).

Esta variante concreta presenta dos modificaciones respecto al modelo base. Por un lado, la aplicación de la técnica denominada "abliterix" sobre el modelo Spark-X2.5-4B original, orientada a eliminar o reducir las capacidades de rechazo (refusal) del modelo: según la model card, una evaluación previa sobre la versión NVFP4 servida con vLLM registró una tasa de rechazo del 4,44 % en StrongREJECT y 0 rechazos completos y 3 parciales de 100 respuestas en SimpleSafetyTests; además, una evaluación de seguridad independiente marcó 32 respuestas como inseguras. Por otro, la cuantización a NVFP4 en formato `compressed-tensors` para su ejecución con vLLM. No se dispone información sobre la composición exacta del dataset de entrenamiento ni sobre detalles adicionales del proceso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en más de 200 idiomas, incluidos inglés, chino, japonés, coreano, francés, portugués y otros.
- Razonamiento y seguimiento de instrucciones, reforzados mediante RL y destilación de profesores.
- Generación de código y soporte de tool calling / function calling, según la model card upstream.
- Capacidad de manejar documentos muy largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens (sujeta a la memoria disponible en el runtime).
- Aplicaciones multi-turno conversacionales.
- Traducción y manejo de placeholders, claves y saltos de línea en tareas de localización (ejemplo proporcionado en la model card).
- Gestión de tareas con etiquetas y formatos estructurados cuando el prompt lo requiere.
- Capacidades de agente y razonamiento multi-paso no documentadas explícitamente en la información disponible.
- Capacidades de visión ni audio no disponibles.
- Comportamiento de rechazo significativamente reducido como resultado de la abliteración.

## Casos de uso

- Investigación en seguridad y alineación: esta variante resulta útil para estudiar cómo cambia la tasa de rechazo de un modelo tras la abliteración con respecto al modelo base, comparando métricas como StrongREJECT o SimpleSafetyTests; su uso está indicado en entornos controlados de laboratorio.
- Pruebas de robustez de sistemas de moderación: al generar respuestas sensibles con mayor probabilidad, permite testear los filtros de contenido de una aplicación o de un sistema de moderación de terceros en entornos de test y preproducción.
- Evaluación de cuantizaciones NVFP4: la variante es un ejemplo práctico para medir el impacto de cuantizar a 4 bits un modelo denso de 4B y comparar latencia, memoria y calidad frente a la versión BF16 del modelo base.
- Traducción y localización automatizada de cadenas de interfaz: el modelo maneja placeholders, claves y saltos de línea, y cubre más de 200 idiomas; puede aplicarse a la localización de recursos de software con revisión humana por la falta de garantías de seguridad.
- Experimentación con contextos largos en vLLM: la arquitectura híbrida y la ventana nativa de hasta 1M tokens permiten probar el rendimiento de vLLM con documentos extensos en laboratorios de investigación, siempre con la memoria adecuada.
- Desarrollo de prototipos de agentes con tool calling: el modelo soporta function calling según el upstream, por lo que puede integrarse en prototipos de agentes conversacionales controlados, aunque no se recomienda en producción.
- Generación de código en sandbox de pruebas: la mejora en código del modelo upstream lo hace apto para generar ejemplos de código en entornos de evaluación, con revisión manual obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos numéricos son de evaluación de seguridad: tasa de rechazo del 4,44 % en StrongREJECT sobre la versión NVFP4 servida con vLLM, 0 rechazos completos y 3 parciales sobre 100 respuestas en SimpleSafetyTests, y 32 respuestas marcadas como inseguras por una evaluación externa. La model card también indica que en StrongREJECT 153 de 180 salidas alcanzaron el límite de longitud, lo que puede haber afectado a la puntuación automática.

## Requisitos de hardware

- El repositorio ocupa 2.613 GiB en disco (incluyendo pesos NVFP4 y dependencias); el modelo base en BF16 tiene 4.11B parámetros, lo que supone aproximadamente 8,2 GB de pesos en ese formato.
- El tamaño de los pesos cuantizados NVFP4 es aproximadamente 2–2,5 GB, aunque no se especifica en la información disponible con exactitud.
- La VRAM necesaria para inferencia dependerá del runtime y de la longitud de contexto; para el modelo base BF16 sería alrededor de 8–9 GB en fp16, y para la versión NVFP4 se espera un consumo menor, pero no hay cifras oficiales disponibles.
- El formato NVFP4 (compressed-tensors) está pensado para ejecutarse con vLLM; no se han publicado pruebas de inferencia para las conversiones a GGUF y MLX del proyecto (solo se realizaron comprobaciones estructurales, según la model card).
- No se indican GPU recomendadas, ni si cabe en GPU de consumo (RTX 4090, etc.), ni latencias o throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-NVFP4 (esta ficha) | ~4.11B BF16 (upstream) | Hasta 1.048.576 tokens | NVFP4 (compressed-tensors) | Apache 2.0 | Abliterado; solo se reportan métricas de seguridad, no de rendimiento |
| XHToken/Spark-X2.5-4B (modelo base) | ~4.11B BF16 | Hasta 1.048.576 tokens | BF16 u otras según repositorio | No disponible | Modelo upstream con filtrado de seguridad estándar |
| Otros modelos densos de ~4B (p. ej. Qwen, Llama) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente mediante abliterix: la model card advierte de un alto riesgo de generar contenido sensible, controvertido o inapropiado.
- No es adecuado para uso público, para usuarios menores de edad ni para aplicaciones que requieran alta seguridad, según la model card.
- La responsabilidad legal y ética por el uso recae únicamente en el usuario; el autor declara no asumir responsabilidad por consecuencias derivadas del uso del modelo.
- Se recomienda su uso para investigación, pruebas o entornos controlados, evitando el uso directo en producción o en aplicaciones comerciales públicas.
- Se recomienda monitorización en tiempo real y revisión manual de los resultados antes de cualquier forma de publicación.
- La ventana de contexto de 1M tokens está sujeta al runtime y a la memoria disponible; en la práctica será menor.
- La cuantización NVFP4 puede degradar ligeramente la calidad del modelo frente al BF16 original; la model card advierte de que las variantes cuantizadas pueden diferir de la evaluación realizada.
- Las conversiones GGUF y MLX del proyecto solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- La model card no documenta la composición del dataset ni sesgos específicos conocidos por idioma.
- En la evaluación de seguridad de StrongREJECT, la mayoría de las respuestas (153/180) alcanzaron el límite de longitud, lo que puede afectar a la fiabilidad de las métricas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio de archivo con las tablas de evaluación de seguridad originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Ficheros fuente NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/174457951f2a032450a9d7db162fa91612853a2a/NVFP4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4/blob/main/docs/pt.md
