# mradermacher/PrismCode-35B-A3B-v2-GGUF

## Resumen

PrismCode-35B-A3B-v2-GGUF es la version cuantizada en formato GGUF del modelo PrismCode-35B-A3B-v2, desarrollado originalmente por el usuario flintglass y publicada por mradermacher, especialista en conversiones a GGUF para llama.cpp. El modelo es un transformer de tipo Mixture of Experts (MoE) con 35.505.251.456 parametros totales, orientado especificamente a la generacion de codigo, con enfasis declarado en Python, y entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre el corpus PrismCode-Hard-Corpus.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad un modelo de codigo de gran tamano en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de variantes IQ y ficheros mmproj multimodales), lo que permite ejecutarlo en hardware muy diverso, desde GPUs de consumo hasta servidores. El modelo base se apoya en la arquitectura Qwen3, segun los tags del repositorio, y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

No se dispone de informacion detallada sobre la longitud de contexto, el numero de parametros activos ni los resultados de benchmarks en la informacion proporcionada; esta ficha lo indica explicitamente en cada apartado correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes ponderadas/imatrix en repositorio i1-GGUF; ficheros mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun los tags del repositorio (moe, qwen3), con 35.505.251.456 parametros totales. La model card no detalla el numero de expertos, el numero de parametros activos por token ni la longitud de contexto nativa. El entrenamiento se realizo sobre el dataset flintglass/PrismCode-Hard-Corpus, un corpus orientado a problemas de codigo de dificultad alta.

La innovacion tecnica declarada es el uso de RLVR (Reinforcement Learning with Verifiable Rewards) combinado con GRPO, un esquema de aprendizaje por refuerzo en el que las recompensas se verifican de forma objetiva (por ejemplo, mediante la ejecucion de tests). Los tags mencionan EvalPlus, lo que sugiere que el pipeline de evaluacion y recompensa se apoya en dicho benchmark de generacion de codigo. No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo, con enfasis declarado en Python.
- Razonamiento orientado a resolucion de problemas de programacion de dificultad alta (corpus Hard).
- Conversacion multi-turno (tag conversational en el repositorio).
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesar entradas visuales cuando se combinan con el modelo principal en llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Asistencia de programacion en Python: el modelo puede generar funciones y resolver problemas de codigo de dificultad alta, aprovechando su entrenamiento con RLVR sobre el corpus Hard; adecuado para integrarse en asistentes de IDE o revision de codigo.
- Generacion de tests unitarios y correccion de errores: dado su entrenamiento con recompensas verificables basadas en ejecucion (EvalPlus), es apropiado para tareas donde la correccion se comprueba ejecutando el codigo generado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (20,5 y 21,8 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM, lo que facilita prototipado sin depender de la nube.
- Servicio de inferencia en servidor: las variantes Q5_K_M, Q6_K y Q8_0 (25,5 a 37,9 GB) ofrecen mayor fidelidad para despliegues con llama.cpp en servidores con GPU de 40-80 GB.
- Analisis de capturas o diagramas de codigo: gracias a los ficheros mmproj multimodales, puede procesar imagenes junto con texto en llama.cpp, por ejemplo para interpretar diagramas de arquitectura o capturas de errores.
- Evaluacion comparativa de tecnicas de RL para codigo: investigadores pueden usar el modelo como referencia para estudiar el efecto de RLVR/GRPO en tareas de programacion verificables.
- Integracion en pipelines de CI/CD: con el tag endpoints_compatible, puede desplegarse tras una API compatible con OpenAI y utilizarse para revision automatica de parches o generacion de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 13,4 GB; Q3_K_S 15,7 GB; Q3_K_M 17,3 GB; Q3_K_L 18,7 GB; IQ4_XS 19,5 GB; Q4_K_S 20,5 GB; Q4_K_M 21,8 GB; Q5_K_S 24,7 GB; Q5_K_M 25,5 GB; Q6_K 29,3 GB; Q8_0 37,9 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU de consumo: las cuantizaciones Q4_K_S y Q4_K_M caben en GPUs de 24 GB (RTX 3090, RTX 4090). Las variantes Q5 y Q6 requieren 32 GB o mas (por ejemplo, RTX 5090 si dispone de esa memoria). Q8_0 requiere alrededor de 40 GB o mas.
- GPU de servidor: A100 40/80 GB, H100 80 GB y L40S 48 GB pueden alojar cualquier cuantizacion del repositorio, incluida Q8_0.
- Despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. Para las variantes ponderadas/imatrix, usar el repositorio mradermacher/PrismCode-35B-A3B-v2-i1-GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2-GGUF | 35.505.251.456 | no disponible | Apache 2.0 | GGUF | MoE orientado a codigo, RLVR/GRPO |
| Qwen3-Coder (variantes MoE) | no disponible | no disponible | Apache 2.0 | safetensors/GGUF | Familia base declarada en los tags; comparacion directa no disponible en la informacion |
| Alternativas de codigo de ~30-35B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- No se especifican la longitud de contexto ni los parametros activos, lo que dificulta planificar despliegues con requisitos de contexto largo.
- Riesgo de alucinacion inherente a los modelos generativos de codigo: el codigo producido debe validarse con tests antes de llevarlo a produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso rapido y Q6_K/Q8_0 para maxima fidelidad.
- El modelo base esta entrenado con RLVR sobre un corpus especifico; puede tener sesgos hacia los estilos y patrones de dicho corpus (Python, problemas de dificultad alta) y rendir peor en otros lenguajes o dominios.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base original (flintglass/PrismCode-35B-A3B-v2) y de la familia Qwen3 antes de un uso comercial a gran escala.
- El repositorio pesa 244,5 GB en total; la descarga de todas las cuantizaciones no es necesaria, pero requiere seleccionar el fichero adecuado.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#PrismCode-35B-A3B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
