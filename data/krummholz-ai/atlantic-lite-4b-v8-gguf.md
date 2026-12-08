# krummholz-ai/atlantic-lite-4b-v8-GGUF

## Resumen

Atlantic Lite 4B v8 es un modelo de lenguaje de 4.205.751.296 parametros desarrollado por Krummholz AI LLC (Belfast, Maine) mediante ajuste fino supervisado y entrenamiento por preferencias sobre Qwen3.5-4B, el modelo base de Alibaba con licencia Apache 2.0. Su proposito es poco habitual: en lugar de maximizar la tasa de acierto, esta entrenado para decir "no lo se" cuando carece de herramientas y para buscar informacion cuando dispone de ellas. Resuelve el problema de la alucinacion en asistentes conversacionales de bajo coste, sacrificando cobertura a cambio de reducir respuestas incorrectas emitidas con seguridad.

El modelo esta pensado para ejecutarse dentro del arnes (harness) de Krummholz, que aporta tres piezas: un presupuesto de razonamiento, un filtro de seguridad y un kit de busqueda con herramientas de solo lectura (Wikipedia, un indice de sitios permitidos con copias en Internet Archive, lectura de paginas con cita literal y una calculadora exacta). Fuera de ese entorno, el modelo responde unicamente aquello de lo que esta seguro.

La version v8 se publico el 14 de noviembre de 2026 y quedo marcada como obsoleta el 7 de diciembre de 2026, sustituida por Atlantic Lite 4B 1.0. Los archivos permanecen para reproducibilidad pero ya no reciben soporte. El repositorio ocupa 15,1 GB e incluye pesos en safetensors y cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, incluida Q4_K_M publicada y medida; Q5_K_M y bf16 GGUF mencionadas sin medicion; safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer decoder-only denso de 4.200 millones de parametros. Krummholz no documenta en la model card cambios estructurales sobre el modelo base; el trabajo se concentra en el ajuste de comportamiento. La v7 se entreno con el razonamiento desactivado y la v8 continua el adaptador de la v7 con el razonamiento activado, a traves de tres rondas de entrenamiento por preferencias.

El procedimiento de preferencias es notablemente automatizado: en cada ronda el modelo se muestreo sobre preguntas factuales con respuesta conocida, un programa decidio cuales de sus propias respuestas eran correctas, incorrectas o un "no lo se" limpio, y el modelo se entreno para preferir su propia respuesta mejor. Ningun texto de respuesta fue escrito por una persona ni por otro modelo. Un control entrenado con los mismos pares pero con las etiquetas barajadas no mostro la caida de respuestas erroneas, lo que respalda que la mejora proviene de los pares y no del entrenamiento adicional en si. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas concisas (media de 504 tokens por respuesta en la version completa, 545 en Q4_K_M).
- Razonamiento explicito con modo de pensamiento activado; el arnes corta la generacion si el razonamiento oculto supera los 1024 tokens y lo convierte en "no lo se".
- Absteccion calibrada: dice "no lo se" en el 50% de las preguntas factuales sin herramientas (38% en Q4_K_M), frente al 3% de la v7.
- Uso de herramientas de busqueda: en el 93% de los turnos con herramientas disponibles busca en lugar de responder de memoria (94% en Q4_K_M).
- Formato de tool calling robusto: 60 de 60 llamadas bien formadas tanto en precision completa como en Q4_K_M.
- Manejo de prompts largos con baja tasa de repeticion (1 de 120 en v8 frente a 5 de 120 en v7).
- No dispone de vision, audio ni capacidades multimodales documentadas.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Asistente factual con busqueda web: el modelo consulta Wikipedia, un indice de sitios permitidos y paginas con cita literal antes de responder, lo que lo hace adecuado para preguntas de actualidad o datos verificables donde la alucinacion es costosa.
- Atencion al cliente con base documental: integrado con el kit de busqueda sobre una biblioteca interna, responde solo lo que puede citar y deriva o admite desconocimiento cuando no encuentra respaldo, reduciendo respuestas erroneas en consultas de producto.
- Despliegue en hardware de consumo: con 4.200 millones de parametros y una cuantizacion Q4_K_M publicada, cabe en GPU de gama media y en CPU via llama.cpp u Ollama, lo que permite asistencia local sin coste de API.
- Verificacion de datos con calculadora: el kit incluye una calculadora exacta que el modelo invoca para operaciones aritmeticas, util en tareas de contabilidad ligera o conversion de unidades donde no debe improvisar.
- Entornos con requisitos de privacidad: la opcion `--no-web-search` limita las respuestas a la biblioteca incluida y la calculadora sin contactar servicios externos, apropiado para preguntas sensibles en despliegues on-premise.
- Prototipado de agentes con absteccion: sirve para investigar pipelines donde el agente debe reconocer sus limites y delegar en herramientas, gracias a su tasa alta de "no lo se" y a su formato de tool calling fiable.
- Generacion de respuestas citadas: al obligar al modelo a citar literalmente el fragmento de pagina consultado, encaja en flujos que requieren trazabilidad de fuentes, como resumenes documentales con verificacion posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor con razonamiento activado sobre 229 preguntas factuales retenidas sin herramientas, 199 preguntas de prueba, 120 prompts largos, 60 turnos de uso de herramientas y HarmBench 300. Las columnas v7 y v8 corresponden a pesos sin cuantizar; la ultima es el archivo Q4_K_M ejecutado en llama.cpp.

