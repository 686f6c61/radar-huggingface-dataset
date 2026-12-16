# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Archive es una colección de cuantizaciones GGUF publicada por GCSA-AiLab a partir de una versión "abliterada" (con ajustes experimentales para reducir la tasa de rechazos) del modelo base XHToken/Spark-X2.5-4B. El modelo original es un transformer denso de 4,11 mil millones de parámetros (BF16), con 36 capas que alternan 27 capas de atención de ventana deslizante y 9 capas de atención completa, y una ventana de contexto nativa de hasta 1.048.576 tokens. Está orientado a uso local y cubre más de 200 idiomas.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente refinado mediante aprendizaje por refuerzo y destilación desde varios profesores, con foco en razonamiento, programación, seguimiento de instrucciones y uso de herramientas. Esta publicación concreta no es un lanzamiento oficial del proveedor del modelo base, sino un derivado comunitario destinado a investigación de comportamiento, evaluación autorizada y experimentos de despliegue.

La relevancia de esta ficha radica en que ofrece tres precisiones listas para llama.cpp (Q4_K_M, Q6_K y Q8_0) de un modelo de 4B con contexto muy largo, lo que permite ejecutarlo en hardware de consumo. No obstante, la model card advierte de que las conversiones GGUF solo pasaron comprobaciones estructurales, sin pruebas de inferencia, y de que el ajuste "abliterado" puede alterar las salvaguardas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 36 capas (27 de ventana deslizante y 9 de atención completa), arquitectura de texto personalizada `spark2_5` |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (según especificaciones del modelo original) |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | Más de 200 idiomas (según el modelo original); no se detalla la lista |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con un esquema de atención híbrido: una capa de atención completa cada tres capas de ventana deslizante (27 deslizantes y 9 completas). Este diseño reduce el coste computacional en documentos largos manteniendo acceso global periódico al contexto, lo que explica su ventana nativa de hasta 1.048.576 tokens. El preentrenamiento se realizó sobre aproximadamente 20 billones de tokens, y el ajuste posterior combinó aprendizaje por refuerzo y destilación desde múltiples modelos profesores, con objetivos de razonamiento, código, seguimiento de instrucciones y uso de herramientas.

La variante "Abliterixed" (etiqueta `abliterix`, versión v24 trial 3) introduce ajustes experimentales sobre el comportamiento de rechazo del modelo base. La model card no documenta el método exacto de abliteración ni los datos empleados en ese ajuste. La conversión a GGUF se realizó para llama.cpp y, según el autor, solo se sometió a comprobaciones estructurales, sin pruebas de inferencia. El runtime debe soportar la arquitectura de texto personalizada `spark2_5`.

## Capacidades

