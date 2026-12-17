# axia-ai/apeiron-1.1-preview

## Resumen

Apeiron 1.1 Preview es un modelo de lenguaje causal de tipo decoder-only obtenido por ajuste fino (fine-tuning) del modelo base Qwen3.5-9B. Lo desarrolla Forever AI (anteriormente Klox AI), la división de IA de axia-ai, y se publica como primera versión Preview de la familia Apeiron. El modelo no introduce una arquitectura nueva: hereda la de Qwen3.5-9B (unos 9.000 millones de parámetros) y añade entrenamiento adicional centrado en identidad, comportamiento conversacional, adaptación a ruso e inglés y uso de herramientas.

Su relevancia práctica reside en tres puntos concretos: se distribuye con pesos en safetensors y cuantizaciones GGUF listas para llama.cpp, Ollama y LM Studio, incluye una plantilla de chat embebida y un Modelfile, y publica el conjunto de datos de entrenamiento (`forever-ai/apeiron-1.1-preview-set`). Está pensado como modelo de 9B desplegable en hardware de consumo, con llamada a herramientas nativa en un formato propio.

El alcance es explícitamente limitado: se trata de un artefacto temprano de ajuste fino, con el conocimiento factual heredado del modelo base, sin evaluación completa de contexto largo ni de alineamiento de seguridad, y con los benchmarks publicados por el propio autor, que muestran resultados por debajo de los modelos de 27B-33B con los que se compara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, heredada de Qwen3.5-9B |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el modelo base Qwen3.5-9B indica ~9B en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (5,24 GiB), Q8_0 (8,87 GiB); pesos en safetensors en precisión completa para carga en fp16 |
| Idiomas soportados | Ruso (ru) e inglés (en) declarados; la model card indica respuesta en el idioma del usuario, probado en ruso, inglés y otros |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y GGUF (`apeiron-1.1-preview-q4_k_m.gguf`, `apeiron-1.1-preview-q8_0.gguf`) |

Otros datos del repositorio: tamaño del repo 15,5 GB, 493 descargas y 2 likes en el momento de la consulta, creado el 24 de octubre de 2026 y actualizado el 17 de diciembre de 2026.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-9B, sin modificaciones estructurales: un transformer causal decoder-only con el que el equipo de Forever AI ha realizado ajuste fino supervisado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que el entrenamiento se orientó a identidad y personalidad del modelo, adaptación lingüística ruso-inglés, seguimiento de instrucciones y patrones de uso de herramientas y agentes.

