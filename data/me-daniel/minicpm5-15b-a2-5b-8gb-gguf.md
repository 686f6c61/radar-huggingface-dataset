# Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF

## Resumen

MiniCPM5-15B-A2.5B-8GB-GGUF es una cuantización GGUF del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB, publicada por el usuario Me-Daniel. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, diseñado para ejecutarse en equipos con recursos limitados, concretamente Macs de 16 GB de memoria unificada.

El problema que resuelve esta publicación es el de permitir ejecutar un modelo de 15B parámetros en hardware de consumo con una ventana de contexto de 64K tokens. Para ello ofrece dos archivos GGUF de 8,6 GB y 8,1 GB que, según el autor, caben en el presupuesto de GPU de un Mac de 16 GB (entre 11.450 MB y 12.700 MB según la máquina) incluso con caché KV completa a 64K.

La relevancia de esta ficha reside en su enfoque metodológico de cuantización: el autor mantiene las proyecciones sensibles de atención a 8 bits y asigna bits a los expertos capa por capa según su sensibilidad medida, usando una importance matrix de 623K tokens que cubre los 4.320 expertos enrutados. El modelo base emplea licencia Apache 2.0 y está pensado para generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención completa en todas las capas |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (2,5B) por token |
| Longitud de contexto | 64K tokens (soportado por la cuantización publicada) |
| Tipos de cuantizacion | IQ4_XS con mezclas Q5_K, Q6_K y Q8_0 según componente |
| Idiomas soportados | no disponible (la model card menciona inglés, chino y código en el dataset de calibración) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer MoE con 28 capas: una primera capa densa seguida de 27 capas con 160 expertos enrutados cada una, de los cuales se activan 16 por token. La atención es completa en todas las capas con solo 2 cabezas KV, lo que reduce el coste de caché a aproximadamente 28 KiB por token de contexto (1,9 GB para 64K tokens). La distribución de pesos del archivo cuantizado es: gate+up de expertos 58%, down de expertos 28%, atención Q6_K/Q8_0 8%, cabeza de salida Q6_K 3% y embeddings Q5_K 2% (estos últimos se mantienen en memoria de CPU).

El proceso de cuantización, documentado en la model card, se basa en tres pasos: primero se mide el daño por GB ahorrado en cada componente y se asignan 8 bits a las proyecciones de salida, clave y valor de la atención, 6 bits a las proyecciones query y gate, al experto compartido, a la primera capa densa y a la cabeza de salida, y 5 bits a los embeddings. Después, cada experto enrutado parte de IQ4_XS y se evalúan 54 variantes para bajar selectivamente capas a IQ3_S (archivo de 8,1 GB) o subir a Q5_K las capas finales más sensibles (archivo de 8,6 GB). Finalmente se construye una importance matrix con 623K tokens de inglés, chino, código, prosa, chat y tool calls que alcanza los 4.320 expertos enrutados. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantillas de chat (el autor evalúa un conjunto específico de "chat with tool calls").
- Razonamiento y generación de código, evidenciado por el conjunto de evaluación de código usado en la comparativa de cuantización.
- Soporte multilingüe limitado a los idiomas presentes en la calibración: inglés y chino principalmente, más código.
- Tool calling / function calling: incluido explícitamente en el conjunto de evaluación de la cuantización, lo que indica que el modelo base soporta esta capacidad.
- Capacidad de ejecución en Apple Silicon mediante llama.cpp, con embeddings en CPU y pesos en GPU.
- No se dispone de información sobre modos de razonamiento extendido (thinking), visión o audio en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el archivo de 8,1 GB deja entre 1,3 y 2,6 GB libres bajo el presupuesto de GPU, permitiendo mantener sesiones de chat de hasta 64K tokens sin swapping agresivo.
- Generación de código asistida en el editor: el modelo mantiene la atención a 8 bits, lo que preserva la calidad en tareas de código (KL de 0,016-0,025 frente al modelo de 8 bits en el conjunto de código), adecuado para autocompletado y explicación de fragmentos.
- Agentes con tool calling en local: el conjunto de evaluación de tool calls muestra la divergencia más baja (KL 0,009-0,013), lo que sugiere que la cuantización preserva bien el formato de llamadas a herramientas para pipelines de agentes.
- Procesamiento de documentos largos: con 64K de contexto y un coste de caché de solo 1,9 GB, permite resumir o extraer información de documentos extensos en hardware de consumo.
- Prototipado y evaluación de modelos MoE: investigadores pueden comparar el comportamiento del modelo cuantizado frente al de 8 bits usando la importance matrix incluida en el repositorio (0,16 GB) para generar otras tallas.
- Despliegue en entornos sin GPU dedicada: al mantener los embeddings en CPU y usar llama.cpp, el modelo puede ejecutarse en portátiles Apple Silicon sin acelerador externo.
- Fine-tuning o destilación sobre las salidas del modelo: la licencia Apache 2.0 permite uso comercial y modificación, incluyendo la generación de datos sintéticos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar presenta divergencia KL frente al modelo de 8 bits en cinco conjuntos de texto reservados (menor es mejor):

