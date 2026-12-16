# AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por AtomicChat y pensada para su uso con llama.cpp y con el agente Hermes. Se trata de un modelo de texto con arquitectura MoE (Mezcla de Expertos), con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre del modelo. El repositorio ocupa 36,5 GB y los metadatos del Hub reportan 55.518.065.792 parámetros en los pesos completos.

La particularidad de esta variante es que integra directamente el adaptador Hermes en el GGUF principal, de modo que puede cargarse como un único archivo sin necesidad de aplicar una LoRA externa. El modelo base Qwen4-35B-A3B está orientado a generación de texto, razonamiento y uso de herramientas (tool calling), y esta versión busca mejorar la eficiencia en sesiones de agente reduciendo el número de tokens de salida y las llamadas a herramientas.

Es relevante porque demuestra la tendencia a publicar cuantizaciones GGUF ya fusionadas con adaptadores específicos para agentes, lo que simplifica el despliegue local en entornos de desarrollo sin infraestructura de GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos, transformer) |
| Parametros totales | 35B (metadatos del Hub: 55.518.065.792) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (imatrix); nivel de cuantización exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer, con alrededor de 35.000 millones de parámetros totales de los que se activan unos 3.000 millones por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. La cuantización GGUF se ha generado con imatrix, técnica que calibra la cuantización por capas usando estadísticas de activaciones.

Sobre el modelo base se ha fusionado un adaptador denominado Hermes, orientado a sesiones de agente y tool calling, de forma que el resultado es un único archivo GGUF sin LoRA externa. Los detalles concretos del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card menciona que el modelo fue probado en Linux con llama.cpp y CUDA.

## Capacidades

