# Lunarster/Pixel-Hydrogen-1

## Resumen

Pixel Hydrogen 1 es un modelo de lenguaje de 12B parámetros publicado por Lunarster, distribuido en formato GGUF para inferencia local con llama.cpp. Se trata de una derivación de google/gemma-4-12B-it: los pesos son idénticos al modelo base y los cambios introducidos por Lunarster se limitan al renombrado del paquete (metadatos GGUF) y a una plantilla de chat personalizada que otorga al modelo la identidad "Pixel Hydrogen 1" en cada conversación.

El modelo está pensado para ejecución local en equipos de consumo, con una ventana de contexto de 131.072 tokens y una cuantización Q4_K_M de aproximadamente 7,4 GB. Es relevante ahora porque permite desplegar un modelo instructivo de 12B con contexto largo en hardware modesto (8-10 GB de RAM o VRAM) usando herramientas estándar del ecosistema llama.cpp como LM Studio, Jan o llama-server.

Al ser una cuantización con identidad modificada de Gemma 4 12B, sus capacidades efectivas son las del modelo base; no se han publicado datos adicionales de entrenamiento, benchmarks ni evaluación específica de esta variante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de google/gemma-4-12B-it) |
| Parámetros totales | 11.907.350.576 (aproximadamente 12B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | GGUF Q4_K_M (aproximadamente 7,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna en la model card de esta variante. El modelo es una cuantización de google/gemma-4-12B-it, por lo que hereda la arquitectura y el entrenamiento del modelo base de Google, que no se detallan en la documentación proporcionada.

Los únicos cambios documentados respecto al modelo base son el renombrado del paquete en los metadatos GGUF (nombre y descripción) y una plantilla de chat personalizada que introduce la identidad "Pixel Hydrogen 1" en cada conversación, combinada con el system prompt que proporcione el usuario. Los pesos no han sido modificados. No se indica si hubo ajuste fino, RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas de Gemma 4 12B instruction-tuned.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Compatibilidad con llama.cpp y aplicaciones que leen la plantilla de chat almacenada en el GGUF (Jan, LM Studio, llama-server con `--jinja`).
- Identidad personalizada "Pixel Hydrogen 1" aplicada mediante plantilla de chat, siempre que la aplicación no la sustituya por la suya propia.
- Ajustes de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64.
- Capacidades específicas de razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada (dependen del modelo base, no documentadas aquí).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con contexto de hasta 131.072 tokens, ejecutándose en un equipo con 8-10 GB de RAM o VRAM mediante LM Studio o Jan, sin depender de servicios en la nube.
- Procesamiento de documentos largos: gracias a la ventana de contexto de 131.072 tokens, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento extensas en local.
- Despliegue en servidor con llama.cpp: usando `llama-server -m Pixel-Hydrogen-1-Q4_K_M.gguf --jinja` se puede exponer una API compatible con endpoints para integrarla en aplicaciones internas.
- Prototipado de chatbots con identidad propia: la plantilla de chat personalizada permite arrancar un asistente con personalidad definida sin necesidad de reentrenar pesos, útil para demos y pruebas de concepto.
- Inferencia en entornos con privacidad estricta: al ejecutarse íntegramente en local en formato GGUF, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: sirve como caso práctico para medir el equilibrio calidad/tamaño de Q4_K_M en un modelo de 12B con contexto largo en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8-10 GB libres para el archivo Q4_K_M (aproximadamente 7,4 GB) con contexto corto; más memoria para contexto largo (hasta 131.072 tokens).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a ejecución local con llama.cpp y puede correr en CPU o GPU.
- Cabe en GPU de consumo: sí, con 8-10 GB de VRAM libres como mínimo para Q4_K_M en contexto corto.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), LM Studio, Jan y cualquier aplicación basada en llama.cpp que lea la plantilla de chat del GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pixel Hydrogen 1 | 12B | 131.072 tokens | GGUF (Q4_K_M) | Apache 2.0 | Cuantización de Gemma 4 12B con plantilla de chat personalizada |
| google/gemma-4-12B-it | 12B | no disponible | no disponible | Apache 2.0 | Modelo base original de Google; pesos idénticos a esta variante |
| Alternativas de 12B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Los pesos son idénticos a google/gemma-4-12B-it; cualquier limitación del modelo base se hereda sin cambios.
- Aplicaciones que sustituyen la plantilla de chat del GGUF por la suya propia (por ejemplo, algunas configuraciones de Ollama) no aplicarán la identidad "Pixel Hydrogen 1".
- No se han publicado datos de sesgos, alucinación ni evaluación de calidad específicos de esta variante.
- Idiomas soportados no documentados en la model card; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- El contexto largo (131.072 tokens) incrementa notablemente el consumo de memoria respecto a los 8-10 GB indicados para contexto corto.
- Aunque la licencia declarada es Apache 2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de uso comercial.
- Modelo con 468 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Lunarster/Pixel-Hydrogen-1
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
