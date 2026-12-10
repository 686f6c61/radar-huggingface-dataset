# DanyaVoredom/DanyLLM-0.8B-GGUF

## Resumen

DanyLLM-0.8B es un ajuste fino experimental del modelo Qwen3.5-0.8B desarrollado por DanyaVoredom, orientado a respuestas en ruso, llamadas a herramientas estructuradas y preguntas sobre Linux y Android. El modelo parte de los pesos del Qwen3.5-0.8B original (772.845.888 par\u00e1metros) y se ha afinado mediante QLoRA sobre el decodificador de lenguaje durante una \u00e9poca, fusionando despu\u00e9s el adaptador en los pesos base y convirtiendo el resultado a GGUF solo texto. Se distribuye bajo licencia Apache 2.0, conserva el chat template y el tokenizer originales y est\u00e1 pensado para ejecuci\u00f3n local en hardware modesto.

Su inter\u00e9s radica en que demuestra un flujo de trabajo reproducible de ajuste fino ligero sobre un modelo peque\u00f1o de la familia Qwen3.5, con dos variantes GGUF (F16 de 1,56 GB y Q4_K_M de 547 MB) y una evaluaci\u00f3n interna de 22 tareas que documenta honestamente las mejoras y los fallos. Es relevante para quienes buscan un modelo conversacional biling\u00fce ruso-ingl\u00e9s con soporte de tool calling que quepa en CPU y en GPUs de consumo, aunque su naturaleza experimental y su escaso volumen de datos de entrenamiento limitan su uso en producci\u00f3n.

El contexto m\u00e1ximo, la composici\u00f3n exacta del dataset y los detalles de arquitectura interna no se detallan en la informaci\u00f3n disponible m\u00e1s all\u00e1 de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), ajuste QLoRA sobre el decodificador de lenguaje |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE seg\u00fan la informaci\u00f3n disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16 (1,56 GB) y Q4_K_M (547 MB); el adaptador se entren\u00f3 en NF4 |
| Idiomas soportados | ruso (ru), ingl\u00e9s (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto); pesos base en safetensors en el modelo original |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-0.8B, un transformer decoder-only de 772.845.888 par\u00e1metros. El entrenamiento se realiz\u00f3 con QLoRA sobre el decodificador de lenguaje durante una \u00fanica \u00e9poca. El split de origen conten\u00eda 4.510 ejemplos de entrenamiento y 237 de validaci\u00f3n antes del filtrado por longitud. Tras el ajuste, el adaptador se fusion\u00f3 en los pesos base originales y se convirti\u00f3 a GGUF solo texto, conservando el chat template y el tokenizer del modelo original, e incluyendo la licencia upstream en el fichero `LICENSE`.

La model card no detalla la composici\u00f3n del dataset m\u00e1s all\u00e1 de su orientaci\u00f3n a respuestas en ruso, tool calling estructurado y preguntas sobre Linux y Android, ni indica si hubo RLHF o DPO. Tampoco se especifican innovaciones t\u00e9cnicas adicionales como decodificaci\u00f3n especulativa o atenci\u00f3n lineal. El resultado se distribuye en dos variantes GGUF verificadas en llama.cpp b13104, con digests SHA256 registrados en `SHA256SUMS`.

## Capacidades

- Generaci\u00f3n de texto conversacional en ruso e ingl\u00e9s.
- Llamadas a herramientas estructuradas (tool calling), incluyendo llamadas autom\u00e1ticas y requeridas, y generaci\u00f3n de respuesta tras recibir el resultado de una herramienta.
- Respuestas a preguntas sobre Linux y Android, \u00e1mbito para el que fue espec\u00edficamente afinado.
- Conversaci\u00f3n multi-turno mediante el chat template embebido.
- Identidad de modelo personalizada: con el system prompt proporcionado se presenta como DanyLLM; sin \u00e9l responde como Qwen3.5.
- No se documentan capacidades de visi\u00f3n, audio, matem\u00e1ticas avanzadas ni modo de razonamiento expl\u00edcito (etiquetas think) en la informaci\u00f3n disponible.

## Casos de uso

