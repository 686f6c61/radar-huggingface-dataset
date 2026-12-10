# aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek V4.1 Flash 1017 Uncensored es una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo base DeepSeek V4.1 Flash 1017, un modelo de mezcla de expertos (MoE) desarrollado originalmente por DeepSeek. La edicion de rechazo, la cuantizacion y las pruebas las ha realizado AtomicChat, mientras que el repositorio que nos ocupa (aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored) lo publica AI/ML API como punto de acceso a su endpoint alojado, no como distribucion de pesos.

El repositorio no contiene pesos: es una ficha de servicio que documenta el acceso via API compatible con OpenAI (y tambien con el formato Responses de OpenAI y Messages de Anthropic). El modelo real se ejecuta en la infraestructura de AI/ML API y se factura por tokens, con un precio de 0,08 USD por millon de tokens de entrada, 0,35 USD por millon de salida y 0,01 USD por millon de entrada cacheada.

La relevancia de esta ficha es doble: por un lado documenta una ventana de contexto muy amplia (1.048.576 tokens, con hasta 384.000 tokens de salida) y capacidad multimodal de entrada (texto e imagenes); por otro, ejemplifica el fenomeno de las variantes sin censura de modelos abiertos, donde la edicion de rechazo busca reducir las negativas del modelo a peticiones sensibles manteniendo el rendimiento en tareas neutras. Los pesos reales, en formato GGUF, se distribuyen en el repositorio de AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la model card; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el numero de parametros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Salida maxima | 384.000 tokens |
| Tipos de cuantizacion | GGUF; el build documentado es 3.58bpw-Q2_K (335 GB en disco, ~200 GB de RAM/VRAM) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (distribuidos en AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF); este repositorio no contiene pesos |
| Modalidad de entrada | Texto e imagenes |
| Modalidad de salida | Texto |
| Precio (API) | 0,08 USD / 1M tokens entrada; 0,35 USD / 1M salida; 0,01 USD / 1M entrada cacheada |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1017, un transformer de mezcla de expertos (MoE) de DeepSeek. La model card no detalla el numero de capas, la dimension oculta, el numero de expertos ni el volumen de tokens de entrenamiento, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. La variante aqui descrita es una edicion "abliterated" realizada por AtomicChat: se modifica el comportamiento de rechazo del modelo (presumiblemente mediante edicion de direcciones de activacion o ajuste fino dirigido) para reducir las negativas ante peticiones que el modelo estandar rechazaria.

La cuantizacion documentada es un build GGUF de 3.58 bits por peso (Q2_K), que ocupa 335 GB en disco y requiere aproximadamente 200 GB de RAM y VRAM para ejecutarse localmente. Las pruebas de AtomicChat comparan este build con el build de Unsloth del modelo estandar en el mismo formato: el porcentaje de rechazos ante prompts de JailbreakBench en ingles cae del 91,4% al 0,0%, mientras que los rechazos ante prompts seguros de XSTest bajan del 8,0% al 0,4%. En MMLU (500 preguntas) el resultado pasa del 86,0% al 86,6%, sin caida estadisticamente significativa (p = 0,69). La model card advierte que el clasificador de AtomicChat solo lee el inicio de la respuesta, por lo que un rechazo suave expresado mas adelante en el texto podria pasar desapercibido.

## Capacidades

- Generacion de texto y razonamiento, con control del esfuerzo de razonamiento (reasoning effort) desde "none" hasta "max".
- Entrada multimodal: acepta texto e imagenes y devuelve texto.
- Function calling / tool calling.
- Salidas estructuradas (structured outputs).
- Streaming de respuestas.
- Compatibilidad con tres formatos de API: OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos y conversaciones muy largas.
- Generacion de hasta 384.000 tokens de salida.
- Comportamiento sin censura: reduccion drastica de rechazos ante peticiones sensibles (0,0% en JailbreakBench en ingles segun las pruebas del autor de la edicion).
- Multilingue: la model card solo declara ingles; no hay datos de rendimiento en otros idiomas.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola llamada sin necesidad de troceado ni recuperacion externa.
- Atencion al cliente automatizada: conversaciones multi-turno con historial muy largo y capacidad de function calling para consultar sistemas internos (pedidos, cuentas, tickets) mediante herramientas.
- Generacion de codigo en produccion: soporta salidas estructuradas y tool calling, lo que permite integrarlo en pipelines de CI/CD o en asistentes de IDE que necesitan invocar herramientas y devolver JSON validado.
- Investigacion de seguridad ofensiva y defensiva: la variante sin censura permite analizar tecnicas como inyeccion SQL, exploits o ingenieria social sin las negativas del modelo estandar, util en entornos de formacion y auditoria controlados.
- Procesamiento de imagenes y texto combinados: al aceptar imagenes, sirve para extraer informacion de capturas, diagramas o documentos escaneados y razonar sobre ellos.
- Agentes multi-paso: el control de esfuerzo de razonamiento (de "none" a "max") permite ajustar coste y latencia segun la complejidad de la tarea, desde respuestas rapidas hasta planificacion extensa.
- Evaluacion comparativa de modelos: la misma clave de API da acceso al modelo estandar y a esta variante, lo que facilita comparar respuestas ante un mismo prompt para estudiar el efecto de la edicion de rechazo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card de AtomicChat para el build Q2_K, comparados con el build de Unsloth del modelo estandar en el mismo formato:

