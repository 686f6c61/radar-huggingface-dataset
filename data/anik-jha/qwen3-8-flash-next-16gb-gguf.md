# anik-jha/Qwen3.8-Flash-Next-16GB-GGUF

## Resumen

Qwen3.8-Flash-Next-16GB-GGUF es una compilación cuantizada a 2 bits del modelo Qwen3.8-Flash-Next, publicada por el usuario anik-jha. No se trata de un modelo original, sino de una poda de expertos (expert pruning) sobre una mezcla de expertos (MoE) de Qwen, combinada con un adaptador LoRA de recuperación, empaquetada en formato GGUF para su uso con llama.cpp. El objetivo declarado es ejecutar un modelo de codificación y razonamiento de gran tamaño en GPUs de 16 GB de VRAM.

La técnica aplicada elimina tres cuartas partes de los expertos de cada capa: de 512 expertos por capa se conservan los 128 mejor puntuados por un método de ranking (reap), y posteriormente se reintroducen dos expertos adicionales por capa que se reentrenan, alcanzando 130 expertos por capa. Los pesos conservados son idénticos a los del GGUF UD-IQ1_M de unsloth, con un promedio de 2,31 bits por peso en los expertos y 2,9 bits por peso en el conjunto del archivo. El autor indica que el nombre IQ2_XXS del archivo corresponde al formato de cuantización más pequeño de los de 2 bits utilizados.

El paquete incluye además una tabla n-gram de 26,8 GB que se mantiene en disco y se lee bajo demanda, un adaptador LoRA de 1,8 GB y un script de cliente (`redraw.py`) que detiene y regenera respuestas cuando detecta repeticiones. El modelo base pertenece a la familia Qwen y se distribuye bajo licencia qwen-community-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), podada y cuantizada en GGUF |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | 10 expertos por token sobre 130 expertos por capa tras la poda (el modelo base usa 10 de 512) |
| Longitud de contexto | 32K tokens medidos; 128K soportados (16,5 GB de VRAM con caché KV de 8 bits) |
| Tipos de cuantización | IQ2_XXS (28% de los pesos) y Q2_0 (28% de los pesos); promedio de 2,9 bits por peso en el archivo completo; expertos a 2,31 bits de media |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con adaptador LoRA separado y tabla n-gram en archivo aparte |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 512 subredes por capa, de las que se activan 10 por token. La compilación de anik-jha aplica una poda de expertos basada en ranking (reap): conserva los 128 expertos mejor puntuados por capa y descarta el resto. Sobre esa base se aplica una "recuperación" en dos partes. Primero, se reintroducen dos expertos eliminados por capa y se reentrenan, quedando 130 expertos por capa. Segundo, se entrena un adaptador LoRA para que las capas podadas a 2 bits produzcan salidas más cercanas a las del modelo sin podar a 4 bits; llama.cpp suma este adaptador durante la inferencia mediante `--lora-scaled`.

El autor no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base, ni si hubo RLHF o DPO. La innovación técnica destacable es la combinación de poda de expertos con reentrenamiento parcial y adaptador de corrección, más una tabla n-gram de 26,8 GB que actúa como mecanismo de consulta de 16 filas por token y que se mantiene en disco para no consumir VRAM. El autor advierte que un modelo podado hasta este punto tiende a quedarse en bucles de repetición durante el razonamiento, y que la receta de inferencia incluye tres mitigaciones: el adaptador, dos flags de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) y el cliente de parada y regeneración.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación de código, con resultados medidos en problemas de Python de HumanEval+ y MBPP+ y en problemas de concurso de LiveCodeBench.
- Razonamiento de varios pasos orientado a la resolución de problemas de programación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistencia de código en equipos con GPU de 16 GB: el modelo cabe en 14,6 GB con contexto de 32K y caché KV de 8 bits, lo que permite desplegarlo en estaciones de trabajo con una única GPU consumer de gama alta y mantener conversaciones de programación con contexto amplio.
- Resolución de problemas de programación tipo concurso: el modelo resuelve 93 de 130 problemas de LiveCodeBench (85 en el primer intento) con la receta completa, por lo que es adecuado para entornos de práctica o evaluación automatizada de código.
- Generación y corrección de funciones Python: con 85,4% en HumanEval+ y 72,5% en MBPP+ usando parada y regeneración, encaja en tareas de autocompletado y generación de funciones cortas en pipelines de desarrollo.
- Prototipado de agentes de código en local: al ejecutarse con llama.cpp y un adaptador LoRA, puede integrarse en flujos de trabajo locales sin depender de servicios en la nube, siempre que se acepte el rendimiento de 23 tokens por segundo medido en un DGX Spark.
- Educación y experimentación con técnicas de poda: el repositorio documenta el proceso de poda, recuperación y cuantización, por lo que sirve como caso de estudio reproducible para investigadores que trabajan en compresión de modelos MoE.
- Despliegue con presupuesto de memoria ajustado: la tabla n-gram permanece en disco y solo se leen 16 filas por token, de modo que el proceso servidor retiene 0,9 GB de RAM y deja la VRAM casi por completo para los pesos y el contexto.
- Evaluación comparativa de cuantizaciones: permite medir en hardware propio la pérdida de precisión entre la compilación de 16 GB y la de 24 GB del mismo autor, con la misma receta de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor. LiveCodeBench usa 130 problemas fáciles y medios (releases v1 a v3); la primera cifra permite hasta tres intentos con parada y regeneración, y la cifra entre paréntesis es el primer intento.

| Benchmark | Este repositorio (2 bits, con recuperación) | Compilación de 24 GB (4 bits, con recuperación) |
|---|---|---|
| LiveCodeBench (130 problemas) | 93 (85) | 109 (98) |
| HumanEval+ (164 problemas) | 85,4% con regeneración; 81,7% en el primer intento | 147 de 164 |
| MBPP+ (378 problemas) | 72,5% con regeneración; 70,6% en el primer intento | 285 de 378 |
| Problemas fáciles de concurso | 61 de 63 | 61 de 63 |

Comparación de poda sin recuperación frente a con recuperación, a 4 bits: la poda simple resolvió 63 de 130 y con recuperación 109 de 130. En 120 problemas distintos, la poda simple a 2 bits resolvió 31 y la poda simple a 4 bits resolvió 53.

Rendimiento de inferencia medido en un NVIDIA DGX Spark: 23 tokens por segundo para un usuario.

## Requisitos de hardware

- VRAM estimada: 14,6 GB con contexto de 32K y caché KV de 8 bits; 15,1 GB con caché KV de 16 bits; 16,5 GB con contexto de 128K y caché KV de 8 bits.
- Composición en memoria: archivo del modelo de 12,1 GB más adaptador de 1,8 GB cargados en la GPU; tabla n-gram de 26,8 GB en disco.
- RAM del proceso servidor: 0,9 GB tras una respuesta con contexto de 32K y caché KV de 8 bits.
- GPU recomendadas: tarjetas con al menos 16 GB de VRAM. El autor midió en un DGX Spark, donde CPU y GPU comparten memoria, no en una tarjeta de 16 GB dedicada.
- Cabe en GPU consumer de 16 GB (por ejemplo, gama RTX 4080/4090 de 16 GB o superior) según las cifras del autor, aunque la medición no se realizó en ese tipo de tarjeta.
- Despliegue: llama.cpp con soporte de `--lora-scaled`, flags `--presence-penalty 1.5 --repeat-last-n 20480` y el cliente `redraw.py` incluido. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 23 tokens por segundo para un usuario en el DGX Spark del autor.
- Descarga total del repositorio: 43,8 GB (13,05 GB de modelo, 28,80 GB de tabla n-gram y 1,92 GB de adaptador, en unidades decimales de Hugging Face).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench (130) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-16GB-GGUF (este) | no disponible (MoE podado, 130 expertos/capa) | 32K medido, 128K soportado | 93 (85 en el primer intento) | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen3.8-Flash-Next-24GB-GGUF | no disponible (MoE podado, 130 expertos/capa) | no disponible | 109 (98 en el primer intento) | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen3.8-Flash-Next (base, sin podar) | no disponible | no disponible | no disponible | qwen-community-1.0 | Pesos originales en Qwen |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está podado a 130 expertos por capa frente a los 512 del modelo base, lo que reduce la capacidad y la diversidad de representaciones.
- La cuantización a 2 bits introduce pérdida de precisión: este repositorio resuelve 16 problemas menos que la compilación de 24 GB en LiveCodeBench.
- Tiende a quedarse en bucles de repetición durante el razonamiento si no se aplican el adaptador, los flags de muestreo y el cliente de parada y regeneración; las puntuaciones publicadas solo son válidas con esa receta completa.
- El nombre del archivo (IQ2_XXS) no refleja la composición real: el 85% de los pesos usa formatos de 2 bits y el archivo promedia 2,9 bits por peso, no 1 bit como sugiere la etiqueta del GGUF de origen.
- Las mediciones de VRAM se realizaron en un DGX Spark con memoria unificada, no en una GPU dedicada de 16 GB, por lo que el comportamiento en tarjetas consumer puede diferir.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación específico ni capacidades de tool calling.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- La tabla n-gram de 26,8 GB debe permanecer accesible en disco; sin ella, el modelo no funciona según la receta descrita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-16GB-GGUF
- Compilación de 24 GB del mismo autor: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-24GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper de referencia citado en las etiquetas: arxiv:2611.20419
- GGUF UD-IQ1_M de unsloth (origen de los pesos conservados): no disponible en la información proporcionada
