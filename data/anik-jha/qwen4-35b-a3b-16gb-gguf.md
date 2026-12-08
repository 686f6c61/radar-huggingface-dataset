# anik-jha/Qwen4-35B-A3B-16GB-GGUF

## Resumen

Qwen4-35B-A3B-16GB-GGUF es una compilación GGUF derivada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El autor de esta ficha, anik-jha, aplica una poda selectiva de expertos mediante la técnica REAP para reducir el peso del modelo desde 23,0 GB hasta 12,5 GB, permitiendo su ejecución en una GPU de 16 GB con contexto de 32K y un consumo medido de 13,1 GB de memoria gráfica. El modelo base es un MoE con 256 expertos por capa del que se activan 8 por token; esta versión conserva los 128 expertos más relevantes de cada capa y elimina el resto.

La motivación del proyecto es hacer viable un modelo de razonamiento y código de gran tamaño en hardware de consumo. Frente a la alternativa de re-cuantizar a menor precisión, el autor mantiene los pesos 4-bit originales del archivo UD-Q4_K_XL de unsloth sin modificar, de modo que los 881 tensores restantes son copias byte a byte. La contrapartida es una pérdida modesta en tareas de código, cuantificada en la model card mediante LiveCodeBench, HumanEval+ y MBPP+.

El modelo conserva el soporte de razonamiento previo a la respuesta (thinking mode) del Qwen4 original, pero elimina el bloque de predicción multi-token y no incluye archivo mmproj, por lo que esta compilación es exclusivamente de texto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 256 expertos por capa, 8 activos por token, un experto compartido por capa |
| Parametros totales | 18.920.993.920 (dato real del safetensors del modelo base) |
| Parametros activos | 8 de 128 expertos por capa tras la poda (8 de 256 en el modelo original) |
| Longitud de contexto | Hasta 128K segun la model card (32K y 128K medidos en memoria) |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, pesos sin re-cuantizar); cache de contexto en q8_0; tabla n-gram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram auxiliar en archivo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 sub-redes por capa de las que se activan 8 por token, más un experto compartido que procesa todos los tokens. Esta compilación no reentrena ni re-cuantiza: parte del archivo 4-bit UD-Q4_K_XL de unsloth y aplica poda de expertos mediante REAP (método descrito en el paper arXiv:2607.16721, "Half the Experts, All the Code"). Para seleccionar qué expertos conservar se procesaron 3,10 millones de tokens con la siguiente composición: 35 % instrucciones de código, 30 % chat general, 17 % registros de sesiones de agentes de código y 17 % llamadas a funciones, todo en el formato de chat propio de Qwen4.

Cada experto recibió una puntuación REAP basada en la proporción de atención que el modelo le asignaba en los tokens para los que fue seleccionado, ponderada por el tamaño de su salida y promediada. Se conservaron los 128 expertos mejor puntuados de cada capa (llama.cpp exige el mismo número por capa). El autor verificó que los 881 tensores restantes coinciden con el archivo original y que el ranking es estable: la correlación de rangos entre mitades del corpus de calibración es 0,987 en una capa típica y 0,963 en la menos estable. Se eliminó el bloque de predicción multi-token y no se incluye proyector multimodal.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder por defecto (thinking mode), con las etiquetas think propias de Qwen4.
- Generación de código: evaluado en LiveCodeBench, HumanEval+ y MBPP+ con resultados cuantificados en la model card.
- Llamadas a funciones y tool calling: parte del corpus de calibración (17 %) incluyó ejemplos de function calling, aunque la model card advierte que esta capacidad no se midió tras la poda.
- Uso agéntico: el 17 % del corpus de selección provino de registros de sesiones de agentes de código.
- Contexto largo: soporta hasta 128K tokens, con consumo medido de 14,7 GB a esa longitud en esta compilación.
- Multilingüismo: no disponible (los idiomas no se declaran y la model card advierte que otras lenguas pueden degradarse más que el código).
- Capacidades multimodales: no disponibles; esta compilación es solo texto, sin archivo mmproj.

## Casos de uso

