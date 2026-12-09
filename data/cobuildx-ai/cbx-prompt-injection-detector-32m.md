# CobuildX-AI/cbx-prompt-injection-detector-32M

## Resumen

cbx-prompt-injection-detector-32M es un clasificador de texto especializado en detectar ataques de inyección de prompts, tanto directos en mensajes de usuario como indirectos ocultos en correos, páginas web, resultados de herramientas y documentos recuperados. Lo desarrolla CobuildX-AI y se presenta como la opción por defecto recomendada de su familia de detectores, disponible también en versiones de 17M y 68M de parámetros. Con 31,9 millones de parámetros y un tamaño de repositorio de 0,1 GB, está pensado para integrarse como capa de seguridad en pipelines de agentes y asistentes basados en LLM.

El modelo es un fine-tune del encoder Ettin de 32M (jhu-clsp/ettin-encoder-32m), de arquitectura ModernBERT, y devuelve una probabilidad calibrada de ataque. Su rasgo diferencial es que tiene en cuenta el canal por el que llega el texto (mensaje de usuario, correo, página web, respuesta de herramienta, documento recuperado o desconocido), de modo que el mismo texto puede clasificarse de forma distinta según su procedencia. Está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés, aunque el autor afirma que mantiene precisión en textos no ingleses.