| Conjunto | Nuestro 8,6 GB | bartowski IQ4_XS 8,6 GB | Nuestro 8,1 GB | llama.cpp IQ4_XS 8,1 GB | OrbitLabsCo 8,3 GB |
|---|---:|---:|---:|---:|---:|
| Wikipedia inglés | 0,024 | 0,027 | 0,034 | 0,098 | 0,041 |
| Código | 0,016 | 0,019 | 0,025 | 0,065 | 0,028 |
| Wikipedia chino | 0,019 | 0,023 | 0,030 | 0,078 | 0,041 |
| Prosa | 0,022 | 0,024 | 0,032 | 0,101 | 0,039 |
| Chat con tool calls | 0,009 | 0,010 | 0,013 | 0,038 | 0,014 |

El archivo de 8,6 GB queda entre un 8% y un 16% más cerca del modelo de 8 bits que el IQ4_XS de bartowski del mismo tamaño. El de 8,1 GB queda entre un 62% y un 68% más cerca que el IQ4_XS estándar de llama.cpp del mismo tamaño y entre un 7% y un 27% más cerca que el archivo de 8,3 GB de OrbitLabsCo. No se han publicado resultados de benchmarks de capacidad (razonamiento, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,7 GB para el archivo de 8,6 GB a 64K de contexto (8,4 GB pesos + 1,9 GB caché KV + 0,35 GB buffer de cómputo); 10,1 GB para el archivo de 8,1 GB.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (presupuestos de GPU de 11.450 MB o 12.700 MB según el modelo de Mac). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; los embeddings se mantienen en CPU para ahorrar memoria de GPU.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que macOS y las aplicaciones comparten los 16 GB, por lo que recomienda cerrar aplicaciones grandes antes de sesiones largas a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (8,6 GB) | 15B totales / 2,5B activos | 64K | Apache 2.0 | GGUF | Este modelo; KL 0,016-0,024 |
| bartowski IQ4_XS 8,6 GB | 15B / 2,5B activos | 64K | Apache 2.0 | GGUF | KL 0,019-0,027; 6 MB mayor |
| llama.cpp IQ4_XS estándar 8,1 GB | 15B / 2,5B activos | 64K | Apache 2.0 | GGUF | KL 0,065-0,101 |
| OrbitLabsCo IQ3_S-IQ4_XS 8,3 GB | 15B / 2,5B activos | 64K | Apache 2.0 | GGUF | KL 0,014-0,041 |

No se dispone de comparativas con modelos de otros fabricantes (p. ej. Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización de 4 bits con mezclas; la divergencia KL frente al modelo de 8 bits, aunque baja, no es cero, y puede degradar tareas sensibles no cubiertas por los conjuntos de evaluación.
- La evaluación se limita a cinco conjuntos de texto (Wikipedia inglés/chino, código, prosa, tool calls); no hay datos de razonamiento matemático, visión ni tareas de agente multi-paso.
- El autor advierte que macOS y las aplicaciones comparten la memoria: cerrar aplicaciones grandes antes de sesiones de 64K para evitar swapping.
- Idiomas soportados no documentados oficialmente; la calibración sugiere inglés y chino, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a modelos de 15B con 2,5B activos; no hay datos de benchmarks de fiabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de OpenBMB y se debe verificar el cumplimiento de sus términos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- No se dispone de información sobre sesgos del modelo base ni sobre restricciones de uso aceptable.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de llama.cpp (librería de despliegue): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