La innovación destacable no es arquitectónica sino de comportamiento: el modelo está anclado a una identidad propia (se reconoce como Apeiron 1.1, recuerda a su predecesor Apeiron 1.0 y se identifica con la familia Ape's de Forever AI), produce llamadas a herramientas en un formato propietario con etiquetas `tool_call` y `tool_response`, y mantiene un tono conciso orientado a negocio. La model card afirma que se corrigió el artefacto de primeras versiones consistente en añadir la instrucción literal "Reply in Russian" en las respuestas. El conjunto de datos de entrenamiento se publica como `forever-ai/apeiron-1.1-preview-set`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida en los GGUF.
- Razonamiento y seguimiento de instrucciones, con tono profesional y conciso orientado a negocio.
- Llamada a herramientas nativa en formato propietario (etiquetas `tool_call` / `tool_response`), entrenada específicamente para ello.
- Razonamiento multi-paso con encadenamiento de acciones: búsqueda, lectura de página y respuesta final.
- Herramientas probadas en vivo por el autor: búsqueda web (Bing), descarga de páginas por HTTP, calculadora, lectura de ficheros y consulta de hora.
- Adaptación multilingüe con respuesta en el idioma del usuario; probado en ruso e inglés.
- Anclaje de identidad: reconoce su nombre, versión, predecesor y desarrollador.
- Capacidades heredadas del modelo base Qwen3.5-9B (conocimiento factual, código y matemáticas), sin cuantificación publicada de su rendimiento tras el ajuste.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en ruso y inglés: el modelo responde en el idioma del usuario y mantiene un tono profesional, lo que lo hace adecuado para atención al cliente o soporte interno en entornos bilingües ruso-inglés con despliegue local en GGUF.
- Agente con búsqueda web y lectura de páginas: la combinación de llamada a herramientas nativa y razonamiento multi-paso permite construir un agente que busque, descargue el contenido de una página y sintetice la respuesta, siempre que se use el wrapper Python `apeiron_agent.py` para ejecutar las herramientas.
- Automatización de tareas con herramientas locales: calculadora, lectura de ficheros y consulta de hora permiten integrar el modelo en flujos internos de cálculo y consulta documental sin salida a servicios externos.
- Prototipado rápido en estación de trabajo: los GGUF Q4_K_M (5,24 GiB) y Q8_0 (8,87 GiB) se cargan directamente en llama.cpp, Ollama o LM Studio, lo que permite validar un asistente conversacional en una GPU de consumo en minutos.
- Base para ajuste fino adicional: al publicarse bajo licencia MIT junto con el dataset de entrenamiento, sirve como punto de partida para equipos que quieran adaptar un modelo de 9B a un dominio concreto sin partir de un modelo cerrado.
- Evaluación de comportamiento de agentes: el formato propietario de llamada a herramientas y el anclaje de identidad lo convierten en un banco de pruebas para estudiar consistencia de identidad y fiabilidad de tool calling en modelos pequeños.
- Generación de código asistida: hereda las capacidades de código de Qwen3.5-9B, aunque el autor no publica métricas específicas de código tras el ajuste, por lo que su uso en producción requiere validación propia.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Las cifras corresponden al propio modelo y a los modelos de comparación que el autor eligió; no se han verificado de forma independiente.

| Benchmark | Gemma4-31B | Muse-Glimmer-30B | Qwen3.8-27B | Nanbeige4.3-33B | Apeiron 1.1 Preview |
|---|---:|---:|---:|---:|---:|
| Terminal-Bench 2.1 | 47,2 | 61,8 | 73,0 | 80,9 | 36,4 |
| Terminal-Bench 4.0 | 0,0 | 1,6 | 6,3 | 23,8 | 15,6 |
| DeepSWE | 2,7 | 4,4 | 42,5 | 65,5 | 35,8 |
| SWE-Atlas-QnA | 3,3 | 17,7 | 41,9 | 50,8 | 33,6 |
| NL2Repo | 33,7 | 27,4 | 48,3 | 53,0 | 40,3 |
| Automation | 9,7 | 15,2 | 38,3 | 54,2 | 31,5 |
| JobBench | 9,0 | 18,3 | 34,5 | 44,8 | 29,7 |
| Toolathlon-Verified | 27,8 | 47,2 | 68,5 | 70,4 | 41,3 |

Lectura de los datos: Apeiron 1.1 Preview supera a Gemma4-31B y Muse-Glimmer-30B en la mayoría de las pruebas de agentes y código, pero queda por detrás de Qwen3.8-27B y Nanbeige4.3-33B en todas las métricas. En Terminal-Bench 2.1 y Toolathlon-Verified la diferencia con los modelos de 27B-33B es de 30 a 37 puntos. No se publican resultados de MMLU, HumanEval, GSM8K ni de tareas de conocimiento general.

## Requisitos de hardware

- VRAM para inferencia en GGUF: aproximadamente 5,5-6,5 GB con Q4_K_M (fichero de 5,24 GiB) y 9-10 GB con Q8_0 (fichero de 8,87 GiB), sumando overhead de contexto KV.
- VRAM en fp16 con safetensors: alrededor de 18-20 GB para pesos más activaciones, según el tamaño del repositorio (15,5 GB).
- GPU de consumo: cabe en GPUs de 8 GB con Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060, RTX 2070) y en GPUs de 12 GB o más con Q8_0 (RTX 3060 12 GB, RTX 4070). En 8 GB solo es viable la cuantización Q4_K_M con contexto moderado.
- GPU de datacenter: A100 40/80 GB, H100 y L40S para fp16 y para servir en paralelo con vLLM o TGI. No se publican configuraciones de tensor parallelism.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama mediante el `Modelfile` incluido, LM Studio con la plantilla de chat embebida, y Transformers en Python con `AutoModelForCausalLM` en `torch.float16` y `device_map="auto"`. No se menciona soporte de vLLM ni de TGI en la documentación del modelo.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento agentes (Terminal-Bench 2.1) | Disponibilidad |
|---|---|---|---|---|---|
| Apeiron 1.1 Preview | ~9B (base Qwen3.5-9B) | No disponible | MIT | 36,4 | HF, GGUF, Ollama, LM Studio |
| Qwen3.5-9B (modelo base) | ~9B | No disponible | No disponible en la información | No disponible | HF |
| Qwen3.8-27B | 27B | No disponible | No disponible en la información | 73,0 | No disponible en la información |
| Nanbeige4.3-33B | 33B | No disponible | No disponible en la información | 80,9 | No disponible en la información |
| Gemma4-31B | 31B | No disponible | No disponible en la información | 47,2 | No disponible en la información |

