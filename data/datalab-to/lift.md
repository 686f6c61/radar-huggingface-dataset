# datalab-to/lift

## Resumen

lift es un modelo de extracción estructurada desarrollado por Datalab, diseñado específicamente para convertir documentos PDF e imágenes en objetos JSON que cumplen un esquema proporcionado por el usuario. Se apoya en decodificación restringida por esquema (schema-constrained decoding), lo que garantiza que la salida sea siempre JSON válido y con los tipos correctos, eliminando la necesidad de post-procesado o validación adicional. El modelo está construido sobre la arquitectura Qwen 3.5, con 9.653 millones de parámetros totales, y se distribuye en formato safetensors bajo licencia OpenRAIL-M modificada.

El problema que resuelve es concreto y recurrente en producción: la extracción fiable de datos estructurados a partir de documentos no estructurados (facturas, contratos, informes). A diferencia de los modelos de propósito general, lift procesa documentos multipágina en una sola pasada, incluyendo valores que se extienden entre páginas, y acepta cualquier JSON Schema estándar. Su relevancia actual radica en que ofrece una alternativa local y ejecutable en una sola GPU con una precisión de campo del 90,2% en el benchmark propio de Datalab, superando a Qwen3.5-9B base (76,3%) y a NuExtract3 (81,5%), y con una latencia mediana de 9,5 segundos por documento, notablemente inferior a la de los servicios en la nube comparados.

El modelo se distribuye con herramientas de CLI (`lift_extract`), una app Streamlit denominada Schema Studio para construir y probar esquemas, y soporte para dos modos de inferencia: local con HuggingFace Transformers y remoto mediante servidor vLLM. El repositorio ocupa 38,7 GB y acumula 2.860 descargas y 211 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 (tag `qwen3_5`), modalidad image-text-to-text |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M modificada (pesos); codigo Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 38,7 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

lift se construye sobre Qwen 3.5, un transformer multimodal de tipo image-text-to-text, con 9,65 mil millones de parámetros. El modelo procesa imágenes de página renderizadas como entrada y genera JSON como salida, lo que implica que la extracción se realiza sobre la representación visual del documento en lugar de sobre texto extraído por OCR. La innovación técnica central es la decodificación restringida por esquema: el JSON Schema proporcionado por el usuario se utiliza para limitar el espacio de decodificación, garantizando que la salida sea siempre válida respecto al esquema y con los tipos correctos (string, number, integer, boolean, arrays y objetos anidados).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo soporta procesamiento de documentos multipágina en una sola pasada, incluyendo la agregación de valores que abarcan varias páginas, lo que sugiere un diseño de contexto adaptado a documentos largos (el benchmark incluye documentos de 6 a 64 páginas). La model card menciona créditos a HuggingFace Transformers, vLLM y Qwen 3.5, pero no detalla el proceso de ajuste ni los datos utilizados.

## Capacidades

- Extracción de datos estructurados desde PDFs e imágenes, devolviendo JSON conforme a cualquier JSON Schema estándar.
- Decodificación restringida por esquema que garantiza salida válida y bien tipada sin post-procesado.
- Procesamiento de documentos multipágina en una sola pasada, incluyendo valores que se extienden entre páginas.
- Manejo de esquemas con tipos `string`, `number`, `integer`, `boolean`, arrays de estos tipos, arrays de objetos y objetos anidados.
- Gestión de campos ausentes: los campos genuinamente no presentes en el documento se devuelven como `null`.
- Soporte de campos `required` y `description` en el esquema para guiar la extracción.
- Dos modos de inferencia: local con HuggingFace Transformers y remoto con servidor vLLM.
- CLI (`lift_extract`) para archivos individuales, esquemas en línea o directorios completos.
- Schema Studio: aplicación Streamlit para construir, guardar y probar esquemas contra documentos propios.
- Limitación de rango de páginas mediante `page_range` (por ejemplo `"0-5"`).
- Soporte de endpoint remoto configurable mediante la variable `VLLM_API_BASE`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de cuentas por pagar: extraer número de factura, importe total, líneas de detalle y fechas de facturas en PDF con un esquema fijo, aprovechando la precisión de campo del 90,2% y la latencia de 9,5 s por documento para procesar lotes en una sola GPU.
- Procesamiento de contratos multipágina: definir un esquema con partes intervinientes, fechas de vigencia, cláusulas y cuantías, y extraer los valores aunque abarquen varias páginas, gracias al procesamiento multipágina en una pasada.
- Digitalización de informes financieros: convertir tablas y agregaciones multi-fuente de informes de 6 a 64 páginas en JSON estructurado para su carga en bases de datos o sistemas de BI.
- Integración en pipelines documentales con vLLM: desplegar `lift_vllm` como servidor y llamar a `lift_extract` desde procesos automatizados de ingesta, con la opción de apuntar a un servidor remoto mediante `VLLM_API_BASE`.
- Construcción de esquemas iterativa con Schema Studio: usar la app Streamlit para diseñar y validar esquemas contra una muestra de documentos antes de fijarlos en producción, reduciendo errores de definición.
- Extracción de campos con distractores y valores nulos: en documentos con campos casi coincidentes o ausentes, el modelo devuelve `null` en los campos no presentes, lo que facilita la validación posterior.
- Prototipado local en una estación de trabajo: ejecutar el modelo con HuggingFace Transformers (`pip install lift-pdf[hf]`) para pruebas sin depender de servicios en la nube.
- Procesamiento por lotes de directorios: usar la CLI para recorrer un directorio completo de PDFs y generar salidas JSON con un esquema guardado.

