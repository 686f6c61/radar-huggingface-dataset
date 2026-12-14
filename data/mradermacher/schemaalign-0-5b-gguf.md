# mradermacher/schemaalign-0.5b-GGUF

## Resumen

SchemaAlign-0.5b es un modelo de lenguaje de 0,5 mil millones de parámetros ajustado mediante PEFT (LoRA) sobre Qwen2.5, desarrollado por el usuario vennyvirtuoso y cuantizado a GGUF por mradermacher. Está especializado en tareas de ETL, mapeo de esquemas (schema mapping) y generación de salidas estructuradas en JSON, orientado a flujos de ingeniería de datos donde se requiere transformar y alinear estructuras de datos entre sistemas heterogéneos.

El modelo se ha entrenado sobre el dataset SchemaAlign y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su tamaño reducido (0,5B) y su naturaleza cuantizada a GGUF lo hacen apto para despliegue en entornos con recursos limitados, incluyendo inferencia en CPU o GPUs de consumo, lo que encaja con su etiquetado como modelo de edge AI.

La relevancia actual radica en la creciente demanda de modelos pequeños y especializados que ejecuten tareas deterministas de transformación de datos de forma local y con bajo coste, evitando el envío de datos sensibles a APIs externas y reduciendo la latencia en pipelines de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5, ajuste PEFT/LoRA) |
| Parametros totales | 0,5 mil millones (según nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5 como arquitectura base (transformer decoder-only) y se ha especializado mediante ajuste fino con PEFT (LoRA) sobre el dataset SchemaAlign, orientado a tareas de mapeo de esquemas y generación de JSON estructurado. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal reside en la especialización vertical: en lugar de un modelo generalista, se ha optimizado un modelo pequeño para una tarea concreta de ingeniería de datos, lo que permite obtener salidas estructuradas fiables con un coste computacional muy reducido. La cuantización a GGUF realizada por mradermacher facilita su ejecución en llama.cpp y entornos similares, con múltiples niveles de compresión que van desde 0,4 GB (Q2_K) hasta 1,1 GB (f16).

## Capacidades

- Generación de texto especializada en tareas de ETL y mapeo de esquemas.
- Producción de salidas estructuradas en JSON (structured outputs).
- Alineación de esquemas entre fuentes de datos heterogéneas.
- Ajuste fino con PEFT/LoRA sobre Qwen2.5, heredando capacidades básicas de generación del modelo base.
- Soporte de conversación (etiqueta conversational en los tags).
- Compatibilidad con endpoints (endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Mapeo de esquemas en pipelines ETL: el modelo puede recibir un esquema origen y un esquema destino y generar la correspondencia de campos en JSON, integrándose en herramientas de integración de datos para automatizar transformaciones repetitivas.
- Validación y normalización de JSON: en procesos de ingesta, el modelo puede reestructurar documentos JSON mal formados o con esquemas inconsistentes hacia un esquema canónico definido, reduciendo el trabajo manual de limpieza.
- Enriquecimiento de datos en entornos edge: al ser un modelo de 0,5B cuantizado a 0,4-0,6 GB, puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi, portátiles sin GPU) para transformar datos localmente sin enviar información sensible a la nube.
- Generación de consultas y transformaciones en herramientas de data engineering: el modelo puede asistir en la creación de mapeos entre tablas de un data warehouse y esquemas de destino, acelerando el desarrollo de pipelines.
- Procesamiento por lotes de bajo coste: en tareas de alto volumen donde cada transformación es sencilla, un modelo de 0,5B ofrece un coste por inferencia muy inferior al de modelos generalistas, con latencia baja en CPU.
- Prototipado rápido de integraciones de datos: los desarrolladores pueden usar el modelo en local para explorar correspondencias entre esquemas antes de codificar reglas deterministas en producción.
- Filtrado y clasificación estructurada previa a ingesta: el modelo puede etiquetar registros según un esquema predefinido, sirviendo como paso previo a sistemas de almacenamiento o validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB para cuantizaciones Q2-Q4, hasta 1,1 GB en f16 (según tamaños de archivo GGUF publicados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| SchemaAlign-0.5b (este) | 0,5B | no disponible | ETL / schema mapping / JSON | Apache 2.0 | GGUF |
| Qwen2.5-0.5B | 0,5B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B | 1,5B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 360M | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |

SchemaAlign-0.5b se diferencia de los modelos generalistas del mismo tamaño por su especialización en tareas de mapeo de esquemas y salidas JSON, a costa de una menor versatilidad fuera de ese dominio. Los modelos generalistas como Qwen2.5-0.5B o SmolLM2-360M ofrecen mayor cobertura de tareas pero no están optimizados para structured outputs ni ETL.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen2.5 y entrenarse sobre un dataset específico, puede heredar sesgos del modelo base y del dataset SchemaAlign.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; en tareas de mapeo de esquemas puede inventar campos o correspondencias inexistentes, por lo que se recomienda validación posterior.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada, lo que dificulta planificar tareas con documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base Qwen2.5 y del dataset SchemaAlign.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica poca validación comunitaria; no hay benchmarks publicados que respalden su rendimiento real. El recuento de parámetros no está verificado y se infiere del nombre del modelo. Se recomienda evaluar exhaustivamente antes de usarlo en producción.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/schemaalign-0.5b-GGUF
- Modelo base: https://huggingface.co/vennyvirtuoso/schemaalign-0.5b
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#schemaalign-0.5b-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
