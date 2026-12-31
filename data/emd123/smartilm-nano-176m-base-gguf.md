# EMD123/SmartiLM-Nano-176M-Base-GGUF

## Resumen

SmartiLM Nano 176M Base es un modelo de lenguaje de tipo base (completion, no instrucciones) desarrollado por EMD123 a partir de google/gemma-3-270m. El autor reconstruyó el vocabulario para hebreo, añadió ocho capas nuevas y continuó el entrenamiento con aproximadamente 2.150 millones de tokens, mayoritariamente en hebreo. El resultado es un modelo de 176.372.352 parámetros orientado a completado de texto en hebreo y como punto de partida para fine-tuning de tareas específicas en ese idioma.

La relevancia práctica reside en su tamaño extremadamente reducido y en una tokenización mucho más eficiente para hebreo: 1,47 tokens por palabra frente a 2,63 del Gemma 3 270M original, lo que reduce el coste de secuencia y el tamaño de los archivos. Solo se distribuyen pesos en formato GGUF para llama.cpp, lo que facilita la ejecución en dispositivos con recursos muy limitados.

No es un modelo conversacional: carece de plantilla de chat y no fue entrenado para seguir instrucciones. Para diálogo, el autor publica una variante distinta, SmartiLM Nano 176M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 270M, con vocabulario reconstruido para hebreo y 8 capas adicionales |
| Parametros totales | 176.372.352 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens en la etapa final de entrenamiento; se reportan pruebas con ventana de 8.192 |
| Tipos de cuantizacion | Q8_0 (embeddings en F16), Q4_K_M con importance matrix (embeddings en F16), F32 |
| Idiomas soportados | Hebreo (he) e ingles (en); entrenamiento mayoritariamente en hebreo |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m, un transformer decoder-only de la familia Gemma 3. Sobre esa base, el autor sustituyó el tokenizador y el vocabulario por uno adaptado al hebreo (lo que reduce el número de tokens por palabra de 2,63 a 1,47) e incorporó ocho capas nuevas a la arquitectura. El tamaño final de parámetros de pesos registrado en los metadatos del Hub es de 176.372.352.

El entrenamiento adicional abarcó unos 2.150 millones de tokens, con predominio de texto en hebreo. La etapa final utilizó secuencias de 4.096 tokens. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, coherente con su naturaleza de modelo base sin instrucciones. El autor reporta que las pruebas de copia muestran perplexity de 1,02 al reproducir un pasaje situado unos 1.500 tokens atrás con ventana de 4.096, y de 1,03 al recuperarlo desde unos 3.000 tokens atrás con ventana de 8.192. Los embeddings de entrada y salida son compartidos, motivo por el que las cuantizaciones las mantienen en F16 para limitar la degradación.

## Capacidades

- Generación de texto y completado de documentos: continúa un texto dado en lugar de responder preguntas.
- Conocimiento factual en hebreo y, en menor medida, en inglés (medido con 147 preguntas por idioma).
- Aritmética básica guiada por ejemplos: sumas de dos y tres cifras, restas de dos cifras, multiplicaciones por una cifra y problemas planteados.
- Tokenización eficiente de hebreo: 1,47 tokens por palabra.
- Capacidad de copia y recuperación de pasajes dentro de ventanas de 4.096 y 8.192 tokens.
- Punto de partida para fine-tuning supervisado en tareas específicas de hebreo.
- No dispone de tool calling, function calling, modo de razonamiento tipo etiquetas think, visión, audio ni capacidades de agente.
- No soporta conversación multi-turno ni seguimiento de instrucciones.

## Casos de uso

- Completado de texto en hebreo en editores o procesadores de texto: el modelo continúa frases o párrafos iniciados por el usuario, con un coste computacional mínimo gracias a sus 176 M de parámetros y a la tokenización a 1,47 tokens por palabra.
- Fine-tuning de clasificadores o extractores específicos: al ser un modelo base con pesos F32 sin pérdida de precisión disponibles, es adecuado como inicialización para tareas etiquetadas en hebreo (por ejemplo, clasificación de documentos o extracción de campos).
- Ejecución en dispositivos muy limitados (móviles, Raspberry Pi o portátiles antiguos): los archivos GGUF de 163 MB (Q4_K_M) y 218 MB (Q8_0) permiten inferencia local sin GPU dedicada mediante llama.cpp.
- Investigación sobre tokenización de lenguas semíticas: permite comparar directamente el impacto de un vocabulario específico para hebreo frente al de Gemma 3 270M con prompts idénticos y decodificación greedy.
- Generación de texto en Sistemas embebidos con almacenamiento restringido: la variante Q4_K_M con importance matrix (163 MB) mantiene una divergencia KL de 0,0453 en hebreo respecto a F32, suficiente para tareas generativas de baja exigencia.
- Pruebas de concepto de modelos pequeños en entornos sin conexión: al no requerir API ni servicios externos, se puede desplegar como motor local de continuación de texto en herramientas internas.
- Benchmarking de cuantizaciones: el repositorio documenta KL divergence y coincidencia en el token top-1 entre cuantizaciones, uso útil para diseñar protocolos de evaluación de GGUF en otros modelos pequeños.

## Benchmarks y rendimiento

Pruebas comparativas frente a Gemma 3 270M, ejecutadas por el autor con archivos Q8_0 en llama.cpp, prompts idénticos, decodificación greedy y sin penalización de repetición:

