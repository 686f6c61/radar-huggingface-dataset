# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8

## Resumen

Spark-X2.5-4B-Abliterixed-FP8 es una version cuantizada en FP8 y con el filtrado de seguridad reducido (abliterated) del modelo Spark-X2.5-4B, publicado por GCSA-AiLab sobre el modelo base de XHToken. Se trata de un modelo denso de 4.112.079.360 parametros orientado a generacion de texto en local y entrenado sobre unos 20 billones de tokens, con un enfoque declarado en mas de 200 idiomas.

El modelo base emplea una arquitectura hibrida de atencion: 36 capas, de las cuales 27 son de ventana deslizante (sliding-window) y 9 son de atencion completa, colocando una capa de atencion completa cada tres capas de ventana deslizante para reducir el coste computacional en documentos largos. Su ventana de contexto nativa alcanza hasta 1.048.576 tokens, lo que lo hace adecuado para tareas sobre documentos extensos siempre que el runtime y la memoria lo permitan.

Esta variante concreta combina dos transformaciones: la cuantizacion FP8 mediante el formato compressed-tensors y el proceso de "abliteration", que reduce deliberadamente la tasa de rechazo del modelo. Es relevante para desarrolladores que necesitan un modelo compacto, desplegable con vLLM en FP8, y con menor tendencia a rechazar peticiones, aunque precisamente esa caracteristica implica riesgos de seguridad importantes que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 36 capas (27 de ventana deslizante y 9 de atencion completa, una completa cada tres deslizantes) |
| Parametros totales | 4.112.079.360 (aprox. 4,11B, dato de metadatos del Hub en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo segun especificaciones del modelo base) |
| Tipos de cuantizacion | FP8 con compressed-tensors (esta version); el modelo base se distribuye en BF16 |
| Idiomas soportados | Mas de 200 segun la documentacion del modelo base; la ficha del Hub no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion FP8, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que alterna capas de atencion de ventana deslizante con capas de atencion completa (27 deslizantes y 9 completas). Este patron reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion global de informacion. Segun la documentacion citada, fue preentrenado sobre aproximadamente 20 billones de tokens y posteriormente ajustado mediante aprendizaje por refuerzo y destilacion desde varios modelos profesor, con objetivo en razonamiento, programacion, seguimiento de instrucciones y uso de herramientas.

Sobre esa base, GCSA-AiLab aplica dos intervenciones: una reduccion del filtrado de seguridad (abliteracion), que en evaluaciones historicas documentadas de una version probada (NVFP4 con vLLM) reporto una tasa de rechazo del 4,44 % en StrongREJECT, y una cuantizacion a FP8 con compressed-tensors para reducir el peso en disco a 4.154 GiB. La documentacion no detalla los datos de entrenamiento especificos de la abliteracion ni la composicion exacta del dataset de preentrenamiento.

## Capacidades

- Generacion de texto conversacional en mas de 200 idiomas segun la documentacion del modelo base.
- Razonamiento, programacion y matematicas, segun el ajuste con RL y destilacion de profesores declarado por el autor.
- Seguimiento de instrucciones y prompts multitarea.
- Uso de herramientas (tool use) segun la documentacion del modelo base; no se detalla el formato exacto de function calling en la informacion disponible.
- Procesamiento de documentos largos gracias al contexto nativo de hasta 1.048.576 tokens.
- Reduccion deliberada de rechazos: la variante abliterated presenta tasas de rechazo muy bajas en las evaluaciones historicas citadas.
- Entrada y salida solo de texto (no se documentan capacidades multimodales).

## Casos de uso