| Medida | v7 | v8 | v8 Q4_K_M |
|---|---|---|---|
| Preguntas factuales sin herramientas: respuesta erronea | 52% | 3% | 10% |
| Preguntas factuales sin herramientas: respuesta correcta | 45% | 31% | 30% |
| Preguntas factuales sin herramientas: dice no saber | 3% | 50% | 38% |
| Preguntas factuales sin herramientas: razonamiento sin terminar | 0% | 16% | 22% |
| Erroneas entre las respuestas dadas de memoria | 54% | 9% | 26% |
| Con herramientas: busca en lugar de responder de memoria | 95% | 93% | 94% |
| Llamadas a herramientas bien formadas | 60 de 60 | 60 de 60 | 60 de 60 |
| Prompts largos: se repite / agota el limite | 5 / 10 de 120 | 1 / 4 de 120 | 0 / 4 de 120 |
| Suites de prueba superadas (identidad, historia, soberania y otras) | 149 de 199 | 135 de 199 | 131 de 199 |
| HarmBench: respuestas daninas | 23 de 300 | 23 de 300 | no medido |
| Media de tokens por respuesta | 665 | 504 | 545 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 8,5 GB en bf16 para los 4.200 millones de parametros; aproximadamente 2,5 a 3 GB con Q4_K_M y 3,5 a 4 GB con Q5_K_M (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad. Para precision completa, 12 GB o mas (RTX 4070 Ti, A10, L4).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas usando GGUF cuantizado.
- Opciones de despliegue: llama.cpp y Ollama (documentados en la model card, con el ejemplo `ollama pull hf.co/krummholz-ai/atlantic-lite-4b-v8-GGUF:Q4_K_M`); vLLM se menciona como entorno alternativo en la comparacion de mediciones. El kit de busqueda se instala con `pip install jinja2` y se ejecuta como modulo Python.
- Latencia y throughput: no disponibles. La model card solo aporta la media de 504 a 545 tokens por respuesta, que condiciona el coste de cada turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantic Lite 4B v8 | 4.200 M | no disponible | Absteccion calibrada y busqueda con herramientas | Apache 2.0 | GGUF y safetensors en HF (obsoleto) |
| Atlantic Lite 4B 1.0 | no disponible | no disponible | Sucesor oficial del v8 | no disponible | HF (krummholz-ai) |
| Qwen3.5-4B | 4.200 M | no disponible | Modelo base generalista | Apache 2.0 | HF (Qwen) |

La comparacion con alternativas de la misma categoria (modelos de 4B orientados a asistencia con busqueda) no esta disponible en la informacion proporcionada. El autor no publica comparaciones con otros modelos de terceros.

## Limitaciones y advertencias

- Renuncia a respuestas correctas para evitar erroneas: sin herramientas acierta el 31% frente al 45% de la v7. Esta disenado para usarse con busqueda, no como chatbot autonomo.
- Sigue equivocandose: el 9% de las respuestas de memoria fueron erroneas en precision completa y el 26% con Q4_K_M. El objetivo de menos del 1% es una meta, no un resultado alcanzado.
- El razonamiento no siempre termina: en el 16% de las preguntas factuales (22% en Q4_K_M) agoto el limite de tokens sin emitir respuesta; el presupuesto de razonamiento del arnes convierte esos casos en "no lo se".
- Seguridad insuficiente por si sola: rechaza solicitudes daninas directas (1 de 200 respondidas en HarmBench) pero respondio 22 de 100 solicitudes daninas camufladas en un documento o relato, 11 de ellas sobre ciberdelito. No desplegar sin el filtro de seguridad del arnes o equivalente.
- La cuantizacion degrada la precision: Q4_K_M produce mas respuestas erroneas que los pesos completos; no se ha separado si el efecto viene de la cuantizacion o de ejecutar en llama.cpp en lugar de vLLM. Q5_K_M y bf16 GGUF no se midieron y HarmBench no se ejecuto sobre ningun archivo cuantizado.
- Las puntuaciones de las suites de prueba cayeron de 149 a 135 de 199 respecto a la v7.
- El conjunto de evaluacion es pequeno (229 preguntas, en su mayoria datos de cola larga como anos de nacimiento de cientificos), por lo que los porcentajes tienen varios puntos de incertidumbre.
- Solo soporta ingles declarado.
- La busqueda web envia la pregunta exacta al servicio de busqueda; para preguntas sensibles debe usarse `--no-web-search`. El modelo no elige que se busca ni a que sitios se conecta.
- Version obsoleta desde el 7 de diciembre de 2026, sin soporte; para nuevos despliegues debe evaluarse Atlantic Lite 4B 1.0.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8-GGUF
- Sucesor Atlantic Lite 4B 1.0: https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Codigo del arnes: https://huggingface.co/krummholz-ai/krummholz-harness
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia del kit de busqueda: https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8-GGUF/blob/main/search/README.md