| Test | Gemma 3 270M | SmartiLM Nano 176M Base |
|---|---:|---:|
| Hechos en hebreo, elegir 1 de 4 respuestas (147) | 50 | **97** |
| Hechos en hebreo, completar la frase (147) | 3 | **41** |
| Hechos en inglés, elegir 1 de 4 respuestas (147) | **130** | 117 |
| Hechos en inglés, completar la frase (147) | **94** | 46 |
| Aritmética en hebreo, con 3 ejemplos resueltos (240) | 25 | **55** |
| Aritmética en inglés, con 3 ejemplos resueltos (240) | 24 | **54** |
| Tokens por palabra en hebreo (menor es mejor) | 2,63 | **1,47** |
| Tamaño de archivo Q8_0 | 292 MB | **189 MB** |

Fidelidad de las cuantizaciones respecto al archivo F32 de referencia (evaluada con `llama-perplexity --kl-divergence` sobre texto no visto en entrenamiento):

| Archivo | Tamaño | Hebreo: perplexity / KLD / same top | Inglés: perplexity / KLD / same top |
|---|---:|---|---|
| F32 (referencia) | 707 MB | 28,87 / 0 / 100 % | 14,65 / 0 / 100 % |
| Q8_0, embeddings F16 | 218 MB | 29,01 / 0,0048 / 96,1 % | 14,70 / 0,0025 / 96,8 % |
| Q8_0 sin embeddings F16 (usado en las pruebas anteriores) | 189 MB | 31,12 / 0,0764 / 82,2 % | 15,10 / 0,0293 / 89,3 % |
| Q4_K_M, imatrix, embeddings F16 | 163 MB | 30,12 / 0,0453 / 87,5 % | 15,13 / 0,0357 / 89,5 % |
| Q4_K_M, imatrix | 133 MB | 32,26 / 0,1117 / 79,2 % | 15,51 / 0,0608 / 85,7 % |
| Q4_K_M sin imatrix | 133 MB | 33,23 / 0,1494 / 76,3 % | 15,78 / 0,0869 / 83,0 % |

No hay datos publicados de MMLU, HumanEval, GSM8K ni benchmarks estándar de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las cuantizaciones (163 MB en Q4_K_M, 218 MB en Q8_0, 707 MB en F32), incluyendo la caché KV para contextos de 4.096 a 8.192 tokens.
- GPU recomendadas: innecesaria; el modelo está pensado para ejecución en CPU mediante llama.cpp. Puede ejecutarse en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, Apple Silicon) y también en CPU sin aceleración.
- Compatibilidad con GPU de consumo: sí, en todas, dado que el peso completo en Q8_0 cabe en menos de 250 MB de memoria.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), entornos compatibles con GGUF como Ollama o LM Studio, y uso desde el Space de demostración del autor. No se menciona soporte específico de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de almacenamiento: el repositorio completo ocupa 1,1 GB, aunque solo es necesario descargar el archivo GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Notas |
|---|---:|---|---|---|---|
| SmartiLM Nano 176M Base | 176 M | 4.096 en entrenamiento; pruebas con 8.192 | Gemma | GGUF | Continuación de texto, foco en hebreo, sin plantilla de chat |
| Google Gemma 3 270M | 270 M | no disponible en la información | Gemma | Safetensors / GGUF | Multilingüe general; 2,63 tokens por palabra en hebreo; mejor en inglés según las pruebas del autor |
| SmartiLM Nano 176M | 176 M | no disponible en la información | Gemma | GGUF | Variante chat del mismo autor, entrenada para instrucciones |

La comparación con Gemma 3 270M se basa en los datos publicados por EMD123: SmartiLM Nano 176M Base nearly duplica la precisión en hechos en hebreo (97 frente a 50 en elección múltiple), pero pierde rendimiento en inglés (117 frente a 130 en elección múltiple y 46 frente a 94 en completado). No se dispone de comparaciones con otros modelos pequeños especializados en lenguas semíticas.

## Limitaciones y advertencias

- No es un modelo de chat: no tiene plantilla de conversación ni fue entrenado para instrucciones. Utilizarlo con formatos de chat produce resultados degradados.
- Deterioro del inglés: el autor reconoce que se perdió parte del conocimiento en inglés por el vocabulario más pequeño y el entrenamiento mayoritariamente en hebreo.
- Riesgo de alucinación elevado en conocimiento factual dado su tamaño (176 M de parámetros) y la naturaleza de modelo base.
- Sin alineación registrada (no se documenta RLHF ni DPO), por lo que no hay mitigaciones de seguridad más allá de las de la licencia Gemma y el modelo original.
- Rendimiento aritmético bajo en términos absolutos (55/240 en hebreo y 54/240 en inglés), insuficiente para tareas de cálculo no trivial.
- Licencia Gemma: impone obligaciones adicionales (entre ellas, el cumplimiento de la política de uso prohibido de Gemma) para uso comercial y requiere conservar las notas de licencia.
- La longitud de entrenamiento final es de 4.096 tokens; los contextos de 8.192 se apoyan en pruebas de copia del autor, no en entrenamiento formal a esa longitud.
- Los benchmarks disponibles son los del propio autor con protocolos propios (147 hechos, 240 ejercicios aritméticos), sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EMD123/SmartiLM-Nano-176M-Base-GGUF
- Variante chat del mismo autor: https://huggingface.co/EMD123/SmartiLM-Nano-176M-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/EMD123/SmartiLM-Nano
- Modelo base: https://huggingface.co/google/gemma-3-270m
