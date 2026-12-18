# bartowski/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled es un modelo de generacion de texto de tipo chat derivado de Nanbeige4.3-3B, un transformer de profundidad en bucle (looped-depth transformer), afinado por WarCollarIndustries y cuantizado a GGUF por bartowski. El modelo esta orientado a razonamiento, programacion y matematicas, con el objetivo explicito de reducir el numero de tokens de respuesta evitando el razonamiento excesivo y repetitivo.

La version publicada aqui es una coleccion de cuantizaciones GGUF generadas con llama.cpp (release b13436) e imatrix, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. Segun los metadatos del Hub, el checkpoint fuente tiene 4.169.800.704 parametros (aproximadamente 4B), aunque la denominacion comercial del modelo es 3B.

Su relevancia actual radica en combinar un modelo pequeno con capacidades de razonamiento y soporte de tool calling en un formato desplegable localmente, con licencia Apache 2.0 y soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad en bucle (looped-depth transformer) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub; el nombre del modelo indica 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S (lista parcial en la informacion disponible) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, descrito en la model card como un transformer de profundidad en bucle (looped-depth transformer), una variante en la que ciertos bloques se reutilizan en varias iteraciones para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Sobre esa base, WarCollarIndustries ha realizado un ajuste fino orientado a razonamiento, codigo y matematicas, con enfasis en respuestas mas concisas y en la reduccion de razonamiento repetitivo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se menciona decodificacion especulativa (el campo correspondiente indica "no"). La cuantizacion se ha realizado con llama.cpp b13436 aplicando imatrix, lo que suele mejorar la fidelidad de las cuantizaciones de baja precision. El formato de prompt emplea etiquetas tipo ChatML (`<|im_start|>` / `<|im_end|>`) y un bloque de razonamiento con etiquetas think antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con modo de pensamiento explicito (etiquetas think) orientado a respuestas mas breves y con menos repeticion.
- Programacion y generacion de codigo.
- Matematicas y resolucion de problemas cuantitativos.
- Soporte de tool calling / function calling mediante un formato XML especifico (`<tools>`, `<tool_call>`, `<function=...>`, `<parameter=...>`).
- Capacidades agenticas y de razonamiento multi-paso, segun las etiquetas del modelo.
- Multilingue limitado a ingles y chino.
- Entrada exclusivamente de texto (sin vision ni audio).

## Casos de uso

- Asistente de programacion local: el modelo puede generar y explicar codigo en un entorno sin conexion usando llama.cpp u Ollama, aprovechando su soporte de tool calling para invocar funciones de un IDE o de un pipeline de CI/CD.
- Automatizacion de tareas agenticas: con el formato XML de herramientas documentado, puede integrarse en agentes que consultan APIs (por ejemplo, precios de acciones en el ejemplo de la model card) y encadenan varias llamadas.
- Tutoria de matematicas en ingles o chino: su enfasis en respuestas concisas con bloque de razonamiento lo hace util para explicaciones paso a paso sin exceso de verbosidad.
- Chat de atencion al cliente en entornos con recursos limitados: al caber en GPU de consumo en cuantizaciones Q4, es viable desplegarlo en estaciones locales o servidores pequenos para conversaciones multi-turno.
- Prototipado rapido de aplicaciones de razonamiento: su tamano reducido permite iterar en portatiles con 8-16 GB de RAM o VRAM antes de escalar a modelos mayores.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, puede usarse en pipelines internos donde no se permite enviar codigo a servicios en la nube.
- Evaluacion de tecnicas de cuantizacion: la disponibilidad de un rango amplio de cuantizaciones (bf16 a Q4_K_S) permite comparar calidad y rendimiento en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun la cuantizacion: bf16 8,34 GB; Q8_0 4,43 GB; Q6_K 3,61 GB; Q5_K_M 3,19 GB; Q4_K_M 2,68 GB; Q4_K_S e IQ4_NL 2,68 GB.
- Cabe en GPU de consumo: cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M; con 4 GB o menos conviene Q4_K_S o cuantizaciones inferiores no listadas en el extracto.
- GPU recomendadas: no hay datos especificos del autor; por tamano, RTX 3060/4060 (8 GB) en Q4_K_M, RTX 4070/4080 o superiores para Q6_K/Q8_0. En A100/H100 el modelo queda muy sobredimensionado en memoria y solo tendria sentido por agregacion de peticiones.
- Opciones de despliegue: llama.cpp (release b13436 o posterior), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo TGI/vLLM en su version original, aunque esta publicacion es exclusivamente GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo compite en la categoria de modelos de 3-4B con razonamiento y tool calling (por ejemplo, variantes pequenas de Qwen o Llama), pero no hay datos verificables en esta ficha para establecer comparaciones numericas.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled (este) | ~4,17B (checkpoint fuente) | No disponible | Apache 2.0 | GGUF (esta publicacion) |
| Alternativas de 3-4B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion propio de modelos de ~3-4B, especialmente en matematicas y codigo complejo; conviene validar salidas en produccion.
- El ajuste fino esta orientado a respuestas breves; puede perder detalle en tareas que requieran explicaciones extensas.
- El nombre comercial (3B) no coincide con el recuento de parametros del Hub (~4,17B), lo que puede afectar a estimaciones de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino provienen de terceros (Nanbeige y WarCollarIndustries); conviene revisar las condiciones del modelo base original.
- El formato de tool calling es un XML propio, no el formato JSON estandar de OpenAI; requiere adaptacion en el cliente.
- Esta publicacion es solo GGUF; no incluye safetensors ni pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/bartowski/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada para cuantizar: https://github.com/ggml-org/llama.cpp/releases/tag/b13436
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-GGUF/blob/main/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-Q4_K_M.gguf