- Generación de texto en más de 200 idiomas, incluyendo tareas de traducción y localización (la model card incluye un ejemplo de traducción de etiquetas de interfaz y mensajes de error a francés y japonés).
- Razonamiento, programación, matemáticas y seguimiento de instrucciones, según los objetivos declarados del ajuste del modelo base.
- Uso de herramientas (tool calling / function calling), citado explícitamente como objetivo del entrenamiento del modelo original.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Contexto muy largo de hasta 1.048.576 tokens nativos, adecuado para documentos extensos, aunque el contexto usable depende del runtime y de la memoria disponible.
- Reducción experimental de rechazos mediante el ajuste "abliterix"; no implica mayor precisión ni capacidades equivalentes al modelo original.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Traducción y localización de software: el modelo puede traducir cadenas de interfaz, mensajes de error y documentación manteniendo claves, marcadores de posición y saltos de línea, gracias a su cobertura de más de 200 idiomas y a su ventana de contexto amplia para procesar catálogos completos en una sola pasada.
- Procesamiento de documentos largos en local: con hasta 1.048.576 tokens de contexto nativo, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas sin fragmentación agresiva.
- Asistente de programación en estación de trabajo: la cuantización Q4_K_M (2,422 GiB) cabe en GPU de consumo y permite autocompletado, explicación de código y generación de pruebas dentro de entornos de desarrollo locales sin conexión.
- Atención al cliente automatizada: el soporte conversacional multi-turno y el contexto largo permiten gestionar hilos de conversación extensos con historial completo, aunque la reducción de rechazos obliga a validar las respuestas antes de exponerlas a usuarios finales.
- Investigación de seguridad y comportamiento de modelos: la variante abliterada está pensada para estudiar tasas de rechazo y comportamiento en entornos controlados; la model card cita evaluaciones históricas con StrongREJECT (4,44 % de rechazo) y SimpleSafetyTests (0 rechazos completos y 3 parciales de 100 respuestas), útiles como línea base reproducible.
- Experimentos de despliegue con llama.cpp: las tres precisiones permiten comparar calidad, memoria y latencia en el mismo runtime, por ejemplo para elegir Q6_K en GPU de 8 GB o Q8_0 en GPU de 12 GB o más.
- Generación de texto multilingüe en dispositivos con recursos limitados: al ser un modelo de 4B cuantizado, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp, cubriendo tareas de redacción y resumen en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación citada corresponde a la variante upstream Spark-X2.5-4B NVFP4 servida con vLLM: tasa de rechazo del 4,44 % en StrongREJECT (con 153 de 180 salidas truncadas por límite de longitud) y, en SimpleSafetyTests, 0 rechazos completos y 3 parciales sobre 100 respuestas, con 32 respuestas marcadas como inseguras por una evaluación de seguridad separada. No hay datos de MMLU, HumanEval, GSM8K ni de rendimiento de las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M, 3,2-4 GB con Q6_K y 4,2-5 GB con Q8_0, añadiendo la memoria de la caché KV según la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para Q4_K_M; 8 GB para Q6_K; 12 GB o más para Q8_0 con contextos largos. En el segmento profesional, A100, H100 o L40S permiten contextos de cientos de miles de tokens.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares; en tarjetas de 6-8 GB funciona con Q4_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp (librería declarada), con servidores compatibles con la API de OpenAI mediante llama-server; también puede usarse en runtimes que soporten la arquitectura `spark2_5`. No se mencionan vLLM, TGI ni Ollama para estas cuantizaciones concretas.
- Latencia y throughput estimados: no disponibles. La model card advierte de que las conversiones GGUF no se probaron en inferencia, por lo que el rendimiento real está sin verificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed (esta ficha) | 4,11B denso | 1.048.576 tokens nativos | Apache-2.0 | GGUF Q4_K_M, Q6_K, Q8_0 en Hugging Face | Derivado comunitario con ajuste de rechazos; sin benchmarks publicados |
| XHToken/Spark-X2.5-4B | 4,11B denso | 1.048.576 tokens nativos | Apache-2.0 | Pesos BF16 en Hugging Face | Modelo base oficial; incluye evaluación de seguridad en NVFP4 con vLLM |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF | 4,11B denso | 1.048.576 tokens nativos | Apache-2.0 | Repositorio único GGUF | Versión previa del mismo derivado, referenciada en la model card |

No se dispone de datos de benchmarks ni de comparaciones con otros modelos de 4B (por ejemplo, familias Qwen o Llama) en la información proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- El ajuste "abliterix" modifica el comportamiento de rechazo del modelo base y puede alterar sus salvaguardas; la model card exige validar las salidas y aplicar medidas de seguridad antes de usarlo en producción.
- Reducir los rechazos no implica mayor precisión ni capacidades intactas: las salidas pueden ser inexactas y no hay benchmarks que respalden la calidad tras el ajuste.
- Las conversiones GGUF solo pasaron comprobaciones estructurales, sin pruebas de inferencia; el funcionamiento real con llama.cpp no está verificado por el autor.
- Requiere un runtime que soporte la arquitectura personalizada `spark2_5`; el código personalizado debe revisarse antes de cargarlo.
- El contexto usable depende de los archivos, el runtime y la memoria; los 1.048.576 tokens son una especificación del modelo original, no una garantía en las cuantizaciones.
- La evaluación de seguridad histórica se realizó con la variante NVFP4 servida con vLLM y con 153 de 180 salidas truncadas en StrongREJECT, lo que puede afectar a la puntuación automática; los resultados no son extrapolables a las cuantizaciones GGUF.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de copyright y la atribución al redistribuir; las dependencias de inferencia tienen sus propios términos.
- Es un derivado comunitario no oficial; no cuenta con soporte del proveedor del modelo base.
- No se documentan sesgos específicos ni limitaciones por idioma más allá de la cobertura declarada de más de 200 idiomas.

## Enlaces

- Repositorio GGUF Archive: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive
- Repositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Repositorio Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Repositorio Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio Abliterixed (no GGUF): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Tablas técnicas y de seguridad: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original del repositorio GGUF: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/zh-CN.md
