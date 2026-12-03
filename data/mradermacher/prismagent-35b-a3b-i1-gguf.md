# mradermacher/PrismAgent-35B-A3B-i1-GGUF

## Resumen

PrismAgent-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por flintglass y orientado específicamente a tareas de agente: function calling, uso de herramientas, generación de JSON conforme a esquema y text-to-SQL. La versión aquí descrita es la cuantización GGUF con calibración imatrix realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo cuenta con 35.505.251.456 parámetros totales (aproximadamente 35,5 mil millones), de los cuales una fracción no especificada está activa por token según el esquema MoE.

La relevancia de esta ficha radica en que el modelo base está entrenado con RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, técnicas que optimizan el comportamiento del modelo en tareas con recompensa verificable, como la ejecución correcta de llamadas a funciones o la validez sintáctica de un JSON. Esto lo hace especialmente adecuado para pipelines de agentes donde la salida estructurada es un requisito, no un extra. La licencia Apache 2.0 y el soporte multilingüe (inglés, chino, coreano, español, francés, alemán, japonés) amplían su aplicabilidad en producción.

El repositorio GGUF ofrece un abanico de cuantizaciones desde Q2_K (13,3 GB) hasta Q6_K (29,3 GB), lo que permite desplegar el modelo desde GPUs de consumo de gama alta hasta estaciones de trabajo con múltiples aceleradores. La arquitectura declarada en las etiquetas es qwen3_5_moe, aunque no se dispone de detalles adicionales sobre la configuración exacta de expertos o la longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia qwen3_5_moe |
| Parametros totales | 35.505.251.456 (35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (calibradas con imatrix) |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas de tipo Mixture-of-Experts, identificada en las etiquetas como qwen3_5_moe. Esto implica que, aunque el modelo tiene 35,5 mil millones de parámetros totales, solo un subconjunto de expertos se activa por token, lo que reduce el coste computacional de inferencia en comparación con un modelo denso del mismo tamaño. No se dispone de información sobre el número de expertos, la dimensión de los mismos, el número de capas ni la estrategia de enrutamiento en la documentación proporcionada.

El entrenamiento se realizó en dos fases destacadas: por un lado, el modelo base flintglass/PrismAgent-35B-A3B fue entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), una técnica que utiliza recompensas objetivamente verificables (por ejemplo, la validez de un JSON o la corrección de una consulta SQL) para guiar el aprendizaje por refuerzo. Por otro, se empleó GRPO (Group Relative Policy Optimization) como algoritmo de optimización de política. El dataset de entrenamiento es flintglass/PrismAgent-RLVR-Dataset. La cuantización aquí presentada utiliza calibración imatrix, que ajusta los pesos cuantizados basándose en la importancia de las activaciones, mejorando la calidad frente a cuantizaciones estáticas equivalentes en tamaño.

## Capacidades