La comparación directa con el modelo base no es posible con los datos disponibles: la model card no publica las métricas de Qwen3.5-9B antes del ajuste, por lo que no se puede cuantificar cuánto aporta el fine-tuning. Frente a los modelos de 27B-33B de la tabla del autor, Apeiron 1.1 Preview compite en tamaño (9B frente a 27B-33B) pero pierde en todas las métricas de agentes y código publicadas. Su ventaja es la licencia MIT y la disponibilidad inmediata en GGUF con herramientas de ejecución local.

## Limitaciones y advertencias

- Conocimiento heredado: la model card advierte de que el conocimiento factual procede casi por completo de Qwen3.5-9B; el ajuste se centró en comportamiento e identidad, no en ampliar conocimiento. Riesgo de alucinación en dominios factuales no cubiertos por el modelo base.
- Arquitectura no propia: no hay innovación arquitectónica; el modelo es un fine-tuning de un modelo de terceros, con las limitaciones del base.
- Herramientas no ejecutables en GGUF: las herramientas (búsqueda, calculadora, etc.) no se ejecutan de forma nativa dentro de los ficheros GGUF; requieren el wrapper Python externo `apeiron_agent.py`. En llama.cpp, Ollama o LM Studio el modelo emitirá la llamada, pero la ejecución corre a cargo del integrador.
- Formato de herramientas propietario: las etiquetas `tool_call` y `tool_response` son un formato propio, no el estándar de OpenAI ni el de Qwen; la integración con frameworks de agentes existentes exige adaptación.
- Contexto largo sin evaluar: la model card indica explícitamente que el rendimiento en contexto largo y el alineamiento de seguridad están en evaluación y no se han probado por completo. No se recomienda su uso en producción con ventanas de contexto extensas sin validación propia.
- Sesgos: no se publica análisis de sesgos. El entrenamiento se centra en ruso e inglés, por lo que el comportamiento en otros idiomas está menos verificado aunque la model card afirme haber probado "otros".
- Licencia MIT: permisiva para uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones del modelo base antes de redistribuir.
- Estado Preview: es la primera versión pública de la familia; el autor advierte de que se trata de un artefacto temprano y de que habrá iteraciones posteriores.
- Benchmarks autopublicados: las cifras de la tabla proceden del propio autor, sin verificación independiente, y no incluyen métricas de conocimiento general ni de código aisladas.

## Enlaces

- Hugging Face: https://huggingface.co/axia-ai/apeiron-1.1-preview
- Modelo referenciado como versión nueva: https://huggingface.co/forever-ai/apeiron-1.1-preview
- Dataset de entrenamiento: `forever-ai/apeiron-1.1-preview-set` (no se proporciona URL directa en la información disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio web del desarrollador: https://axia-ai.xyz
- Wrapper de herramientas: `apeiron_agent.py` (referenciado en la model card; no se proporciona URL directa)
