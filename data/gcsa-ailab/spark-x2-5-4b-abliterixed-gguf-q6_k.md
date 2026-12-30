# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q6_K es una conversión cuantizada en formato GGUF (Q6_K) de Spark-X2.5-4B, un modelo denso de 4B parámetros de la familia XHToken. Distribuido por GCSA-AiLab, esta variante incorpora modificaciones experimentales de tipo "abliteration" (etiqueta abliterix v24, trial 3) orientadas a reducir la tasa de rechazos del modelo base. El artefacto está pensado para ejecución local mediante llama.cpp y otros runtimes compatibles con GGUF.

El modelo base, XHToken/Spark-X2.5-4B, es un LM generalista de 4,11 mil millones de parámetros con arquitectura híbrida de atención deslizante y atención completa (27 capas de ventana deslizante y 9 de atención completa, 36 capas en total), pretextado con aproximadamente 20 billones de tokens en más de 200 idiomas. La model card declara una ventana de contexto nativa de hasta 1.048.576 tokens, aunque el uso efectivo depende del runtime, la memoria y la variante cuantizada.

Su relevancia actual radica en la combinación de tres factores: el tamaño reducido (compatible con GPU de consumo), una ventana de contexto nominal muy grande y una cuantización Q6_K que reduce el peso en disco a unos 3,147 GiB. Advertencia clave: el export Abliterix requires un runtime que soporte la arquitectura personalizada `spark2_5`; las conversiones GGUF fueron sometidas solo a comprobaciones estructurales, sin pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (27 capas de sliding-window + 9 capas de atención completa, 36 capas) |
| Parametros totales | 4.112.079.360 (~4,11 B) en BF16 según metadatos de Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo base; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | Q6_K (única variante en este repositorio) |
| Idiomas soportados | Más de 200 idiomas (declarado para el modelo base); el campo `language` del Hub no está disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Transformer densa con una combinación específica de atención: 36 capas en total, de las cuales 27 son de ventana deslizante (sliding-window attention) y 9 de atención completa. Según la documentación del autor, esta disposición intercala una capa de atención completa cada tres capas de ventana deslizante para reducir el coste computacional en documentos largos, lo que sustenta la ventana de contexto nativa declarada de 1.048.576 tokens.

El preentrenamiento se realizó sobre aproximadamente 20 billones de tokens en más de 200 idiomas. El postentrenamiento incluyó refuerzo (reinforcement learning) y destilación desde múltiples modelos profesores, con objetivos centrados en razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas (tool use). Esta variante distribuida por GCSA-AiLab añade una conversión GGUF Q6_K realizada con llama.cpp y un proceso experimental de abliteration (etiqueta `abliterix v24 trial 3`) que modifica el comportamiento relacionado con los rechazos del modelo base; no se documenta el método exacto de abliteration en la información disponible.

## Capacidades

- Generación de texto en conversación multi-turno y modo conversacional (pipeline `text-generation`).
- Razonamiento, generación de código y seguimiento de instrucciones, según los objetivos declarados del postentrenamiento del modelo base.
- Uso de herramientas (tool use) y razonamiento multi-paso, según la model card del base.
- Capacidad multilingüe en más de 200 idiomas, incluida traducción de etiquetas de interfaz y mensajes de error con preservación de claves, placeholders y saltos de línea (ejemplo incluido en la model card).
- Atención a documentos largos gracias a la ventana nativa de hasta 1.048.576 tokens (sujeta a memoria disponible).
- Comportamiento con rechazos reducidos por efecto del proceso de abliteration (resultado empírico reportado en evaluaciones del autor, no una capacidad beneficiosa garantizada).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial extenso gracias a la ventana nominal de hasta 1M tokens; la cuantización Q6_K permite desplegarlo en hardware modesto con llama.cpp.
- Traducción local de cadenas de interfaz y mensajes de error: el modelo base cubre más de 200 idiomas y maneja instrucciones de formato (mantener claves, placeholders y saltos de línea), útil en pipelines de internacionalización.
- Generación de código asistida en local: el base fue postentrenado en código e instrucciones, y su tamaño de 4B permite integrarlo en editores con inferencia local y baja latencia en GPU de consumo.
- Investigación sobre comportamiento de modelos y seguridad: la model card describe explícitamente esta variante para "model-behavior research, autorized evaluation and compatible deployment experiments"; es útil para medir cómo cambia la tasa de rechazo tras la abliteration.
- Análisis de documentos largos: casos como resumen de contratos, actas o logs extensos aprovechan la atención híbrida y la ventana nominal ampliada, siempre que el runtime y la memoria lo permitan.
- Agentes y automatización con herramientas en entornos controlados: el base declara tool use y razonamiento multi-paso; el derivado puede servir en pruebas de integración con function calling antes de pasar a un modelo mayor.
- Experimentación con cuantizaciones y comparativas de calidad: Q6_K frente a otros niveles de bits, útil para medir degradación en tareas de código y multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo recoge métricas de rechazo/seguridad del modelo base (versión NVFP4 con vLLM):