- Generación de texto conversacional multi-turno.
- Function calling y tool use: el modelo está etiquetado explícitamente para invocación de funciones y uso de herramientas.
- Generación de JSON conforme a esquema (json-schema, structured-output), lo que permite integrarlo en pipelines que requieren salidas parseables.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural.
- Generación de código.
- Razonamiento multi-paso orientado a agentes.
- Soporte multilingüe en inglés, chino, coreano, español, francés, alemán y japonés.
- Capacidad de visión: la model card indica que es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático.
- Entrenamiento con RLVR y GRPO, orientado a tareas con recompensa verificable.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede actuar como planificador que decide qué herramienta invocar en cada paso, gracias a su entrenamiento específico en function calling y su capacidad de razonamiento multi-paso. Se integraría en frameworks de agentes que expongan un conjunto de herramientas vía JSON schema.
- Generación de consultas SQL en aplicaciones de business intelligence: un usuario formula una pregunta en lenguaje natural y el modelo genera la consulta SQL correspondiente, con la ventaja de que el entrenamiento con RLVR refuerza la corrección sintáctica y semántica de la salida.
- Extracción de datos estructurados: dado un texto libre, el modelo produce un JSON conforme a un esquema predefinido, útil para pipelines de ingesta de documentos, formularios o correos.
- Asistente de atención al cliente con integración de backend: el modelo puede gestionar conversaciones multi-turno e invocar APIs de consulta de pedidos, devoluciones o estado de cuenta mediante tool calling, manteniendo el contexto de la conversación.
- Generación de código en entornos de desarrollo: integrado en un IDE o en un pipeline de CI/CD, el modelo puede generar fragmentos de código o parches, y su capacidad de structured output facilita la generación de diffs o configuraciones en formato parseable.
- Automatización de flujos RPA con salida estructurada: el modelo interpreta instrucciones en lenguaje natural y emite llamadas a funciones que un orquestador ejecuta, reduciendo la necesidad de parsear texto libre.
- Asistente multilingüe para soporte técnico: al cubrir español, francés, alemán, japonés, coreano y chino, puede desplegarse en entornos de soporte con usuarios de distintos idiomas sin necesidad de modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde aproximadamente 13,3 GB para i1-Q2_K hasta 29,3 GB para i1-Q6_K. La opción i1-Q4_K_M ocupa 21,8 GB y la i1-Q5_K_M 25,4 GB.
- GPU recomendadas: para cuantizaciones Q4 o superiores se recomienda una GPU con 24 GB o más de VRAM (RTX 3090, RTX 4090, A10G, L4 con 24 GB, A100 40 GB, H100). Para cuantizaciones Q2 o Q3 puede ser suficiente una GPU de 16 GB, aunque con pérdida de calidad.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones i1-Q2_K (13,3 GB), i1-Q3_K_S (15,6 GB) e i1-IQ3_S (15,7 GB) caben en GPUs de 16 GB como la RTX 4060 Ti 16 GB o la RTX 4080. Las cuantizaciones Q4_K_M (21,8 GB) caben en una RTX 4090 de 24 GB. Las cuantizaciones Q5 y Q6 requieren 24 GB o más, o bien repartir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye ficheros imatrix para crear cuantizaciones propias. No se dispone de información sobre soporte en vLLM o TGI para este formato GGUF concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismAgent-35B-A3B (esta ficha) | 35,5 mil millones (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Entrenado con RLVR/GRPO para agentes y structured output |
| Modelos densos de ~30-35B (p. ej. familia Qwen de 32B) | ~32 mil millones | no disponible | variable | GGUF, safetensors | Sin especialización declarada en function calling verificable |
| Modelos MoE de ~30-40B con expertos | variable | no disponible | variable | variable | La comparación directa requiere datos de benchmarks no disponibles |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; se recomienda evaluar el comportamiento en dominios sensibles antes de desplegarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; el entrenamiento con RLVR reduce errores en tareas verificables, pero no elimina la generación de contenido falso en tareas abiertas.
- Longitud de contexto no documentada: no es posible planificar despliegues que dependan de ventanas de contexto largas sin verificar este dato en el modelo base.
- Aunque la licencia es Apache 2.0, que permite uso comercial, deben revisarse las condiciones del modelo base flintglass/PrismAgent-35B-A3B y de los datos de entrenamiento (flintglass/PrismAgent-RLVR-Dataset) para confirmar que no existen restricciones adicionales.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_S) pueden degradar la calidad en tareas de structured output, donde la precisión sintáctica es crítica; se recomienda Q4_K_M o superior para producción.
- El modelo está etiquetado como modelo de visión, pero los ficheros mmproj no están incluidos en este repositorio; deben obtenerse del repositorio estático si se requiere capacidad multimodal.
- La información sobre parámetros activos y configuración de expertos no está disponible, lo que limita la estimación precisa de coste computacional por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismAgent-35B-A3B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/PrismAgent-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Página de descargas del cuantizador: https://hf.tst.eu/model#PrismAgent-35B-A3B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
