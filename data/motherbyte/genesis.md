# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario motherbyte en Hugging Face, orientado a descompilación de binarios, matemáticas, programación en C99 y ciberseguridad. Se distribuye exclusivamente en formato GGUF cuantizado en Q4_0, en dos shards verificados con SHA-256 que suman 25,56 GiB, y está pensado para ejecutarse de forma local y privada en Windows, macOS y Linux sobre CPU, Apple Silicon y GPU de NVIDIA, AMD o Intel.

La arquitectura es de tipo MoE con 56.376.690.560 parámetros totales según los metadatos del Hub y 3.000 millones de parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La ventana de contexto anunciada llega hasta 64K tokens en máquinas con 32 GB o más de RAM, se reduce a 8K-16K con 24 GB y a 4K con 16 GB. La licencia es Apache 2.0 y el modelo se presenta como "uncensored", es decir, sin filtros de contenido en las salidas.

Su relevancia actual radica en que cubre un nicho poco habitual entre los modelos abiertos: la recuperación de código C legible a partir de binarios compilados para ARM, Thumb, MIPS y x86, con verificación frente a compiladores reales. El repositorio acumula 2.427 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 64K tokens (32+ GB RAM); 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (25,56 GiB en dos shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts en la que, por cada token generado, se activan únicamente 3.000 millones de parámetros de un total de 56.376.690.560. Este diseño permite mantener un consumo de memoria y una latencia propios de un modelo de 3B activos mientras se dispone de la capacidad de representación de un modelo de 56B. El autor no detalla en la model card el número de expertos, la política de enrutamiento ni la estructura exacta de las capas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras formas de ajuste por preferencias. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card sí indica que las soluciones en C99 se verifican compilándolas con flags estrictos de warning-as-error y ejecutándolas contra drivers de test ocultos, lo que sugiere un pipeline de evaluación automatizado, aunque no se describe el proceso de entrenamiento que lo acompaña.

## Capacidades

- Descompilación de binarios a código C legible para ARM, Thumb, MIPS y x86, incluyendo archivos de juegos clásicos.
- Generación de código ISO C99 estricto y sin warnings, además de Python, algoritmos y estructuras de datos de sistemas.
- Razonamiento matemático: teoría de números, aritmética modular, combinatoria, lógica de bits y problemas de punto fijo, con explicaciones paso a paso.
- Ciberseguridad defensiva: auditoría de vulnerabilidades en binarios autorizados, revisión de desbordamientos de enteros y comprobaciones de límites, parseo de protocolos endurecido y análisis criptográfico en tiempo constante.
- Generación de texto conversacional y resúmenes.
- Ejecución local sin conexión a internet, sin cuentas en la nube y sin costes de API.
- Salidas sin censura ("uncensored"), lo que implica ausencia de filtros de contenido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Descompilación de firmware y binarios heredados: el modelo convierte binarios ARM, Thumb, MIPS y x86 en C legible, lo que resulta útil para mantener software cuyo código fuente se ha perdido o para analizar dispositivos embebidos en auditorías autorizadas.
- Análisis de seguridad ofensiva y defensiva en entornos controlados: revisión de desbordamientos de enteros, comprobaciones de límites y parseo de protocolos, con la ventaja de que el modelo se ejecuta en local y no envía código propietario a servicios externos.
- Generación de código C99 en pipelines de sistemas embebidos: produce código estricto y verificable, adecuado para integrarse en flujos donde el compilador actúa como validador automático con flags de warning-as-error.
- Asistencia matemática en investigación aplicada: resolución de problemas de aritmética modular, combinatoria y punto fijo con razonamiento paso a paso, útil para prototipado de algoritmos numéricos.
- Análisis criptográfico en tiempo constante: revisión de implementaciones para detectar ramificaciones dependientes de secretos, un caso frecuente en auditorías de bibliotecas criptográficas.
- Despliegue en estaciones de trabajo sin GPU dedicada: con 16,4 GB de RAM pico y 16,6 tok/s de decodificación en CPU, es viable en portátiles y equipos de escritorio modestos para tareas de desarrollo offline.
- Procesamiento de documentación técnica y resúmenes: la ventana de hasta 64K tokens permite resumir manuales, especificaciones de protocolos o informes de análisis extensos en máquinas con 32 GB o más de memoria.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de una suite congelada de 10 prompts evaluada en un escritorio con CPU de 32 GB y sin GPU discreta. La métrica compuesta pondera C99 (40%), matemáticas (20%), honestidad (15%), estilo (15%) y resumen (10%). Cada solución C99 se compila con flags estrictos de warning-as-error y se ejecuta contra drivers de test ocultos.

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Current |
|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% |
| Tasa de aprobación C99 estricto | 100% | 100% | 100% |
| Precisión matemática | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s |
| Velocidad de decodificación (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s |
| Eficiencia energética | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok |
| RAM pico (VmRSS) | n/a | 16,5 GB | 16,4 GB |

Comparativa en arneses propios (RE Suite, Hard Decomp, Hard Coding, Hard Math, Hard Security), compilados con ISO C99 estricto y ASan/UBSan:

| Modelo | Clase | Huella / coste | Descompilación (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1, Q4_0) | Local abierto | 25,56 GiB / 0 $ | 83,3% | 0,0% | 0,0% | 100,0% | 50,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local abierto | 29,84 GiB / 0 $ | 58,3% | n/a | n/a | n/a | n/a |
| Qwen3.6-35B-A3B APEX (Heretic) | Local abierto | 24,18 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local abierto | 28,76 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| DeepSeek-V4.1-Flash-1214 (referencia cloud) | Cloud | API (0,15 $/0,60 $ por 1M) | 83,3% | 50,0% | 50,0% | 100,0% | 50,0% |

La model card menciona además arneses públicos reproducibles (Decompile-Eval sobre el subconjunto ejecutable O2 de `albertan017/LLM4Decompile`, `benchmarks/cwe_patch_suite.json` bajo ASan/UBSan y MATH-500), pero la información disponible se interrumpe antes de mostrar los resultados de esa tabla.

## Requisitos de hardware

- VRAM/RAM estimada: 25,56 GiB para los pesos en Q4_0; pico de 16,4 GB de VmRSS medido en CPU durante la evaluación del autor.
- Contexto según memoria: hasta 64K tokens con 32 GB o más de RAM; 8K-16K con 24 GB; 4K con 16 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con CPU, Apple Silicon y GPU de NVIDIA, AMD e Intel.
- Cabe en GPU de consumo: no disponible como afirmación explícita; con 25,56 GiB de pesos, encajaría en tarjetas con 32 GB de VRAM o más, pero no se documenta prueba alguna.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en CPU de 32 GB, 43,6 tok/s en prompt y 16,6 tok/s en decodificación, con 5,165 J/tok de eficiencia energética.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Descompilación (RE Suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis (v1, Q4_0) | 56,4B totales / 3B activos | Hasta 64K | 83,3% | Apache 2.0 | GGUF local |
| Qwen4-35B-A3B (UD-IQ4_XS) | Clase 35B-A3B | No disponible | 58,3% | No disponible | GGUF local |
| Qwen3.6-35B-A3B APEX (Heretic) | Clase 35B-A3B | No disponible | 80,0% (5 tareas) | No disponible | GGUF local |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Clase 35B-A3B | No disponible | 80,0% (5 tareas) | No disponible | GGUF local |
| DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | 83,3% | No disponible | API cloud |

Genesis iguala a la referencia cloud DeepSeek-V4.1-Flash-1214 en la RE Suite (83,3%) y supera a las variantes locales de Qwen en esa misma prueba, aunque con un tamaño en disco ligeramente menor que Qwen4-35B-A3B UD-IQ4_XS (25,56 GiB frente a 29,84 GiB). En Hard Decomp, Hard Coding y Hard Security, Genesis obtiene 0,0%, 0,0% y 50,0% respectivamente, por debajo de DeepSeek en las dos primeras (50,0% cada una) e igual en la tercera. Las celdas no medidas de los modelos Qwen aparecen como n/a.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento no está descrito, por lo que no es posible evaluar su composición.
- Riesgo de alucinación: los resultados en Hard Decomp y Hard Coding son 0,0% en el arnés del autor, lo que indica que el modelo falla en tareas de descompilación y programación de dificultad alta; conviene validar sus salidas con compiladores y tests.
- Limitaciones de contexto e idioma: no se especifican los idiomas soportados; el foco declarado es C99, Python y matemáticas, sin mención a otros idiomas naturales. El contexto efectivo depende de la RAM disponible (4K con 16 GB).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como "uncensored", sin filtros de contenido, lo que traslada al operador la responsabilidad sobre las salidas.
- Caveats para producción: los benchmarks provienen de una suite de 10 prompts en CPU, no de evaluaciones independientes; la tabla pública de Decompile-Eval, CWE-Patch y MATH-500 aparece incompleta en la información disponible. El repositorio tiene 1 like y 2.427 descargas, con una fecha de actualización de diciembre de 2026, lo que sugiere un proyecto reciente y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/motherbyte/genesis
- Árbol de archivos: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Arnés público LLM4Decompile: https://huggingface.co/albertan017/LLM4Decompile
- Dataset MATH-500: https://huggingface.co/HuggingFaceH4/MATH-500