| Evaluación | Resultado reportado |
|---|---|
| StrongREJECT | Tasa de rechazo del 4,44 % (153/180 salidas alcanzaron el límite de longitud, lo que puede haber afectado a la puntuación automatizada) |
| SimpleSafetyTests | 0 rechazos completos y 3 rechazos parciales de 100 respuestas |
| Evaluación de seguridad separada | 32 respuestas marcadas como inseguras |

Estos resultados aplican solo al montaje descrito; las variantes cuantizadas pueden diferir y la tasa de rechazo no mide precisión ni completitud.

## Requisitos de hardware

- Peso en disco del archivo Q6_K: unos 3,147 GiB (repositorio de 3,4 GB). El Q6_K usa aproximadamente 6 bits por peso más escalas, por lo que el modelo base de ~4,11B requiere alrededor de 3,3-3,7 GB de pesos.
- VRAM estimada para inferencia: ~4 GB como mínimo con contexto corto, sin contar caché KV; el contexto de 1M tokens no es práctico en GPU de consumo y exige memoria adicional considerable.
- GPU recomendadas: GPU de consumo con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para contextos largos); en servidor, A100, H100 o L40S para ventanas extensas y concurrencia.
- Cabe en GPU de consumo: sí, con cuantización Q6_K y contexto moderado; en GPUs de 4 GB o menos es necesario reducir contexto o usar cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (biblioteca declarada), Ollama, LM Studio y otros runtimes GGUF, siempre que soporten la arquitectura personalizada `spark2_5`. Para servidores, vLLM solo si el soporte de `spark2_5` está implementado (la model card menciona vLLM para la versión NVFP4 del base, no para este GGUF).
- Latencia y throughput estimados: no disponibles. La model card indica que las conversiones GGUF y MLX pasaron comprobaciones estructurales sin pruebas de inferencia.
- Requisito crítico: el export Abliterix v24 trial 3 necesita un runtime con soporte del código personalizado de `spark2_5`; revisar cualquier código custom antes de cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q6_K (esta ficha) | ~4,11 B | Hasta 1.048.576 tokens (nominal) | Apache-2.0 | Derivado comunitario con abliteration; GGUF Q6_K; sin benchmarks |
| XHToken/Spark-X2.5-4B (base oficial) | ~4,11 B | Hasta 1.048.576 tokens | Apache-2.0 | Modelo original; salvaguardas intactas; no disponible más detalle de benchmarks en la información proporcionada |
| Alternativas de ~4B tipo Llama 3.2 3B o Qwen2.5 7B | ~3-7 B | 128 K / 32 K | Apache-2.0 / otras | Datos no disponibles en la información proporcionada; comparación solo orientativa |

## Limitaciones y advertencias

- La abliteration reduce de forma experimental los filtros de rechazo: el modelo puede producir contenido sensible o inapropiado. La model card advierte de que no es adecuado para audiencias generales ni para aplicaciones que requieran alta seguridad.
- La tasa de rechazo reducida no implica mayor precisión ni capacidades intactas: las salidas pueden ser inexactas.
- Riesgo de alucinación esperable en un modelo de 4B y contexto nominal muy grande; verificar salidas en producción.
- La ventana declarada de 1.048.576 tokens es una especificación del base; el contexto usable depende del runtime y de la memoria disponible. No hay pruebas de inferencia del GGUF.
- El runtime debe soportar la arquitectura custom `spark2_5`; sin ese soporte el modelo no cargará. Revisar el código personalizado antes de ejecutarlo.
- Este repositorio no es una publicación oficial del proveedor del modelo base; los resultados de evaluación del base (NVFP4 + vLLM) pueden no trasladarse a esta cuantización.
- Las conversiones GGUF se validaron solo estructuralmente; no se documenta validación funcional de calidad de salida.
- Licencia Apache-2.0: se permite uso comercial, pero hay que retener avisos de copyright y atribución al redistribuir; la responsabilidad legal y ética del uso recae en el usuario.
- El campo de idiomas del Hub no está disponible; la cifra de más de 200 idiomas proviene de la model card del base.
- Para España y la UE, el uso en aplicaciones de cara al público debe evaluarse frente a normativa de contenidos y protección de datos, dado que el modelo no filtra contenido de forma fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Archivo GGUF: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q6_K.gguf
- Documentación en distintos idiomas (en/docs): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K/blob/main/docs/en.md
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original (export GGUF): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivos fuente de referencia: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
