# LGTEAMai/Nano-1.4-Fast-GGUF

## Resumen

Nano 1.4-Fast es un modelo de lenguaje compacto de 594,3 millones de parámetros desarrollado desde cero por LGTEAMai. Se trata de un modelo de chat bilingüe (inglés y ruso) entrenado con 18.490 millones de tokens de preentrenamiento y una ventana de contexto de 8.192 tokens. Incorpora un modo de razonamiento compacto mediante etiquetas think, lo que permite separar el proceso de pensamiento de la respuesta final en tareas que lo requieran.

El repositorio que nos ocupa, `Nano-1.4-Fast-GGUF`, contiene las cuantizaciones en formato GGUF del modelo base `LGTEAMai/Nano-1.4-Fast`, pensadas para su ejecución con llama.cpp, LM Studio y llama-cpp-python. Se ofrecen dos variantes: F16 (referencia sin pérdida de cuantización) y Q8_0 (prácticamente sin pérdida), ambas con el tokenizador y la plantilla de chat embebidos en el propio fichero.

La relevancia de este modelo radica en su tamaño reducido (menos de 600 millones de parámetros) combinado con licencia Apache 2.0 y un peso de fichero que ronda los 600 MiB en Q8_0, lo que permite desplegarlo en CPU o en GPUs de consumo con 2 GB o más de VRAM. No obstante, es un modelo puramente conversacional, sin soporte de tool calling ni capacidades agénticas, lo que acota su ámbito de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según model card del modelo base; detalles no disponibles) |
| Parametros totales | 594.334.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F16 (16-bit float), Q8_0 (8-bit) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 y Q8_0); el modelo base se distribuye presumiblemente en safetensors, no confirmado |
| Tokenizador | Nano LM-2.1, BPE a nivel de byte, 64.007 tokens, pre-tokenizador gpt-2, eos_token_id = 4, padding_token_id = 64004 |
| Base RoPE | 100.000 |
| Tokens de razonamiento | think (id 64000) y cierre de think (id 64001) |
| Plantilla de chat | Jinja nativa con `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>` |
| Muestreo recomendado | temp = 0.6, top_p = 0.9, top_k = 40, repeat_penalty = 1.1 |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base más allá de identificarlo como un transformer decoder-only. Se sabe que fue entrenado desde cero por LGTEAMai con 18.490 millones de tokens de preentrenamiento, una cifra aproximadamente 31 veces superior al número de parámetros, lo que se sitúa en un rango razonable para modelos de este tamaño. No se especifica la composición del dataset ni si se aplicaron fases de RLHF, DPO u otro tipo de ajuste por preferencias.

La innovación técnica destacable es el modo de razonamiento compacto mediante etiquetas think, con tokens dedicados en el vocabulario (64000 y 64001). Esto permite al modelo emitir un bloque de pensamiento antes de la respuesta final, activable o no según la tarea. El tokenizador propio (Nano LM-2.1) y la plantilla Jinja embebida en los ficheros GGUF facilitan el despliegue sin configuración adicional. No se dispone de información sobre técnicas de atención lineal, decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y ruso.
- Razonamiento compacto mediante etiquetas think, con bloque de pensamiento separado de la respuesta.
- Aritmética y operaciones matemáticas básicas (la model card incluye un ejemplo con una multiplicación).
- Respuesta concisa y directa, orientada a asistencia conversacional.
- Soporte de plantilla de chat nativa con roles system, user y assistant.
- No dispone de tool calling ni function calling (la model card indica explícitamente que es un modelo puramente de chat y desaconseja su uso con herramientas agénticas de LM Studio).
- No dispone de capacidades de visión, audio ni multimodalidad.
- No se documentan capacidades de generación de código más allá de la generación de texto general.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos multi-turno con hasta 8.192 tokens de contexto en CPU o en GPUs con 2 GB de VRAM, lo que lo hace adecuado para prototipos y aplicaciones de escritorio sin conexión.
- Chat bilingüe inglés-ruso: útil para aplicaciones de atención al usuario en ruso o para entornos bilingües donde no se requiere un modelo grande, gracias a su entrenamiento específico en ambos idiomas.
- Razonamiento paso a paso en tareas acotadas: el modo think permite obtener cadenas de razonamiento cortas antes de la respuesta, útil en problemas aritméticos o de lógica simple.
- Despliegue embebido o en dispositivos de bajos recursos: con el fichero Q8_0 de 606 MiB, puede integrarse en aplicaciones de escritorio, Raspberry Pi o contenedores con recursos limitados mediante llama.cpp.
- Filtrado y reformulación de texto: generación de resúmenes breves, reescritura de mensajes o respuestas plantilla en pipelines ligeros.
- Base para fine-tuning o experimentación: al ser Apache 2.0 y tener un tamaño reducido, sirve como punto de partida para ajustes específicos de dominio o para investigación en modelos pequeños.
- Servidor local compatible con la API de OpenAI: la model card menciona endpoints compatibles, lo que permite exponerlo vía LM Studio Local Server en `/v1/chat/completions` para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite a la model card del modelo base para consultar benchmarks, pero dichos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para Q8_0 y 1,1 GB para F16, según los tamaños de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; la model card indica que Q8_0 funciona con fluidez en CPU o en cualquier GPU de 2 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), LM Studio, llama-cpp-python; la model card menciona compatibilidad con endpoints, lo que sugiere uso vía servidor local compatible con la API de OpenAI. No se menciona soporte explícito de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de offload: LM Studio recomienda GPU Offload máximo (30 capas).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia cualitativa, se puede comparar con otros modelos pequeños de la misma categoría, aunque sin cifras de rendimiento verificadas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nano 1.4-Fast | 594,3 M | 8.192 | en, ru | Apache 2.0 | GGUF, safetensors (base) |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 362 M | 8.192 | inglés (principal) | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B | 2,6 B | 8.192 | multilingüe | Gemma license | safetensors, GGUF |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de parámetros y contexto de los modelos alternativos son de conocimiento público general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo puramente conversacional: no soporta tool calling ni function calling, y la model card advierte explícitamente de que no debe usarse con herramientas agénticas de LM Studio (modo Bionic).
- Cobertura lingüística limitada a inglés y ruso; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Ventana de contexto de 8.192 tokens, inferior a la de muchos modelos contemporáneos, lo que limita el procesamiento de documentos largos.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real no puede validarse de forma objetiva.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo entrenado desde cero por un autor poco conocido (LGTEAMai), conviene auditar su comportamiento antes de usarlo en producción.
- El repositorio tiene 0 likes y 968 descargas en el momento de la consulta, lo que indica una adopción limitada y escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-GGUF
- Modelo base: https://huggingface.co/LGTEAMai/Nano-1.4-Fast
- Sitio web del autor: https://lgteamai.xyz
