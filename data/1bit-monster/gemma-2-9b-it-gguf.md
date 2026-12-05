# 1bit-MONSTER/gemma-2-9b-it-GGUF

## Resumen

Este repositorio no contiene un modelo nuevo, sino una redistribución (mirror) del GGUF Q4_K_M de Gemma 2 9B Instruct cuantizado originalmente por bartowski. El autor, 1bit-MONSTER, rehospeda los bytes sin modificar y añade mediciones de rendimiento propias sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S) usando su propio motor de inferencia basado en llama.cpp. El modelo subyacente es Gemma 2 9B Instruct, desarrollado por Google DeepMind, un transformer decoder-only de 9.241.705.984 parámetros con contexto de 8.192 tokens.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Gemma 2 9B Instruct, un modelo denso de tamaño medio ampliamente utilizado para despliegue local; por otro, sirve como referencia de rendimiento real en GPUs integradas de gran ancho de memoria (Strix Halo), un escenario cada vez más habitual para inferencia en el borde. La cuantización Q4_K_M reduce el peso a aproximadamente 5,8 GB, lo que permite ejecutarlo en equipos con 8 GB de memoria unificada o VRAM.

No se trata de un MoE ni de un modelo con modo de razonamiento extendido: es un modelo denso convencional, ajustado por instrucciones, con soporte de chat multi-turno y una ventana de contexto de 8K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (modelo base Gemma 2 9B) |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base esta entrenado mayoritariamente en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |
| Tamano del repo | 5,8 GB |
| Modelo base | google/gemma-2-9b-it |
| Cuantizador original | bartowski/gemma-2-9b-it-GGUF (revision d731033f3dc4018261fd39896e50984d398b4ac5) |
| Fichero incluido | gemma-2-9b-it-Q4_K_M.gguf |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 9B Instruct, un transformer decoder-only denso de Google DeepMind. Gemma 2 introduce mejoras respecto a la primera generación, como atención con ventana deslizante intercalada con atención global completa en capas alternas, lo que reduce el coste de atención en contextos largos manteniendo 8.192 tokens de ventana efectiva. El ajuste por instrucciones se realizó mediante supervisión y optimización por preferencias humanas (RLHF), según la documentación pública de Google para la familia Gemma 2.

Este repositorio concreto no aporta información sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni los detalles del proceso de alineación. Tampoco documenta el proceso de cuantización: el autor declara explícitamente que no cuantizó, convirtió ni reescribió la model card, sino que rehospeda los bytes de bartowski sin cambios. La única aportación técnica propia son las mediciones de rendimiento con su motor (ruta llama.cpp GGUF sobre backend HRX) y una compilación concreta de llama.cpp (build 5776842df).

## Capacidades

- Generación de texto conversacional multi-turno en formato chat instruct.
- Razonamiento general y respuesta a instrucciones complejas.
- Generación y explicación de código en lenguajes habituales.
- Resolución de problemas matemáticos de nivel medio.
- Resumen, reescritura y extracción de información de documentos de hasta 8K tokens.
- Soporte multilingüe limitado; el modelo base está optimizado para inglés y no se documentan idiomas adicionales en este repo.
- No se documenta soporte nativo de tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama en un equipo con 8 GB de memoria unificada, el modelo gestiona diálogos multi-turno de hasta 8K tokens, suficiente para sesiones de soporte técnico o consultas encadenadas sin perder el hilo.
- Generación de código en el editor: con 9B parámetros y Q4_K_M, cabe en una GPU consumer de 8-12 GB y ofrece autocompletado y explicación de fragmentos con latencia aceptable (12 tok/s en Strix Halo según las mediciones del autor).
- Procesamiento por lotes de documentos: la ventana de 8K permite resumir informes, extraer entidades o clasificar correos en pipelines offline donde el throughput prima sobre la latencia interactiva (326 tok/s de prefill medidos en Strix Halo).
- Prototipado de agentes y cadenas de razonamiento: aunque no se documenta tool calling nativo, el formato instruct permite implementar bucles de razonamiento con prompting estructurado y parseo externo de acciones.
- Educación y tutoría: el modelo puede explicar conceptos, corregir ejercicios y adaptar el nivel de detalle, con la ventaja de ejecutarse en local sin enviar datos a la nube.
- Investigación en eficiencia de inferencia: este repo sirve como referencia reproducible para comparar backends (llama.cpp con HRX frente al antiguo backend Vulkan, que según el autor alcanzaba 960 tok/s de prefill y 28,4 tok/s de generación).
- Despliegue en el borde sin conectividad: al ser un GGUF de 5,8 GB, puede distribuirse en dispositivos con memoria unificada y ejecutarse completamente offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas aportadas son de rendimiento de inferencia, medidas por el autor en hardware concreto:

