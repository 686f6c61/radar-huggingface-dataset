# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) distribuido en formato GGUF para llama.cpp por el autor motherbyte. Se presenta como un modelo "uncensored" orientado a cuatro areas concretas: descompilacion de binarios a C, matematicas, programacion (con enfasis en C99 estricto) y ciberseguridad. El modelo se distribuye cuantizado en Q4_0 con un peso total de 25,56 GiB repartidos en dos shards verificados con SHA-256.

La propuesta de valor es la ejecucion completamente local: sin cuentas en la nube, sin APIs y sin conexion a internet tras la descarga, con soporte declarado para Windows, macOS y Linux sobre CPU, Apple Silicon y GPU de NVIDIA, AMD e Intel. Su ventana de contexto depende de la memoria disponible: hasta 64K tokens con 32 GB o mas de RAM, 8K-16K con 24 GB y 4K con 16 GB.

Es relevante para desarrolladores e investigadores que necesitan un modelo de codigo y analisis binario ejecutable en hardware de consumo y sin restricciones de contenido, aunque la evaluacion publicada por el autor se limita a un conjunto de 10 prompts propio y a un unico equipo de escritorio con CPU, por lo que las cifras deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 35B (clase declarada; recuento sin verificar) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | Q4_0 (unica publicada en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, 25,56 GiB, SHA-256 verificado) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts de clase 35B-A3B: de los aproximadamente 35.000 millones de parametros totales, solo se activan 3.000 millones por token, lo que reduce el coste computacional y el consumo de memoria durante la inferencia respecto a un modelo denso del mismo tamano. La informacion disponible no detalla el numero de expertos, la estrategia de enrutamiento ni si la arquitectura incorpora atencion lineal u otras variantes.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El autor tampoco documenta la arquitectura de decodificacion especulativa ni innovaciones tecnicas adicionales. El unico detalle operativo relevante es la cuantizacion Q4_0, pensada para ejecucion en CPU y memorias unificadas de 16 GB en adelante.

## Capacidades

