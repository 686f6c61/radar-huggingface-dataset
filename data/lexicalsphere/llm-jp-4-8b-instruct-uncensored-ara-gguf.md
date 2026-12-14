# lexicalsphere/llm-jp-4-8b-instruct-uncensored-ara-GGUF

## Resumen

llm-jp-4-8b-instruct-uncensored-ara-GGUF es una cuantización en formato GGUF del modelo tokinasin/llm-jp-4-8b-instruct-uncensored-ara, que a su vez deriva de llm-jp/llm-jp-4-8b-instruct, el modelo instructivo de 8 000 millones de parámetros desarrollado por el consorcio japonés LLM-jp. La modificación principal del modelo intermedio consiste en una eliminación de censura mediante la técnica Arbitrary-Rank Ablation (ARA) de la herramienta Heretic, que sustrae direcciones de activación asociadas a comportamientos de rechazo. Esta versión GGUF la publica el usuario lexicalsphere con cuantización Q4_K_M calibrada por imatrix sobre aproximadamente 21 MB de texto en japonés.

El modelo resuelve el problema de desplegar un LLM instructivo japonés-inglés de 8B en hardware de consumo, manteniendo la ventana de contexto de 65 536 tokens del modelo original y un comportamiento conversacional sin las negativas típicas de los modelos alineados de forma conservadora. Es relevante para desarrolladores que necesitan inferencia local en llama.cpp con soporte de plantilla de chat Harmony compatible, y para investigadores que estudian los efectos de las técnicas de ablación sobre la alineación.

La arquitectura es LlamaForCausalLM con 32 capas, dimensión oculta de 4096 y un vocabulario de 196 608 tokens, lo que explica el tamaño relativamente grande del vocabulario para un modelo de 8B. El repositorio ocupa 10,6 GB y acumula 622 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 32 capas, hidden 4096) |
| Parametros totales | 8 590 200 832 (8,59B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 536 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, con calibracion imatrix) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 196 608 tokens |
| Plantilla de chat | Harmony compatible, marcador `chat_format=llm-jp-harmony-v1` |
| Tamano del archivo GGUF | 5 304 882 112 bytes (aprox. 4,94 GiB) |
| SHA256 | `c24f509b21b7b28bb1e09c65246cf608792f4cfffcd2626e9823759738f0d65a` |

## Arquitectura y entrenamiento

El modelo base llm-jp-4-8b-instruct es un transformer decoder-only de tipo Llama con 32 capas, dimensión oculta de 4096 y un vocabulario de 196 608 tokens, entrenado por el consorcio LLM-jp. La información disponible no detalla el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de RLHF o DPO en el modelo original; estos datos deben consultarse en la model card de llm-jp/llm-jp-4-8b-instruct.

