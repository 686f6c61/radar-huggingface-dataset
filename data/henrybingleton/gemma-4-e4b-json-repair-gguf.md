# HenryBingleton/gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma 4 E4B — Signal Refinery V2 JSON Repair es un ajuste fino (fine-tune) del modelo Google Gemma 4 E4B-it, publicado por el desarrollador independiente HenryBingleton bajo el identificador `HenryBingleton/gemma-4-E4B-json-repair-GGUF`. El modelo está especializado en una única tarea: recuperar JSON estrictamente válido según RFC 8259 a partir de flujos truncados, cadenas sin cerrar, volcados de diccionarios de Python/JS, logs de contenedores con ruido y prosa conversacional que envuelve la carga útil. Se distribuye en formato GGUF y está pensado para su uso con llama.cpp, LM Studio u otros runtimes compatibles.

El ajuste se ha realizado sobre el conjunto de datos Signal Refinery V2 (2.250 filas de entrenamiento), con una partición de validación independiente de 250 filas que cubre ocho categorías de fallo. Según la model card, el fine-tune alcanza un 100 % de JSON válido parseable en esa partición, frente al 96,8 % del modelo base, y eleva la coincidencia exacta de esquema y valores del 93,2 % al 98,0 %. La licencia declarada es Apache 2.0.

El modelo es relevante en el contexto de pipelines de function calling y MCP (Model Context Protocol), donde la robustez frente a salidas malformadas reduce la necesidad de reintentos y de capas de reparación externas. No obstante, se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin documentación sobre arquitectura interna ni parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del fine-tune; únicamente indica que se parte de `google/gemma-4-E4B-it`. No se especifican el número de parámetros, la longitud de contexto, el tipo de transformer ni si emplea mezcla de expertos. Tampoco se detalla el método de ajuste (SFT, LoRA, QLoRA u otro), la tasa de aprendizaje, el número de épocas ni la composición exacta del dataset más allá del recuento de filas.

Los datos de entrenamiento provienen del conjunto Signal Refinery V2, con 2.250 filas de entrenamiento y 250 de validación. Las categorías de fallo cubiertas incluyen, según la tabla de resultados, `unclosed_quote_stream_cut`, `python_js_dict_dump`, `truncation_and_commas` y otras cinco no nombradas explícitamente. Existe una muestra estratificada gratuita de 100 filas publicada en Hugging Face y un dataset comercial completo de 2.500 filas (con pistas directas y de razonamiento) distribuido a través de Gumroad. La model card menciona la existencia de etiquetas think en la pista de razonamiento del dataset comercial, sin detallar su uso en el fine-tune publicado.

## Capacidades

- Recuperación de JSON estrictamente válido (RFC 8259) a partir de texto corrupto o incompleto.
- Reparación de cadenas sin cerrar y flujos cortados a mitad de emisión (`unclosed_quote_stream_cut`).
- Conversión de volcados de diccionarios de Python y objetos JS a JSON canónico.
- Extracción de cargas útiles JSON embebidas en logs de contenedores con ruido.
- Eliminación de prosa conversacional que envuelve la carga útil JSON generada por otros LLM.
- Corrección de truncamientos y comas mal colocadas (`truncation_and_commas`).
- Soporte declarado para function calling y structured output mediante etiquetas de la comunidad (`function-calling`, `structured-output`, `mcp`).
- Salida determinista recomendada con `temperature=0.0`.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Reparación de salidas de function calling en producción: cuando un LLM emite argumentos JSON truncados o con comillas sin cerrar, este modelo puede actuar como capa de recuperación antes de invocar la herramienta, reduciendo los fallos de parseo en pipelines de agentes.
- Integración en servidores MCP: como paso de normalización de las cargas útiles intercambiadas entre cliente y servidor, garantizando que el JSON cumpla RFC 8259 antes de su validación de esquema.
- Limpieza de logs de contenedores: extracción de configuración estructurada embebida en líneas de log con ruido, útil en herramientas de observabilidad y diagnóstico automatizado.
- Migración de configuraciones legacy: conversión de volcados de diccionarios de Python o literales JS a JSON canónico para su consumo por servicios que exigen JSON estricto.
- Preprocesado en pipelines RAG o ETL: normalización de metadatos y payloads generados por otros modelos antes de indexarlos o almacenarlos en bases de datos documentales.
- Validación en CI/CD de prompts y plantillas: ejecución del modelo sobre salidas truncadas de forma determinista para verificar que las plantillas de structured output generan JSON parseable.
- Capa de tolerancia a fallos en gateways de LLM: reparación de respuestas antes de devolverlas al cliente, evitando errores 500 por `json.loads()` fallido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de validación de 250 filas no vistas, con `temperature=0.0`:

| Metrica | Gemma 4 E4B base | Fine-tune Signal Refinery V2 | Delta |
|---|---|---|---|
| JSON valido parseable | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 % (0 fallos de sintaxis) |
| Coincidencia exacta de esquema y valores | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 % (-70,6 % tasa de error) |
| Recuperacion de flujo cortado (`unclosed_quote_stream_cut`) | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 % |
| Coercion de dict Python/JS (`python_js_dict_dump`) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 % |
| Cargas truncadas (`truncation_and_commas`) | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base, que no se especifica en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp y LM Studio (mencionados explícitamente en la model card, con soporte de gramática JSON y aplicación de esquema); otros runtimes compatibles con GGUF no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base `google/gemma-4-E4B-it` sirve como referencia directa de comparación en la tabla de benchmarks anterior (mejora de +3,2 puntos en JSON parseable y +4,8 puntos en coincidencia exacta). Para alternativas especializadas en reparación de JSON no hay información disponible.

## Limitaciones y advertencias

- Modelo publicado con cero descargas y cero likes; no hay evidencia de uso en producción ni validación independiente de los resultados reportados.
- Los benchmarks proceden exclusivamente de la partición de validación del propio autor; no se han verificado de forma externa.
- El modelo declara únicamente inglés; el rendimiento en otros idiomas no está documentado.
- La model card advierte de que es necesario eliminar los bloques de código Markdown antes de llamar a `json.loads()`, o bien activar la gramática JSON o la aplicación de esquema en LM Studio o llama.cpp.
- Riesgo de alucinación en la reconstrucción de valores: al reparar flujos truncados, el modelo puede inferir contenido ausente; la coincidencia exacta de esquema y valores es del 98,0 %, no del 100 %.
- La licencia Apache 2.0 se declara sobre el fine-tune, pero el modelo base Gemma de Google tiene sus propios términos de uso que conviene revisar antes de un despliegue comercial.
- El dataset comercial completo se distribuye por separado en Gumroad; la muestra gratuita es de solo 100 filas.
- No se especifican parámetros, contexto ni arquitectura, lo que dificulta la planificación de recursos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/gemma-4-E4B-json-repair-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de muestra (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Dataset comercial Signal Refinery V2: https://powerstream.gumroad.com