| Metrica | Hardware / backend | Resultado |
|---|---|---|
| Prefill (pp512) | Strix Halo, llama.cpp build 5776842df, backend HRX | 326 ± 2 tok/s |
| Generacion (tg128) | Strix Halo, llama.cpp build 5776842df, backend HRX | 12 ± 0,1 tok/s |
| Prefill (pp512) | Strix Halo, backend Vulkan (retirado) | 960 tok/s |
| Generacion (tg128) | Strix Halo, backend Vulkan (retirado) | 28,4 tok/s |

Medición del 28 de noviembre de 2026 con `llama-bench -p 512 -n 128 -r 3`, `--device HRX0 -ngl 99`, en una maquina compartida. El autor indica que el backend Vulkan fue eliminado del motor, por lo que las cifras antiguas no son reproducibles con la versión actual.

## Requisitos de hardware

- VRAM/memoria estimada para Q4_K_M: aproximadamente 5,8 GB de pesos más overhead de contexto y KV cache; en la práctica, entre 7 y 8 GB para 8K de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) o APUs con memoria unificada amplia como AMD Strix Halo (Ryzen AI Max+ 395).
- Cabe en GPU consumer: sí, en modelos con 8 GB o más. En 6 GB requeriría cuantizaciones más agresivas (Q3_K_M o Q2_K), no incluidas en este repo.
- Opciones de despliegue: llama.cpp (ruta usada por el motor 1bit), Ollama, LM Studio, y servidores compatibles con GGUF. El autor documenta `1bit serve -m gemma-2-9b-it-Q4_K_M.gguf --device hrx`.
- Latencia y throughput: 12 tok/s de generación y 326 tok/s de prefill en Strix Halo con backend HRX. En GPUs dedicadas con mayor ancho de banda se espera un throughput superior, pero no hay mediciones publicadas en este repo.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar, aunque no se detalla en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 2 9B Instruct (este repo, Q4_K_M) | 9,24B | 8.192 | Gemma Terms of Use | GGUF en HF | Mirror de bartowski sin modificaciones; mediciones en Strix Halo |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community License | Pesos originales y multiples GGUF | Contexto mucho mayor; requiere aceptar licencia de Meta |
| Mistral 7B Instruct v0.3 | 7,24B | 32.000 | Apache 2.0 | Pesos originales y GGUF | Licencia permisiva; menor tamaño y contexto mayor que Gemma 2 9B |
| Qwen 2.5 7B Instruct | 7,62B | 32.768 | Apache 2.0 | Pesos originales y GGUF | Buen rendimiento multilingüe y en código |

La comparación de calidad no puede establecerse con datos de este repo, ya que no se publican benchmarks. Las diferencias principales son de licencia (Gemma impone términos de uso específicos), contexto (8K frente a 32K-128K de alternativas) e idiomas (Gemma 2 está orientado al inglés).

## Limitaciones y advertencias

- Este repositorio es un mirror: no hay garantía de que el autor mantenga el fichero actualizado respecto al original de bartowski, aunque declara que los bytes son idénticos en la revisión indicada.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- Ventana de contexto de 8.192 tokens, inferior a la de competidores contemporáneos como Llama 3.1 8B (128K) o Qwen 2.5 7B (32K).
- El modelo base está entrenado principalmente en inglés; el rendimiento en castellano puede ser inferior y no se documenta en la información disponible.
- Riesgo de alucinación inherente a los modelos de 9B parámetros, especialmente en tareas de conocimiento factual especializado.
- No se documenta soporte nativo de tool calling, lo que limita su uso directo en agentes que dependan de function calling estructurado.
- La cuantización Q4_K_M introduce una pérdida de calidad respecto a los pesos en bf16; para tareas sensibles conviene evaluar variantes Q5_K_M o Q6_K.
- Las mediciones de rendimiento corresponden a un único hardware (Strix Halo) y a una compilación concreta de llama.cpp; no son extrapolables a otras GPUs.
- El backend Vulkan que lograba 28,4 tok/s fue retirado del motor, por lo que las cifras actuales (12 tok/s) son inferiores a las históricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-9b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Cuantización original de bartowski: https://huggingface.co/bartowski/gemma-2-9b-it-GGUF
- Motor de inferencia 1bit: https://github.com/1bit-MONSTER/engine
- Familia 1bit en Hugging Face: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada de la familia: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
