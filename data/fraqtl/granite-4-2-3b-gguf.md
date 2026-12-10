# fraQtl/granite-4.2-3b-GGUF

## Resumen

Esta ficha describe la cuantización GGUF Q4_0 del modelo IBM Granite 4.2 3B, publicada por el usuario fraQtl en Hugging Face. No se trata de un modelo nuevo, sino de una compilación cuantizada del modelo base `ibm-granite/granite-4.2-3b` de IBM, con 3.659.737.600 parámetros, pensada para su ejecución en llama.cpp y entornos compatibles con GGUF. El autor aplica un redondeo GPTQ ponderado por Hessiano (en lugar del redondeo al más cercano) sobre un mapa de tipos Q4_0 idéntico al de bartowski, manteniendo exactamente el mismo tamaño de archivo (2.169.464.640 bytes) pero con una supuesta mayor fidelidad al modelo original en bf16.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización de un modelo de la familia Granite 4.2 de IBM, orientada a instrucciones y uso de herramientas. Por otro, presenta una metodología de evaluación poco habitual en cuantizaciones comunitarias: comparación de KL next-token contra el original bf16, MMLU-Pro sobre 12.026 preguntas y BFCL v4 en categorías no-live, con intervalos de confianza y pruebas pareadas. El autor reporta que su Q4_0 cambia un 33 % menos de respuestas que el Q4_0 de bartowski en MMLU-Pro y acierta 146 preguntas más, con una mejora de +45 puntos en BFCL v4.

El modelo base es un transformer de 3B parámetros con licencia Apache 2.0, lo que permite uso comercial. Esta compilación GGUF hereda esa licencia. La información disponible no incluye detalles sobre la arquitectura interna del modelo base (número de capas, atención, contexto máximo), por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2 3B); detalles internos no disponibles |
| Parametros totales | 3.659.737.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 2.169.464.640 bytes (aproximadamente 2,2 GB) |
| SHA256 | ce8aedb892e909047d30bb76206dab77cc7de6da7e3571fb64516b1868f7d2b8 |
| Modelo base | ibm-granite/granite-4.2-3b |
| Autor de la cuantizacion | fraQtl |
| Descargas | 193 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo IBM Granite 4.2 3B, un transformer de 3.659.737.600 parámetros. La información proporcionada no detalla el número de capas, la dimensionalidad de los embeddings, el mecanismo de atención ni la composición del dataset de entrenamiento del modelo base. Tampoco se indica si hubo RLHF, DPO u otras fases de alineamiento. Estos datos deben consultarse en la model card oficial de `ibm-granite/granite-4.2-3b`.

La innovación técnica de esta ficha reside en el proceso de cuantización, no en el modelo. El autor describe dos pasos: primero, redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar de redondeo al más cercano, utilizando una matriz de importancia construida a partir de una mezcla de calibración de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat propia de Granite. Segundo, todos los tensores se fijan al mapa de tipos Q4_0 de bartowski, de modo que el archivo resultante ocupa exactamente los mismos bytes que el comparador. El autor indica que su build Q4_K_M no se publicó porque, aunque cambiaba menos respuestas, no superaba su guardia de tool calling. También aclara que el modelo es solo de texto y que las mediciones se hicieron en un único build, sin pruebas en dispositivo.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repo y la plantilla de chat de Granite.
- Instrucciones y razonamiento: el autor evalúa MMLU-Pro con modo thinking desactivado y respuesta de primera letra, lo que sugiere soporte de modo thinking en el modelo base.
- Uso de herramientas (tool calling / function calling): evaluado con BFCL v4 en las categorías simple, multiple, parallel, parallel-multiple e irrelevance, con 1.240 prompts.
- Modelo solo de texto: el autor indica explícitamente "Text model only", por lo que no hay visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el uso de herramientas y las categorías parallel de BFCL apuntan a flujos multi-paso.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue en infraestructura de inferencia compatible con GGUF.

## Casos de uso

