# bartowski/flintglass_PrismTool-Clean-4B-GGUF

## Resumen

PrismTool-Clean-4B es un modelo de chat de 4.000 millones de parámetros desarrollado por flintglass, afinado a partir de Qwen3.5-4B y especializado en function calling, tool use y abstención controlada. El modelo está diseñado para elegir la herramienta correcta junto con sus parámetros y, de forma destacada, para abstenerse cuando falta un parámetro obligatorio o la acción solicitada no está soportada. Su orientación declarada es el despliegue como componente de un agente con herramientas sobre hardware de borde (edge-ai).

La ficha que nos ocupa corresponde a la cuantización GGUF publicada por bartowski, que genera versiones desde bf16 hasta Q4_0 mediante llama.cpp (release b13119) con calibración imatrix. El modelo base cuenta con 4.205.751.296 parámetros reales según los pesos en safetensors y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

El modelo está entrenado exclusivamente para texto e inglés, con un formato de prompt basado en las etiquetas de ChatML de Qwen (etiquetas im_start e im_end) e incluye una fase de razonamiento previa a la llamada a herramienta mediante etiquetas think. Es relevante ahora porque cubre un nicho muy concreto —agentes ligeros que deben saber cuándo no actuar— con un tamaño que cabe en GPUs de consumo y en dispositivos de borde, y con una licencia permisiva que facilita su integración en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0 (y superiores truncados en la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-4B, con 4.205.751.296 parámetros totales. No es un modelo de mezcla de expertos, por lo que todos los parámetros están activos en cada paso de inferencia. La model card no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados; únicamente se identifica el corpus flintglass/PrismTool-Clean-Corpus como dataset asociado al ajuste fino. Tampoco se documenta si hubo fases de RLHF o DPO, ni innovaciones de arquitectura más allá de la herencia de Qwen3.5.

El ajuste fino está orientado explícitamente a tres comportamientos: selección de herramienta, rellenado correcto de parámetros y abstención. El formato de prompt con herramientas define una estructura XML con bloques tool_call, function y parameter, e indica que las llamadas deben ir precedidas de razonamiento en lenguaje natural pero nunca seguidas de él. La model card no menciona decodificación especulativa (indica explícitamente "Speculative decoding: no"). Las cuantizaciones publicadas usan imatrix para mejorar la calidad en bits bajos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Function calling y tool use con formato XML estructurado (bloques tool_call, function y parameter).
- Selección de herramienta entre un conjunto definido en el system prompt.
- Rellenado de parámetros obligatorios y opcionales a partir de la petición del usuario.
- Abstención controlada: el modelo está entrenado para no inventar parámetros faltantes ni ejecutar acciones no soportadas.
- Razonamiento previo a la llamada mediante etiquetas think en el turno del asistente.
- Comportamiento de fallback: si no hay función disponible, responde con su conocimiento general sin mencionar la existencia de herramientas.
- Capacidades multilingües limitadas al inglés según la model card.
- No soporta visión, audio ni otras modalidades (input únicamente texto).

## Casos de uso

- Agentes de atención al cliente en el borde: el modelo puede residir en un dispositivo local, interpretar la petición del usuario, decidir si debe invocar una función (consulta de pedido, cambio de dirección) y abstenerse si faltan datos como el número de pedido, devolviendo una pregunta de aclaración en lugar de una llamada malformada.
- Automatización de back office con herramientas internas: integración en pipelines donde el modelo recibe un catálogo de funciones (crear ticket, consultar stock, enviar correo) y debe seleccionar la adecuada con parámetros válidos, con la garantía de que no ejecutará acciones no definidas.
- Asistentes de voz o chat en dispositivos de consumo: al caber en cuantizaciones de 2,6-2,9 GB (Q4_0, Q4_K_M), puede ejecutarse en portátiles y mini-PC con GPU integrada o en Apple Silicon mediante llama.cpp u Ollama.
- Enrutado de intenciones en sistemas RAG: usar el modelo como clasificador y extractor de parámetros antes de recuperar documentos, aprovechando su capacidad de abstención para descartar consultas fuera de catálogo.
- Componente de agentes multi-paso en automatización de escritorio: el modelo decide la siguiente herramienta a invocar en cada paso y puede negarse a continuar si el estado no contiene los parámetros necesarios.
- Prototipado rápido de integraciones de function calling: su formato XML explícito y su licencia Apache 2.0 permiten validar flujos de herramientas en local antes de escalar a modelos mayores.
- Filtrado y validación de llamadas en producción: puede colocarse como primera etapa que decide si una petición es ejecutable, reduciendo llamadas innecesarias a herramientas costosas o peligrosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en Q4_0, 2,7 GB en Q4_K_M, 2,9 GB en Q4_K_L, 3,3 GB en Q5_K_M, 3,7 GB en Q6_K y 4,5 GB en Q8_0, más el espacio de contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 y H100 pueden ejecutarlo sobradamente, aunque en las GPU de gama alta el cuello de botella será la latencia de un modelo pequeño más que la memoria.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores, y también en Apple Silicon (formatos Q4_1 y Q4_0 con mejor rendimiento tokens/watt según la model card).
- Opciones de despliegue: llama.cpp (versión b13119 o superior), Ollama, y cualquier runtime compatible con GGUF; la model card indica endpoints_compatible. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-4B | 4,2 B | no disponible | Function calling y abstención | Apache 2.0 | GGUF (bartowski) y safetensors (flintglass) |
| Qwen3.5-4B (base) | ~4 B | no disponible | Chat general | no disponible | safetensors |
| Alternativas de tool calling de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible. La comparación más directa es con su modelo base Qwen3.5-4B, del que hereda arquitectura y tokenizador pero del que se diferencia por el ajuste fino específico en herramientas y abstención.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: aunque está entrenado para abstenerse, no hay benchmarks publicados que cuantifiquen su tasa de llamadas incorrectas o de parámetros inventados.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas o con catálogos de herramientas extensos sin verificación empírica.
- Formato de prompt rígido: requiere respetar el formato XML de herramientas y el prefijo de etiquetas think; desviarse de él puede degradar la calidad de las llamadas.
- Sin modalidades adicionales: no procesa imágenes ni audio, lo que limita su uso en agentes multimodales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B por si impone requisitos adicionales no reflejados en esta ficha.
- Modelo pequeño: con 4 B de parámetros, su capacidad de razonamiento complejo y de seguir instrucciones largas es inferior a la de modelos de 30 B o más; no es adecuado como sustituto de un LLM grande en tareas de razonamiento abierto.
- Cuantizaciones de 4 bits: pueden degradar la precisión en la selección de herramientas; la model card recomienda Q6_K o Q5_K_M para máxima calidad.
- Sin datos de benchmarks ni de latencia: no se puede estimar su rendimiento en producción sin pruebas propias.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/bartowski/flintglass_PrismTool-Clean-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismTool-Clean-4B
- Dataset de ajuste fino: flintglass/PrismTool-Clean-Corpus (referenciado en la model card)
- llama.cpp release b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
