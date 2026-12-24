# mangaba-ai/Mangaba-Agente-Zero-595M

## Resumen

Mangaba-Agente-Zero-595M es un modelo de lenguaje de 595,2 millones de parametros especializado en llamada a funciones (*tool calling*) en portugues e ingles, desarrollado por Mangaba AI. Se presenta como un modelo "crecido" por etapas: partio de pesos aleatorios en un modelo de 125M, se amplio a 409M mediante clonacion de anchura y alcanzo los 595M anadiendo 15 capas por crecimiento en profundidad (*depth growth*).

La propuesta resulta relevante porque demuestra un pipeline de preentrenamiento desde cero sin modelo base de terceros, con tokenizer propio de 32.768 tokens y una ventana de contexto de solo 2.048 tokens, orientado de forma exclusiva a la generacion de llamadas JSON a herramientas y a la decision de cuando no llamar a ninguna. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

El modelo fue entrenado en dos fases sobre una NVIDIA L40S en un centro de datos en Brasil: un preentrenamiento adicional de 0,30 mil millones de tokens en 4 h 28 min y un ajuste supervisado (SFT) de 0,41 mil millones de tokens en 6 h 08 min sobre 283.597 conversaciones con herramientas. Los resultados declarados por el autor muestran un 96,1 % de JSON valido y un 97,3 % de acierto en la decision de llamar o responder sobre 1.855 ejemplos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de estilo Qwen3: 45 capas, dimension 1.152, 18 cabezas (6 de clave/valor, 64 por cabeza), FFN 2.560 |
| Parametros totales | 595.243.008 (37,7 M en el embedding, compartido con la salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura sigue un decodificador estilo Qwen3 con 45 capas, dimension de modelo de 1.152, 18 cabezas de atencion de las que 6 son de clave/valor con 64 dimensiones por cabeza, y una red feed-forward de 2.560 unidades. El tokenizer es un BPE a nivel de bytes propio, de 32.768 tokens, que incluye `<tool_call>`, `<tool_response>` y `<tools>` como tokens unicos para delimitar las llamadas a herramientas. El crecimiento se realizo por etapas: de 125M a 409M mediante clonacion 2x de la anchura, y de 409M a 595M mediante profundidad, insertando 15 capas nuevas (una despues de cada dos) como copias de la anterior con las proyecciones de salida a cero, de modo que la diferencia en logits antes del entrenamiento es exactamente 0.

El preentrenamiento acumulado suma 1,13 mil millones de tokens en el 125M, 0,29 mil millones adicionales en el 409M y 0,30 mil millones mas en el 595M (4 h 28 min en una NVIDIA L40S). La mezcla de datos es constante: 45 % portugues (GigaVerbo-v2, porcion educativa), 25 % ingles (FineWeb-Edu), 15 % codigo (CodeParrot) y 15 % conversaciones con herramientas. El ajuste supervisado posterior empleo 283.597 conversaciones de tool calling (xLAM/APIGen, Glaive, Hermes y las versiones en portugues de function-calling-pt-pt), 0,41 mil millones de tokens durante 6 h 08 min, con orden barajado por epoca y sin repeticion. Las etiquetas de la model card mencionan tambien el optimizador Muon y tecnicas de *hypercloning*, aunque no se detallan hiperparametros de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Llamada a funciones y herramientas con salida JSON valida delimitada por etiquetas tool_call.
- Decision de llamar o no a una herramienta: responde en texto cuando ninguna es aplicable, con el 100 % de acierto declarado en When2Call (568 ejemplos EN/PT).
- Soporte del formato de herramientas estilo OpenAI mediante `apply_chat_template(tools=...)`.
- Capacidad de razonamiento multi-turno limitada al contexto de 2.048 tokens.
- No se documentan capacidades multimodales (vision o audio), ni modo de razonamiento extendido tipo "thinking".
- No se documenta soporte explicito de ejecucion de codigo ni de planeamiento de agentes de varios pasos.

## Casos de uso

- Integracion de asistentes con APIs REST: el modelo traduce una peticion en lenguaje natural en una llamada JSON con nombre y argumentos, por lo que puede conectarse a endpoints existentes mediante un enrutador de tools; sus 96,1 % de JSON valido reducen la necesidad de reintentos.
- Chatbots en portugues de Brasil con acciones sobre sistemas: adecuado para dialogos cortos donde el bot debe consultar una base de datos o reservar recursos; el 97,3 % de acierto en la decision de llamar o responder evita disparos indebidos.
- Agentes con herramientas en entornos corporativos: con un contexto de 2.048 tokens encaja en flujos con un unico turno de usuario mas la definicion de herramientas, por ejemplo enrutado de incidencias o consultas de estado de pedidos.
- Evaluacion y prototipado de pipelines de tool calling: por su tamano reducido y su licencia Apache 2.0 resulta util como modelo de referencia para medir latencia y coste frente a modelos mayores.
- Despliegue en entornos edge y on-premise: con 595 M de parametros y pesos de 2,4 GB en safetensors, puede ejecutarse en GPUs de gama media o incluso CPU con cuantizacion, lo que permite operar sin salida a internet en cumplimiento de normativas de datos.
- Investigacion sobre crecimiento de modelos (*model growth*): permite reproducir el experimento de clonacion de anchura y crecimiento en profundidad, ya que el autor publica los tres eslabones de la cadena (125M, 409M y 595M).
- Generacion asistida con contexto breve: respuestas cortas escoltadas por una llamada estructurada, apropiado para clasificadores de intenciones que ademas devuelven metadatos reservados mediante function calling.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card, medidos sobre 1.855 ejemplos separados antes del entrenamiento, primer turno del asistente y generacion greedy. Una llamada solo cuenta como correcta si el nombre y los argumentos son identicos a la referencia.

| Base de prueba | Ejemplos | JSON valido | Decision correcta | Nombre correcto | Llamada identica |
|---|---:|---:|---:|---:|---:|
| xLAM (ingles) | 325 | 99,4 % | 99,7 % | 96,9 % | 78,2 % |
| xLAM traducido (portugues) | 321 | 99,1 % | 99,7 % | 96,3 % | 76,0 % |
| Glaive | 175 | 100 % | 89,1 % | 64,9 % | 59,5 % |
| ToolACE (ingles) | 201 | 90,5 % | 93,5 % | 68,0 % | 48,8 % |
| ToolACE (portugues) | 201 | 92,1 % | 94,0 % | 68,6 % | 44,2 % |
| When2Call (saber cuando no llamar), EN y PT | 568 | No disponible | 100 % | No disponible | No disponible |
| **General** | **1.855** | **96,1 %** | **97,3 %** | **84,8 %** | **65,0 %** |

Frente al modelo predecesor Mangaba-Agente-Zero-409M, sobre los mismos ejemplos, el 595M mejora en 1,2 puntos el JSON valido, 0,8 puntos el nombre correcto y 3,0 puntos la llamada identica, mientras que retrocede 0,1 puntos en la decision. El avance se concentra en ToolACE (nombre +2,3 en ingles y +5,8 en portugues; llamada identica +5,8 y +4,7) y en xLAM (llamada identica +4,7 y +2,2). En Glaive el 595M queda por debajo del 409M, segun indica el propio autor. Las metricas estan marcadas como no verificadas (`verified: false`) en el model-index.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 1,2 GB de pesos mas activaciones y cache KV; el repositorio ocupa 2,4 GB por incluir el checkpoint y el tokenizer.
- VRAM estimada: entre 2 y 3 GB en bfloat16 para lotes pequenos con contexto de 2.048 tokens; en cuantizacion de 8 bits o 4 bits no documentada oficialmente se reduciria a algo menos de 1 GB.
- GPU recomendadas: el autor uso una NVIDIA L40S para el entrenamiento; para inferencia basta con GPUs consumer como RTX 3060, RTX 4060 Ti o RTX 4090, e incluso una GPU integrada con 4 GB podria alojar el modelo cuantizado.
- Despliegue: compatible con transformers y text-generation-inference (tags del Hub), y en principio convertible a GGUF para llama.cpp u Ollama, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Zero-595M | 595 M | 2.048 | Tool calling en pt/en | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento del alta) |
| Mangaba-Agente-Zero-409M | 409 M | No especificado en la ficha (mismo tokenizer y contexto) | Tool calling en pt/en | Apache 2.0 (asumido por la linea; no confirmado) | Hugging Face |
| Mangaba-Agente-Zero-125M | 125 M | No especificado en la ficha | Tool calling en pt/en | Apache 2.0 (asumido por la linea; no confirmado) | Hugging Face |
| Alternativas de ~0,5-0,6 B con tool calling (p. ej. Qwen3-0.6B) | ~600 M | 32.768 en la familia Qwen3 | Razonamiento general y tool calling | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos publicados frente a modelos de terceros en la informacion disponible; la unica comparacion documentada es la mejora frente al Mangaba-Agente-Zero-409M descrita en la seccion anterior.