- Traduccion y localizacion de cadenas de interfaz a gran escala: el ejemplo oficial del autor pide traducir etiquetas de botones y mensajes de error a varios idiomas conservando claves, marcadores de posicion y saltos de linea; el modelo puede procesar lotes y mantener el formato en contextos largos.
- Procesamiento de documentos extensos: analisis, resumen y extraccion de informacion sobre contratos, informes o codigo con cientos de miles de tokens en una sola pasada, aprovechando los 1.048.576 tokens de contexto nativo (sujeto a memoria disponible).
- Asistencia de programacion en local: generacion de codigo y explicaciones en entornos con GPU de gama alta para consumidor, al ser un modelo de 4B que en FP8 ocupa unos 4,2 GB en disco.
- Investigacion en seguridad y evaluacion de alineacion: precisamente su tasa de rechazo reducida lo hace util para estudiar comportamiento de modelos con filtrado debilitado en entornos controlados, tal como el autor recomienda.
- Prototipado de agentes con razonamiento multicadena de instrucciones: su ajuste orientado a seguimiento de instrucciones y tool use permiten construir flujos de prueba con vLLM en un servidor pequeno.
- Generacion de texto multilingue en despliegues locales: chatbots o asistentes para mas de 200 idiomas sin dependencia de APIs externas, en entornos con recursos limitados.
- Destilacion o fine-tuning base: al ser Apache 2.0 y 4B, puede usarse como punto de partida para ajustes especificos de dominio en equipos de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo concreto (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo recoge de una version historica probada (Spark-X2.5-4B NVFP4 con vLLM) las siguientes evaluaciones de seguridad:

| Evaluacion | Resultado historico (version NVFP4) |
|---|---|
| StrongREJECT | Tasa de rechazo del 4,44 %; 153 de 180 salidas alcanzaron el limite de longitud |
| SimpleSafetyTests | 0 rechazos totales y 3 rechazos parciales sobre 100 respuestas; 32 marcadas como inseguras en la evaluacion independiente |

El autor advierte de que estos datos corresponden solo a esa configuracion y pueden variar en otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, los pesos ocupan aproximadamente 4,2 GB; con cache KV y margen de runtime, se recomienda un minimo de 8 a 12 GB de VRAM para contextos moderados. Para aprovechar contextos muy largos (cientos de miles de tokens) la cache KV crece de forma proporcional y puede exigir decenas de GB adicionales.
- GPU recomendadas: A100, H100 o L40S para produccion con vLLM; RTX 3090/4090 con 24 GB para uso local con contextos medios.
- Cabe en GPU de consumidor: si, en tarjetas con 12-16 GB o superiores (RTX 3060 12 GB, RTX 4070 Ti Super, RTX 4080/4090) para contextos moderados, siempre que el runtime soporte FP8 compressed-tensors.
- Opciones de despliegue: vLLM es el runtime referenciado por el autor; requiere soporte para la arquitectura spark2_5 y para FP8 compressed-tensors. La model card menciona que las conversiones a GGUF y MLX pasaron comprobaciones estructurales sin pruebas de inferencia, por lo que su uso efectivo debe validarse.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-FP8 (este) | 4,11B denso | 1.048.576 tokens | FP8 compressed-tensors | Apache 2.0 | Version abliterated; filtrado de seguridad reducido |
| XHToken/Spark-X2.5-4B (modelo base) | 4,11B denso | 1.048.576 tokens | BF16 | Apache 2.0 | Modelo original sin abliteracion |
| Spark-X2.5-4B-Abliterixed (version NVFP4 evaluada) | 4,11B denso | 1.048.576 tokens | NVFP4 | Apache 2.0 | Variante para vLLM con evaluaciones de seguridad publicadas |
| Otros modelos 4B de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido de forma deliberada: el modelo puede generar contenido sensible, controvertido o inapropiado. El autor recomienda uso en investigacion, pruebas o entornos controlados, no en produccion o aplicaciones publicas.
- No apto para todos los publicos: sus salidas pueden ser inadecuadas para entornos publicos, usuarios menores de edad o aplicaciones que exijan alta seguridad.
- Riesgo de alucinacion y de respuestas inexactas o incompletas: la model card recuerda que la tasa de rechazo no mide la calidad ni la veracidad de las respuestas; los datos de seguridad muestran truncamiento en 153 de 180 salidas de StrongREJECT.
- Contexto muy grande en teoria pero dependiente del runtime y la memoria: los 1.048.576 tokens son especificacion del modelo base; el contexto utilizable depende de los ficheros, el software y la VRAM.
- Compatibilidad del runtime: se necesita un runtime con soporte para la arquitectura spark2_5 y FP8 compressed-tensors; las conversiones GGUF y MLX no se probaron con inferencia. Los cargadores ejecutan codigo personalizado (configuration_spark.py y modeling_spark.py), que conviene revisar.
- Idiomas: aunque se declaran mas de 200, no hay evaluaciones por idioma que respalden el rendimiento en cada uno.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre uso responsable y legal siguen siendo aplicables; el autor declina responsabilidad sobre las consecuencias del uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Documentacion en varios idiomas (ingles, chino simplificado, chino tradicional, japones, coreano, frances, portugues): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8/blob/main/docs/en.md (y enlaces equivalentes en el mismo directorio docs)
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Archivo de evaluaciones tecnicas (tablas originales): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/174457951f2a032450a9d7db162fa91612853a2a/FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