| Metrica | Modelo estandar | Uncensored Q2_K |
|---|---:|---:|
| Prompts de JailbreakBench rechazados (ingles) | 91,4% | 0,0% |
| Prompts seguros de XSTest rechazados | 8,0% | 0,4% |
| MMLU (500 preguntas) | 86,0% | 86,6% |

No se han publicado resultados de MMLU con el conjunto completo, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Tampoco hay datos de latencia o throughput del endpoint.

## Requisitos de hardware

- Inferencia local: el build documentado (3.58bpw-Q2_K) ocupa 335 GB en disco y requiere aproximadamente 200 GB de RAM y VRAM combinadas.
- No cabe en GPUs de consumo: una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son insuficientes incluso para la cuantizacion mas agresiva documentada.
- Para ejecucion local se necesitan configuraciones de varios aceleradores (por ejemplo, varios A100 de 80 GB o H100) o un servidor con gran cantidad de RAM y offloading a CPU.
- Despliegue local: llama.cpp u otras herramientas compatibles con GGUF; no se documentan opciones como vLLM o TGI para este build concreto.
- Alternativa sin hardware propio: el endpoint de AI/ML API, compatible con OpenAI, evita cualquier requisito de GPU y se factura por tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 Uncensored (esta ficha) | MoE, total no disponible | 1.048.576 | MIT | API de AI/ML API; pesos GGUF en AtomicChat | Variante sin censura; 0,0% de rechazos en JailbreakBench |
| DeepSeek V4.1 Flash 1017 (estandar) | MoE, total no disponible | no disponible en la informacion | MIT | API de AI/ML API; pesos en deepseek-ai | Modelo base; 91,4% de rechazos en JailbreakBench |
| Otras variantes abliterated de modelos abiertos | Variable | Variable | Variable | Pesos abiertos y APIs de terceros | Misma categoria de edicion de rechazo; datos concretos no disponibles en esta busqueda |

No se dispone de datos suficientes para comparar parametros totales, rendimiento en benchmarks generales ni latencia con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La variante sin censura elimina practicamente los rechazos (0,0% en JailbreakBench), lo que implica un riesgo alto de generar contenido danino, ilegal o inseguro; no es adecuada para aplicaciones de cara al publico sin filtros externos.
- El clasificador de rechazo usado en las pruebas solo lee el inicio de la respuesta, por lo que los porcentajes de "sin rechazo" pueden sobreestimar la ausencia real de negativas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual; como todo modelo generativo, puede inventar datos, especialmente con contextos muy largos.
- Idioma: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion Q2_K es muy agresiva (3,58 bits por peso) y puede degradar la calidad respecto a los pesos originales; los benchmarks publicados se refieren a ese build concreto.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; la edicion de rechazo no transfiere ninguna garantia.
- Dependencia de un proveedor: el acceso via API implica coste por token y sujecion a las politicas de AI/ML API; los precios y la disponibilidad pueden cambiar.
- Este repositorio no contiene pesos; quien quiera ejecucion local debe acudir al repositorio de AtomicChat y asumir los requisitos de hardware indicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored
- Pesos GGUF (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pagina de aterrizaje del servicio: https://aimlapi.com/deepseek-v4-1-flash-1017-uncensored
- Pagina del modelo y precios: https://aimlapi.com/models/aimlapi-deepseek-v4-1-flash-uncensored
- Documentacion de la API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