## Benchmarks y rendimiento

Evaluación sobre un benchmark propio de 225 documentos (6–64 páginas por documento, ~11.000 campos puntuados) con casos adversarios: valores entre páginas, listas exhaustivas, campos que deben quedar nulos, distractores casi coincidentes y agregación multi-fuente. Puntuación determinista por coincidencia exacta. Todos los modelos reciben las mismas imágenes de página renderizadas y extraen cada documento en una sola pasada.

| Modelo | Tamano | Precision por campo | Precision documento completo | Latencia mediana* | Caracteristicas |
|---|---|---|---|---|---|
| Datalab API | — | 95,9% | 44,4% | 30,8 s | Citas + verificación |
| Gemini Flash 3.5 | — | 91,3% | 40,0% | 28,1 s | — |
| lift | 9B | 90,2% | 20,9% | 9,5 s | — |
| Azure Content Understanding | — | 83,4% | 22,2% | 73,7 s | — |
| NuExtract3 | 4B | 81,5% | 8,4% | 8,3 s | — |
| Qwen3.5-9B | 9B | 76,3% | 24,0% | 16,8 s | — |

*Por documento, 8 peticiones concurrentes. Modelos locales (lift, Qwen3.5-9B, NuExtract3) servidos con vLLM en una sola GPU; Gemini, Datalab y Azure vía API. La latencia varía con el hardware y la carga; tratar como relativa, no absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9,65B parámetros en safetensors, los pesos en precisión completa rondan los 19 GB; en cuantización de 8 bits aproximadamente 10 GB y en 4 bits aproximadamente 5-6 GB, aunque el modelo no documenta cuantizaciones soportadas.
- GPU recomendadas: no se especifican. El benchmark se ejecutó con vLLM en una sola GPU sin identificar el modelo concreto.
- Cabe en GPU de consumo: no confirmado. Por tamaño, una GPU con 24 GB de VRAM (RTX 4090, RTX 3090) podría alojar los pesos en precisión reducida, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: vLLM (modo recomendado, `lift_vllm`), HuggingFace Transformers (`--method hf`, requiere `pip install lift-pdf[hf]`), servidor remoto vía `VLLM_API_BASE`.
- Latencia: mediana de 9,5 s por documento con 8 peticiones concurrentes en una sola GPU con vLLM, según el benchmark del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Precision por campo | Precision documento completo | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lift | 9B | 90,2% | 20,9% | 9,5 s | OpenRAIL-M modificada | Pesos en Hugging Face |
| NuExtract3 | 4B | 81,5% | 8,4% | 8,3 s | no disponible | no disponible |
| Qwen3.5-9B | 9B | 76,3% | 24,0% | 16,8 s | no disponible | no disponible |
| Datalab API | — | 95,9% | 44,4% | 30,8 s | servicio propietario | API de pago |

lift ofrece la mayor precisión por campo entre los modelos locales comparados (90,2% frente a 81,5% de NuExtract3 y 76,3% de Qwen3.5-9B), con una latencia inferior a la de Qwen3.5-9B y ligeramente superior a NuExtract3. La API propietaria de Datalab supera a lift en precisión (95,9% por campo, 44,4% por documento completo) pero con mayor latencia y dependencia de servicio externo. En precisión por documento completo, Qwen3.5-9B (24,0%) supera a lift (20,9%), lo que indica que lift acierta más campos individuales pero falla con más frecuencia en al menos un campo por documento.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos usan una OpenRAIL-M modificada, gratuita para investigación, uso personal y startups con menos de 5 millones de dólares de financiación o ingresos. No puede usarse de forma competitiva con la API de Datalab. Para uso comercial más amplio se requiere licencia de pago.
- Precisión por documento completo limitada: solo el 20,9% de los documentos se extraen con todos los campos correctos, frente al 44,4% de la API de Datalab; para flujos donde un solo error invalida el documento, esto puede ser insuficiente.
- Sin verificación ni citas integradas: la model card indica que la verificación por campo, las citas y las puntuaciones de confianza solo están disponibles en la API alojada de Datalab, no en el modelo local.
- Idiomas soportados no documentados: no se especifica qué idiomas maneja, lo que impide garantizar su comportamiento en documentos en castellano u otras lenguas sin evaluación propia.
- Longitud de contexto no disponible: aunque el benchmark cubre documentos de hasta 64 páginas, no se publica la ventana de contexto exacta ni cómo se gestionan documentos que la excedan.
- Riesgo de alucinación: aunque la decodificación restringida por esquema garantiza JSON válido, no garantiza que los valores sean correctos; el modelo puede rellenar campos con valores plausibles pero erróneos, especialmente en documentos con distractores.
- Dependencia de la calidad del esquema: la model card recomienda mantener los esquemas simples y escribir descripciones en campos no evidentes; esquemas mal definidos degradan la extracción.
- Sin datos sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad.
- Requisitos de hardware no publicados: no se especifican VRAM, GPU recomendadas ni cuantizaciones soportadas, lo que dificulta planificar el despliegue.
- Cuantizaciones no documentadas: no se indica si existen versiones GGUF u otros formatos para despliegue en CPU o GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datalab-to/lift
- Playground gratuito: https://www.datalab.to/playground
- API alojada de Datalab: https://www.datalab.to/
- Precios y licencias comerciales: https://www.datalab.to/pricing
- Comunidad en Slack: https://www.datalab.to/community
- Changelog de la plataforma: https://docs.datalab.to/platform/changelog
- HuggingFace Transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- Qwen 3.5: https://github.com/QwenLM/Qwen3
