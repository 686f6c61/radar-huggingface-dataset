# mradermacher/Nanbeige4.3-3B-Abliterated-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-GGUF es la distribucion en formato GGUF de los pesos cuantizados del modelo Nanbeige4.3-3B-Abliterated, una variante "abliterated" (sin capa de rechazo) del modelo base Nanbeige4.3-3B de shima-ai. La cuantizacion la realiza mradermacher, un conocido autor de versiones GGUF para llama.cpp, e incluye 12 variantes que van desde Q2_K (1,9 GB) hasta f16 (8,4 GB), lo que permite desplegar el modelo en hardware muy modesto.

El modelo emplea una arquitectura de tipo looped-transformer (transformer con bloques recurrentes) orientada a tareas de agente, con soporte para ingles y chino. Con 4.169.800.704 parametros totales segun los metadatos del Hub, se posiciona en la categoria de modelos pequenos (3B) aptos para ejecucion local en GPU de consumo o incluso CPU. La licencia Apache 2.0 facilita su uso comercial.

Su relevancia actual radica en la combinacion de tres factores: un modelo de 3B con capacidad de agente, una variante sin restricciones de rechazo (util para investigacion sobre alineamiento y jailbreaks) y una amplia gama de cuantizaciones GGUF listas para usar con llama.cpp, Ollama o motores compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bloques recurrentes) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un looped transformer, una variante de transformer en la que un conjunto de bloques se ejecuta de forma recurrente (loop) varias veces sobre la misma representacion, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Esta tecnica se asocia con mejoras en razonamiento iterativo y tareas de agente, y es coherente con la etiqueta "agent" de la model card.

El modelo base Nanbeige4.3-3B-Abliterated procede de shima-ai, y esta version GGUF es una cuantizacion estatica generada por mradermacher a partir de los pesos originales en formato transformers. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Abliterated" implica que se ha aplicado una tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir la tendencia del modelo a negarse a responder peticiones.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento iterativo potenciado por la arquitectura looped transformer.
- Orientado a tareas de agente (etiqueta "agent" en la model card).
- Capacidad de conversacion multi-turno (etiqueta "conversational").
- Variante abliterated: menor tasa de rechazo ante peticiones sensibles, util para investigacion sobre alineamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin la capa de rechazo, comparando respuestas con la version original para analizar sesgos y mecanismos de negativa.
- Despliegue local en portatiles y equipos de consumo: con cuantizaciones Q4_K_M de 2,7 GB, el modelo cabe en GPU integradas o en CPU con RAM moderada, ideal para prototipado sin conexion.
- Agentes conversacionales en entornos con recursos limitados: la etiqueta "agent" y el tamano de 3B lo hacen adecuado para asistentes locales que ejecutan tareas multi-paso en ingles o chino.
- Generacion de texto en chino: el soporte nativo de zh lo hace util para aplicaciones orientadas al mercado chino donde modelos mas grandes serian inviables por coste.
- Chatbots de atencion al cliente en produccion ligera: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribucion complejas.
- Educacion e investigacion academica: el rango de cuantizaciones (desde Q2_K hasta f16) permite estudiar el impacto de la precision en el rendimiento de un looped transformer de 3B.
- Pruebas de pipelines GGUF: sirve como banco de pruebas para validar integraciones con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,9 GB (Q2_K) y 8,4 GB (f16); la opcion recomendada Q4_K_M ocupa 2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien es viable en Apple Silicon con Metal.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna de gama media o superior; incluso en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los endpoints compatibles con la API de OpenAI estan indicados por la etiqueta "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-GGUF | 4,17B | no disponible | Apache 2.0 | GGUF | Looped transformer, abliterated, en/zh |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | GGUF, safetensors | Modelo generalista, ampliamente soportado |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | GGUF, safetensors | Fuerte en chino y codigo |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | GGUF, safetensors | Modelo compacto de Google |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no se dispone de datos de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- La variante abliterated elimina la capa de rechazo, por lo que puede generar contenido inapropiado o danino; no es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 3B; la precision factica sera inferior a la de modelos mas grandes.
- Contexto maximo no documentado en la informacion disponible; conviene verificar en el modelo base antes de usarlo en tareas que requieran ventanas largas.
- Soporte limitado a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base procede de shima-ai y conviene verificar los terminos del modelo original.
- La cuantizacion Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El modelo es una cuantizacion de terceros (mradermacher); no hay garantia de que el proceso de cuantizacion preserve todas las capacidades del original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