- Asistente t\u00e9cnico de soporte Linux y Android: el modelo fue afinado espec\u00edficamente para preguntas de estos sistemas, por lo que puede resolver dudas de comandos, configuraci\u00f3n y diagn\u00f3stico en un chatbot local sin dependencia de la nube.
- Automatizaci\u00f3n de tool calling en agentes ligeros: al pasar y recibir resultados de herramientas de forma estructurada, encaja en pipelines donde el modelo decide qu\u00e9 funci\u00f3n invocar y redacta la respuesta final a partir del resultado.
- Atenci\u00f3n al cliente en ruso: su ajuste orientado al ruso lo hace adecuado para conversaciones multi-turno en ese idioma en entornos con recursos limitados, siempre que se validen las respuestas por su tendencia a la alucinaci\u00f3n.
- Despliegue en dispositivos de gama baja: la variante Q4_K_M de 547 MB funciona en CPU (probada en dos hilos de un SM-A175F a unos 5,4 tokens/s), lo que permite integrarlo en aplicaciones de escritorio o m\u00f3viles sin GPU.
- Prototipado r\u00e1pido de asistentes biling\u00fces ruso-ingl\u00e9s: sirve para validar flujos conversacionales y de herramientas antes de migrar a modelos mayores, gracias a su licencia Apache 2.0 y a su peque\u00f1o tama\u00f1o.
- Educaci\u00f3n e investigaci\u00f3n sobre ajuste fino: el proyecto documenta el proceso QLoRA, la fusi\u00f3n del adaptador y la evaluaci\u00f3n interna, por lo que es un caso de estudio \u00fatil para reproducir flujos de cuantizaci\u00f3n GGUF.
- Generaci\u00f3n de respuestas en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card no reporta benchmarks est\u00e1ndar (MMLU, HumanEval, GSM8K, etc.). S\u00ed incluye una evaluaci\u00f3n interna de 22 tareas deterministas:

| Pesos | Tamano | Comprobacion interna de 22 tareas |
|---|---:|---:|
| Base sin ajustar, NF4 Transformers | no disponible | 10/22 |
| Adaptador ajustado, NF4 Transformers | no disponible | 18/22 |
| DanyLLM-F16.gguf | 1,56 GB | 17/22 |
| DanyLLM-Q4_K_M.gguf | 547 MB | 16/22 |

Adem\u00e1s, en dos hilos de CPU de un SM-A175F se midi\u00f3 una velocidad de generaci\u00f3n agregada de aproximadamente 3,2 tokens/s para F16 y 5,4 tokens/s para Q4_K_M, excluyendo el procesamiento del prompt. No se han publicado resultados de benchmarks est\u00e1ndar en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M (547 MB) requiere menos de 1 GB de VRAM o RAM; la F16 (1,56 GB) requiere alrededor de 2 GB. No se dispone de cifras oficiales m\u00e1s all\u00e1 de los tama\u00f1os de fichero.
- GPU recomendadas: cualquier GPU de consumo con 2 GB o m\u00e1s de VRAM puede alojar la variante F16; la Q4_K_M cabe en GPUs integradas y en memoria unificada. No se especifican modelos concretos como A100 o H100 porque el tama\u00f1o no los requiere.
- Cabe en GPU de consumo: s\u00ed, en pr\u00e1cticamente cualquier GPU moderna; tambi\u00e9n funciona en CPU, como demuestra la prueba en un SM-A175F.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con `--jinja`), y por extensi\u00f3n cualquier runtime compatible con GGUF. No se documenta soporte de vLLM, TGI u Ollama en la informaci\u00f3n disponible.
- Latencia y throughput: aproximadamente 3,2 tokens/s (F16) y 5,4 tokens/s (Q4_K_M) en dos hilos de CPU de un SM-A175F, excluyendo el procesamiento del prompt. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DanyLLM-0.8B | 772.845.888 | no disponible | 17/22 (F16) y 16/22 (Q4_K_M) en prueba interna propia | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B (base) | 772.845.888 | no disponible | 10/22 en la misma prueba interna | Apache 2.0 (seg\u00fan el modelo base) | Pesos en Hugging Face |
| Otros modelos de ~0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparaci\u00f3n directa con el modelo base muestra una mejora de 10/22 a 18/22 en la comprobaci\u00f3n interna tras el ajuste. No se dispone de datos de benchmarks est\u00e1ndar ni de comparaciones con otros modelos de la misma categor\u00eda en la informaci\u00f3n proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como experimental, con solo 4.510 ejemplos de entrenamiento y una \u00e9poca de ajuste.
- Puede fallar en peticiones de aclaraci\u00f3n, en tool calling de varios pasos y en instrucciones de redacci\u00f3n literal, seg\u00fan las comprobaciones internas del autor.
- La variante Q4_K_M dio una respuesta incorrecta en una prueba factual sencilla en ruso que la F16 acert\u00f3, lo que sugiere p\u00e9rdida de precisi\u00f3n con la cuantizaci\u00f3n agresiva.
- Riesgo de alucinaci\u00f3n inherente a un modelo de menos de mil millones de par\u00e1metros; no se documentan sesgos concretos.
- Identidad inconsistente: sin el system prompt proporcionado, el modelo se identifica como Qwen3.5 en lugar de DanyLLM.
- Idiomas limitados a ruso e ingl\u00e9s; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La longitud de contexto no est\u00e1 documentada, por lo que no debe asumirse una ventana amplia en producci\u00f3n.
- Licencia Apache 2.0 permite uso comercial, pero el car\u00e1cter experimental y la falta de benchmarks est\u00e1ndar desaconsejan su uso en producci\u00f3n sin evaluaci\u00f3n propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanyaVoredom/DanyLLM-0.8B-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Repositorio llama.cpp (runtime de referencia, build b13104): no disponible en la informaci\u00f3n proporcionada
