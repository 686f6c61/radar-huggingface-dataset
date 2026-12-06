# flintglass/Gemma-4-31B-PrismExtract-GGUF

## Resumen

Gemma-4-31B-PrismExtract es un modelo de extraccion de informacion estructurada derivado de la familia Gemma 4, afinado especificamente para convertir texto libre en JSON conforme a un esquema (JSON-Schema) y para resolver tareas de extraccion con invariancia matematica. Lo publica el usuario flintglass y esta disponible tanto en pesos completos como en esta variante cuantizada en GGUF para su uso con llama.cpp y Ollama. El modelo resuelve el problema de obtener salidas estructuradas fiables a partir de documentos no estructurados (facturas, contratos, correos, formularios) sin necesidad de post-procesado fragil.

El modelo base declara 30.697.345.596 parametros (aproximadamente 31B), lo que lo situa en la gama alta de modelos densos desplegables en una sola GPU de 24 GB cuando se cuantiza a Q4_K_M. Su propuesta de valor se centra en tres metricas declaradas por el autor: 96,33 % de validacion con una mejora de 9,00 puntos, 97,29 % en el conjunto "hard", 97,74 % de coincidencia exacta (EM) en esquemas OOD estrictamente no vistos y 100 % de JSON valido.

Esta ficha cubre la variante GGUF, que es la via practica de despliegue local. La informacion disponible procede de la model card y de los metadatos de Hugging Face; los detalles de arquitectura y entrenamiento no estan documentados en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma 4) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~18 GB), Q5_K_M (~21 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo base pertenece a la familia Gemma 4 y cuenta con 30.697.345.596 parametros; no se indica que emplee mezcla de expertos (MoE), por lo que cabe tratarlo como un modelo denso de aproximadamente 31B. La model card no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni la ventana de contexto.

En cuanto al entrenamiento, la informacion disponible solo indica que el modelo esta especializado en extraccion conforme a JSON-Schema y en invariancia matematica, con resultados declarados sobre conjuntos de validacion, "hard" y esquemas OOD no vistos. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Esta variante GGUF es una cuantizacion verificada con llama-cli del modelo original flintglass/Gemma-4-31B-PrismExtract, sin cambios de arquitectura respecto al original.

## Capacidades

- Extraccion de informacion estructurada: genera JSON conforme a un esquema proporcionado por el usuario (JSON-Schema) a partir de texto libre.
- Salida JSON valida: el autor declara un 100 % de JSON valido en sus evaluaciones, lo que reduce la necesidad de reparacion o reintentos.
- Invariancia matematica: maneja valores numericos, totales y calculos dentro del proceso de extraccion (por ejemplo, importes en facturas).
- Generalizacion a esquemas no vistos: declara 97,74 % de coincidencia exacta en esquemas OOD estrictamente no vistos.
- Generacion de texto conversacional: el tag "conversational" indica soporte de interaccion multi-turno, aunque el foco es la extraccion.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con APIs de inferencia compatibles con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; no se declaran.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto de una factura y un esquema con campos como proveedor, fecha, lineas e importe total, y devuelve JSON listo para insertar en un ERP. Su invariancia matematica y su 100 % de JSON valido lo hacen adecuado para pipelines contables sin post-procesado.
- Procesamiento de contratos y documentos legales: dado un esquema de clausulas, partes y fechas, el modelo extrae los campos estructurados de contratos en texto plano, aprovechando su generalizacion a esquemas OOD para tipos documentales no vistos en entrenamiento.
- Enriquecimiento de correos y formularios: conversion de correos de clientes o formularios web en registros estructurados (nombre, motivo de contacto, prioridad) para su volcado en un CRM, con despliegue local en una GPU de 24 GB mediante Q4_K_M.
- Normalizacion de datos para analitica: extraccion de entidades y metricas de informes y articulos hacia un esquema comun antes de cargarlos en un almacen de datos, reduciendo trabajo manual de limpieza.
- Extraccion en el borde o en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama en hardware propio (24 GB de VRAM o 32 GB de Apple Silicon en Q4_K_M), los documentos sensibles no salen de la infraestructura del cliente.
- Generacion de datos sinteticos estructurados: uso del modelo para producir registros JSON conformes a un esquema en tareas de aumento de datos o pruebas de integracion de sistemas que consumen APIs con contratos definidos.
- Microservicio de extraccion con API compatible: despliegue detras de un endpoint compatible con llama.cpp para ofrecer extraccion bajo demanda a otras aplicaciones internas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los declarados por el autor en la model card, sin comparacion con otros modelos:

| Metrica | Resultado |
|---|---|
| Validacion | 96,33 % (+9,00 pts) |
| Conjunto "hard" | 97,29 % |
| Esquemas OOD estrictamente no vistos (EM) | 97,74 % |
| JSON valido | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB con Q4_K_M y aproximadamente 21 GB con Q5_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) para Q4_K_M; para Q5_K_M conviene margen adicional o GPUs de 24 GB con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con la cuantizacion Q4_K_M; en Apple Silicon con 32 GB de memoria unificada segun la model card.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y endpoints compatibles con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-31B-PrismExtract (GGUF) | ~31B | no disponible | apache-2.0 | GGUF |
| Modelo base flintglass/Gemma-4-31B-PrismExtract | ~31B | no disponible | apache-2.0 | safetensors (presumible) |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion estrecha: esta afinado para extraccion conforme a esquema; su comportamiento en generacion abierta, codigo o razonamiento general puede degradarse respecto al modelo base.
- Riesgo de alucinacion: en extraccion, el riesgo se traduce en valores inventados o campos rellenados incorrectamente; conviene validar la salida contra el esquema y contra la fuente.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base y de sus datos de entrenamiento.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar documentos largos con garantias.
- Licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Gemma 4, que no se detallan en la informacion proporcionada.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- Verificacion: las cuantizaciones se declaran verificadas con llama-cli, pero no hay informes independientes de calidad de las mismas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