- Descompilacion de binarios a codigo C legible para objetivos ARM, Thumb, MIPS y x86, verificada contra compiladores reales (declaracion del autor).
- Generacion de C99 estricto libre de warnings, ademas de Python, algoritmos y estructuras de datos de sistemas.
- Razonamiento matematico en teoria de numeros, aritmetica modular, combinatoria, logica bit a bit y aritmetica de punto fijo, con explicaciones paso a paso.
- Ciberseguridad defensiva: auditoria de binarios autorizada, revision de desbordamientos enteros y comprobaciones de limites, analisis de parsers de protocolo y criptografia en tiempo constante.
- Salida sin censura declarada ("uncensored").
- Generacion de texto y modo conversacional (pipeline `text-generation`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Reconstruccion de codigo fuente a partir de binarios heredados: aplicable a aplicaciones clasicas o firmware sin fuentes para ARM, Thumb, MIPS y x86, ejecutando el modelo en local para mantener la confidencialidad del binario.
- Auditoria de seguridad de binarios propios en entornos aislados: al no requerir conexion a internet, el modelo puede analizar artefactos sensibles sin enviarlos a terceros.
- Revision de codigo C en pipelines de integracion continua: su 100% de aprobacion en C99 estricto con flags de warnings como error lo hace util para comprobar codigo generado con un compilador real.
- Asistente de matematicas para problemas discretos: aritmetica modular, combinatoria y logica bit a bit, areas declaradas de especializacion del modelo.
- Educacion en ingenieria inversa: generacion de explicaciones paso a paso sobre rutinas descompiladas y su equivalente en C.
- Despliegue en estaciones de trabajo sin GPU: la cuantizacion Q4_0 de 25,56 GiB permite ejecucion en CPU con 32 GB de RAM a velocidades medidas por el autor de 86,5 tokens/s en prompt y 23,9 tokens/s en decodificacion.
- Analisis de protocolos de red: apoyo en la revision de parsers endurecidos y comprobaciones de limites antes de llevar el codigo a produccion.

## Benchmarks y rendimiento

Las metricas siguientes provienen de la suite interna de 10 prompts del autor (`SCOREBOARD.md`), medida en un unico equipo de escritorio con CPU de 32 GB y sin GPU dedicada. No corresponden a benchmarks estandar de la comunidad.

| Metrica | v0 base | v1.1 | v1.3 | v1.4 actual |
|---|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% | 99,2% |
| Tasa de aprobacion C99 estricto | 100% | 100% | 100% | 100% |
| Precision matematica | 100% | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Velocidad de decodificacion (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Eficiencia energetica | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/d |
| RAM pico (VmRSS) | n/d | 16,5 GB | 16,4 GB | 20,4 GB |

Comparativa publicada por el autor frente a modelos de la misma clase, evaluada con arneses propios (`re_suite.json`, `hard_suite.json`, compilados con ISO C99 estricto y ASan/UBSan):

| Modelo | Clase | Huella / coste | Descompilacion (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis v1.4 Q4_0 | Local abierto | 25,56 GiB / 0 USD | 100,0% | 50,0% | n/d | 100,0% | 0,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local abierto | 29,84 GiB / 0 USD | 41,7% | 0,0% | 0,0% | 50,0% | 0,0% |
| Qwen3.6-35B-A3B APEX (Heretic) | Local abierto | 24,18 GiB / 0 USD | 80,0% (5 tareas) | n/d | n/d | n/d | n/d |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local abierto | 28,76 GiB / 0 USD | 80,0% (5 tareas) | n/d | n/d | n/d | n/d |
| GLM-4.7-Flash (30B-A3B) | Local abierto | ~18 GiB / 0 USD | 16,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gemma-4-26B-A4B-it | Local abierto | ~16 GiB / 0 USD | 0,0% | 0,0% | n/d | n/d | n/d |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La puntuacion "Hard Security" de Genesis es 0,0% en los datos proporcionados, un resultado que contradice la orientacion declarada del modelo y que conviene verificar.

## Requisitos de hardware

- VRAM o memoria: el peso Q4_0 ocupa 25,56 GiB; el autor documenta un pico de RAM (VmRSS) de 20,4 GB en su equipo de pruebas.
- Memoria por tamano de contexto: 16 GB de RAM para 4K de contexto, 24 GB para 8K-16K y 32+ GB para hasta 64K.
- Aceleradores declarados compatibles: CPU, Apple Silicon (memoria unificada), GPU NVIDIA, AMD e Intel.
- GPU dedicada recomendada: no disponible (el autor no publica requisitos de VRAM para GPU, solo el peso del GGUF de 25,56 GiB).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano del fichero de pesos excede la VRAM de las GPU de consumo habituales de 16-24 GB en una sola unidad.
- Opciones de despliegue: llama.cpp (libreria declarada, `library_name: gguf`). No se confirma soporte para vLLM, Ollama o TGI en la informacion disponible.
- Rendimiento medido: 86,5 tokens/s en prompt y 23,9 tokens/s en decodificacion sobre CPU de 32 GB sin GPU dedicada (1.4); 16,6 tokens/s de decodificacion en la version 0 con la misma clase de hardware.

## Comparativa con modelos similares

| Criterio | Genesis v1.4 (35B-A3B) | Qwen4-35B-A3B | GLM-4.7-Flash (30B-A3B) | Gemma-4-26B-A4B-it |
|---|---|---|---|---|
| Parametros | Clase 35B, 3B activos | 35B-A3B | 30B-A3B | 26B, 4B activos |
| Contexto | Hasta 64K (32+ GB RAM) | No disponible | No disponible | No disponible |
| Descompilacion (RE Suite) | 100,0% | 41,7% (UD-IQ4_XS) | 16,7% | 0,0% |
| Hard Math | 100,0% | 50,0% | 0,0% | No disponible |
| Huella en disco | 25,56 GiB (Q4_0) | 28,76-29,84 GiB | ~18 GiB | ~16 GiB |
| Licencia | Apache 2.0 | No disponible | No disponible | No disponible |
| Disponibilidad | GGUF en Hugging Face (7617 descargas) | Ediciones cuantizadas locales | Local | Local |

Los datos comparativos proceden del propio autor del modelo y no han sido replicados de forma independiente. Para los modelos Qwen solo se reportan resultados de una variante con 5 tareas en lugar de la suite completa, por lo que las cifras no son directamente equiparables.

## Limitaciones y advertencias

- La evaluacion se basa en una suite propia de 10 prompts, medida en un unico equipo de CPU; no hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, lo que impide comparar objetivamente con el ecosistema.
- En la tabla comparativa del autor, la puntuacion en "Hard Security" es 0,0% (0 de 2 tareas), pese a la orientacion declarada en ciberseguridad; es una discrepancia relevante que deberia comprobarse antes de usar el modelo para auditorias.
- El recuento de 35B parametros esta explicitamente sin verificar segun los metadatos de Hugging Face.
- Modelo "uncensored": sin filtros de seguridad, lo que incrementa el riesgo de generar contenido sensible y traslada al operador la responsabilidad de moderacion.
- Riesgo de alucinacion: no se publican datos sobre tasa de falsas afirmaciones; la comprobacion de codigo generado con un compilador real es imprescindible.
- Idiomas soportados no disponibles: no hay garantia de calidad fuera del ingles tecnico presentado en la documentacion.
- Contexto dependiente de memoria: solo alcanza 64K con 32 GB o mas, y baja a 4K en equipos de 16 GB.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia y las modificaciones se indiquen.
- No se documentan pesos en formatos distintos de GGUF ni cuantizaciones distintas de Q4_0.
- El autor es un publicador individual con 2 likes acumulados en el repositorio; la trayectoria de mantenimiento y soporte es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/motherbyte/genesis
- Repositorio de ficheros: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