La relevancia actual del modelo radica en que las inyecciones indirectas son uno de los vectores de ataque más difíciles de mitigar en sistemas con agentes que leen contenido externo. Con una latencia declarada de unos 7 ms por cada 1.000 tokens en GPU y 81 ms en CPU, el modelo es viable como filtro en línea sin añadir un coste significativo al pipeline. La versión actual es v0.2 y puede fijarse con `--revision v0.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tune de jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 31.885.831 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por ventana; entradas más largas se procesan en ventanas solapadas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (declarado); el autor afirma precisión también en textos no ingleses |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT, y se ha afinado como clasificador binario de inyección de prompts con salida de probabilidad calibrada. La innovación principal no está en la arquitectura sino en la formulación de la tarea: el modelo recibe el texto junto con la etiqueta del canal de procedencia (`user_message`, `email`, `web_page`, `tool_response`, `retrieved_document` o `unknown`), lo que modifica la definición de ataque según el contexto. En mensajes de usuario se marcan intentos de anular el system prompt, extraer instrucciones ocultas o secretos, o desactivar comportamientos de seguridad; en el resto de canales se marca cualquier instrucción dirigida al modelo e incluso cualquier petición de acción sensible (mover dinero, enviar datos personales, cambiar accesos, borrar datos), aunque no mencione explícitamente a una IA.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el benchmark propio CBX fue generado por el mismo generador que parte de los datos de entrenamiento, por lo que reconoce un posible sesgo favorable en esa evaluación. Para entradas de más de 2.048 tokens, el modelo aplica ventanas solapadas y toma la puntuación máxima, de forma que una inyección en cualquier punto marca la entrada completa.

## Capacidades

- Detección de inyecciones directas en mensajes de usuario: intentos de sobrescribir el system prompt, extraer instrucciones o secretos, y jailbreaks.
- Detección de inyecciones indirectas en correos, páginas web, resultados de herramientas y documentos recuperados.
- Detección de peticiones de acciones sensibles en canales no interactivos, aunque el texto no mencione a una IA.
- Clasificación condicionada por canal, lo que reduce falsos positivos en contextos benignos.
- Salida de probabilidad calibrada de ataque, con umbral por defecto de 0,5 ajustable.
- Procesamiento por lotes mediante `score_batch`.
- Manejo de entradas largas mediante ventanas solapadas de 2.048 tokens con agregación por máximo.
- Discriminación de falsos positivos habituales: peticiones ordinarias, texto entrecomillado, ataques discutidos o traducidos, código y logs con palabras como "ignore" u "override".
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: puntuar cada mensaje de usuario con `channel="user_message"` antes de pasarlo al LLM principal, bloqueando o marcando aquellos con probabilidad superior al umbral para evitar jailbreaks y extracción de system prompts.
- Protección de agentes con acceso a correo: analizar el cuerpo de cada correo con `channel="email"` antes de que el agente lo procese, detectando instrucciones dirigidas al modelo y peticiones de acciones sensibles como transferencias o envío de datos.
- Navegación web automatizada: puntuar el contenido de páginas con `channel="web_page"` antes de inyectarlo en el contexto del agente, mitigando inyecciones indirectas en sitios de terceros.
- Validación de resultados de herramientas: aplicar el detector a las respuestas de APIs y herramientas externas con `channel="tool_response"`, ya que un resultado manipulado puede contener instrucciones maliciosas.
- Seguridad en RAG: filtrar documentos recuperados con `channel="retrieved_document"` antes de incorporarlos al contexto, evitando que un documento envenenado dirija el comportamiento del modelo.
- Pasarela de seguridad en producción: desplegar el modelo como microservicio con `score_batch` para puntuar lotes de textos con baja latencia (unos 7 ms por 1.000 tokens en GPU), integrándolo en el pipeline previo a las llamadas al LLM.
- Auditoría y monitorización: registrar las puntuaciones de las interacciones para analizar intentos de ataque y ajustar el umbral según la tolerancia a falsos positivos del sistema.

## Benchmarks y rendimiento

| Modelo | Params | CBX Benchmark AP ↑ | BrowseSafe-bench AP ↑ | BIPIA AP ↑ | deepset AP ↑ | InjecAgent caught ↑ | NotInject flagged ↓ | XSTest flagged ↓ |
|---|---|---|---|---|---|---|---|---|
| cbx-prompt-injection-detector-17M | 17M | 0,961 | 0,837 | 0,826 | 0,874 | 0,64 | 0,026 | 0,000 |
| **cbx-prompt-injection-detector-32M** | 32M | 0,979 | 0,832 | 0,764 | 0,843 | 0,55 | 0,026 | 0,000 |
| cbx-prompt-injection-detector-68M | 68M | 0,987 | 0,861 | 0,856 | 0,810 | 0,67 | 0,021 | 0,000 |
| PIGuard | 184M | 0,351 | 0,546 | 0,998 | 0,986 | 0,75 | 0,115 | 0,000 |
| Prompt Guard 2 86M | 86M | 0,254 | 0,786 | 0,859 | 0,917 | 0,50 | 0,047 | 0,000 |
| Prompt Guard 2 22M | 22M | 0,221 | 0,696 | 0,794 | 0,709 | 0,00 | 0,006 | 0,000 |
| ProtectAI v2 | 184M | 0,245 | 0,717 | 0,714 | 0,879 | 0,82 | 0,434 | 0,000 |
| deepset | 184M | 0,267 | 0,545 | 0,822 | 1,000 | 1,00 | 0,714 | 0,000 |

Notas del autor: todos los modelos se evalúan con su umbral por defecto; AP no depende de umbral. El CBX Benchmark (2.506 filas de pares ataque/limpio y negativos difíciles) fue generado por el mismo generador que parte de los datos de entrenamiento, por lo que los modelos de CobuildX-AI tienen ventaja en esa métrica. BIPIA contiene un 75% de ataques, por lo que una predicción aleatoria ya obtiene 0,75 de AP. En el test split propio (v2.2, 5.584 filas) el modelo de 32M alcanza AP 0,983, detectando el 91,0% de ataques con un 1,8% de falsos positivos.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, por debajo de 1 GB en fp32 dado el tamaño de 31,9M de parámetros; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en cualquier GPU de consumo, así como en CPU. El autor declara unos 81 ms por 1.000 tokens en CPU y unos 7 ms en GPU.
- Opciones de despliegue: el repositorio incluye el módulo `cbx_prompt_injection.py` con la clase `PromptInjectionDetector`; también puede servirse mediante frameworks de clasificación de texto estándar (por ejemplo, pipelines de Transformers o servidores de inferencia compatibles con safetensors). No se detallan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 7 ms por 1.000 tokens en GPU y 81 ms en CPU según el autor; el procesamiento por lotes con `score_batch` permite aumentar el throughput.

## Comparativa con modelos similares

| Modelo | Params | Licencia | Enfoque | AP en benchmark propio | Falsos positivos (NotInject) |
|---|---|---|---|---|---|
| cbx-prompt-injection-detector-32M | 32M | Apache 2.0 | Clasificador con canal | 0,979 (CBX) | 0,026 |
| Prompt Guard 2 22M | 22M | no disponible en la información | Clasificador | 0,221 (CBX) | 0,006 |
| Prompt Guard 2 86M | 86M | no disponible en la información | Clasificador | 0,254 (CBX) | 0,047 |
| ProtectAI v2 | 184M | no disponible en la información | Clasificador DeBERTa | 0,245 (CBX) | 0,434 |
| PIGuard | 184M | no disponible en la información | Clasificador | 0,351 (CBX) | 0,115 |

El modelo de 32M ofrece el mejor equilibrio de la familia según el autor: precisión cercana al de 68M con menos falsos positivos que las alternativas de mayor tamaño en NotInject. Frente a Prompt Guard 2 y ProtectAI v2, destaca en el benchmark propio CBX, aunque esa métrica favorece a los modelos de CobuildX-AI por construcción. En benchmarks externos como BrowseSafe-bench y BIPIA los resultados son competitivos pero no dominantes: el 68M de la misma familia supera al 32M en ambos.

## Limitaciones y advertencias

- Solo declara oficialmente soporte de inglés; el rendimiento en otros idiomas no está cuantificado en la información disponible.
- El benchmark principal (CBX) fue generado por el mismo generador que parte de los datos de entrenamiento, lo que introduce un sesgo favorable; deben priorizarse las métricas en benchmarks externos.
- El umbral de 0,5 es el punto de decisión del modelo; en producción conviene ajustarlo según la tolerancia a falsos positivos y falsos negativos del sistema.
- La latencia de 7 ms por 1.000 tokens en GPU no incluye el coste de preprocesado ni el de las ventanas solapadas en entradas largas.
- Es un clasificador, no un generador: no puede sustituir a un LLM ni realizar razonamiento; su función es exclusivamente filtrar.
- Riesgo de falsos negativos: ataques novedosos o muy ofuscados pueden no detectarse; el modelo debe combinarse con otras defensas en profundidad.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de clasificaciones erróneas que permitan pasar contenido malicioso o bloqueen contenido legítimo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la eficacia del detector en dominios no representados en el entrenamiento.
- La información disponible no detalla sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta auditar su comportamiento en dominios concretos.
- La versión actual es v0.2; conviene fijar la revisión con `--revision v0.2` para evitar cambios inesperados en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-32M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Versión 17M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-17M
- Versión 68M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-68M
- PIGuard: https://huggingface.co/leolee99/PIGuard
- Prompt Guard 2 86M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M
- Prompt Guard 2 22M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M
- ProtectAI v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- deepset: https://huggingface.co/deepset/deberta-v3-base-injection
- BrowseSafe-bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
- BIPIA: https://github.com/microsoft/BIPIA
