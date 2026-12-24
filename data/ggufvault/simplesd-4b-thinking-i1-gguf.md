# ggufvault/SimpleSD-4B-thinking-i1-GGUF

## Resumen
SimpleSD-4B-thinking-i1-GGUF es la version cuantizada en formato GGUF del modelo apple/SimpleSD-4B-thinking, un modelo de lenguaje de 4.022 millones de parametros (~4,02 B) construido sobre la arquitectura Qwen3ForCausalLM y derivado directamente de Qwen/Qwen3-4B-Thinking-2507. Lo publica el usuario ggufvault, que no es el desarrollador original del modelo base, sino el autor de esta conversion a GGUF orientada a inferencia local con llama.cpp, Ollama, LM Studio y runtimes compatibles.

El modelo original incorpora un proceso de autodestilacion (self-distillation) de Apple que mejora la generacion de codigo respecto a su base Qwen3-4B-Thinking-2507, con incrementos de +3,3 y +3,9 puntos en LiveCodeBench v6 pass@1 y pass@5 respectivamente. Esta variante i1-GGUF aplica cuantizacion no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, usando un corpus de calibracion mixto (chat, tool calling, matematicas y codigo).

Resulta relevante en diciembre de 2026 porque permite desplegar un modelo de razonamiento con modo thinking y una ventana de contexto nominal de 262.144 tokens en hardware de consumo, con un repositorio de 2,4 GB y licencia apple-amlr. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recien publicado y sin validacion comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal basado en Qwen3) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 262.144 tokens (256K) segun la model card |
| Tipos de cuantizacion | IQ4_XS (iMatrix / imatrix); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en otro repo |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF; la libreria declarada en el Hub es transformers |
| Modelo base | apple/SimpleSD-4B-thinking |
| Linaje upstream | Qwen/Qwen3-4B-Thinking-2507 |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), con soporte de tools |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Temperatura recomendada | 0,6 (top_p 0,95, top_k 20, segun generation_config.json) |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer causal denso correspondiente a la clase Qwen3ForCausalLM, con 4,02 mil millones de parametros y una ventana de contexto maxima declarada de 262.144 tokens. La variante thinking del modelo introduce un modo de razonamiento explicito mediante etiquetas think, heredado del linaje Qwen3-4B-Thinking-2507. La model card del repositorio cuantizado no detalla el numero de capas, la dimension oculta ni los detalles de atencion (por ejemplo, si usa atencion lineal o GQA), por lo que esos datos figuran como no disponibles.

El entrenamiento original corresponde a apple/SimpleSD-4B-thinking, que aplica autodestilacion sobre la base Qwen3-4B-Thinking-2507. No se documenta en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, por lo que se marcan como no disponibles. La unica innovacion tecnica declarada explicitamente es el proceso de autodestilacion y la mejora resultante en codigo medida sobre LiveCodeBench v5 y v6.

La cuantizacion i1-GGUF utiliza pesos no lineales IQ4_XS con proteccion de los tensores de salida y embedding en Q8_0 (perfil "kaggle_27b_q8"), y una matriz de importancia derivada de un corpus de calibracion estratificado en chat multi-turno, llamadas a funciones, cadena de pensamiento matematica y fragmentos de codigo.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de roles system, user y assistant.
- Modo de razonamiento (thinking) mediante etiquetas think, heredado de Qwen3-4B-Thinking-2507.
- Generacion de codigo, con mejoras medidas frente a la base Qwen3-4B-Thinking-2507 en LiveCodeBench v5 y v6 (ver seccion de benchmarks).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, y respuestas de herramienta en `<tool_response>`.
- Soporte de agentes y razonamiento multi-paso: la plantilla Jinja detecta conversaciones con multiples llamadas a herramientas y gestiona indices de consulta (`multi_step_tool`).
- Razonamiento matematico por cadena de pensamiento, apoyado en calibracion con GSM8K.
- Multilingue: no disponible; no se especifica el conjunto de idiomas soportados.
- Contexto largo nominal de 262.144 tokens, sujeto a la memoria KV disponible en el runtime y a la cuantizacion.
- Integracion de endpoints compatible y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente de programacion local en IDE: el modelo con cuantizacion IQ4_XS ocupa 2,4 GB, cabe en GPU de consumo y ofrece modo thinking para razonar sobre refactorizaciones y errores de compilacion sin enviar codigo a servicios externos.
- Agentes de automatizacion con herramientas: la plantilla ChatML incluye marcado `<tools>` y `<tool_call>`, lo que permite orquestar llamadas a APIs (busqueda, bases de datos, ejecucion de comandos) con varios pasos encadenados mediante el manejo de mensajes `<tool_response>`.
- Analisis de repositorios completos: con hasta 262.144 tokens de contexto nominal, el modelo puede ingerir varios archivos fuente o un historial extenso de conversacion, siempre que la VRAM asignada a la cache KV lo permita.
- Tutoria de matematicas y razonamiento: el modo thinking y la calibracion con GSM8K lo hacen adecuado para generar explicaciones paso a paso en entornos educativos locales sin dependencia de la nube.
- Atencion al cliente con ejecucion en el perimetro del cliente: el formato conversacional ChatML y la licencia apple-amlr permiten integrarlo en chat multi-turno on-premise, siempre que se revise la compatibilidad de la licencia con el caso de uso comercial.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en un servidor llama.cpp o Ollama para revisar diffs, redactar pruebas o sugerir correcciones antes de fusionar, con un tiempo de respuesta acotado por el tamano reducido del modelo.
- Prototipado en equipos sin GPUs de datacenter: su tamano (4,02 B) y el formato GGUF facilitan ejecutar demostraciones en portatiles con GPU consumer o incluso en CPU con llama.cpp.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son de la base original apple/SimpleSD-4B-thinking antes de la cuantizacion. No hay mediciones especificas de esta version IQ4_XS, por lo que estos numeros son de referencia y no reflejan necesariamente el rendimiento tras cuantizar:

| Modelo | LCBv6 pass@1 | LCBv6 pass@5 | LCBv5 pass@1 | LCBv5 pass@5 |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 54,5 | 67,5 | 59,6 | 70,3 |
| SimpleSD-4B-thinking (modelo original) | 57,8 (+3,3) | 71,4 (+3,9) | 63,1 (+3,5) | 74,7 (+4,4) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la informacion disponible para este repositorio cuantizado.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en IQ4_XS ocupan aproximadamente 2,4 GB en disco; en memoria se espera un uso cercano a 2,5-3 GB para los pesos, mas la cache KV proporcional al contexto elegido.
- Contexto largo: con 256K tokens de contexto la cache KV puede requerir decenas de GB adicionales segun la cuantizacion de KV y el modelo de atencion; para uso practico en consumer GPU se recomienda reducir el contexto efectivo o cuantizar la cache.
- GPU recomendadas: A100, H100 o L40S sobran para el modelo, pero no son necesarias; para contexto largo a velocidad razonable se recomiendan RTX 4090, RTX 3090 o RTX 4080 con 16-24 GB de VRAM.
- Cabe en GPU consumer: si, claramente en GPUs con 8 GB o mas para contextos moderados (8K-16K), y en 12-16 GB para contextos medios con cache KV cuantizada.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI son los runtimes indicados en la model card; no se menciona soporte de vLLM ni TGI para GGUF. El repositorio se marca como compatible con endpoints.
- Latencia y throughput: no disponible en la informacion proporcionada.
- CPU: viable con llama.cpp en modo solo CPU, con latencias mayores; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LCBv6 pass@1 (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleSD-4B-thinking-i1-GGUF (esta ficha) | 4,02 B | 262.144 | 57,8 (base sin cuantizar) | apple-amlr | GGUF en el Hub |
| Qwen3-4B-Thinking-2507 | ~4 B (Qwen3) | no disponible en la ficha | 54,5 | licencia de Qwen3 (no detallada aqui) | Hub de Qwen |
| SimpleSD-4B-thinking (original) | 4,02 B | 262.144 | 57,8 | apple-amlr | Hub de Apple |
| ggufvault/SimpleSD-4B-thinking-GGUF (K-quants) | 4,02 B | 262.144 | no disponible (cuantizados Q8_0 a Q4_K_M) | apple-amlr | GGUF en el Hub |

La comparativa se limita a las variantes del mismo linaje porque la informacion disponible no incluye otros modelos de la misma categoria. No disponible para comparar con alternativas externas como Llama 3.x u otros Qwen3 cuantizados, ya que no hay datos en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia apple-amlr: es necesario revisar los terminos exactos de Apple antes de cualquier uso comercial o redistribucion; no se documenta en esta ficha su compatibilidad con productos derivados.
- Cuantizacion IQ4_XS: la cuantizacion a 4 bits puede reducir la precision frente al modelo original, especialmente en tareas de codigo y matematicas; los benchmarks publicados son del modelo antes de cuantizar.
- Contexto nominal frente a contexto real: aunque la ventana declarada es de 262.144 tokens, la calidad puede degradarse en ventanas muy largas y el coste de memoria KV puede hacer inviable ese contexto en consumer GPU.
- Riesgo de alucinacion: como todo modelo de 4 B, es propenso a inventar APIs, referencias o resultados cuando no tiene informacion; el modo thinking puede dar una falsa sensacion de fiabilidad.
- Idiomas: no se especifica el conjunto de idiomas soportados; no conviene asumir un buen rendimiento en castellano sin evaluacion previa.
- Sesgos: no hay documentacion de evaluacion de sesgos en la informacion disponible.
- Repositorio recien publicado: 0 descargas y 0 likes; no hay validacion de la comunidad ni resultados de terceros.
- Runtime: el soporte del formato GGUF depende de la version de llama.cpp; caracteristicas como el razonamiento con etiquetas think y el tool calling requieren versiones recientes y la plantilla Jinja embebida (`--jinja`).
- Ausencia de datos de despliegue: no hay cifras de latencia, throughput ni consumo de memoria publicadas, por lo que deben medirse en el entorno objetivo.

## Enlaces
- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/SimpleSD-4B-thinking-i1-GGUF
- Modelo base: https://huggingface.co/apple/SimpleSD-4B-thinking
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/SimpleSD-4B-thinking-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca referenciados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