## Limitaciones y advertencias

- Contexto muy corto (2.048 tokens): no es apto para conversaciones largas, historiales extensos ni agentes que acumulen muchas llamadas consecutivas.
- Solo portugues (pt-BR) e ingles; otros idiomas (incluido el espanol de Espana) no estan evaluados ni declarados como soportados.
- El rendimiento en ToolACE es notablemente inferior: solo 44-49 % de llamadas identicas y un 90-92 % de JSON valido, lo que sugiere fragilidad con esquemas de argumentos complejos.
- Regresion frente al 409M en Glaive (nombre y llamada identica), lo que indica que el crecimiento en profundidad no beneficia uniformemente a todos los dominios de tool calling.
- Riesgo de alucinacion en nombres de herramientas y argumentos fuera de los patrones vistos en el SFT; la metrica general de llamada identica del 65,0 % implica que aproximadamente uno de cada tres intentos no coincide exactamente con la referencia.
- Las metricas del model-index tienen `verified: false`; son declaraciones del autor sin verificacion independiente.
- Recursos y visibilidad muy limitados: 0 descargas y 0 likes, lo que implica ausencia de revisiones externas y de soporte comunitario.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero no hay declaracion de garantias ni de mitigacion de sesgos.
- El tokenizer incluye etiquetas `tool_call` como tokens unicos; integraciones genericas deberan respetar ese formato o perderan fiabilidad en la delimitacion de llamadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M
- Modelo predecesor (409M): https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-409M
- Modelo origen (125M): https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Coleccion "Modelos base do zero": https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Articulo del autor sobre el 595M: https://www.mangaba.ia.br/artigos/agente-595m-mais-fundo-em-duas-noites
- Articulo del autor sobre el 409M: https://www.mangaba.ia.br/artigos/agente-409m-crescido-em-uma-noite
- Articulo del autor sobre el 125M: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
