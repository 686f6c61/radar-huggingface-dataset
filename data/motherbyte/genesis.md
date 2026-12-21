# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por el usuario `motherbyte` en Hugging Face bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF `Q4_0` (25,56 GiB repartidos en dos shards verificados con SHA-256) y está orientado a ejecución local con llama.cpp en Windows, macOS y Linux, sin dependencia de servicios en la nube. Su foco declarado son cuatro areas: descompilacion de binarios a C, matematicas, programacion en C99/Python y ciberseguridad ofensiva/defensiva autorizada.

El modelo se presenta como una variante "uncensored" de la clase 35B-A3B, es decir, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La model card declara una ventana de contexto de hasta 64K tokens en maquinas con 32 GB o mas de RAM, reduciendose a 8K-16K con 24 GB y a 4K con 16 GB. El repositorio ocupa 59,6 GB en total, aunque el peso cuantizado principal son 25,56 GiB.

Su relevancia actual radica en que combina un perfil de cuantizacion agresivo (Q4_0) con un enfoque muy especializado en tareas de ingenieria inversa y sistemas, un nicho poco cubierto por modelos generalistas. No obstante, la informacion publicada es escasa en aspectos clave (idiomas, datos de entrenamiento, arquitectura interna) y los benchmarks proceden de un suite propio de 10 prompts, no de evaluaciones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | ~35.000 millones (clase 35B-A3B, no verificado) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | Hasta 64K tokens (32+ GB RAM); 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (25,56 GiB en dos shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts de la clase 35B-A3B: activa aproximadamente 3.000 millones de parametros por token sobre un total de unos 35.000 millones. La model card no detalla el numero de expertos, el mecanismo de enrutamiento, la dimension de las cabezas de atencion ni si se usa atencion lineal o sliding-window attention. Tampoco especifica el numero de capas ni el vocabulario.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. La unica referencia tecnica al proceso es que las soluciones C99 se verifican "directamente contra compiladores reales" y se ejecutan contra drivers de test ocultos, lo que sugiere un pipeline de evaluacion automatizada con retroalimentacion de compilador, pero no se describe como parte del entrenamiento. El modelo se etiqueta como "uncensored", sin que se documente la tecnica empleada para eliminar el filtrado de seguridad.

## Capacidades

- Descompilacion de binarios a codigo C legible para las arquitecturas ARM, Thumb, MIPS y x86, con verificacion contra compiladores reales.
- Generacion de codigo C99 estricto y sin warnings, Python, algoritmos y estructuras de datos de sistemas.
- Razonamiento matematico: teoria de numeros, aritmetica modular, combinatoria, logica de bits y problemas de coma fija, con pasos intermedios.
- Ciberseguridad: auditoria de vulnerabilidades en binarios autorizados, revision de desbordamientos de enteros y comprobaciones de limites, parsing de protocolos endurecido y analisis criptografico de tiempo constante.
- Generacion de texto conversacional y modo chat.
- Ejecucion local en CPU, Apple Silicon y GPUs NVIDIA, AMD e Intel.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Ingenieria inversa de binarios legacy: el modelo puede recuperar codigo C a partir de ejecutables compilados para ARM, Thumb, MIPS o x86, util para mantener software cuyo codigo fuente se ha perdido o para analizar firmware de dispositivos.
- Auditoria de seguridad autorizada: revision de codigo y binarios propios en busca de desbordamientos de enteros, errores de comprobacion de limites y fallos en parsers de protocolo, aprovechando su foco declarado en ciberseguridad.
- Generacion de codigo C99 para sistemas embebidos: produce C estricto y sin warnings, adecuado para integrarse en pipelines con `-Wall -Wextra -Werror` y compilacion cruzada.
- Asistencia matematica en contextos tecnicos: resolucion de problemas de aritmetica modular, combinatoria y coma fija con razonamiento paso a paso, util para desarrollo de algoritmos numericos.
- Analisis de criptografia: revision de implementaciones de primitivas criptograficas para detectar patrones de tiempo no constante, con la limitacion de que el modelo no ejecuta pruebas formales.
- Despliegue en entornos aislados: al ejecutarse con llama.cpp sin conexion a internet, encaja en estaciones de trabajo air-gapped donde no se permite enviar codigo a APIs externas.
- Prototipado local en equipos de 16-32 GB: con cuantizacion Q4_0 y 3.000 millones de parametros activos, permite inferencia en CPU o Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados proceden de un suite propio de 10 prompts (`SCOREBOARD.md`), evaluado en una CPU de escritorio con 32 GB de RAM y sin GPU dedicada. No son benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% | 99,2% |
| Tasa de aprobacion C99 estricto | 100% | 100% | 100% | 100% |
| Precision matematica | 100% | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Velocidad de decodificacion (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Eficiencia energetica | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | no disponible |
| RAM pico (VmRSS) | no disponible | 16,5 GB | 16,4 GB | 20,4 GB |

La calidad compuesta pondera C99 (40%), matematicas (20%), honestidad (15%), estilo (15%) y resumen (10%). Cada solucion C99 se compila con flags de warning-as-error y se ejecuta contra drivers de test ocultos.

Comparativa declarada por el autor en su propio arnes (RE Suite, Hard Decomp, Hard Coding, Hard Math, Hard Security):

| Modelo | Clase | Huella | RE Suite | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis v1.4 Q4_0 | Local Open | 25,56 GiB | 83,3% | 0,0% | 0,0% | 100,0% | 50,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB | 41,7% | 0,0% | 0,0% | 50,0% | 0,0% |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB | 80,0% (5 tareas) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB | 80,0% (5 tareas) | no disponible | no disponible | no disponible | no disponible |
| GLM-4.7-Flash (30B-A3B) | Local Open | ~18 GiB | 16,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gemma-4-26B-A4B-it | Local Open | ~16 GiB | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Qwen3-Coder-30B-A3B | Local Open | ~18 GiB | 58,3% | 50,0% | 50,0% | 0,0% | 100,0% |
| Muse Glimmer 1.5 30B (Uncensored, Q4_K_M) | Local Open | ~16 GiB | 33,3% | 0,0% | 0,0% | 0,0% | 0,0% |

Advertencia: estos resultados son autoinformados por el autor, sobre un arnes propio, sin evaluacion independiente ni replicacion externa.

## Requisitos de hardware

- VRAM/RAM estimada: el peso Q4_0 ocupa 25,56 GiB; la model card reporta un pico de 20,4 GB de RAM (VmRSS) en la version v1.4, lo que sugiere que parte de los pesos se mapea desde disco o se gestiona con offload.
- RAM recomendada: 32 GB o mas para contexto de hasta 64K tokens; 24 GB para 8K-16K; 16 GB para 4K.
- GPU recomendadas: no se especifican modelos concretos. La model card menciona soporte para NVIDIA, AMD e Intel, asi como Apple Silicon y CPU.
- Cabe en GPU de consumo: no hay datos confirmados. Con 25,56 GiB de pesos, no cabe completo en GPUs de 24 GB (RTX 4090, RTX 3090) sin offload parcial; si cabria en GPUs de 32 GB o mas (RTX 5090, A6000) siempre que el runtime lo permita.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras herramientas compatibles con GGUF no se mencionan en la model card.
- Latencia y throughput: en CPU de escritorio de 32 GB, 86,5 tok/s en prompt y 23,9 tok/s en decodificacion (v1.4). No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Genesis v1.4 | 35B-A3B (~3B activos) | Hasta 64K | Apache 2.0 | GGUF Q4_0 en HF | Enfoque en descompilacion, C99 y seguridad |
| Qwen3-Coder-30B-A3B | 30B-A3B | no disponible | no disponible | Local Open | Mejor en Hard Coding (50%) y Hard Security (100%) segun el arnes del autor |
| GLM-4.7-Flash | 30B-A3B | no disponible | no disponible | Local Open, ~18 GiB | Peor en RE Suite (16,7%) segun el arnes del autor |
| Gemma-4-26B-A4B-it | 26B-A4B | no disponible | no disponible | Local Open, ~16 GiB | 0% en todas las categorias del arnes del autor |

La comparativa procede integramente de la tabla publicada por el autor; no hay evaluaciones independientes que confirmen estas cifras. Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no se documenta que mecanismo se uso para eliminar el filtrado de seguridad, lo que implica riesgo de generar contenido inapropiado o peligroso sin aviso.
- Riesgo de alucinacion: no se han publicado evaluaciones de honestidad o calibracion fuera del suite propio del autor (15% de peso en honestidad dentro de una metrica compuesta de 10 prompts).
- Evaluacion muy limitada: todos los benchmarks proceden de un suite de 10 prompts disenado por el autor, sin replicacion externa ni benchmarks estandar (MMLU, HumanEval, GSM8K).
- Idiomas no documentados: la model card no especifica que idiomas soporta; no hay garantia de calidad fuera del ingles tecnico.
- Contexto efectivo incierto: la ventana de 64K depende de la RAM disponible y no se documenta si el modelo fue entrenado con esa longitud o si se extrapola.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte ni mantenimiento documentado.
- Un solo like y 4.424 descargas en Hugging Face: proyecto de autor individual sin comunidad ni revision por pares.
- El tag "uncensored" y el foco en ciberseguridad pueden limitar su uso en entornos corporativos con politicas de contenido.
- La model card no documenta el proceso de entrenamiento ni la procedencia de los datos, lo que impide evaluar sesgos o problemas de licencias de datos.

## Enlaces

- Hugging Face: https://huggingface.co/motherbyte/genesis
- Repositorio de archivos: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
