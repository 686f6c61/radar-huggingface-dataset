# flintglass/Gemma-4-E4B-PrismExtract-GGUF

## Resumen

Gemma-4-E4B-PrismExtract es un modelo de extraccion de datos estructurados desarrollado por flintglass, derivado del modelo base Gemma-4-E4B (familia Gemma de Google, adaptada por el autor). Su proposito concreto es convertir texto libre en JSON que cumpla un esquema predefinido, con especial enfasis en la invariancia matematica (que los valores numericos extraidos coincidan exactamente con los del texto fuente). El autor reporta un 97,67 % de exact match en validacion y un 97,29 % en un test sintetico con esquemas no vistos, manteniendo un 100 % de validez de esquema y de matematicas.

El modelo tiene 7.463.013.674 parametros totales segun los pesos en safetensors, aunque la nomenclatura "E4B" sugiere un tamano efectivo de 4B. Se distribuye principalmente en formato GGUF cuantizado para inferencia en CPU y dispositivos de borde mediante llama.cpp y Ollama, lo que lo hace accesible en portatiles y hardware consumer. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual reside en la demanda de modelos pequenos y fiables para tareas de extraccion estructurada en pipelines de produccion, donde la validez del JSON y la fidelidad numerica son criticas y donde ejecutar modelos frontier de 30x a 160x mas grandes resulta inviable por coste o latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma-4-E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `--ctx-size 8192` |
| Tipos de cuantizacion | Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,0 GB); pesos originales del modelo base presumiblemente safetensors, no disponibles en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo es un fine-tune de flintglass/Gemma-4-E4B-PrismExtract, que a su vez deriva de la familia Gemma-4. El sufijo "E4B" sugiere un modelo de 4B parametros efectivos, aunque los pesos reportados suman 7,46B, posiblemente por incluir capas de embedding o componentes adicionales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion declarada es el entrenamiento orientado a "JSON-schema y math-invariant extraction": el modelo aprende a respetar esquemas arbitrarios y a preservar la fidelidad numerica. El autor menciona un test sintetico con esquemas no vistos (unseen-schema), lo que indica entrenamiento con variedad de esquemas para favorecer la generalizacion. No hay informacion sobre tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Extraccion de datos estructurados: genera JSON conforme a un esquema proporcionado, con validez de esquema reportada del 100 %.
- Invariancia matematica: preserva valores numericos exactos del texto fuente (100 % de validez matematica segun el autor).
- Generalizacion a esquemas no vistos: 97,29 % de exact match en test sintetico con esquemas nuevos.
- Generacion de texto conversacional: el tag `conversational` sugiere soporte de chat multi-turno.
- Inferencia en CPU y dispositivos de borde mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de plantillas Jinja para formateo de prompts (`--jinja` en el quickstart).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de facturas y recibos: el modelo recibe el texto OCR de una factura y un esquema JSON con campos como importe, fecha, IVA y proveedor, devolviendo JSON valido con valores numericos exactos, lo que evita errores de redondeo en contabilidad.
- Procesamiento de formularios y documentos legales: dado un esquema de campos contractuales (partes, fechas, clausulas), el modelo extrae la informacion de texto libre manteniendo fidelidad literal en cifras y referencias.
- Enriquecimiento de datos en pipelines ETL: integrado como paso de transformacion texto-a-JSON en un pipeline, con la garantia de validez de esquema que reduce la necesidad de validacion posterior.
- Extraccion en dispositivos de borde: con la cuantizacion Q4_K_M (5,0 GB) puede ejecutarse en portatiles y equipos con 8-16 GB de RAM mediante llama.cpp u Ollama, sin depender de la nube, util para entornos con requisitos de privacidad.
- Procesamiento de tickets de soporte: extraccion de campos estructurados (categoria, prioridad, producto, numero de pedido) desde descripciones libres de usuarios para enrutamiento automatico.
- Normalizacion de datos cientificos o financieros: extraccion de tablas y cifras de informes en texto a JSON estructurado, aprovechando la invariancia matematica para preservar magnitudes y unidades.
- Servicio local de extraccion via API: desplegado con `llama-server` en el puerto 8080, puede exponer un endpoint HTTP compatible con herramientas que consumen APIs de chat.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Resultado | Variacion reportada |
|---|---|---|
| Validation Exact Match (Val EM) | 97,67 % | +8,00 pts |
| Hard Exact Match (Hard EM) | 97,43 % | +2,00 pts |
| Unseen-schema synthetic test Schema EM | 97,29 % | no disponible |
| Validez de esquema | 100,0 % | no disponible |
| Validez matematica | 100,0 % | no disponible |

El autor afirma superar a LLMs frontier de 30x a 160x mas grandes en la tarea de extraccion, pero no se aportan los nombres ni los resultados de esos modelos comparados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,0 GB para Q4_K_M, 5,4 GB para Q5_K_M y 7,5 GB para Q8_0, mas overhead del contexto (el quickstart usa 8192 tokens).
- GPU recomendadas: no se especifican; al ser GGUF para llama.cpp, funciona en CPU y en GPU consumer. Cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter (A100, H100) si se desea mayor throughput.
- Cabe en GPU consumer: si, con Q4_K_M o Q5_K_M en tarjetas de 8 GB o mas; Q8_0 requiere aproximadamente 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. El autor menciona que supera a LLMs frontier de 30x a 160x mas grandes, pero no identifica cuales. Como referencia cualitativa de categoria (modelos pequenos para extraccion estructurada), podrian considerarse alternativas como modelos de 3-8B con fine-tune para JSON, pero no se aportan sus especificaciones ni resultados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-E4B-PrismExtract | 7,46B (efectivo 4B) | no disponible | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- No se documentan sesgos conocidos, pero al derivar de Gemma-4 hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: aunque la validez de esquema es alta, el modelo puede inventar valores cuando el texto fuente no contiene el dato solicitado; no se documenta un comportamiento de "campo ausente".
- La longitud de contexto no se especifica en la model card; el ejemplo usa 8192 tokens, por lo que documentos muy largos pueden requerir truncado o fragmentacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma-4 de Google, que puede imponer restricciones adicionales de uso aceptable.
- El repositorio pesa 19,0 GB por incluir varias cuantizaciones; descargar solo el archivo necesario.
- No se documenta soporte de tool calling, agentes ni vision, por lo que no es adecuado para tareas que requieran esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- llama.cpp (runtime recomendado): no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
