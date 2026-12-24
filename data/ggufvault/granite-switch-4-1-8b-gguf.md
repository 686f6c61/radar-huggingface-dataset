# ggufvault/granite-switch-4.1-8b-GGUF

## Resumen
`ggufvault/granite-switch-4.1-8b-GGUF` es una recopilación de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-switch-4.1-8b`, desarrollado por IBM y cuantizado aquí por el usuario `ggufvault`. Se trata de un modelo de generación de texto de aproximadamente 9.960 millones de parámetros totales (9,77B según el autor de la ficha), pensado para despliegue local mediante llama.cpp, Ollama, LM Studio y Jan.

Su rasgo diferencial es la arquitectura `GraniteSwitchForCausalLM` (familia `granite_switch`), etiquetada como «decision-model», con una ventana de contexto máxima de 131.072 tokens. El paquete ofrece pesos estáticos K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M, así como una variante con cuantizaciones iMatrix ponderadas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en un repositorio separado.

La relevancia actual es práctica: permite ejecutar un modelo de la familia Granite 4.1 con ventana de 128K en hardware de consumo, manteniendo la plantilla de conversación Jinja2 con detección de adaptadores (LoRA/ALoRA) para tareas como decisión, detección de alucinaciones, citación, reescritura de consultas y clarificación de preguntas. La licencia Apache 2.0 facilita tanto uso comercial como redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteSwitchForCausalLM (familia `granite_switch`); transformer causal, detalle interno no disponible |
| Parametros totales | 9.963.933.696 (9,96B en metadatos del Hub; el autor declara 9,77B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Estáticos K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M. Variante iMatrix ponderada (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio aparte |
| Idiomas soportados | no disponible (la ficha oficial no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja2 embebida y soporte `--jinja` |

Metadatos adicionales: pipeline `text-generation`; `base_model: ibm-granite/granite-switch-4.1-8b` con relación `quantized`; tamaño del repositorio 22,2 GB; token EOS `<|end_of_text|>`; plantilla de chat de 12.730 caracteres copiada del tokenizador base; descargas 0 y likes 0 en el momento de la consulta; fechas de creación y actualización: 24 de diciembre de 2026.

## Arquitectura y entrenamiento
El artículo base es un modelo de la familia Granite 4.1 de IBM bajo la clase `GraniteSwitchForCausalLM` (`granite_switch`), con ventana máxima de 131.072 tokens. La ficha de esta cuantización no detalla la composición interna (número de capas, atención, dimensión de ocultos, si es denso o MoE) ni el entrenamiento del modelo original: no hay número de tokens de preentrenamiento, composición del dataset ni mención a RLHF o DPO. Con los datos proporcionados no se puede confirmar si es denso o un modelo con mecanismo de decisión conmutada.

La innovación visible en esta publicación es la plantilla de conversación, que expone un mapa de adaptadores con tokens dedicados: `<|guardian-core|>`, `<|answerability|>`, `<|citations|>`, `<|hallucination_detection|>`, `<|query_clarification|>`, `<|query_rewrite|>` y `<|decision|>`. Algunos se declaran de tipo ALoRA (answerability, query_clarification, query_rewrite y decision) y otros de tipo LoRA (citations, hallucination_detection). La plantilla inserta el token correspondiente en la cabecera del rol adecuado, de modo que el modelo puede activar adaptadores específicos sin cargar pesos distintos. También documenta cómo formatear herramientas en XML (`<tools>`, `<tool_call>`) y un mensaje de sistema para documentos.

La cuantización se realizó con `llama.cpp` usando cuantización estática K-Quant y un corpus de calibración propio denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + herramientas + código + cadena de razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantización en sí no cambia la arquitectura; solo reduce la precisión de los pesos.

## Capacidades
- Generación de texto conversacional multi-turno con contexto muy largo (hasta 131.072 tokens).
- Llamada a herramientas y funciones: la plantilla define cómo declarar herramientas y devolver argumentos JSON dentro de `<tool_call>`.
- Flujos agénticos y de varios pasos, si se invoca correctamente el adaptador `decision` o se encadena con tool calling.
- Adaptadores especializados mediante tokens dedicados: revisión (`guardian-core`), detección de alucinaciones, citación, evaluación de si la pregunta es respondible, reescritura y clarificación de consultas.
- Capacidad multilingüe: no disponible en la información proporcionada (no hay lista de idiomas).
- Modo de razonamiento/trazado: no disponible (no consta thinking mode; la plantilla no define etiquetas de este tipo).
- Visión y audio: no disponible (modelo `text-generation`, sin modalidades declaradas).
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio está marcado como `endpoints_compatible`.

## Casos de uso
- Enrutado de consultas y clasificación de intención: usando el adaptador `decision` o `query_clarification` sobre el prefijo de plantilla adecuado, el modelo decide si una entrada debe responderse directamente, requerir aclaración o reescribirse antes de buscar, lo que permite montar un router previo a un sistema RAG con coste local cero por token de API.
- Integración de un asistente de documentación con citas: el adaptador `citations` produce referencias verificables y el modelo puede procesar documentos largos dentro de 128K de contexto, siendo útil para soporte técnico y lectura de normativa.
- Detección de alucinaciones en un pipeline de QA: el adaptador `hallucination_detection` permite marcar respuestas no respaldadas por las fuentes, lo que permite añadir una capa de validación antes de mostrar respuestas al usuario.
- Atención al cliente automatizada en local: con 131.072 tokens de contexto se pueden conservar historiales extensos de conversación y fichas de cliente para reducir re-consulta de información; la cuantización Q8_0 o Q6_K permite ejecutar el modelo en una GPU de consumidor o incluso CPU con llama.cpp.
- Asistente de programación local con tool calling: la plantilla soporta herramientas y el corpus de calibración incluyó código Python, por lo que es adecuado para autocompletado, explicación de código y llamadas a funciones de herramientas de desarrollo desde LM Studio u Ollama.
- Despliegue de asistentes en entornos sin red o con datos sensibles: los GGUF funcionan en llama.cpp, Ollama, Jan y Open WebUI, lo que facilita la ejecución completamente offline en estaciones de trabajo.
- Investigación reproducible de cuantizaciones: el repositorio expone cuantizaciones estáticas en Q8_0, Q6_K, Q5_K_M y Q4_K_M y enlaza a una variante iMatrix ponderada, permitiendo comparar la degradación por nivel de cuantización sobre las mismas tareas (chat, tool calling, code, math).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La ficha del repositorio solo describe el corpus de calibración y el método de cuantización, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware
- Estimación de VRAM para inferencia (9,96B parámetros): Q8_0 aproximadamente 10-12 GB; Q6_K aproximadamente 8-10 GB; Q5_K_M aproximadamente 7-8 GB; Q4_K_M aproximadamente 6-7 GB. Las cifras incluyen margen para KV-cache, por lo que se recomienda añadir 1-2 GB adicionales según la longitud de contexto.
- Contexto de 128K: la KV-cache puede crecer varios GB; para longitudes largas conviene cuantizar la KV-cache o restringir el contexto efectivo, aunque la ficha no detalla opciones de KV-cache.
- GPU recomendadas: para Q8_0, GPU con al menos 16 GB (RTX 4060 Ti 16 GB, RTX 4080, L4, A10); para Q6_K y Q5_K_M, RTX 4090 o RTX 4080 de 16 GB; para Q4_K_M puede bastar una RTX 3090/4090 o RTX 4070 Ti con 12-16 GB. En centros de datos, A100 40/80 GB y H100 son holgadas.
- Cabida en GPU de consumidor: sí en los cuantizados Q6_K y Q4_K_M con GPU de 12-16 GB; Q8_0 requiere 16 GB o más. Para contextos muy largos se recomienda bajar a Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints; también se puede cargar desde Transformers (el repositorio declara `library_name: transformers` y `transformers` entre sus tags).
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares
No hay suficientes datos del modelo original (tamaño de entrenamiento, resultados de benchmarks ni arquitectura detallada) para una comparativa rigurosa. Las alternativas más obvias de la misma familia o tamaño residen en el propio catálogo de Granite 4.1 y en cuantizaciones de otros autores, pero no se dispone de sus fichas en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/granite-switch-4.1-8b-GGUF | 9,96B (metadatos Hub) | 131.072 | Apache 2.0 | GGUF K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M), plantilla Jinja2 con adaptadores |
| ibm-granite/granite-switch-4.1-8b | 9,77B segun autor | 131.072 | Apache 2.0 | Modelo base al que se aplica la cuantización; pesos originales |
| ggufvault/granite-switch-4.1-8b-i1-GGUF | el mismo base | 131.072 | Apache 2.0 | Variante con iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Otras alternativas de ~8B | no disponible | no disponible | no disponible | No se han aportado datos comparables en la búsqueda |

## Limitaciones y advertencias
- Sesgos: no hay información sobre sesgos del modelo base ni sobre su alineamiento.
- Riesgo de alucinación: la plantilla incluye un adaptador específico `hallucination_detection`, lo que sugiere que el modelo base no garantiza respuestas verificadas; conviene validar como en cualquier LLM de 8-10B.
- Idiomas: la ficha no declara idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que el modelo base permita.
- Uso de adaptadores: los adaptadores ALoRA/LoRA (guardian-core, answerability, citations, hallucination_detection, query_clarification, query_rewrite, decision) requieren que el runtime respete la plantilla `--jinja`. En su variante GGUF no se incluyen pesos LoRA separados en este repositorio; la activación efectiva depende de que el runtime aplique el token correcto en la posición correcta (role header o prompt).
- Cuantización: los cuantizados Q6_K y Q4_K_M reducen la precisión; el autor no publica métricas de degradación, por lo que hay que validar en la tarea propia.
- Contexto largo: aunque la ventana es de 131.072 tokens, no hay datos de rendimiento ni de longitud efectivamente entrenada; no se garantiza igual calidad a 128K que a 8K.
- Licencia: Apache 2.0 permite uso comercial y redistribución, pero el repositorio cuantizado atribuye el desarrollo original a IBM y mantiene la licencia original; conservar el aviso de licencia.
- Madurez de la publicación: el repositorio tiene 0 descargas y 0 likes, y fue creado el 24 de diciembre de 2026, por lo que no hay evidencia de comunidad ni de estabilidad de los ficheros; conviene verificar hashes antes de usarlo en producción.
- Falta de benchmarks: no se han publicado mediciones; cualquier decisión de despliegue debe basarse en pruebas propias.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Variante iMatrix ponderada: https://huggingface.co/ggufvault/granite-switch-4.1-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
