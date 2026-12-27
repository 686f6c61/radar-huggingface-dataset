# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de código abierto y sin censura, publicado por el usuario motherbyte en Hugging Face. Está orientado a tareas de decompilación de binarios, matemáticas, programación en C99 y Python, y ciberseguridad, y se distribuye en formato GGUF Q4_0 (25,56 GiB repartidos en dos shards verificados con SHA-256) para su ejecución local mediante llama.cpp.

La arquitectura es MoE de la clase 35B-A3B, con 3.000 millones de parámetros activos por token, lo que segun el autor permite respuestas rápidas y un uso de memoria contenido en equipos con 16 a 32+ GB de RAM o memoria unificada. La ventana de contexto alcanza hasta 64K tokens en máquinas con 32+ GB de RAM, 8K-16K en 24 GB y 4K en 16 GB.

Es relevante porque propone un modelo local, privado y sin coste de API orientado a ingeniería inversa y auditoría de código, con una política declarada de salidas sin censura y soporte para CPU, Apple Silicon y GPU NVIDIA, AMD e Intel. El repositorio acumula 6.940 descargas y 2 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 35B (clase 35B-A3B, segun el autor; recuento sin verificar) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | Hasta 64K tokens (32+ GB RAM); 8K-16K en 24 GB; 4K en 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (25,56 GiB en dos shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Genesis es un transformer de tipo Mixture-of-Experts de la clase 35B-A3B: el modelo activa únicamente 3.000 millones de parámetros por token en lugar de la red completa, lo que reduce el coste computacional por paso de decodificación. El autor lo distribuye exclusivamente como pesos cuantizados a Q4_0 en formato GGUF, repartidos en dos shards con verificación SHA-256, y con soporte para llama.cpp.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de ajuste. Tampoco se detalla si existe una innovación técnica adicional más allá del diseño MoE. La model card menciona que las soluciones en C99 se compilan con flags estrictos de warnings-as-errors y se ejecutan contra drivers de prueba ocultos, lo que sugiere un pipeline de evaluación propio centrado en verificación funcional, pero no se describe el proceso de entrenamiento.

## Capacidades

- Decompilación de binarios a código C legible para objetivos ARM, Thumb, MIPS y x86, según el autor, verificado contra compiladores reales.
- Generación de código ISO C99 estricto, Python, algoritmos y estructuras de datos de sistemas.
- Razonamiento matemático: teoría de números, aritmética modular, combinatoria, lógica de bits y problemas de punto fijo con pasos intermedios.
- Ciberseguridad: auditoría de vulnerabilidades en binarios autorizada, revisión de overflows de enteros y comprobaciones de límites, parsing de protocolos endurecido y análisis criptográfico de tiempo constante.
- Generación de texto conversacional y modo de razonamiento conciso paso a paso.
- Política declarada de salidas sin censura (uncensored).
- No se indica soporte de tool calling, function calling, agentes o capacidades de visión, audio o multimodalidad en la información disponible.

## Casos de uso

- Decompilación asistida de binarios heredados: el modelo recibe fragmentos de ensamblador o representaciones intermedias de objetivos ARM, Thumb, MIPS o x86 y devuelve código C reconstruido, útil en proyectos de preservación de software y análisis de firmware.
- Auditoría de seguridad de código C en entornos controlados: revisión de código fuente propio para detectar overflows de enteros, problemas de límites de buffers y parsing de protocolos inseguro, con el modelo como primera pasada antes de revisión humana.
- Generación de código C99 en pipelines de desarrollo: el modelo produce código que el autor evalúa compilándolo con flags estrictos de warnings-as-errors, lo que lo hace adecuado para tareas donde la verificación con compilador es automática.
- Resolución de problemas matemáticos de competición o de ingeniería: aritmética modular, combinatoria y punto fijo con explicaciones paso a paso, útil en herramientas de apoyo a la docencia o a validaciones numéricas.
- Asistente local de programación en máquina de desarrollo: al ejecutarse con llama.cpp en CPU o GPU consumer, permite autocompletado y generación de funciones sin conexión a internet ni coste de API.
- Análisis de algoritmos criptográficos: revisión de implementaciones para detectar comparaciones no constantes o patrones vulnerables a ataques de temporización, en contextos de auditoría autorizada.
- Prototipado de parsers de red: generación de parsers en C o Python para formatos de protocolo con comprobaciones explícitas de límites, aprovechando la orientación del modelo a parsing endurecido.

## Benchmarks y rendimiento

La model card publica una tabla de evolución propia evaluada con una suite congelada de 10 prompts sobre una CPU de escritorio con 32 GB de RAM y sin GPU dedicada:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Current |
|---|---|---|---|---|
| Composite Quality | 100,0% | 99,6% | 99,6% | 99,2% |
| Strict C99 Pass Rate | 100% | 100% | 100% | 100% |
| Math Accuracy | 100% | 100% | 100% | 100% |
| Prompt Speed (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Decode Speed (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Energy Efficiency | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| Peak RAM (VmRSS) | n/a | 16,5 GB | 16,4 GB | 20,4 GB |

El autor indica que la puntuación compuesta pondera C99 (40%), Math (20%), Honesty (15%), Style (15%) y Summary (10%), y que cada solución C99 se compila con flags estrictos de warnings-as-errors y se ejecuta contra drivers de prueba ocultos. Se trata de una suite propia de 10 prompts, no de benchmarks estándar como MMLU o HumanEval.

La model card incluye además una comparativa propia contra modelos de la misma clase, con harness propios (`benchmarks/re_suite.json` y `benchmarks/hard_suite.json`, compilados con ISO C99 estricto y ASan/UBSan):

| Modelo | Clase | Huella / coste | Decompilacion (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | Local Open | 25,56 GiB / $0 | 100,0% | 50,0% | n/a | 100,0% | 0,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB / $0 | 41,7% | 0,0% | 0,0% | 50,0% | 0,0% |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB / $0 | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB / $0 | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| GLM-4.7-Flash (30B-A3B) | Local Open | ~18 GiB / $0 | 16,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gemma-4-26B-A4B-it | Local Open | ~16 GiB / $0 | 0,0% | 0,0% | no disponible | no disponible | no disponible |

El autor advierte que en la suite difícil hay dos tareas por columna (los saltos son de 50 puntos), que las filas sin marca son un intento por tarea con hasta 8.192 tokens por respuesta, y que `n/a` significa no medido o demasiadas respuestas cortadas. Los datos de la fila de Gemma-4 están parcialmente truncados en la información disponible.

## Requisitos de hardware

- Huella de pesos: 25,56 GiB en GGUF Q4_0 (dos shards verificados con SHA-256). El repositorio completo ocupa 59,6 GB.
- Memoria RAM recomendada: el autor indica 16 GB a 32+ GB de RAM o memoria unificada. Con 16 GB el contexto máximo es de 4K tokens, con 24 GB de 8K-16K y con 32+ GB hasta 64K.
- Pico de RAM medido por el autor en la evaluación v1.4: 20,4 GB (VmRSS) sobre una CPU de escritorio de 32 GB.
- GPU: el autor declara soporte en Windows, macOS y Linux para CPU, Apple Silicon y GPU NVIDIA, AMD e Intel. No se especifican modelos de GPU concretos ni cifras de VRAM para GPU dedicada en la información disponible.
- En GPU consumer: al tratarse de un modelo de 25,56 GiB en Q4_0, no cabe en tarjetas de 16 GB o 24 GB de VRAM sin offload parcial a RAM; el autor no publica cifras de rendimiento en GPU consumer.
- Opciones de despliegue: llama.cpp (único runtime declarado, dado el formato GGUF). No se mencionan vLLM, Ollama, TGI ni otros.
- Rendimiento declarado en CPU de escritorio de 32 GB: 86,5 tok/s de prompt y 23,9 tok/s de decodificación (v1.4).

## Comparativa con modelos similares

La tabla publicada por el autor compara Genesis con modelos de la misma clase (MoE de aproximadamente 26B a 35B con 3B-4B activos), todos ejecutados localmente con harness propios:

| Aspecto | Genesis v1.4 | Qwen4-35B-A3B | GLM-4.7-Flash (30B-A3B) | Gemma-4-26B-A4B-it |
|---|---|---|---|---|
| Parametros | 35B-A3B | 35B-A3B | 30B-A3B | 26B-A4B |
| Huella GGUF | 25,56 GiB (Q4_0) | 29,84 GiB (UD-IQ4_XS) | ~18 GiB | ~16 GiB |
| Decompilacion (RE Suite) | 100,0% | 41,7% | 16,7% | 0,0% |
| Hard Decomp | 50,0% | 0,0% | 0,0% | 0,0% |
| Hard Math | 100,0% | 50,0% | 0,0% | no disponible |
| Hard Security | 0,0% | 0,0% | 0,0% | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face, GGUF | Hugging Face, GGUF | Hugging Face | Hugging Face |

El autor también incluye dos variantes de Qwen de 35B-A3B (APEX Heretic y Abliterated) con 80,0% en una suite de decompilación de 5 tareas, pero sin datos en las demás columnas. Debe tenerse en cuenta que todas las cifras proceden de suite y harness propios del autor, no de evaluaciones independientes.

## Limitaciones y advertencias

- Las cifras de benchmarks son de una suite propia de 10 prompts y harness del autor, sin evaluación independiente ni benchmarks estándar (MMLU, HumanEval, GSM8K). No son comparables directamente con resultados publicados de terceros.
- En Hard Security el modelo puntúa 0,0% en el harness del autor, igual que el resto de modelos comparados, lo que indica que la tarea es difícil o que el harness no discrimina en ese punto.
- El modelo se declara sin censura (uncensored), lo que implica que no aplica filtros de seguridad en las salidas; en producción conviene añadir capas de moderación y controles de uso.
- Las capacidades de ciberseguridad declaradas se limitan a auditoría autorizada, pero no hay garantía técnica de que el modelo rechace peticiones maliciosas.
- No se han publicado los idiomas soportados ni datos de entrenamiento; se desconoce el comportamiento multilingüe y los sesgos del dataset.
- El recuento de parámetros (35B totales, 3B activos) figura en la model card sin verificar.
- El proceso de decompilación se anuncia verificado contra compiladores reales, pero no se publica la tasa de fallos en binarios reales fuera de la suite de evaluación.
- La cuantización Q4_0 puede degradar la precisión en tareas de razonamiento matemático o de generación de código respecto a pesos de mayor precisión, aunque el autor reporta 100% en Math y C99 en su suite.
- No se indica soporte de tool calling, function calling ni modo agente; conviene no asumirlo sin probarlo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia de los pesos y posibles términos adicionales no reflejados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/motherbyte/genesis
- Archivos del repositorio: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard del autor: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
