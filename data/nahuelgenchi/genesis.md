# nahuelgenchi/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de tipo Mixture-of-Experts publicado por el usuario `nahuelgenchi` en Hugging Face, distribuido en formato GGUF y basado en el modelo `ukisai/Swift-Qwen4-35B-A3B`. Su autor lo presenta como un modelo abierto y sin censura orientado a descompilación de binarios, matemáticas, programación y ciberseguridad ofensiva y defensiva. La model card del autor apunta a un repositorio alternativo (`motherbyte/genesis`), lo que introduce cautela sobre la trazabilidad del artefacto publicado.

La arquitectura declarada es MoE de la clase 35B-A3B, con 3.000 millones de parámetros activos por token, lo que permite ejecución local en CPU, Apple Silicon y GPU de consumo con 16 a 32 GB de memoria o memoria unificada. El peso principal es un GGUF `Q4_0` de 25,56 GiB repartido en dos shards con verificación SHA-256, y la ventana de contexto declarada llega hasta 64K tokens con 32 GB de RAM (8K-16K con 24 GB y 4K con 16 GB).

Es relevante porque propone un caso de uso poco cubierto en modelos abiertos —recuperación de código C a partir de binarios y análisis de vulnerabilidades en entornos locales sin conexión—, con un harness de evaluación propio que compila y ejecuta cada solución en C99 estricto. Conviene advertir que los benchmarks son autoinformados por el autor, no verificados de forma independiente, y que el modelo cuenta con pocas señales de validación externa (2 likes y 7.583 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 35B (dato declarado por el autor; el recuento no está verificado en Hugging Face) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF `Q4_0` (25,56 GiB en dos shards); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | `ukisai/Swift-Qwen4-35B-A3B` |
| Tamaño del repositorio | 59,6 GB |
| Pipeline | text-generation |
| Librería | gguf |

## Arquitectura y entrenamiento

Genesis se presenta como un modelo MoE de la clase 35B-A3B, es decir, con 35.000 millones de parámetros totales y 3.000 millones activados por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso equivalente y hace viable su ejecución en memoria de 16 a 32 GB. Está derivado del modelo `ukisai/Swift-Qwen4-35B-A3B`, por lo que hereda la arquitectura transformer MoE propia de la familia Qwen4, aunque la información proporcionada no detalla el número de expertos, el diseño de atención, la longitud de entrenamiento ni la ventana de contexto nativa.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, las técnicas de alineación empleadas (RLHF, DPO, SFT) ni el procedimiento de ajuste que llevó desde el modelo base hasta Genesis. La model card sí detalla el sistema de evaluación: un conjunto congelado de 10 prompts (`SCOREBOARD.md`) con compilación en C99 estricto con advertencias tratadas como errores y ejecución contra drivers de test ocultos, además de una suite de descompilación (`benchmarks/re_suite.json`) y una suite de tareas difíciles (`benchmarks/hard_suite.json`) compiladas con ASan/UBSan. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Descompilación de binarios hacia C legible, con soporte declarado para objetivos ARM, Thumb, MIPS y x86 y verificación frente a compiladores reales.
- Generación de código en ISO C99 estricto sin advertencias, además de Python y estructuras de datos de sistemas y algoritmos.
- Matemáticas: teoría de números, aritmética modular, combinatoria, lógica de bits y aritmética de punto fijo con razonamiento paso a paso.
- Ciberseguridad: auditoría de vulnerabilidades en binarios autorizados, revisión de desbordamientos de enteros y comprobaciones de límites, análisis de criptografía de tiempo constante y parseo de protocolos endurecido.
- Salida sin censura (política "uncensored" declarada por el autor).
- Ejecución totalmente local, sin cuentas en la nube, sin cuotas de API y sin conexión a Internet tras la descarga.
- Compatibilidad con llama.cpp en Windows, macOS y Linux, sobre CPU, Apple Silicon, GPU NVIDIA, AMD e Intel.
- Soporte de tool calling, function calling, agentes o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Descompilación de binarios propietarios o antiguos: el modelo convierte fragmentos de código ensamblado de ARM, Thumb, MIPS o x86 en C legible, útil para proyectos de preservación de software o análisis de compatibilidad de binarios heredados.
- Análisis de vulnerabilidades en auditorías autorizadas: revisa código C propio o de terceros con permiso, señalando desbordamientos de enteros, faltas de comprobación de límites y parseos de protocolo inseguros, con el modelo ejecutándose en local para no exponer código confidencial.
- Generación de código C99 en producción: produce módulos estrictos, sin advertencias con `-Werror`, integrables en pipelines de compilación y test automatizados; el harness del autor compila y ejecuta cada propuesta, lo que facilita la verificación automática.
- Asistencia en tareas de matemáticas discretas: resuelve problemas de aritmética modular, combinatoria y lógica de bits con desarrollo paso a paso, adecuado para ejercicios de oposición, documentación técnica o verificación de fórmulas.
- Revisión de implementaciones criptográficas: analiza si rutinas de comparación o verificación de etiquetas están escritas en tiempo constante, un caso recurrente en revisión de código de seguridad.
- Procesamiento local de datos sensibles: al ejecutarse sin conexión en equipos con 16-32 GB de RAM, permite trabajar con código o binarios sujetos a confidencialidad sin enviarlos a servicios en la nube.
- Educación y formación en ingeniería inversa: puede usarse como apoyo para explicar instrucciones y reconstruir la lógica de funciones pequeñas, siempre que se respete la legalidad y los términos de la ingeniería inversa aplicables.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y están medidos en un único equipo de escritorio con 32 GB de RAM y CPU, sin GPU discreta. No son resultados verificados de forma independiente.

Suite propia del autor (conjunto congelado de 10 prompts, `SCOREBOARD.md`):

| Métrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% | 99,2% |
| Tasa de aprobación C99 estricto | 100% | 100% | 100% | 100% |
| Precisión matemática | 100% | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Velocidad de decodificación (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Eficiencia energética | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| RAM máxima (VmRSS) | n/a | 16,5 GB | 16,4 GB | 20,4 GB |

La métrica de calidad compuesta pondera C99 (40%), matemáticas (20%), honestidad (15%), estilo (15%) y resumen (10%).

Comparativa declarada por el autor frente a modelos abiertos locales:

| Modelo | Clase | Huella / coste | Descompilación (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | Local abierto | 25,56 GiB / 0 $ | 100,0% | 50,0% | n/a | 100,0% | 0,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local abierto | 29,84 GiB / 0 $ | 41,7% | 0,0% | 0,0% | 50,0% | 0,0% |
| Qwen3.6-35B-A3B APEX (Heretic) | Local abierto | 24,18 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local abierto | 28,76 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| GLM-4.7-Flash (30B-A3B) | Local abierto | ~18 GiB / 0 $ | 16,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gemma-4-26B-A4B-it | Local abierto | ~16 GiB / 0 $ | 0,0% | 0,0% | — | — | — |

Los propios datos del autor muestran 0,0% en la tarea de seguridad difícil y un 50,0% en descompilación difícil, y dejan Coding como "n/a".

## Requisitos de hardware

- VRAM/RAM: el GGUF `Q4_0` ocupa 25,56 GiB en disco y el autor reporta un pico de 20,4 GB de RSS en la última versión, ejecutando en CPU. Se recomienda un mínimo de 32 GB de RAM o memoria unificada para el contexto completo de 64K.
- Ventana de contexto según memoria: 4K con 16 GB, 8K-16K con 24 GB, hasta 64K con 32+ GB.
- GPU: la model card declara soporte para NVIDIA, AMD e Intel, además de Apple Silicon y CPU, pero no se detallan modelos concretos ni VRAM recomendada por GPU.
- GPU de consumo: la información disponible no confirma el encaje en tarjetas concretas de consumo; con 25,56 GiB de pesos en Q4_0, encaja de forma ajustada en GPU de 32 GB y requeriría cuantizaciones más agresivas (no documentadas) para tarjetas de 16-24 GB.
- Despliegue: llama.cpp es la vía documentada (repositorio con librería `gguf`). No se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 86,5 tok/s de prompt y 23,9 tok/s de decodificación en CPU con 32 GB de RAM y 20,4 GB de RSS. No se publican datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado (RE Suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | 35B MoE, 3B activos | Hasta 64K | 100,0% | Apache 2.0 | GGUF en Hugging Face, 7.583 descargas |
| Qwen4-35B-A3B (UD-IQ4_XS) | 35B MoE, 3B activos | No disponible | 41,7% | No disponible en la información | GGUF local |
| Qwen3.6-35B-A3B APEX (Heretic) | 35B MoE, 3B activos | No disponible | 80,0% (5 tareas) | No disponible en la información | GGUF local |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | 35B MoE, 3B activos | No disponible | 80,0% (5 tareas) | No disponible en la información | GGUF local |
| GLM-4.7-Flash (30B-A3B) | 30B MoE, 3B activos | No disponible | 16,7% | No disponible en la información | GGUF local |
| Gemma-4-26B-A4B-it | 26B MoE, 4B activos | No disponible | 0,0% | No disponible en la información | GGUF local |

Las puntuaciones son las declaradas por el autor de Genesis en su propia model card, obtenidas con su propio harness (`benchmarks/re_suite.json` y `benchmarks/hard_suite.json`). No hay resultados independientes para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Los benchmarks son autoinformados pelo autor del modelo, sin verificación independiente, y el propio harness tiene solo 10 prompts y dos tareas por columna en la suite difícil, lo que da poca potencia estadística (cada puntuación se mueve en pasos de 50 puntos).
- El resultado de seguridad dura es 0,0% en la tabla del autor; la utilidad del modelo en auditoría de vulnerabilidades está por tanto poco respaldada empíricamente.
- La celda de Hard Coding figura como "n/a" en los resultados del propio autor.
- No se documentan datos de entrenamiento, alineación ni sesgos; el modelo declara política de salida sin censura, lo que aumenta el riesgo de contenido inapropiado en producción y exige filtrado propio.
- Riesgo de alucinación no cuantificado: no hay evaluación de veracidad independiente y la métrica de honestidad del autor supone solo el 15% de la puntuación compuesta.
- Idiomas soportados: no disponible; la ausencia de evaluación multilingüe desaconseja su uso en castellano u otros idiomas sin comprobación previa.
- La licencia es Apache 2.0, permisiva para uso comercial, pero el modelo base es `ukisai/Swift-Qwen4-35B-A3B` y no se proporciona prueba del cumplimiento de las condiciones de ese modelo base ni de los datos de entrenamiento subyacentes.
- Discrepancia de trazabilidad: el ID consultado es `nahuelgenchi/genesis`, mientras que la model card enlaza al repositorio `motherbyte/genesis`, con dos embeddings. Hay que verificar de quién son los pesos que se descargan. El repositorio ocupa 59,6 GB frente a los 25,56 GiB de un GGUF Q4_0, lo que sugiere artefactos adicionales no descritos.
- El recuento de parámetros no está verificado en Hugging Face, por lo que el tamaño real de 35B y de 3B activos proviene sólo de la documentación del autor.
- No se documentan cuantizaciones más allá de `Q4_0`, lo que restringe el despliegue en equipos con menos de 32 GB.
- Los casos de ingeniería inversa deben ejecutarse solo sobre código y binarios para los que se tenga autorización legal expresa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Model card y pesos referenciados por el autor: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard de evaluación del autor: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia referenciada en la model card: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