La modificación intermedia aplica Heretic con Arbitrary-Rank Ablation (ARA), una técnica de edición de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a respuestas de rechazo. El autor del modelo intermedio declara una tasa de rechazo de 5 sobre 100 y una divergencia KL de 0,0781 respecto al modelo original, valores que el publicador de esta cuantización no ha vuelto a medir. La cuantización Q4_K_M emplea calibración imatrix con aproximadamente 21 MB de texto en japonés, lo que preserva mejor la distribución de activaciones en ese idioma que una cuantización sin calibración. La plantilla de chat es compatible con Harmony e incluye el marcador que activa el parser llm-jp Harmony de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Razonamiento y respuesta a instrucciones en el formato de chat Harmony.
- Generación de código y tareas de matemáticas básicas propias de un modelo instructivo de 8B (sin datos de benchmark publicados en esta ficha).
- Comportamiento sin censura: reducción declarada de negativas (5/100 en la evaluación del autor del modelo intermedio).
- Soporte de contexto largo de hasta 65 536 tokens, útil para documentos extensos o historiales de conversación prolongados.
- Compatibilidad con llama.cpp, llama-server y herramientas derivadas (Ollama, LM Studio) mediante el formato GGUF.
- Soporte de la plantilla Harmony para integración con endpoints compatibles con OpenAI.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en japonés: el modelo mantiene diálogos multi-turno con contexto de hasta 65 536 tokens, adecuado para atención al cliente o asistencia interna en entornos donde no se quiere enviar datos a la nube.
- Procesamiento de documentos largos en japonés: resumen, extracción de información y preguntas sobre contratos, informes o manuales que superan los 30 000 tokens, aprovechando la ventana extendida.
- Generación de código en entornos con recursos limitados: al caber en una GPU de consumo en Q4_K_M, se puede integrar en un flujo de autocompletado o revisión de código sin depender de APIs externas.
- Investigación sobre alineación y censura: permite comparar el comportamiento del modelo original frente a la versión con ablación ARA para estudiar cómo afecta la edición de pesos a las respuestas y a la coherencia.
- Prototipado rápido en llama.cpp: con un único archivo GGUF de 4,94 GiB, se puede desplegar en llama-server y exponer un endpoint compatible con OpenAI para pruebas de producto.
- Traducción japonés-inglés asistida: aunque no es un modelo de traducción especializado, su bilingüismo declarado permite tareas de traducción y reescritura en ambos idiomas en contextos de bajo volumen.
- Chatbot sin restricciones para entornos creativos o de rol: la reducción de rechazos permite generar narrativa o contenido que los modelos alineados de forma conservadora suelen declinar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las métricas declaradas por el autor del modelo intermedio para la ablación: tasa de rechazo de 5/100 y divergencia KL de 0,0781 frente a llm-jp/llm-jp-4-8b-instruct, sin que el publicador de esta cuantización las haya verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 a 6,5 GB con Q4_K_M y contexto moderado; el consumo crece con la longitud de contexto por la caché KV (32 capas, 4096 de dimensión oculta, vocabulario grande).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues con contexto largo o varias peticiones concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM en Q4_K_M y contexto corto; con 12 GB o más se puede usar contexto largo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier frontend que consuma GGUF; el marcador `chat_format=llm-jp-harmony-v1` requiere una versión de llama.cpp que incluya el parser llm-jp Harmony (verificado con b12977).
- Latencia y throughput: no disponible; no se han publicado medidas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lexicalsphere/llm-jp-4-8b-instruct-uncensored-ara-GGUF | 8,59B | 65 536 | ja, en | Apache 2.0 | GGUF Q4_K_M |
| llm-jp/llm-jp-4-8b-instruct | 8,59B | 65 536 | ja, en | Apache 2.0 | safetensors |
| tokinasin/llm-jp-4-8b-instruct-uncensored-ara | 8,59B | 65 536 | ja, en | Apache 2.0 | safetensors |
| Llama 3.1 8B Instruct | 8,03B | 131 072 | multilingue | Llama 3.1 Community | safetensors, GGUF |

La comparación con Llama 3.1 8B es orientativa por tamaño y categoría; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre ambos en esta ficha. La ventaja diferencial de este modelo frente a los dos primeros es el formato GGUF listo para llama.cpp y la eliminación de censura; frente a Llama 3.1 8B, su especialización en japonés y su licencia Apache 2.0 sin restricciones de uso comercial.

## Limitaciones y advertencias

- La eliminación de censura puede aumentar la probabilidad de generar contenido dañino, ofensivo o inexacto; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- La tasa de rechazo y la divergencia KL declaradas (5/100 y 0,0781) no han sido verificadas por el publicador de esta cuantización; deben tratarse como datos no reproducidos.
- Riesgo de alucinación inherente a un modelo de 8B; no hay benchmarks publicados que permitan acotar su fiabilidad en tareas factuales.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; tareas sensibles a matices pueden degradarse.
- El contexto de 65 536 tokens es el del modelo base, pero el consumo de memoria de la caché KV con ese contexto puede exceder la VRAM de GPU de consumo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo del contenido generado.
- La model card no documenta sesgos específicos ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lexicalsphere/llm-jp-4-8b-instruct-uncensored-ara-GGUF
- Modelo intermedio: https://huggingface.co/tokinasin/llm-jp-4-8b-instruct-uncensored-ara
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-instruct
- Heretic (herramienta de ablación): no disponible en la información proporcionada
- llama.cpp: no disponible en la información proporcionada