- Asistencia de código en GPU de 16 GB: un desarrollador puede ejecutar el modelo en local con llama-server y 32K de contexto usando 13,1 GB de VRAM, lo que permite autocompletado, refactorización y explicación de código sin depender de la nube.
- Agentes de programación en estación de trabajo: el modelo conserva el formato de chat de Qwen4 y admite plantillas Jinja (--jinja), por lo que puede integrarse en bucles agénticos que editan ficheros y ejecutan tests en local.
- Generación de tests unitarios en CI: con tool calling y contexto de 32K, puede recibir el diff de un pull request y proponer pruebas, ejecutándose en un runner con GPU consumer.
- Prototipado de razonamiento matemático y algorítmico: el thinking mode permite resolver problemas de competición (LiveCodeBench mide exactamente esto) antes de emitir la respuesta final.
- Evaluación e investigación sobre poda de expertos: los archivos selections/ y eval/provenance.json permiten reproducir el experimento REAP y comparar el impacto de la poda en distintas tareas.
- Despliegue en entornos con memoria unificada: medido en una NVIDIA DGX Spark, donde CPU y GPU comparten pool de memoria, el modelo cabe holgadamente y deja espacio para el sistema.
- Servicio de chat multi-turno de propósito general: aunque el autor advierte que el conocimiento general puede degradarse más que el código, el modelo sigue siendo utilizable para conversación con contexto largo en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando esta compilación podada con el archivo UD-Q4_K_XL sin podar de unsloth:

| Benchmark | UD-Q4_K_XL (sin podar) | Esta compilacion | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas) | 114 | 108 | -5 puntos (IC 95 %: -12 a +2) |
| HumanEval+ (164 problemas) | 150 | 146 | -2 puntos (IC 95 %: -7 a +2) |
| MBPP+ (378 problemas) | 271 | 278 | +2 puntos (IC 95 %: -2 a +6) |

Detalles de evaluación: LiveCodeBench usó el prompt, la extracción de respuesta y el grader propios del benchmark sobre 130 problemas fáciles y medios de sus tres primeras releases, con 16 peticiones paralelas, las mismas opciones de muestreo del comando de ejecución y hasta 32.768 tokens por respuesta. HumanEval+ y MBPP+ se puntuaron con EvalPlus. Se realizó una única ejecución por problema y modelo; los intervalos reflejan variabilidad por conjunto de problemas, no por regeneración.

## Requisitos de hardware

- VRAM estimada: 13,1 GB con contexto de 32K y caché en q8_0; 14,7 GB con contexto de 128K. Sin caché de 8 bits, el consumo a 32K sube a 13,4 GB.
- Fichero del modelo: 12,5 GB (la lista de Hugging Face muestra 13,39 GB por usar base 1000).
- Fichero de tabla n-gram: 10,7 GB que permanecen en disco mediante mmap y no ocupan VRAM; el proceso servidor usó 0,9 GB de RAM más la caché de fichero del sistema operativo.
- GPU: cabe en tarjetas de 16 GB; medido en una NVIDIA DGX Spark con memoria unificada CPU/GPU. No se han publicado mediciones en GPU discretas de 16 GB con pool separado.
- GPU consumer: sí, cualquier tarjeta con 16 GB o más de VRAM.
- Despliegue: llama.cpp (builds con soporte Qwen4, PR #33626 fusionado el 2026-12-03; verificado con el commit a274a3948 sin modificar). No se mencionan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta compilacion (REAP50) | 18,9B totales, 8 expertos activos de 128 por capa | 128K | LCB 108/130, HE+ 146/164, MBPP+ 278/378 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-Q4_K_XL (sin podar) | 18,9B totales, 8 expertos activos de 256 por capa | 128K | LCB 114/130, HE+ 150/164, MBPP+ 271/378 | Apache 2.0 | GGUF en HF (unsloth) |
| Qwen4-35B-A3B original (safetensors) | 18,9B totales | 128K | no disponible en esta informacion | Apache 2.0 | HF |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda degrada el rendimiento en código: -5 puntos en LiveCodeBench y -2 en HumanEval+, con intervalos que incluyen tanto mejoras como empeoramientos en algunos benchmarks.
- El autor advierte explícitamente que el código agéntico, las llamadas a herramientas, el contexto largo, la entrada de imagen, el conocimiento general y otros idiomas no se midieron y pueden degradarse más que el código.
- Esta compilación es solo texto: no incluye archivo mmproj ni bloque de predicción multi-token, por lo que no se beneficia del speed-up opcional --spec-type draft-mtp de llama.cpp.
- Requiere un build de llama.cpp con soporte Qwen4 y el fichero de tabla n-gram: sin --ple el modelo no arranca.
- La memoria se midió en una DGX Spark con memoria unificada; el comportamiento en GPU discretas de 16 GB puede diferir.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la model card no aborda sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del modelo Qwen4 original.
- El corpus de calibración está sesgado hacia código (52 % entre instrucciones y sesiones de agentes), lo que puede penalizar tareas de conocimiento general más que las de programación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del método REAP: https://arxiv.org/abs/2607.16721
- Pull request de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo UD-Q4_K_XL de unsloth (referenciado en la model card): no disponible como enlace directo en la información proporcionada
