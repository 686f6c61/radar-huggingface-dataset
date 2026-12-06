# flintglass/Gemma-4-E4B-PrismAgent

## Resumen

Gemma-4-E4B-PrismAgent es un ajuste fino (LoRA SFT fusionado) del modelo multimodal google/gemma-4-e4b-it, desarrollado por el usuario independiente flintglass. Su objetivo es especializar un modelo de 4B de clase "edge" en flujos de trabajo agénticos: llamada a herramientas con la sintaxis nativa de Gemma-4, razonamiento multi-turno sobre servidores MCP (Model Context Protocol), generación de SQL sobre SQLite y salida estructurada en JSON Schema.

El modelo parte de una base Apache-2.0 y se entrena sobre el corpus propio flintglass/PrismMCP-Agent-Corpus, con 1 época de LoRA en BF16 (r=32, alpha=64, lr=6e-5) y fusión posterior en safetensors BF16. El resultado declarado es una mejora de +6,68 puntos en la macro media de cuatro suites de ejecución (5.377 tareas), con un incremento de +12,50 puntos en el benchmark OOD multi-turno PrismMCP-Test y de +26,80 puntos en SQLite en vivo, reduciendo además el consumo de tokens en torno al 44% y el tiempo de reloj un 44%.

Es relevante ahora porque demuestra que un modelo de 4B puede cubrir tareas de agente con tool calling nativo y despliegue en el borde, aunque con concesiones medibles en tareas de un solo turno (BFCL Live y JSON Schema estricto), donde la base rinde mejor. La ficha siguiente recoge solo los datos publicados por el autor; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Gemma-4; detalles internos no disponibles |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); BF16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-e4b-it, un transformer multimodal de tipo image-text-to-text con 7.941.100.832 parámetros totales según los safetensors publicados. No se documentan en la información disponible detalles sobre atención, número de capas, dimensión oculta ni longitud de contexto. El pipeline declarado es text-generation, aunque la clase de carga recomendada es AutoModelForImageTextToText, lo que confirma la naturaleza multimodal de la base.

El entrenamiento consiste en un SFT con LoRA de 1 época en BF16 (r=32, alpha=64, lr=6e-5) sobre el corpus flintglass/PrismMCP-Agent-Corpus, compuesto por trayectorias multi-turno de MCP con licencias Apache-2.0/MIT, datos de tool calling, abstención, SQL sobre SQLite y extracción con JSON Schema. Se declara cero solapamiento con las 5.377 tareas de test. El adaptador se fusiona limpiamente en safetensors BF16. La innovación principal es el uso de la sintaxis nativa de tool calling de Gemma-4 (etiquetas tool_call y tool_response) y la optimización de la eficiencia de tokens, con reducciones del 17% al 41% según la suite.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Llamada a herramientas y function calling con la sintaxis nativa de Gemma-4 (etiquetas tool_call).
- Razonamiento agéntico multi-paso sobre servidores MCP (Model Context Protocol).
- Recuperación de errores y reintentos en cadenas de herramientas.
- Despacho paralelo de herramientas (parallel tool dispatch).
- Generación de SQL sobre SQLite en vivo.
- Salida estructurada conforme a JSON Schema (con rendimiento inferior a la base en esta tarea).
- Abstención y petición de aclaración cuando falta información.
- Capacidades multimodales heredadas de la base (image-text-to-text).
- Modo thinking desactivable mediante enable_thinking=False en la plantilla de chat.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Agentes MCP en producción: el modelo puede orquestar llamadas a servidores MCP multi-turno con recuperación de errores, lo que encaja en asistentes que consultan varias herramientas encadenadas (inventario, facturación, CRM) y necesitan reintentar cuando una llamada falla.
- Automatización de consultas SQLite: con +26,80 puntos sobre la base en sql_sqlite_test, es adecuado para generar y ejecutar consultas SQL en aplicaciones locales o de borde con bases SQLite embebidas.
- Asistente de atención al cliente con herramientas: el soporte de function calling nativo permite consultar stock, estado de pedidos o tickets mediante llamadas estructuradas dentro de una conversación multi-turno.
- Extracción de datos estructurados en pipelines: aunque para JSON Schema puro el autor recomienda PrismExtract, este modelo puede integrarse en flujos donde la extracción convive con llamadas a herramientas y razonamiento multi-paso.
- Despliegue en el borde y dispositivos con recursos limitados: las cuantizaciones GGUF de 5,0 a 7,5 GB permiten ejecución local con llama.cpp en hardware de consumo, útil para agentes offline o con requisitos de privacidad.
- Orquestación de agentes con presupuesto de tokens ajustado: la reducción de tokens del 17% al 41% según la suite lo hace adecuado para entornos con coste por token o latencia crítica.
- Prototipado de flujos agénticos con abstención controlada: su capacidad de pedir aclaración (94,66% en abstention) sirve para asistentes que deben detenerse ante ambigüedad en lugar de inventar.

