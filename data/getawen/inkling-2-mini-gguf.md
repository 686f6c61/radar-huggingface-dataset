# GetAwen/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Thinking Machines, distribuido en este repositorio por el usuario GetAwen en formato GGUF cuantizado. El modelo cuenta con 26.070.385.152 parámetros totales (aproximadamente 26 mil millones), si bien al tratarse de un MoE solo una fracción de ellos se activa por token, lo que permite un equilibrio entre capacidad y coste computacional. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La variante publicada en este repositorio, etiquetada como `AD-IQ2_XXS-Q2-dense-q4`, está específicamente optimizada para inferencia en CPU en dispositivos móviles. El autor ha recuantizado los pesos densos de `Q8_0` a `Q4_0` aprovechando las rutas rápidas KleidiAI SME2 / NEON i8mm, manteniendo intactos los expertos enrutados del MoE, los embeddings, las normas y el `lm_head`. El resultado es un archivo de 6,94 GiB (7.448.985.600 bytes) que, según el autor, es un 420 MB más pequeño y ejecuta la matmul densa 4,57 veces más rápido, con una calidad equivalente en benchmarks multi-turno.

Este repositorio es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamaño en hardware sin GPU dedicada, especialmente en entornos móviles o de borde, donde el consumo de memoria y la velocidad de CPU son críticos. La disponibilidad en formato GGUF lo hace compatible con el ecosistema llama.cpp y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q2 (dense), Q4_0 (pesos densos recuantizados), Q8_0 (original de los densos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Inkling-2-Mini-AD-IQ2_XXS-Q2-dense-q4.gguf`, 6,94 GiB) |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini`, emplea una arquitectura Mixture of Experts con 26.070.385.152 parámetros totales. La información disponible no detalla el número de parámetros activos por token, el número de expertos, la dimensión del modelo, el número de capas ni la longitud de contexto nativa. Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset) ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación.

La innovación técnica destacable de esta variante GGUF reside en la recuantización selectiva: los pesos de las capas lineales densas se convierten de `Q8_0` a `Q4_0`, mientras que los expertos enrutados del MoE, los embeddings, las capas de normalización y el `lm_head` se preservan en su cuantización original (IQ2_XXS/Q2). Esta estrategia busca maximizar la velocidad en CPU mediante las rutas rápidas KleidiAI SME2 / NEON i8mm, que aceleran las operaciones de matmul con enteros de 4 bits, sin degradar la calidad de forma significativa según las pruebas del autor. El archivo resultante ocupa 7.448.985.600 bytes y tiene un SHA-256 verificado.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Razonamiento y generación de código: no se confirma explícitamente en la información disponible, aunque es esperable en un modelo de esta familia; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructuras de despliegue estándar.

## Casos de uso

- Inferencia en dispositivos móviles y de borde: el archivo GGUF de 6,94 GiB y la optimización KleidiAI SME2 / NEON i8mm permiten ejecutar el modelo en CPU de smartphones y tablets de gama alta, sin GPU dedicada, para asistentes locales y procesamiento de lenguaje natural offline.
- Asistentes conversacionales locales: gracias al tag `conversational` y al formato GGUF, se puede integrar en aplicaciones de chat que funcionan íntegramente en el dispositivo, preservando la privacidad del usuario y evitando costes de API.
- Prototipado rápido en estaciones de trabajo sin GPU: con llama.cpp u Ollama, un desarrollador puede desplegar el modelo en un portátil convencional para validar flujos conversacionales antes de escalar a infraestructura con GPU.
- Procesamiento por lotes en CPU de bajo coste: en entornos donde no hay GPUs disponibles, el modelo puede ejecutar tareas de generación de texto y resumen en servidores CPU, aprovechando la recuantización Q4_0 para reducir el uso de memoria.
- Investigación en eficiencia de modelos MoE: la variante permite estudiar el impacto de la recuantización selectiva (densos en Q4_0, expertos en IQ2_XXS) en la calidad y la velocidad, sirviendo como referencia para experimentos de compresión.
- Despliegue en entornos con restricciones de memoria: el tamaño de 6,94 GiB permite cargar el modelo en sistemas con 8 GB de RAM, algo inviable con las cuantizaciones de mayor precisión del modelo base.
- Integración en pipelines de CI/CD para pruebas de regresión conversacional: al ser un GGUF ligero y compatible con endpoints, puede ejecutarse en runners de CPU para validar respuestas del modelo en cada commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una "calidad equivalente en benchmarks multi-turno" tras la recuantización, así que no se aportan cifras numéricas de MMLU, HumanEval, GSM8K ni otras métricas. Tampoco se detallan latencia ni throughput medidos, salvo la afirmación de que la matmul densa es 4,57 veces más rápida con la ruta KleidiAI SME2 / NEON i8mm.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al ser un GGUF para CPU, requiere al menos 6,94 GiB de memoria disponible para cargar el archivo, más overhead del runtime (aproximadamente 7-8 GB de RAM en total).
- GPU recomendadas: no aplica para esta variante optimizada para CPU; el modelo puede ejecutarse en GPU mediante llama.cpp con soporte CUDA/Metal, pero la optimización principal es para CPU móvil.
- ¿Cabe en GPU de consumo? El archivo de 6,94 GiB cabe en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070), aunque la variante está pensada para CPU.
- Opciones de despliegue: llama.cpp (con soporte KleidiAI), Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles numéricamente; el autor reporta una mejora de 4,57x en matmul densa respecto a la variante Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta variante) | ~26 mil millones (MoE) | no disponible | Apache 2.0 | GGUF (6,94 GiB) | Optimizado para CPU móvil, densos en Q4_0 |
| Inkling-2-Mini (base, thinkingmachines) | ~26 mil millones (MoE) | no disponible | Apache 2.0 | safetensors (original) | Pesos completos, requiere GPU |
| AtomicChat/Inkling-2-Mini-GGUF (origen) | ~26 mil millones (MoE) | no disponible | Apache 2.0 | GGUF (IQ2_XXS-Q2) | Densos en Q8_0, 420 MB más grande |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~26B) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo derivado de un base no documentado en esta ficha, no se pueden evaluar sesgos específicos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para esta variante cuantizada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; la cuantización agresiva (IQ2_XXS en expertos, Q4_0 en densos) puede degradar la calidad en tareas sensibles a precisión numérica o de razonamiento profundo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y la atribución correspondiente.
- Caveats para producción: la recuantización de densos a Q4_0 puede introducir divergencias respecto al modelo base en tareas de alta precisión; el autor afirma calidad equivalente solo en benchmarks multi-turno, no en todas las tareas. Además, el rendimiento óptimo depende de hardware con soporte KleidiAI SME2 / NEON i8mm; en CPUs sin estas instrucciones, la ventaja de velocidad puede no materializarse.
- El repositorio tiene pocas descargas (1.909) y un solo like, por lo que la validación comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GetAwen/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de origen de la cuantización: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