- Asistente conversacional local: el archivo Q4_0 de 2,2 GB cabe en GPU de consumo y permite desplegar un chatbot de 3B parámetros con llama.cpp u Ollama en equipos con 6-8 GB de VRAM, manteniendo la plantilla de chat de Granite.
- Automatización de soporte con contexto multi-turno: la etiqueta `conversational` y la calibración con conversaciones de chat lo hacen adecuado para gestionar diálogos de atención al cliente en local, aunque la longitud de contexto no está documentada y debe verificarse contra el modelo base.
- Integración de tool calling en pipelines: el autor reporta 766 puntos en BFCL v4 no-live frente a 721 del comparador, lo que respalda su uso en agentes que invocan funciones simples, múltiples y en paralelo.
- Evaluación comparativa de cuantizaciones: sirve como referencia metodológica para equipos que quieran medir fidelidad de cuantizaciones con KL next-token y MMLU-Pro pareado, en lugar de fiarse solo de la perplejidad.
- Prototipado de razonamiento y conocimiento general: con 3.657 respuestas correctas en MMLU-Pro (12.026 preguntas), es útil para tareas de conocimiento y razonamiento de dificultad media en entornos con recursos limitados.
- Despliegue en edge o entornos sin GPU dedicada: al ser GGUF Q4_0, puede ejecutarse en CPU con llama.cpp, lo que permite prototipos en portátiles o servidores sin acelerador.
- Filtrado y clasificación de texto en local: un modelo de 3B cuantizado a 4 bits es viable para tareas de etiquetado, extracción o resumen en lotes donde la privacidad impide enviar datos a la nube.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor de la cuantización y comparan este archivo con el Q4_0 de bartowski, no con el modelo original en bf16 de forma directa en todas las métricas.

| Benchmark | fraQtl Q4_0 (este repo) | bartowski Q4_0 | Diferencia |
|---|---|---|---|
| MMLU-Pro, respuestas correctas (12.026 preguntas) | 3.657 | 3.511 | +146 |
| MMLU-Pro, respuestas cambiadas vs original | 2.333 | 3.487 | −1.154 (−33 %) |
| MMLU-Pro, respuestas correctas rotas | 513 | 811 | −298 |
| BFCL v4 no-live (1.240 prompts) | 766 | 721 | +45 |
| KL de tarea (instrucciones + tool calling) | 0,0502 | 0,1077 | −53,4 % |
| KL general (conocimiento + razonamiento) | 0,0506 | 0,0863 | −41,4 % |

El autor reporta que la comparación MMLU-Pro es pareada contra bartowski Q4_0 con prueba exacta de McNemar a dos colas: 937 solo-ours frente a 2.091 solo-theirs, p = 6 × 10⁻¹⁰⁰, con la misma dirección en cada mitad (par 1.176 vs 1.733; impar 1.157 vs 1.754). En BFCL v4, la cota inferior del 95 % pareado es +45 [+22,5], declarado no inferior. Las ventanas con menor KL son 80/80 en tarea y 64/64 en general. El autor advierte que KL mide cercanía al original, no corrección de respuestas, y que no se midió en dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para los pesos en Q4_0; con overhead de contexto y caché KV, entre 3 y 4 GB para contextos moderados (la longitud exacta de contexto no está disponible).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM, como RTX 3050, RTX 3060, RTX 4060, RTX 4090; también A100 o H100 para despliegues por lotes con mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4-6 GB de VRAM o más, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El autor indica explícitamente que no se midió en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU-Pro (correctas) | BFCL v4 no-live | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fraQtl Q4_0 (este repo) | 3,66 B | No disponible | Q4_0 | 3.657 | 766 | Apache 2.0 | Hugging Face |
| bartowski Q4_0 (comparador) | 3,66 B | No disponible | Q4_0 | 3.511 | 721 | Apache 2.0 | Hugging Face |
| IBM Granite 4.2 3B (bf16, original) | 3,66 B | No disponible | bf16 | Referencia | Referencia | Apache 2.0 | Hugging Face |

La comparación se limita al mismo modelo base en distintas cuantizaciones, porque la información disponible no incluye datos de modelos alternativos de otros fabricantes. No se dispone de cifras de contexto, idiomas ni benchmarks de modelos comparables de la misma categoría (por ejemplo, otros 3B de la familia Llama o Qwen), por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Modelo solo de texto: no soporta visión ni audio, según indica el autor.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin consultar la model card del modelo base.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificar el modelo original.
- Riesgo de alucinación: inherente a modelos de 3B parámetros; el autor no reporta métricas de factualidad.
- Sesgos: no documentados en la información proporcionada; deben evaluarse a partir de la model card de IBM.
- Una sola build medida: el autor advierte que las métricas corresponden a un único build del archivo y no se midieron en dispositivo.
- El build Q4_K_M no se publicó: el autor indica que cambiaba menos respuestas pero no superaba su guardia de tool calling, lo que sugiere que la elección de Q4_0 responde a ese criterio y no a una superioridad general.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Repo con pocas descargas (193) y cero likes: la validación comunitaria es escasa; conviene reproducir las métricas antes de usarlo en producción.
- El autor acredita a IBM por el modelo base, a bartowski por el archivo comparador y a llama.cpp por el formato; no se trata de un modelo entrenado por fraQtl.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- Perfil de bartowski en Hugging Face (comparador): https://huggingface.co/bartowski
- Imagen del repo: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF/resolve/main/granite-4.2-3b-GGUF.png
