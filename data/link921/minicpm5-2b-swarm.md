# link921/MiniCPM5-2B-Swarm

## Resumen

MiniCPM5-2B-Swarm es un modelo de lenguaje de 2.570 millones de parametros obtenido mediante un ajuste fino con LoRA en BF16 sobre el modelo base openbmb/MiniCPM5-2B. Lo publica el usuario link921 en Hugging Face el 24 de diciembre de 2026, bajo licencia Apache 2.0 y con etiqueta de idioma ingles. Su proposito no es superar al modelo base en capacidad general, sino transferir trazas de colaboracion multiagente (tablon de mensajes compartido, llamadas a herramientas y resolucion de problemas matematicos) generadas en el marco SmolSwarm de Hugging Face.

El entrenamiento se realizo con el subconjunto full_24k de FineSwarms-Math: 2.595 trayectorias de entrenamiento (38,83 millones de tokens) y 136 trayectorias de validacion (2,14 millones de tokens), separadas estrictamente por problem_id para evitar fugas. La relevancia actual del checkpoint reside en que demuestra que se puede destilar un comportamiento de enjambre agente sobre una GPU de portatil de 24 GB, sin necesidad del entorno completo de Legion/pi, y que el autor publica de forma transparente tanto los resultados positivos (reduccion del 18,9 % en la perdida de validacion) como los negativos (caida de precision en un arnes de horizonte corto fuera de distribucion).

