# alvarohdez27/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una republicación cuantizada del modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario alvarohdez27 como parte de una práctica académica (RA3 de Fundamentos de la Inteligencia Artificial Generativa, 2.º DAM). El repositorio ofrece dos ficheros GGUF listos para ejecutar en local con llama.cpp y LM Studio: una versión Q8_0 de 531,07 MB y otra Q4_K_M de 397,81 MB, generadas a partir de los pesos originales en Safetensors sin reentrenamiento.

El modelo base es un transformer decoder-only de 494.032.768 parámetros (pesos completos según los metadatos del Hub) con una ventana de contexto declarada de 32.768 tokens y soporte declarado para español e inglés. Su interés práctico radica en que permite desplegar un asistente conversacional en equipos muy modestos, incluidos portátiles sin GPU dedicada, con un consumo de memoria observado de entre 651,9 MB y 735,1 MB en LM Studio.

La licencia Apache 2.0 del modelo original se mantiene, lo que facilita el uso comercial y la redistribución de las cuantizaciones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su validación se limita a una batería artesanal de ocho preguntas ejecutada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), según el modelo base Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (declarada en la plantilla de chat de los GGUF) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (F16 generado como paso intermedio, no publicado) |
| Idiomas soportados | Español e inglés (según los metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; pesos originales en Safetensors en el modelo base |

Ficheros incluidos en el repositorio:

| Archivo | Cuantizacion | Tamano en disco |
|---|---|---:|
| `qwen05-Q8_0.gguf` | Q8_0 | 531,07 MB |
| `qwen05-Q4_K_M.gguf` | Q4_K_M | 397,81 MB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2 con 494 millones de parámetros y contexto de 32.768 tokens. No se ha publicado en este repositorio información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esos datos pertenecen al modelo base y no se reproducen en la model card de esta cuantización.

El trabajo realizado sobre el modelo base es exclusivamente de conversión y cuantización. Los pesos Safetensors se convirtieron a GGUF F16 con `convert_hf_to_gguf.py` de llama.cpp (commit 24cb049) y, a partir de ese F16, cada variante se generó por separado con `llama-quantize` de llama.cpp b13642. Durante la cuantización Q4_K_M, 144 de los 290 tensores requirieron un formato alternativo porque sus 896 columnas no eran divisibles entre 256; la herramienta cambió 132 tensores de Q4_K a Q5_0 y 12 de Q6_K a Q8_0. Ninguna cuantización implica reentrenamiento ni ajuste fino: solo se modifica la representación numérica de los pesos.

## Capacidades

- Generación de texto conversacional multi-turno en formato instruct, con plantilla de chat incluida en los ficheros GGUF.
- Razonamiento básico y respuesta a preguntas de cultura general, aritmética, traducción y programación (validado en una batería artesanal de ocho preguntas).
- Generación de código en Python, Java y SQL, y consultas de Git, según las pruebas del autor; los ejemplos generados no se compilaron.en
- Producción de salidas estructuradas básicas tipo JSON.
- Traducción entre español e inglés.
- Capacidad multilingüe limitada a español e inglés según los metadatos declarados.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento extendido, visión ni audio en la información disponible.

## Casos de uso

- Asistente de escritorio en local sin GPU: el GGUF Q4_K_M ocupa 397,81 MB y se cargó con 735,1 MB de RAM en LM Studio sobre un equipo con i7-7700 y RTX 3060; es viable en portátiles modestos para consultas cortas y ayuda de programación fuera de línea.
- Prototipado rápido de interfaces conversacionales: la conversión a GGUF con plantilla de chat embebida permite integrar el modelo en LM Studio u Ollama sin escribir código de tokenización ni definir el formato de prompt manualmente.
- Generación de snippets educativos de Python, Java y SQL: las pruebas del autor cubren esas materias y el modelo responde en español, lo que lo hace adecuado para entornos de formación técnica donde no hay conectividad externa.
- Traducción puntual español-inglés dentro de aplicaciones locales: el modelo produce traducciones directas (el ejemplo reportado devuelve `cat` para una traducción simple), suficiente para tareas de baja exigencia y sin dependencia de APIs de pago.
- Edición y reescritura de textos en español en aplicaciones de notas: al caber en 1 GB de RAM, puede mantenerse cargado en segundo plano para resumen, reformulación o corrección de frases cortas.
- Evaluación comparativa de cuantizaciones: el repositorio publica Q8_0 y Q4_K_M junto a métricas de RAM y tokens/s, lo que sirve como material de referencia en asignaturas de IA generativa para medir el efecto de la cuantización sobre velocidad y consumo.
- Asistente de documentación técnica offline: el contexto de 32.768 tokens permite pasar fragmentos largos de ficheros o manuales, aunque la calidad de razonamiento de un modelo de 0,5B limita la profundidad del análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor publica una comparativa interna sobre ocho preguntas propias (cálculo, cultura general, traducción, Python, JSON, Java, SQL y Git), con temperatura 0, contexto de 8.192 tokens y máximo de 200 tokens por respuesta, una ejecución por versión:

| Version | Tamano en disco | RAM de LM Studio | Tokens/s medios | Aciertos |
|---|---:|---:|---:|---:|
| F16 (referencia local) | 994,16 MB | 1.095,4 MB | 43,9 | 7/8 (87,5 %) |
| Q8_0 | 531,07 MB | 651,9 MB | 72,8 | 7/8 (87,5 %) |
| Q4_K_M | 397,81 MB | 735,1 MB | 65,8 | 7/8 (87,5 %) |

Equipo de pruebas: Intel Core i7-7700 a 3,60 GHz, NVIDIA GeForce RTX 3060, 32 GB de RAM, Windows 11 Pro (10.0.22631), LM Studio 0.4.28 y Python 3.14.10. En la pregunta marcada como incorrecta, las tres versiones respondieron `32` a la suma `17 + 25`. La medición de RAM corresponde al conjunto de procesos de LM Studio sin desglose de memoria de GPU. El autor advierte que la puntuación idéntica no demuestra la misma calidad general y que el corrector basado en subcadenas puede dar por válidas soluciones incompletas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 397,81 MB en disco para Q4_K_M y 531,07 MB para Q8_0; en LM Studio se observaron 735,1 MB y 651,9 MB de RAM respectivamente con contexto de 8.192 tokens.
- GPU recomendadas: el autor validó en una NVIDIA GeForce RTX 3060; el tamaño permite ejecución en cualquier GPU consumer con 2 GB o más de VRAM. No se han publicado pruebas en A100, H100 ni en GPUs de gama entrada tipo GTX 1650.
- Cabida en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o equivalentes; también es viable en CPU pura con i7-7700.
- Opciones de despliegue: llama.cpp (herramienta con la que se generaron los ficheros), LM Studio 0.4.28 (validado por el autor) y cualquier runtime compatible con GGUF citado en los tags, como Ollama; no se ha validado vLLM ni TGI para esta variante.
- Latencia y throughput: 72,8 tokens/s de media con Q8_0 y 65,8 tokens/s con Q4_K_M en el equipo de pruebas; la referencia F16 obtuvo 43,9 tokens/s. Los tiempos pueden variar según el hardware y la carga del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (esta ficha) | 494 M | 32.768 | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | 7/8 en batería propia; 65,8-72,8 tok/s |
| Qwen/Qwen2.5-0.5B-Instruct (base original) | 494 M | 32.768 | Apache 2.0 | Safetensors | No disponible en la información proporcionada |
| Otras cuantizaciones GGUF de Qwen2.5-0.5B-Instruct en la comunidad | 494 M | 32.768 | Apache 2.0 | GGUF | No disponible en la información proporcionada |
| Modelos de ~0,5B alternativos (p. ej. familias TinyLlama o SmolLM) | ~0,5 B | No disponible | No disponible | GGUF disponible en la comunidad | No disponible en la información proporcionada |

La comparativa con modelos de otros fabricantes no puede completarse con datos verificados dentro de la información disponible; los únicos valores numéricos fiables son los del modelo base y las mediciones del autor sobre esta cuantización.

## Limitaciones y advertencias

- Riesgo de alucinación y errores aritméticos: las tres versiones respondieron `32` a `17 + 25`, y el propio autor señala que la prueba de validación se basa en subcadenas y puede aprobar respuestas incompletas.
- Capacidad lingüística acotada: los metadatos declaran solo español e inglés; no hay datos de otros idiomas ni evaluación multilingüe.
- Contexto nominal de 32.768 tokens: aunque la plantilla lo declara, no se han publicado pruebas de calidad con ventanas largas; un modelo de 0,5B degrada su seguimiento de instrucciones y su coherencia con contextos extensos.
- Cuantización Q4_K_M con formato mixto: 144 de los 290 tensores usan tipos alternativos (132 Q5_0 y 12 Q8_0), lo que introduce pequeñas diferencias de precisión frente al F16 sin cuantizar.
- Ejemplos de código no compilados: la validación del autor solo confirmó la generación de texto; el código producido debe revisarse y probarse antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y aviso de licencia; no impone restricciones de uso indebido, por lo que el filtrado de contenido debe implementarse en la aplicación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, validación realizada en una única configuración de hardware y con una sola ejecución por versión; no hay garantía de mantenimiento ni de actualizaciones.
- Plantilla de chat y parámetros de muestreo: no se documentan en la model card recomendaciones de temperatura o top-p más allá del valor 0 usado en las pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/alvarohdez27/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado para la conversión: https://github.com/ggml-org/llama.cpp/commit/24cb049
