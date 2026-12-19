# AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF

## Resumen

Qwen4-35B-A3B Unlooped Hermes GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario AtomicChat y optimizada para su uso con el agente Hermes Agent sobre llama.cpp. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que permite una inferencia mucho mas rapida que un modelo denso del mismo tamano total.

La variante "Unlooped Hermes" incorpora un adaptador LoRA de Hermes fusionado en los pesos, orientado a mejorar el comportamiento en tareas de agente: llamadas a herramientas (tool calling), edicion de archivos y reparacion de codigo. El autor publica tres cuantizaciones (IQ2_M, IQ3_S y Q4_K_M) con el adaptador ya integrado, de modo que basta con descargar un unico archivo para ejecutar el modelo.

Su relevancia actual radica en que ofrece un MoE de gran tamano total pero bajo coste de computo por token, ejecutable en hardware de consumo con cuantizacion agresiva, y afinado especificamente para flujos agente-herramienta, un caso de uso cada vez mas demandado en desarrollo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | ~3B (sufijo A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, IQ3_S, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con adaptador Hermes fusionado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts dentro de un transformer, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion reduce el coste de inferencia frente a un modelo denso equivalente, manteniendo una capacidad de representacion propia de un modelo de mayor tamano. Los detalles concretos de entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Sobre ese base, AtomicChat aplica un adaptador Hermes (denominado "Unlooped Hermes") orientado a tareas de agente, que se fusiona en los pesos de cada cuantizacion GGUF. Segun la model card, el adaptador se entrena para reducir el numero de tokens de salida y mejorar la tasa de exito en sesiones de agente con llamadas a herramientas. Las cuantizaciones se generan con imatrix (importancia matricial) para preservar calidad en bits bajos. El autor indica que las pruebas se realizaron en Linux con llama.cpp y CUDA.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de tareas de codigo, incluyendo reparacion de funciones Python.
- Tool calling / function calling, con soporte especifico para el protocolo de herramientas de Hermes Agent.
- Ejecucion de agentes multi-paso: procesamiento de archivos, edicion y verificacion mediante pruebas.
- Integracion con harness de agentes (tag harness-adapter) y compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; la model card indica explicitamente que las tres GGUFs son "text-only".

## Casos de uso

- Agente de codigo local: el modelo puede ejecutarse con Hermes Agent sobre llama.cpp para reparar funciones Python y procesar archivos en un bucle de herramienta-observacion-accion, aprovechando el adaptador Hermes fusionado que reduce tokens de salida un 10,9% en las pruebas del autor.
- Asistente de desarrollo en estaciones de trabajo sin GPU de datacenter: al ser un MoE con ~3B parametros activos, la cuantizacion Q4_K_M permite inferencia interactiva en GPUs de consumo, sirviendo como copiloto de codigo y edicion de archivos.
- Automatizacion de tareas de mantenimiento de repositorios: el modelo puede inspeccionar archivos, aplicar parches y validar resultados con pruebas, integrándose en pipelines locales de CI.
- Chat conversacional con herramientas: la etiqueta conversational y el soporte de tool calling permiten construir asistentes que consultan APIs o bases de datos mediante function calling.
- Evaluacion de agentes en entornos controlados: los tres niveles de cuantizacion (IQ2_M, IQ3_S, Q4_K_M) permiten comparar calidad frente a requisitos de VRAM en un mismo harness.
- Despliegue en entornos con memoria limitada: la variante IQ2_M reduce el peso del modelo para equipos con poca VRAM, manteniendo el adaptador Hermes para tareas de agente.
- Prototipado de flujos MCP (Model Context Protocol): el modelo puede conectarse a servidores MCP para ampliar sus herramientas, segun las guias enlazadas por el autor.

## Benchmarks y rendimiento

El autor publica una comparativa entre el base Unlooped y el Unlooped Hermes, ambos en Q4_K_M, sobre 100 intentos (50 tareas sinteticas ejecutadas dos veces) en Hermes Agent. La mitad de las tareas requeria reparar funciones Python y la otra mitad procesar archivos.

| Metrica (todos los intentos) | Unlooped | Unlooped Hermes | Cambio | Intervalo 95% |
|---|---:|---:|---:|---:|
| Sesiones exitosas | 88/100 | 90/100 | +2,0 pp | -3,0 a +7,0 pp |
| Pruebas de archivo superadas | 93/100 | 96/100 | +3,0 pp | -2,0 a +9,0 pp |
| Tokens de salida | 273.445 | 243.524 | -10,9% | -20,0 a -1,4% |
| Tokens de entrada (con contexto cacheado) | 3.270.462 | 2.944.669 | -10,0% | -17,7 a -2,0% |
| Llamadas a herramientas | 496 | 467 | -5,8% | -12,7 a +1,1% |
| Suma de tiempos de decodificacion | 6.364,0 s | 5.848,5 s | -8,1% | -17,5 a +1,9% |
| Suma de tiempos de sesion | 7.585,4 s | 7.364,9 s | -2,9% | -13,9 a +11,7% |

En el subconjunto de 86 pares donde ambos modelos tuvieron exito, los tokens de salida bajaron de 197.484 a 172.020 (-12,9%, IC 95% -23,5 a -1,4%), el tiempo de decodificacion de 4.555,9 s a 4.219,7 s (-7,4%) y el tiempo de sesion de 5.609,9 s a 5.268,6 s (-6,1%). El autor advierte que los intervalos de exito y tiempo de sesion incluyen cero, por lo que la prueba no establece mejora de calidad ni de velocidad; si se confirma la reduccion de tokens de salida. La mediana de tiempo de sesion fue 62,0 s frente a 61,5 s, y el rendimiento agregado fue 41,6 frente a 43,0 tokens/s. El build fusionado gano 4 pares y perdio 2 en completitud.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Q4_K_M se situa en torno a 20-22 GB de pesos para un modelo de ~35B, IQ3_S en torno a 15-17 GB e IQ2_M en torno a 11-13 GB; estas cifras son estimaciones a partir del tamano nominal y no aparecen publicadas en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, Q4_K_M requiere GPUs de 24 GB o superiores (RTX 4090, RTX 3090, A6000) o configuraciones multi-GPU; IQ3_S e IQ2_M pueden caber en GPUs de 16 GB.
- GPU de consumo: Q4_K_M cabe en RTX 4090/3090 (24 GB); IQ3_S e IQ2_M estan pensadas para GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (probado por el autor en Linux con CUDA), y por compatibilidad de formato GGUF, servidores como Ollama o llama-server. vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: el autor reporta 41,6 tokens/s (Unlooped) y 43,0 tokens/s (Unlooped Hermes) en Q4_K_M durante las pruebas de agente, con sesiones de hasta seis en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF | 35B nominales (~3B activos) | no disponible | Apache 2.0 | GGUF (IQ2_M, IQ3_S, Q4_K_M) | Adaptador Hermes fusionado, orientado a agentes |
| AtomicChat/Qwen4-35B-A3B-GGUF | 35B nominales (~3B activos) | no disponible | Apache 2.0 | GGUF | Mismas cuantizaciones sin adaptador Hermes |
| Qwen/Qwen4-35B-A3B | 35B nominales (~3B activos) | no disponible | Apache 2.0 | safetensors (formato base) | Modelo original sin cuantizar |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto, es aplicable el riesgo habitual, especialmente en tareas de codigo sin verificacion.
- El autor reporta un bucle de repeticion que interrumpio una sesion de Hermes aunque su solucion superase las pruebas de archivo, lo que indica que el adaptador puede inducir bucles en algunos casos.
- Las mejoras de exito y tiempo de sesion del adaptador Hermes tienen intervalos de confianza que incluyen cero; no hay evidencia estadistica solida de mejora de calidad.
- Contexto e idiomas no documentados en la informacion disponible; la model card indica que las GGUFs son solo texto, sin vision ni audio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- Las cifras de VRAM son estimaciones basadas en el tamano de los pesos y no estan publicadas por el autor.
- El repositorio ocupa 93,3 GB en total por incluir varias cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Otras cuantizaciones de Qwen4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Guia para ejecutar Qwen4-35B-A3B en local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Guia de Hermes Agent en local: https://atomic.chat/blog/guides/how-to-run-hermes-agent-locally
- Comparativa Hermes Agent vs Claude Code: https://atomic.chat/blog/guides/hermes-agent-vs-claude-code
- Ocho agentes de IA locales: https://atomic.chat/blog/guides/best-local-ai-agents
- Guia de agentes de IA en local: https://atomic.chat/blog/guides/how-to-run-ai-agents-locally
- Que es un servidor MCP: https://atomic.chat/blog/guides/what-is-mcp-server
- Hermes Agent (GitHub): https://github.com/NousResearch/hermes-agent
- Atomic Chat (GitHub): https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Atomic Chat: https://atomic.chat/