- Generación de texto conversacional en un solo turno y en múltiples turnos.
- Razonamiento y resolución de tareas de programación: la model card reporta tareas de reparación de funciones Python y procesamiento de archivos.
- Tool calling / function calling, con integración específica para el agente Hermes.
- Ejecución de sesiones de agente con múltiples pasos y uso de herramientas (hasta seis sesiones concurrentes en las pruebas del autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión o audio: no soportados (el modelo es text-only según la model card).

## Casos de uso

- Agente de programación local: el modelo puede ejecutar sesiones de agente que reparan funciones Python y procesan archivos, integrándose en un flujo de trabajo con llama.cpp y el agente Hermes. La model card reporta 90/100 sesiones completadas con éxito en tareas sintéticas de reparación de código.
- Automatización de tareas de mantenimiento de repositorios: con tool calling y capacidad de multi-step reasoning, puede invocar herramientas para leer archivos, aplicar parches y verificar resultados en pipelines de CI/CD locales.
- Asistente de desarrollo en estación de trabajo: al ser un GGUF de 36,5 GB, puede desplegarse en una GPU de gama alta o en un servidor con llama.cpp, ofreciendo un asistente de código sin dependencia de APIs externas.
- Procesamiento por lotes de archivos: las pruebas del autor incluyen tareas de procesamiento de archivos, por lo que el modelo es adecuado para scripts que transforman o validan ficheros de forma automatizada.
- Evaluación de agentes y harness: el modelo sirve como referencia para comparar variantes de cuantización y adaptadores en entornos de harness de agentes, dado que el autor publica métricas detalladas de tokens y tiempos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con pesos abiertos bajo licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Integración con clientes compatibles con endpoints: la etiqueta endpoints_compatible sugiere su uso en aplicaciones que consumen APIs de tipo OpenAI, aunque no se detalla el soporte exacto.

## Benchmarks y rendimiento

La model card incluye una comparación entre el modelo base Unlooped y la variante Unlooped Hermes (el GGUF fusionado de este repositorio) en 100 intentos de sesiones de agente Hermes (50 tareas sintéticas ejecutadas dos veces por modelo):

| Metrica (todos los intentos) | Unlooped | Unlooped Hermes | Cambio | Intervalo 95% |
|---|---:|---:|---:|---:|
| Sesiones exitosas | 88/100 | 90/100 | +2,0 pp | -3,0 a +7,0 pp |
| Tests de archivo superados | 93/100 | 96/100 | +3,0 pp | -2,0 a +9,0 pp |
| Tokens de salida | 273.445 | 243.524 | -10,9% | -20,0 a -1,4% |
| Tokens de entrada (incl. contexto en caché) | 3.270.462 | 2.944.669 | -10,0% | -17,7 a -2,0% |
| Llamadas a herramientas | 496 | 467 | -5,8% | -12,7 a +1,1% |
| Suma de tiempos de decodificación | 6.364,0 s | 5.848,5 s | -8,1% | -17,5 a +1,9% |
| Suma de tiempos de sesión | 7.585,4 s | 7.364,9 s | -2,9% | -13,9 a +11,7% |

En el subconjunto de éxitos conjuntos (86 pares emparejados), los tokens de salida bajaron de 197.484 a 172.020 (-12,9%, IC 95% -23,5 a -1,4%), el tiempo de decodificación de 4.555,9 s a 4.219,7 s (-7,4%) y el tiempo de sesión de 5.609,9 s a 5.268,6 s (-6,1%). El rendimiento agregado fue de 41,6 tokens/s para la variante Hermes frente a 43,0 tokens/s para la base. La mediana de tiempo de sesión fue de 62,0 s frente a 61,5 s, y el modelo fusionado ganó 4 pares y perdió 2 en finalización.

El propio autor advierte que los intervalos de confianza de éxito de sesión y tiempo transcurrido incluyen el cero, por lo que la prueba no establece una mejora de calidad ni de velocidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 36,5 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) más el margen para contexto y KV cache. Con cuantizaciones más agresivas del mismo modelo base el requisito sería menor, pero no se detalla el nivel de cuantización de este archivo.
- GPU recomendadas: GPU con 48 GB o más de VRAM (A6000, A100 40/80 GB, H100) para cargar el archivo completo; en GPUs de 24 GB (RTX 4090) sería necesario descargar capas a RAM del sistema o usar una cuantización más reducida.
- Cabe en GPU de consumo: no con el archivo completo de 36,5 GB; sí con cuantizaciones más pequeñas del mismo modelo base, no disponibles en este repositorio.
- Opciones de despliegue: llama.cpp (probado por el autor en Linux con CUDA), y por extensión cualquier runtime compatible con GGUF; el autor menciona Atomic Chat como cliente. No se confirma soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor reporta 41,6 tokens/s en la variante Hermes y 43,0 tokens/s en la base durante las pruebas de agente, en el hardware no especificado de su entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Adaptador Hermes fusionado, orientado a agente |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Modelo base sin adaptador |
| AtomicChat/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Otras cuantizaciones del mismo base, sin Hermes fusionado |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card menciona que un bucle de repetición interrumpió una sesión Hermes aunque su solución pasó los tests de archivo, lo que indica posibles fallos de generación en tareas largas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el modelo es text-only.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, no disponible en la información.
- Caveats para producción: las mejoras reportadas en tokens de salida son consistentes, pero los intervalos de confianza de éxito y tiempo de sesión incluyen el cero, por lo que no hay evidencia sólida de mejora de calidad o velocidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa.
- El tamaño de 36,5 GB limita su despliegue en GPUs de consumo sin descarga a RAM o cuantizaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Otras cuantizaciones Qwen4 de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Guía de Hermes Agent local: https://atomic.chat/blog/guides/how-to-run-hermes-agent-locally
- Comparativa Hermes Agent vs Claude Code: https://atomic.chat/blog/guides/hermes-agent-vs-claude-code
- Guía de agentes locales: https://atomic.chat/blog/guides/best-local-ai-agents
- Guía de agentes de IA locales: https://atomic.chat/blog/guides/how-to-run-ai-agents-locally
- Guía sobre MCP Server: https://atomic.chat/blog/guides/what-is-mcp-server
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
