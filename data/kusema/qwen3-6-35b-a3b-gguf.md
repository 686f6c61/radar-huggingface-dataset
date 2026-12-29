# kusema/Qwen3.6-35B-A3B-GGUF

## Resumen
`kusema/Qwen3.6-35B-A3B-GGUF` es un repositorio espejo (mirror) sin modificaciones de los pesos cuantizados en GGUF de `Qwen/Qwen3.6-35B-A3B`, el modelo de lenguaje de la familia Qwen3.6 desarrollado por el equipo Qwen de Alibaba Cloud. El modelo base tiene 34.660.610.688 parámetros totales de pesos y sigue una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parámetros activos por token, según los metadatos del Hub y la nomenclatura A3B.

Este repositorio no aporta entrenamiento ni innovación técnica propia: su función es servir de copia verificable (tamaño y SHA-256 coincidentes) para la aplicación de dictado por voz Kusema, que ejecuta el modelo localmente con llama.cpp en el ordenador del usuario para limpiar transcripciones, redactar notas de reuniones y responder preguntas. Su relevancia radica en que permite ejecutar un modelo MoE de 35 B con una cuantización Q4_K_M de 20,5 GB en hardware local, manteniendo la compatibilidad con el ecosistema llama.cpp y la licencia Apache 2.0 del modelo original.

La cuantización disponible es un único archivo GGUF en formato Q4_K_M; no se detallan en la información disponible otros niveles de cuantización, idiomas soportados ni datos de contexto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, según la nomenclatura del modelo base; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3 mil millones (deducido de la denominación A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se indican otros niveles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo `Qwen3.6-35B-A3B-Q4_K_M.gguf` de 20.542.732.576 bytes) |

## Arquitectura y entrenamiento
El repositorio espejo no contiene información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `Qwen/Qwen3.6-35B-A3B`. Los metadatos del Hub y la nomenclatura A3B indican una arquitectura de mezcla de expertos (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3 mil millones de parámetros activos, pero no se detalla la composición de expertos, el número de capas, la ventana de contexto ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO).

La única innovación técnica verificable asociada a este repositorio es el formato de cuantización Q4_K_M, que reduce los pesos del modelo original a un archivo GGUF de 20,5 GB para su ejecución con llama.cpp y Ollama, permitiendo el despliegue local en GPU de consumo o CPU con memoria suficiente. El modelo original incluye probablemente la etiqueta de modo conversacional indicada en los metadatos (`conversational`), pero no se especifica en la información disponible si emplea etiquetas think u otros mecanismos de razonamiento.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con `endpoints_compatible` para su uso mediante APIs compatibles con el ecosistema de Hugging Face.
- Ejecución local con llama.cpp, que habilita el funcionamiento sin conexión en equipos de escritorio.
- Limpieza de dictados y redacción de positas de reuniones: es el uso declarado por Kusema para la aplicación de dictado.
- Respuesta a preguntas (aplicación? mencionada en la model card: "questions").
- No se dispone de información sobre soporte de tool calling, function calling, uso de agentes, capacidades multilingües, visión, audio o matemáticas.
- No se dispone de información sobre un modo de razonamiento o de etiquetas think en la documentación del repositorio.

## Casos de uso
- Limpieza de dictado por voz en escritorio: Kusema usa el archivo GGUF con llama.cpp para corregir transcripciones de voz sin conexión, con la ventaja de que la cuantización Q4_K_M de 20,5 GB permite ejecutarlo en un equipo personal con GPU de consumo.
- Redacción de notas de reuniones: el modelo recibe transcripciones y genera resúmenes o notas estructuradas como borradores que el usuario revisa, aprovechando su licencia Apache 2.0 para uso local sin restricciones comerciales.
- Asistente local de preguntas y respuestas: la etiqueta `conversational` y el tamaño MoE con 3 B activos permiten mantener un chat interactivo en local, aunque no se especifica la longitud de contexto que limita la conversación.
- Integración en flujos de automatización de text con llama.cpp u Ollama: el formato GGUF lo hace compatible con cliente de inferencia locales, lo que sirve para tareas de generación de texto por lotes en entornos sin acceso a la nube.
- Prototipado de aplicaciones de escritorio en Windows: al ser un archivo único con SHA-256 verificable, resulta adecuado para distribuir en instaladores que comprueban la integridad tras la descarga, como hace Kusema.
- Evaluación comparativa de cuantizaciones MoE: el espejo permite reproducir el binario exacto de ggml-org para medir calidad frente a otras cuantizaciones antes de desplegar el modelo en producción.
- No se documentan en la información disponible casos de uso con tool calling, agentes, código o visión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio es un espejo sin modificaciones y la model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica. Tampoco se aportan datos de latencia ni de throughput específicos para la cuantización Q4_K_M.

