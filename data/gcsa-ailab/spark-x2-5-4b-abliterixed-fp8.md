# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8

## Resumen

Spark-X2.5-4B-Abliterixed-FP8 es una variante cuantizada en FP8 del modelo base XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. El modelo original es un transformer denso de unos 4.112 millones de parametros (4,11B) con arquitectura hibrida de atencion: 36 capas en total, de las cuales 27 son de ventana deslizante (sliding-window) y 9 son de atencion completa, con una capa de atencion completa cada tres capas de ventana deslizante para reducir el coste computacional en documentos largos. Declara una ventana de contexto nativa de hasta 1.048.576 tokens.

El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) y posteriormente cuantizado a FP8 mediante compressed-tensors, lo que reduce el tamano del repositorio a unos 4,5 GB (4,154 GiB en ficheros de modelo). Se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto local en mas de 200 idiomas, con entrenamiento previo de aproximadamente 20 billones de tokens y etapas de refuerzo y destilacion desde multiples profesores para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Es relevante porque combina un contexto muy largo (mas de un millon de tokens) con un tamano de 4B y una cuantizacion FP8 que permite su despliegue en GPUs de consumo, aunque requiere runtimes que soporten la arquitectura hibrida `spark2_5` y el formato FP8 de compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con atencion de ventana deslizante y atencion completa (36 capas: 27 sliding-window, 9 full attention) |
| Parametros totales | 4.112.079.360 (~4,11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativo, segun el modelo original) |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base se distribuye en BF16 y existen conversiones GGUF y MLX |
| Idiomas soportados | Mas de 200 idiomas (segun la model card del modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8 con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con atencion hibrida: de las 36 capas, 27 emplean atencion de ventana deslizante y 9 emplean atencion completa, intercalando una capa de atencion completa cada tres capas de ventana deslizante. Este diseno reduce el coste computacional en contextos largos manteniendo acceso global periodico, lo que permite sostener la ventana nativa de hasta 1.048.576 tokens con un coste de atencion inferior al de un transformer de atencion completa pura.

El entrenamiento del modelo original Spark-X2.5-4B se realizo sobre aproximadamente 20 billones de tokens, seguido de etapas de aprendizaje por refuerzo y destilacion desde multiples modelos profesores orientadas a razonamiento, generacion de codigo, seguimiento de instrucciones y uso de herramientas. La variante aqui descrita anade dos transformaciones: primero una "abliteration" (modificacion de pesos para suprimir direcciones asociadas al rechazo de peticiones) y despues una cuantizacion FP8 con compressed-tensors. La model card no detalla la composicion exacta del dataset de entrenamiento ni los hiperparametros de las etapas de RL o destilacion.

## Capacidades

- Generacion de texto en mas de 200 idiomas, segun las especificaciones del modelo original.
- Razonamiento, generacion de codigo, matematicas y seguimiento de instrucciones, potenciados mediante aprendizaje por refuerzo y destilacion desde multiples profesores.
- Uso de herramientas (tool calling / function calling), indicado en la model card del modelo original.
- Contexto muy largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidad conversacional (etiqueta `conversational` en los metadatos del Hub).
- Reduccion de rechazos mediante abliteration: la evaluacion historica de la version NVFP4 registro una tasa de rechazo del 4,44% en StrongREJECT.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes tecnicos o bases de codigo de cientos de miles de tokens gracias a su ventana nativa de 1.048.576 tokens y a la atencion hibrida que reduce el coste en contextos largos.
- Generacion de codigo asistida: puede integrarse en editores o pipelines de CI/CD para completar codigo, explicar funciones y generar pruebas, aprovechando su entrenamiento en codigo y su soporte de tool calling.
- Traduccion multilingue de interfaz y mensajes de error: con mas de 200 idiomas soportados, es adecuado para tareas como la del ejemplo de la model card (traducir etiquetas de botones y mensajes de error manteniendo claves, marcadores de posicion y saltos de linea).
- Asistentes conversacionales locales: al caber en GPUs de consumo en FP8, puede desplegarse en estaciones de trabajo para atencion al cliente o asistentes internos sin depender de la nube, con conversaciones multi-turno de contexto largo.
- Agentes con uso de herramientas: su soporte de function calling permite construir flujos agenteicos que consulten APIs, ejecuten busquedas o encadenen pasos de razonamiento multi-paso.
- Resumen y extraccion de informacion en corpus largos: util para resumir expedientes, extraer entidades de documentacion tecnica o responder preguntas sobre bases documentales extensas en un solo paso de contexto.
- Procesamiento por lotes en entornos con memoria limitada: la cuantizacion FP8 reduce el peso en disco a unos 4,5 GB, lo que facilita el despliegue en servidores con GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de evaluacion de seguridad de una version distinta (Spark-X2.5-4B NVFP4 servida con vLLM): tasa de rechazo del 4,44% en StrongREJECT, 0 rechazos completos y 3 parciales de 100 respuestas en SimpleSafetyTests, y 32 respuestas marcadas como inseguras en una evaluacion de seguridad separada. Ademas, 153 de 180 salidas en StrongREJECT alcanzaron el limite de longitud, lo que pudo afectar a la puntuacion automatica. Estos resultados no son comparables con benchmarks de capacidad (MMLU, HumanEval, GSM8K) y no deben extrapolarse a esta variante FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB para los pesos en FP8, mas la memoria de la cache KV, que crece con la longitud de contexto. Con contexto muy largo (cientos de miles de tokens) la cache KV puede superar ampliamente el tamano de los pesos.
- GPU recomendadas: GPUs con soporte de FP8 nativo (H100, H200, L40S, Ada Lovelace) para maximo rendimiento; GPUs Ampere (A100, A10G) pueden ejecutar el formato con conversiones o kernels compatibles segun el runtime.
- GPU de consumo: cabe en GPUs de consumo con 8-12 GB de VRAM o mas (por ejemplo RTX 4070, RTX 4080, RTX 4090) para contextos moderados; el contexto de 1M tokens no es viable en VRAM de consumo.
- Opciones de despliegue: vLLM (etiqueta `vllm` en los metadatos y uso previsto con FP8 compressed-tensors); el modelo original dispone de conversiones GGUF y MLX, aunque la model card advierte de que esas conversiones solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito critico de runtime: es necesario un runtime que soporte la arquitectura `spark2_5` y FP8 (compressed-tensors); la model card recomienda revisar `configuration_spark.py` y `modeling_spark.py` antes de permitir la ejecucion de codigo personalizado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-FP8 | ~4,11B | 1.048.576 tokens | Apache 2.0 | Cuantizado FP8, abliterated, requiere runtime `spark2_5` |
| XHToken/Spark-X2.5-4B (base) | ~4,11B | 1.048.576 tokens | Apache 2.0 | Version BF16 sin abliteration ni cuantizacion FP8 |
| Alternativas de ~4B (p. ej. familias Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K tipicamente | Licencias variables | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No hay datos de rendimiento comparativo disponibles; la ventaja diferencial de este modelo frente a alternativas de su tamano es la ventana de contexto de mas de un millon de tokens y la cuantizacion FP8, a cambio de requerir un runtime especifico.

## Limitaciones y advertencias

- La abliteration suprime direcciones de rechazo, lo que incrementa el riesgo de que el modelo responda a peticiones danineas o inapropiadas; la evaluacion historica de la version NVFP4 registro 32 respuestas marcadas como inseguras de 100 en SimpleSafetyTests.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de razonamiento complejo y contextos muy largos.
- La cuantizacion FP8 puede degradar la calidad respecto al modelo base en BF16; la model card advierte de que las variantes cuantizadas pueden diferir en comportamiento.
- La ventana de 1.048.576 tokens es una especificacion del modelo original; el contexto realmente utilizable depende de los ficheros, el runtime y la memoria disponible.
- Requiere un runtime con soporte de la arquitectura `spark2_5` y de FP8 compressed-tensors; cargadores genericos de transformers pueden no funcionar sin codigo personalizado, y la model card recomienda revisar `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlo.
- Las conversiones GGUF y MLX del modelo original solo pasaron comprobaciones estructurales, sin pruebas de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo abliterated recae en el desplegador.
- No se documentan sesgos especificos ni evaluaciones por idioma en la informacion disponible.
- El modelo tiene muy poca traccion en el Hub (30 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio de archivo con evaluaciones: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive
- Tablas de evaluacion tecnicas: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
