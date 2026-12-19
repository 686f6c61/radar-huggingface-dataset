# EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el equipo Qwen de Alibaba Cloud. Se trata de un modelo de lenguaje causal especializado en codigo, afinado para instrucciones y orientado a tareas de generacion, razonamiento y correccion de codigo, asi como a su uso como agente de programacion. Esta publicado en el Hub por el usuario EthicalSecurity-Agency-ceo como espejo cuantizado del modelo base oficial.

El modelo parte de la serie Qwen2.5-Coder, que cubre seis tamanos (0,5B, 1,5B, 3B, 7B, 14B y 32B) y fue entrenada sobre 5,5 billones de tokens que incluyen codigo fuente, datos de grounding texto-codigo y datos sinteticos. La variante de 7B ofrece un equilibrio entre capacidad y requisitos de hardware, con 7,61B de parametros totales (6,53B sin embeddings), 28 capas y una ventana de contexto completa de 32.768 tokens en formato GGUF.

Su relevancia actual reside en que permite ejecutar un modelo de codigo competitivo en hardware de consumo mediante llama.cpp y otras herramientas compatibles con GGUF, con cuantizaciones desde q2_K hasta q8_0, manteniendo licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV en atencion |
| Parametros totales | 7,61B (6,53B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en GGUF (hasta 131.072 con YARN en vLLM sobre modelos no GGUF) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en segmentos para archivos grandes) |
| Capas | 28 |
| Cabezas de atencion | 28 para Q y 4 para KV (GQA) |
| Etapa de entrenamiento | Preentrenamiento y postentrenamiento (instruct) |
| Tamano del repo | 100,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con RoPE (Rotary Position Embedding), activacion SwiGLU, normalizacion RMSNorm y sesgo en las proyecciones QKV. La atencion utiliza Grouped Query Attention (GQA) con 28 cabezas para consultas y 4 para claves y valores, lo que reduce el coste de memoria en inferencia respecto a atencion multi-cabeza completa. Consta de 28 capas y 7,61B de parametros totales, de los cuales 6,53B corresponden a pesos no de embedding.

El entrenamiento se realizo sobre 5,5 billones de tokens que combinan codigo fuente, datos de grounding texto-codigo y datos sinteticos, segun la documentacion de la familia Qwen2.5-Coder. La variante Instruct incorpora postentrenamiento orientado a instrucciones y conversacion. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas especificas de RLHF o DPO, por lo que esos datos se consideran no disponibles. La innovacion principal de la familia es el escalado del entrenamiento en tokens y la mejora en generacion, razonamiento y correccion de codigo, ademas del soporte de contexto largo (hasta 128K en los modelos originales, limitado a 32.768 tokens en esta version GGUF salvo uso de YARN en vLLM).

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion.
- Razonamiento sobre codigo y reparacion de errores (code fixing).
- Razonamiento matematico y competencias generales heredadas de Qwen2.5.
- Modo conversacional (chat) con formato de instrucciones.
- Capacidad de actuar como agente de codigo (code agent) en flujos de varios pasos.
- Soporte de contexto largo: 32.768 tokens en GGUF; hasta 131.072 con YARN en vLLM sobre modelos no GGUF.
- Generacion de texto general y tareas de texto-codigo (text-code grounding).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Capacidades multilingues: los metadatos indican unicamente ingles (en).

## Casos de uso

- Asistente de programacion local: ejecutado con llama.cpp u Ollama en un portatil o estacion de trabajo, el modelo puede autocompletar funciones, explicar codigo y sugerir correcciones sin depender de la nube, gracias a que las cuantizaciones q4_K_M o q5_K_M caben en GPU de consumo.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y generar comentarios de revision o parches de correccion, aprovechando su entrenamiento en code fixing y su ventana de 32.768 tokens para incluir contexto de varios archivos.
- Generacion de tests unitarios: dado un modulo o una funcion, el modelo produce casos de prueba y datos de ejemplo, integrable en scripts de precommit o tareas de automatizacion.
- Migracion y traduccion entre lenguajes: el modelo puede traducir fragmentos de codigo entre lenguajes (por ejemplo, Python a Go) y explicar las diferencias semanticas, util en tareas de modernizacion de codebases.
- Chatbot tecnico de documentacion: con formato conversacional y contexto de 32K, puede responder preguntas sobre una base de codigo o documentacion tecnica introducida en el prompt.
- Agente de codigo en flujos multi-paso: el modelo puede planificar y ejecutar tareas de edicion de archivos y ejecucion de comandos cuando se integra en un framework de agentes, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Prototipado de scripts y automatizacion: generacion rapida de scripts de shell, Python o SQL para tareas de administracion y analisis de datos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de la familia Qwen2.5-Coder y a la documentacion de Qwen para los resultados detallados de evaluacion y las metricas de velocidad y memoria en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia (7,61B de parametros): aproximadamente 3-4 GB en q2_K/q3_K_M, 4,5-5,5 GB en q4_K_M, 5,5-6,5 GB en q5_K_M, 6,5-7,5 GB en q6_K y 8-9 GB en q8_0, sin contar el espacio adicional para la ventana de contexto (que crece con la longitud de secuencia).
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para uso profesional en estacion de trabajo; RTX 4060 Ti de 16 GB o RTX 4070 para uso en consumo con cuantizaciones q4_K_M o q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones q4_K_M o inferiores; en 6 GB con q3_K_M o q2_K.
- Opciones de despliegue: llama.cpp (recomendado por la model card), Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM solo para los modelos no GGUF con YARN para contexto extendido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card enlaza a la tabla de speed benchmark de Qwen para datos de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-GGUF (este) | 7,61B | 32.768 (GGUF); 131.072 con YARN en vLLM | Apache 2.0 | GGUF | Especializado en codigo, cuantizaciones q2_K a q8_0 |
| Qwen2.5-Coder-7B-Instruct (original) | 7,61B | 131.072 con YARN | Apache 2.0 | safetensors | Version no cuantizada; requiere vLLM para contexto extendido |
| Qwen2.5-Coder-32B-Instruct | 32B (no disponible el desglose exacto) | 131.072 con YARN | Apache 2.0 | safetensors/GGUF | Mayor capacidad; la model card lo cita como estado del arte open source en codigo |
| CodeQwen1.5-7B | 7B (no disponible el detalle) | no disponible | Apache 2.0 (segun la familia CodeQwen) | safetensors/GGUF | Generacion anterior de la serie; Qwen2.5-Coder mejora generacion, razonamiento y correccion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web y de codigo, puede reproducir sesgos presentes en esos corpus.
- Riesgo de alucinacion: como todo LLM, puede generar APIs, funciones o fragmentos de codigo inexistentes; se recomienda validar la salida con tests y revision humana.
- Limitaciones de contexto: en formato GGUF la ventana completa es de 32.768 tokens; el contexto de 131.072 tokens solo esta soportado mediante YARN en vLLM y sobre modelos no GGUF.
- Limitaciones de idioma: los metadatos indican solo ingles (en); el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el repositorio es un espejo de terceros y conviene verificar la procedencia de los archivos antes de usarlo en produccion.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado por un usuario no oficial; se recomienda contrastar los pesos con el repositorio oficial Qwen/Qwen2.5-Coder-7B-Instruct-GGUF. Los archivos GGUF pueden estar divididos en segmentos que requieren fusion con llama-gguf-split. El tamano del repo (100,4 GB) sugiere que contiene todas las cuantizaciones, por lo que conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio oficial GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Blog de la familia Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Guia de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- llama.cpp: https://github.com/ggerganov/llama.cpp