## Requisitos de hardware
- VRAM estimada para la cuantización Q4_K_M: unos 20,5 GB de pesos, por lo que conviene contar con al menos 22-24 GB de memoria gráfica o de memoria del sistema compartida en caso de carga en CPU.
- GPU recomendadas: modelos de 24 GB o más de VRAM (RTX 3090, RTX 4090, RTX 4090D, L4, A6000, A100, H100) para cargar el archivo completo en GPU; el modelo base de 35 B MoE es sensible al ancho de banda de memoria.
- GPU de consumo: no cabe en tarjetas de 8-16 GB salvo con offloading parcial a CPU mediante llama.cpp, que ralentiza la inferencia. En una RTX 4090 de 24 GB cabe, aunque con poco margen para el contexto KV.
- Opciones de despliegue: llama.cpp (librería declarada del repositorio y usada por Kusema), Ollama (compatible con GGUF) y servidores derivados de llama.cpp; no se menciona vLLM ni TGI en la documentación del repositorio.
- Latencia y throughput: no disponible. En una MoE de 3 B activos sobre llama.cpp en GPU de consumo se espera un throughput alto, pero no hay cifras oficiales en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kusema/Qwen3.6-35B-A3B-GGUF | 34,7 B totales; ~3 B activos (MoE) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| ggml-org/Qwen3.6-35B-A3B-GGUF | 34,7 B totales; ~3 B activos (MoE) | No disponible | Apache 2.0 | GGUF en Hugging Face (origen sin modificar de este espejo) |
| Qwen/Qwen3.6-35B-A3B | 34,7 B totales; ~3 B activos (MoE) | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

El espejo de kusema es byte a byte idéntico a la revisión `52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a` del repositorio de ggml-org, por lo que funcionalmente la única diferencia es la procedencia. No se dispone de información sobre modelos comparables de otros desarrolladores ni sobre diferencias de rendimiento.

## Limitaciones y advertencias
- Repositorio espejo sin atribución de entrenamiento propio: el equipo de Kusema no creó, entrenó ni respalda el modelo; la model card recomienda usar el repositorio original de ggml-org salvo que se necesite esta copia.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin consultar la model card del modelo base.
- Contexto no disponible: no se puede planificar atención al cliente de conversaciones largas ni otro uso que requiera ventanas amplias.
- Riesgo de alucinación: el propio autor advierte que los resultados son borradores que el usuario debe revisar, lo que indica un modelo no apto para salidas críticas sin supervisión.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se incluyen avisos sobre sesgos ni restricciones específicas de uso en la información disponible.
- Distribución con un único cuantizado Q4_K_M: no se ofrecen variantes Q8_0, Q6_K, Q5_K_M ni de menor tamaño para equipos con menos VRAM, lo que limita el despliegue en hardware modesto.
- El archivo de 20,5 GB requiere espacio en disco y una verificación SHA-256 completa antes de usarlo en Kusema; una descarga corrupta o truncada impedirá la ejecución.
- No hay benchmarks publicados que permitan comparar la degradación de calidad introducida por la cuantización Q4_K_M frente al modelo original en precisión completa.

## Enlaces
- Hugging Face: https://huggingface.co/kusema/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización original: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF/tree/52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a
- Aplicación Kusema: https://github.com/neulinc/kusema
- Licencia Apache 2.0: https://huggingface.co/kusema/Qwen3.6-35B-A3B-GGUF/blob/main/LICENSE