Su arquitectura es LlamaForCausalLM, con un vocabulario de 130.560 tokens y una ventana de contexto de 128.000 tokens (128K) heredada del modelo base. Es, por tanto, un checkpoint de investigacion y experimentacion, no un modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, decoder-only), derivada de openbmb/MiniCPM5-2B |
| Parametros totales | ~2,57B (unos 2.570 millones, segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens (128K) |
| Tipos de cuantizacion | BF16 en el repositorio; el autor no publica cuantizaciones GGUF/INT4/INT8 propias. Al ser compatible con llama.cpp/Ollama por arquitectura, son posibles, pero no se distribuyen |
| Idiomas soportados | Ingles (etiqueta de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada en pesos BF16 independientes) |
| Metodo de ajuste | LoRA sobre BF16, r=32, alpha=64, todas las capas lineales (q/k/v/o/gate/up/down) |
| Plantilla de chat | chat_template.jinja nativa de MiniCPM5-2B; llamadas a herramientas en XML `<function name="..."><param name="...">...</param></function>` |
| Tamano del repositorio | 5,0 GB |
| Descargas / likes | 70 descargas, 3 likes (a la fecha de los metadatos) |
| Fecha de publicacion | 24 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer causal estandar de tipo LlamaForCausalLM (no es MoE, ni SSM, ni hibrido), tomado de openbmb/MiniCPM5-2B con 2,57B parametros, vocabulario de 130.560 tokens y contexto de 128K. El ajuste fino consistio en una LoRA en BF16 con rango 32 y alpha 64 aplicada a todas las capas lineales (q, k, v, o, gate, up y down), posteriormente fusionada en un checkpoint completo de pesos BF16. Se entreno en una unica GPU de portatil de 24 GB.

Los datos provienen del subconjunto full_24k de FineSwarms-Math: 2.595 trayectorias de entrenamiento con 38,83 millones de tokens y 136 de validacion con 2,14 millones, divididas estrictamente por problem_id. Las trayectorias se renderizaron con la plantilla de chat nativa de MiniCPM5-2B, con llamadas a herramientas en XML verificadas en formato de ida y vuelta sobre 50 filas y 1.245 llamadas a herramientas. Se aplico enmascarado exacto de perdida solo para el asistente: se supervisan unicamente las etiquetas think, las respuestas, las llamadas `<function>` y el token de fin `<|im_end|>`, mientras que las publicaciones de companeros de equipo y las salidas de herramientas se enmascaran con -100. No se documenta uso de RLHF ni de DPO; el procedimiento es una destilacion cruzada de LoRA (cross-model LoRA distillation) sobre trazas de colaboracion multiagente.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat nativa de MiniCPM5-2B.
- Razonamiento matematico de competicion, orientado a problemas de respuesta entera (dominio principal del ajuste).
- Llamada a herramientas (tool calling / function calling) con esquema de herramientas estilo OpenAI pasado a apply_chat_template y salida en XML `<function name="..."><param name="...">...</param></function>`.
- Comportamiento de agente en enjambre: uso de un tablon de mensajes compartido mediante las herramientas board_post y board_read, ademas de ejecucion segura de Python con run_python.
- Razonamiento multipaso con etiquetas think cuando se habilita el modo de pensamiento en la plantilla (aunque las evaluaciones del autor se hicieron con enable_thinking=False).
- Colaboracion entre varios agentes (configuraciones Team@4, Majority@4 y Pass@4 segun el arnes de evaluacion del autor).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; no disponible informacion sobre otros idiomas.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion sobre orquestacion multiagente: usar el modelo como uno de los cuatro agentes de una configuracion Team@4 con tablon compartido (board_post/board_read) para estudiar como el modelo reparte subtareas en un problema comun. Es adecuado porque el ajuste se hizo precisamente sobre trazas de ese tipo.
- Destilacion pequena de un razonador matematico: desplegar el modelo en un entorno educativo o de prototipado para resolver problemas de aritmetica y competicion de nivel bajo con 128K de contexto, suficiente para pegar enunciados largos y trabajo intermedio.
- Evaluacion comparativa de estrategias de colaboracion: emplear el checkpoint como brazo "destilado" frente al modelo base de 2B en experimentos sobre difusion de tablon, votacion mayoritaria o muestreo repetido, usandolo como referencia de linea base.
- Investigacion academica sobre destilacion cruzada de LoRA: el modelo sirve como caso reproducible (receta LoRA r=32/alpha=64, 38,83 millones de tokens, enmascarado solo asistente) en articulos sobre eficiencia de ajuste con una sola GPU de 24 GB.
- Prototipos de agentes con herramientas: integrarlo con transformers y un pequeno runtime de herramientas (board_post, board_read, run_python) para validar el analisis y la ejecucion de llamadas en XML antes de llevar la arquitectura a un modelo mas grande.
- Analisis de fallos de horizonte corto: como caso de estudio de por que un agente pequeno "despilfarra" presupuesto de tokens publicando en el tablon antes de leer a sus companeros y concluir, util para diseno de politicas de enrutamiento o de limite de rondas.
- Experimentos de cuantizacion: aunque el autor distribuye BF16, la arquitectura Llama permite cuantizar a 4 u 8 bits y medir el impacto en la precision matematica; el checkpoint es pequeno y barato de iterar.

## Benchmarks y rendimiento

Perdida de validacion en distribucion (FineSwarms-Math, 136 problemas no vistos, enmascarado solo asistente, max_seq_length=24.576, CE por fragmentos en lm_head):

| Modelo | eval_loss | Perplejidad | Cambio relativo |
|---|---:|---:|---:|
| openbmb/MiniCPM5-2B (base) | 0,5381 | 1,7128 | — |
| MiniCPM5-2B-Swarm | 0,4362 | 1,5468 | -18,9 % |

Evaluacion fuera de distribucion en MathArena/smallmath (subconjunto estratificado de 24 problemas, 4 por nivel de dificultad de los niveles 1 a 6, arnes local: max_rounds=4, max_new_tokens=768 en Solo y 640 en Team@4, temperature=0,7, top_p=0,95, enable_thinking=False, run_python seguro y tablon compartido):

| Metodo | MiniCPM5-2B (base) | MiniCPM5-2B-Swarm |
|---|---:|---:|
| Solo | 25,0 % | 25,0 % |
| Team@4 (media por agente) | 29,2 % | 21,9 % |
| Majority@4 | 41,7 % | 33,3 % |
| Pass@4 | 45,8 % | 33,3 % |
| Tokens de salida medios en Solo | 648,6 | 751,7 |
| Tokens de salida medios en Team@4 | 4.547,2 | 4.978,1 |

Comportamiento de tablon (Team@4), segun los hallazgos resumidos en la model card:

| Metrica | MiniCPM5-2B (base) | MiniCPM5-2B-Swarm |
|---|---:|---:|
| Agentes que publican al menos una vez | 38,5 % | 77,1 % |
| Publicaciones por problema | 1,88 | 4,12 |
| Uso de board_read | 43,8 % | 10,4 % |

## Requisitos de hardware

- Inferencia en BF16: peso de ~2,57B parametros (repositorio de 5,0 GB); se puede ejecutar en una unica GPU de 24 GB sin cuantizar, con margen para contexto y cache KV.
- Cuantizacion: aunque no se distribuyen GGUF, al ser arquitectura Llama cabe en formatos de 4 y 8 bits; a 8 bits son unos 2,6-3 GB de pesos y a 4 bits unos 1,5-2 GB, mas cache KV segun contexto.
- GPU recomendadas: cualquier GPU de 24 GB (por ejemplo, RTX 3090, RTX 4090 o A10G) para BF16; A100/H100 solo si se necesita contexto muy largo o procesamiento en lote. El autor lo entreno en una GPU de portatil de 24 GB.
- Cabe en GPU de consumidor: si, en RTX 3090/4090 (24 GB) en BF16 y en tarjetas de 8-12 GB con cuantizacion (no verificada por el autor).
- Opciones de despliegue: Hugging Face transformers (recomendado por el autor, con trust_remote_code=True); la model card indica compatibilidad con text-generation-inference y endpoints_compatible; tecnicamente compatible con vLLM y llama.cpp/Ollama por arquitectura, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles. Los unicos datos de coste son tokens de salida medios en evaluacion (648,6 en Solo y 4.547,2 en Team@4 para el modelo base, y 751,7 y 4.978,1 para el ajustado, sobre el arnes del autor).
- Ajuste fino adicional: la receta original (LoRA r=32, alpha=64) cabe en una sola GPU de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| MiniCPM5-2B-Swarm (este) | ~2,57B | 128K | Apache 2.0 | Hugging Face (link921), 70 descargas | eval_loss 0,4362 en FineSwarms-Math; 25,0 % Solo y 21,9 % Team@4 en smallmath |
| openbmb/MiniCPM5-2B | ~2,57B | 128K | no disponible en los datos | Hugging Face (openbmb) | eval_loss 0,5381 en el mismo conjunto; 25,0 % Solo y 29,2 % Team@4 |
| SmolSwarm-9B (oficial) | ~9B (autodestilado) | no disponible | no disponible | no disponible en los datos | Referencia de la receta, autodestilado sobre Qwen3.5-9B en el entorno pi/Legion |
| Qwen3.5-9B (profesor) | ~9B | no disponible | no disponible | no disponible en los datos | Usado como fuente de trazas en la autodestilacion de SmolSwarm |

## Limitaciones y advertencias

- Modelo de investigacion y experimentacion: el autor lo declara explicitamente; no es un checkpoint listo para produccion generalista.
- Deterioro en el arnes fuera de distribucion: Team@4 cae de 29,2 % a 21,9 %, Majority@4 de 41,7 % a 33,3 % y Pass@4 de 45,8 % a 33,3 %. La ventaja del enjambre se pierde en horizonte corto.
- Comportamiento de tablon desequilibrado: las publicaciones se duplican (38,5 % a 77,1 % de agentes que publican y de 1,88 a 4,12 publicaciones por problema) mientras board_read cae de 43,8 % a 10,4 %. El modelo gasta presupuesto escribiendo antes de leer a los companeros.
- Sesgos: no se documentan analisis especificos de sesgo en la model card; al estar entrenado sobre trazas matematicas en ingles, la generalizacion fuera de ese dominio es incierta.
- Riesgo de alucinacion: no cuantificado por el autor; en tareas de matematica de competicion la precision medida en smallmath es de solo 25-33 %, por lo que las respuestas deben verificarse.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: la ventana es de 128K, pero las evaluaciones reales del autor se hicieron con presupuestos de 640-768 tokens nuevos, de modo que el rendimiento a contextos largos no esta validado de forma empirica en este checkpoint.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no obstante, la calidad medida desaconseja usarlo en produccion sin evaluacion propia.
- Modo de razonamiento: las evaluaciones se hicieron con enable_thinking=False; el rendimiento con etiquetas think activadas no esta documentado.
- Compatibilidad: requiere trust_remote_code=True en transformers por la plantilla de chat personalizada; el analisis de llamadas a herramientas depende del formato XML `<function>` concreto de MiniCPM5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/link921/MiniCPM5-2B-Swarm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Dataset de evaluacion fuera de distribucion: https://huggingface.co/datasets/MathArena/smallmath
- Dataset relacionado: https://huggingface.co/datasets/HuggingFaceSwarms/SmallMath
- Receta SmolSwarm: https://github.com/huggingface/smol-swarm
- Paper, blog y demo: no disponibles en la informacion suministrada.