## Benchmarks y rendimiento

Resultados declarados por el autor con decodificación greedy (do_sample=False, enable_thinking=False) sobre 5.377 tareas de ejecución verificada:

| Benchmark | Tareas | Base gemma-4-e4b-it | PrismAgent | Delta | Tokens medios (base -> entrenado) |
|---|---:|---:|---:|---:|---:|
| OOD PrismMCP-Test (MCP multi-turno) | 1.144 | 43,27% | 55,77% | +12,50 pts | 89,3 -> 52,8 (-41%) |
| SQLite en vivo (sql_sqlite_test) | 1.000 | 55,40% | 82,20% | +26,80 pts | 37,4 -> 31,2 (-17%) |
| BFCL Live (tool calling simple/paralelo) | 2.233 | 75,06% | 67,49% | -7,57 pts | 64,2 -> 42,3 (-34%) |
| JSON Schema estricto (jsonschema_test) | 1.000 | 91,30% | 86,30% | -5,00 pts | 132,6 -> 102,0 (-23%) |
| Macro media 4 suites | 5.377 | 66,26% | 72,94% | +6,68 pts | -44% tiempo de reloj |

Desglose por habilidad en PrismMCP-Test:

| Habilidad MCP | Base | PrismAgent | Delta |
|---|---:|---:|---:|
| Recuperación de errores y reintento | 30,71% | 53,56% | +22,85 pts |
| Síntesis JSON estructurada | 24,52% | 42,15% | +17,63 pts |
| Cadenas de herramientas multi-paso | 51,35% | 60,66% | +9,31 pts |
| Despacho paralelo de herramientas | 32,24% | 38,82% | +6,58 pts |
| Abstención y aclaración | 98,47% | 94,66% | -3,81 pts |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16 GB solo para pesos (7,94B parámetros), más overhead de activaciones y caché KV; se recomienda GPU de 24 GB o superior para margen.
- Cuantización GGUF Q4_K_M (5,0 GB): cabe en GPUs de consumo de 8 GB, como RTX 3060 Ti, RTX 4060 o RTX 3070.
- Cuantización Q5_K_M (5,4 GB) y Q8_0 (7,5 GB): aptas para GPUs de 8-12 GB; Q8_0 requiere al menos 10-12 GB para dejar margen.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB).
- Despliegue: transformers con AutoModelForImageTextToText, llama.cpp y llama-cli (verificado por el autor con GGUF), y potencialmente vLLM o TGI, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: el autor declara una reducción del 44% en tiempo de reloj frente a la base en la evaluación, pero no publica valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismAgent | 7,94B | no disponible | Agente MCP, tool calling, SQL | apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-e4b-it (base) | 7,94B | no disponible | Multimodal generalista | apache-2.0 | Hugging Face |
| flintglass/Gemma-4-E4B-PrismExtract | no disponible | no disponible | Extracción JSON Schema (97,43% Hard EM) | apache-2.0 | Hugging Face |
| flintglass/Gemma-4-E4B-PrismSQL | no disponible | no disponible | SQL especializado | apache-2.0 | Hugging Face |

Frente a la base, PrismAgent mejora en MCP multi-turno y SQL, pero pierde en BFCL Live y JSON Schema estricto. Para extracción pura, el propio autor recomienda PrismExtract. No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- Pierde 7,57 puntos en BFCL Live y 5,00 puntos en JSON Schema estricto respecto a la base; no es la mejor opción para tool calling de un solo turno ni para extracción JSON pura.
- La abstención y aclaración cae 3,81 puntos frente a la base (de 98,47% a 94,66%).
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones muy largas.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en cadenas de herramientas largas; el autor no publica evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica escasa validación comunitaria.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, conviene verificar las condiciones de la base google/gemma-4-e4b-it, también Apache-2.0 según la model card.
- El repositorio ocupa 15,9 GB; el despliegue en BF16 exige hardware de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Variante PrismSQL: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Variante PrismExtract: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Variante PrismGuard: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
- Variante PrismVerify: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify
