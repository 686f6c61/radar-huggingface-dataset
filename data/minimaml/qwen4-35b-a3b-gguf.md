# MinimaML/Qwen4-35B-A3B-GGUF

## Resumen

MinimaML/Qwen4-35B-A3B-GGUF es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, desarrollada por Minima Machine Learning (MinimaML). El modelo base, Qwen4-35B-A3B, es un transformer de tipo MoE (Mixture of Experts) creado por el equipo Qwen, con 56.376.690.560 parametros totales segun los metadatos del Hub y aproximadamente 3.000 millones de parametros activos por token (indicado por el sufijo A3B del nombre). La cuantizacion GGUF esta disenada para ejecutarse en llama.cpp estandar y busca reproducir lo mas fielmente posible el comportamiento del modelo original en 16 bits.

Lo relevante de esta version es el metodo de cuantizacion: los expertos se redondean cuidadosamente y las partes pequenas del modelo se entrenan para copiar el modelo de 16 bits. Segun la model card, el fichero Q4_K_M es un 8,8% mas cercano al modelo de 16 bits que la cuantizacion UD-Q4_K_M de Unsloth, medido con divergencia KL sobre 45 ventanas de 8.192 tokens de respuestas generadas por el propio modelo con modo pensamiento activado.

La licencia es Apache-2.0, la misma que el modelo original. El repositorio ocupa 80,3 GB e incluye multiples variantes de cuantizacion (Q4_K_M, IQ4_XS, IQ2_S), cada una dividida en dos partes: la parte 1 contiene los tensores del modelo y la parte 2 (21,76 GB) contiene la tabla de n-gramas del modelo en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; incluye capa MTP (Multi-Token Prediction) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token (inferido del sufijo "A3B"; no se detalla en la model card) |
| Longitud de contexto | No disponible (la model card muestra ejemplos con -c 16384, pero no declara el maximo soportado) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, IQ2_S (GGUF, con imatrix) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en dos ficheros por variante; parte 2 con tabla n-gram en 8 bits) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) desarrollado por el equipo Qwen. Incluye una capa MTP (Multi-Token Prediction) que en esta cuantizacion se toma sin cambios del GGUF de Unsloth (Apache-2.0). El suffijo "A3B" del nombre indica aproximadamente 3.000 millones de parametros activos por token, frente a los 56.376.690.560 parametros totales del checkpoint. La model card no detalla la distribucion exacta de expertos ni el numero de capas.

El proceso de cuantizacion de MinimaML consiste en redondear los expertos de forma cuidadosa y entrenar las partes pequenas del modelo para imitar al modelo de 16 bits. El entrenamiento de calibracion uso muestras de github-code-clean (ficheros con licencias permisivas), OpenCodeInstruct, OpenCodeReasoning, OpenMathReasoning (NVIDIA, CC BY 4.0), Magicoder-OSS-Instruct, trayectorias SWE-smith y SWE-Gym, UltraChat 200k (MIT), Glaive function calling v2, NuminaMath-CoT (Apache-2.0) y respuestas escritas por el propio Qwen4-35B-A3B a prompts de esos conjuntos. Se eliminaron muestras solapadas con benchmarks comunes. La variante IQ2_S se construye a partir de UD-IQ2_S de Unsloth, volviendo a redondear sus expertos y entrenando las partes pequenas.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo pensamiento (la model card menciona "thinking on" y etiquetas think).
- Razonamiento matematico y cientifico, evaluado con AIME y GPQA en la model card.
- Generacion y razonamiento sobre codigo, evaluado con LiveCodeBench; el conjunto de calibracion incluye datos de codigo e instrucciones.
- Tool calling / function calling: el dataset de calibracion incluye Glaive function calling v2.
- Razonamiento multi-paso y trayectorias de agentes de software: el calibracion incluye trayectorias de SWE-smith y SWE-Gym.
- Decodificacion especulativa mediante la capa MTP (opciones --spec-type draft-mtp y --spec-draft-n-max en llama.cpp).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp estandar.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno como modelo conversational; en un despliegue con llama-server se puede configurar el contexto segun la VRAM disponible (el ejemplo de la model card usa 16.384 tokens) y activar o desactivar el modo pensamiento segun la necesidad de latencia.
- Generacion de codigo en produccion: el modelo se ha calibrado con datos de codigo (github-code-clean, OpenCodeInstruct, OpenCodeReasoning) y soporta tool calling, por lo que puede integrarse en pipelines de asistencia a la programacion o revision de codigo.
- Agentes de software multi-paso: las trayectorias SWE-smith y SWE-Gym usadas en la calibracion lo orientan a tareas de resolucion de incidencias y modificacion de repositorios con razonamiento multi-paso.
- Razonamiento matematico y cientifico: los benchmarks AIME y GPQA de la model card (91,1 y 85,2 en la variante Q4_K_M) indican capacidad para resolver problemas matematicos y cientificos de nivel competitivo.
- Despliegue en hardware consumer: con cuantizacion Q4_K_M (23,59 GB en la parte 1) y -ncmoe 24, la model card reporta ejecucion en una RTX 5080 de 16 GB con 93,1 tok/s de escritura, lo que permite uso interactivo en estaciones de trabajo con una sola GPU.
- Despliegue en entornos con VRAM muy limitada: la variante IQ2_S (14,02 GB en la parte 1) reporta 152,0 tok/s de escritura con -ncmoe 10 en el mismo equipo, adecuada para prototipos o entornos con menos memoria.
- Procesamiento de respuestas largas: en la model card se evalua con respuestas de 4.000 a 32.000 tokens, lo que indica uso viable en tareas de generacion extensa (informes, analisis de codigo largo).

## Benchmarks y rendimiento

Benchmarks del modelo con modo pensamiento activado y limite de 60.000 tokens, mismas preguntas para todos los modelos (datos de la model card):

| Modelo | AIME | GPQA | LiveCodeBench | Media |
|---|---|---|---|---|
| Original, 16 bits | 93,1 | 83,8 | 64,1 | 80,3 |
| MinimaML Q4_K_M | 91,1 | 85,2 | 62,3 | 79,5 |
| Unsloth UD-Q4_K_M | 90,8 | 86,5 | 64,1 | 80,5 |

Metricas de fidelidad y velocidad (RTX 5080 16 GB, llama.cpp b13171, MTP activado, 24 capas de expertos en RAM, contexto de 16K; mediana y rango de 4 ejecuciones intercaladas):

| Fichero | Tamano (parte 1) | KL | Velocidad escritura | Velocidad lectura |
|---|---|---|---|---|
| MinimaML Q4_K_M | 23,59 GB | 0,0367 | 93,1 tok/s [91,9; 93,6] | 696 tok/s [656; 701] |
| Unsloth UD-Q4_K_M | 23,66 GB | 0,0403 | 94,5 tok/s [93,3; 95,3] | 671 tok/s [631; 680] |
| MinimaML IQ4_XS | 20,98 GB | 0,0184 | 100,8 tok/s [100,6; 101,4] | No disponible |
| Unsloth UD-IQ4_XS | 20,52 GB | 0,0236 | 103,0 tok/s [101,5; 104,6] | No disponible |
| MinimaML IQ2_S | 14,02 GB | 0,0617 | 152,0 tok/s [149,7; 152,3] | No disponible |
| Unsloth UD-IQ2_S | 14,02 GB | 0,0673 | 149,0 tok/s [146,8; 150,9] | No disponible |

Notas de la model card: la KL se mide sobre 45 ventanas de 8.192 tokens de respuestas del modelo de 16 bits (codigo, matematicas y texto general, con el mismo peso), texto no usado en entrenamiento. Las variantes IQ4_XS e IQ2_S no se han ejecutado en los benchmarks de AIME/GPQA/LiveCodeBench, por lo que una menor KL no implica todavia mas respuestas correctas. La KL de las variantes pequenas se calculo sobre las 24 respuestas largas mencionadas, tokens 4.000 a 16.000, con otro texto distinto al de la primera tabla, por lo que ambas tablas no son comparables directamente.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 23,59 GB en la parte 1 y 21,76 GB en la parte 2; IQ4_XS, 20,98 GB; IQ2_S, 14,02 GB. La parte 2 es la tabla n-gram en 8 bits.
- GPU recomendadas: no se indican modelos concretos; la model card usa una RTX 5080 de 16 GB como referencia.
- Cabe en GPU consumer: si, con la tecnica -ncmoe que mantiene parte de los expertos en RAM. En RTX 5080 de 16 GB se usan -ncmoe 24 para Q4_K_M, -ncmoe 20 para IQ4_XS y -ncmoe 10 para IQ2_S. Con mas VRAM se recomienda reducir o eliminar -ncmoe.
- Opciones de despliegue: llama.cpp (llama-server) en version b13171 o stock; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API.
- Comando de ejemplo de la model card:
  `llama-server -m Qwen4-35B-A3B-MinimaML-Q4_K_M-00001-of-00002.gguf -ngl 99 -ncmoe 24 -c 16384 --jinja --spec-type draft-mtp --spec-draft-n-max 2`
- Latencia y throughput estimados: en RTX 5080 16 GB con Q4_K_M, 93,1 tok/s de escritura y 696 tok/s de lectura (mediana de 4 ejecuciones); IQ4_XS, 100,8 tok/s de escritura; IQ2_S, 152,0 tok/s de escritura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media AIME/GPQA/LiveCodeBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinimaML Q4_K_M | 56,38B totales (~3B activos) | No disponible | 79,5 | Apache-2.0 | GGUF en HF |
| Unsloth UD-Q4_K_M | 56,38B totales (~3B activos) | No disponible | 80,5 | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B original (16 bits) | 56,38B totales (~3B activos) | No disponible | 80,3 | Apache-2.0 | Original en HF |
| MinimaML IQ4_XS | 56,38B totales (~3B activos) | No disponible | No evaluado en benchmarks | Apache-2.0 | GGUF en HF |
| Unsloth UD-IQ4_XS | 56,38B totales (~3B activos) | No disponible | No evaluado en benchmarks | Apache-2.0 | GGUF en HF |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no aporta analisis especifico, pero la cuantizacion introduce divergencia respecto al modelo de 16 bits (KL de 0,0367 en Q4_K_M), por lo que puede aumentar la tasa de errores en tareas sensibles.
- Las variantes IQ4_XS e IQ2_S no se han evaluado en los benchmarks de AIME, GPQA y LiveCodeBench; una mejor KL no garantiza mas respuestas correctas en esas pruebas.
- Las metricas KL de la primera tabla y de las variantes pequenas se calcularon sobre textos distintos, por lo que no son comparables entre si.
- Las mediciones de velocidad corresponden a una RTX 5080 de 16 GB, llama.cpp b13171 y condiciones concretas (-ncmoe, contexto 16K); en otro hardware o configuracion los valores pueden diferir.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede garantizar el rendimiento en castellano u otros idiomas.
- Longitud de contexto maxima: no disponible; el ejemplo de uso usa 16.384 tokens pero el modelo base podria soportar mas o menos.
- Restricciones de licencia: Apache-2.0 permite uso comercial; nevertheless, el modelo es una version modificada del original de Qwen y la capa MTP proviene del GGUF de Unsloth (Apache-2.0), lo que debe respetarse en redistribuciones.
- Es necesario descargar ambas partes (parte 1 y parte 2) en la misma carpeta y abrir la primera; la parte 2 debe tener el nombre correspondiente para que coincida con la parte 1.
- El repositorio ocupa 80,3 GB, lo que requiere espacio en disco considerable para multiples variantes.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MinimaML/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (base de la variante IQ2_S y origen de la capa MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Web del autor: https://minimaml.com
- Contacto: contact@minimaml.com
