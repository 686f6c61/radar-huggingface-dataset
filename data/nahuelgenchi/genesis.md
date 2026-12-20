# nahuelgenchi/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario nahuelgenchi, derivado del modelo base `ukisai/Swift-Qwen4-35B-A3B`. Se distribuye unicamente en formato GGUF cuantizado en Q4_0 (25,56 GiB repartidos en dos shards verificados con SHA-256) y esta orientado a tareas de decompilacion de binarios a C99, matematicas, programacion de sistemas y auditoria de seguridad. El autor lo presenta como un modelo "uncensored" ejecutable de forma local en Windows, macOS y Linux sobre CPU, Apple Silicon y GPUs NVIDIA, AMD e Intel.

La propuesta de valor es el despliegue completamente local sin dependencia de la nube: con 3.000 millones de parametros activos por token, el modelo esta pensado para maquinas con 16-32 GB de RAM o memoria unificada, con una ventana de contexto que escala segun la memoria disponible (4K en 16 GB, 8K-16K en 24 GB y hasta 64K en 32+ GB). El repositorio ocupa 59,6 GB en total y acumula 3.003 descargas y 1 like en el momento de la consulta.

Conviene senalar que la model card contiene afirmaciones dificilmente verificables (porcentajes de "Composite Quality" superiores al 99% en versiones anteriores, etiquetas de decompilacion de arquitecturas ARM/Thumb/MIPS/x86) y que la propia tabla de benchmarks muestra una caida notable de calidad en la version actual (v1.4) frente a versiones previas. Los datos de parametros y contexto proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B, segun la model card) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el autor indica clase 35B-A3B) |
| Parametros activos | 3.000 millones por token (segun la model card) |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (25,56 GiB en dos shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts en la que, segun el autor, solo se activan 3.000 millones de parametros por token, lo que reduce el coste computacional y la huella de memoria frente a un modelo denso de tamano equivalente. El modelo base declarado es `ukisai/Swift-Qwen4-35B-A3B`, por lo que la arquitectura subyacente corresponde a la familia Qwen4 en su variante MoE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otra alineacion posterior.

La model card menciona que las soluciones C99 generadas se verifican compilando con flags estrictos de advertencia como error y ejecutandolas contra drivers de test ocultos, lo que sugiere un proceso de evaluacion orientado a compilabilidad, aunque no se detalla si ese bucle de verificacion se utilizo tambien durante el entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo se comercializa como "uncensored", es decir, sin las capas habituales de rechazo de peticiones, lo que es relevante tanto para casos de uso de seguridad ofensiva autorizada como para el riesgo de generar contenido inapropiado.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso en dominios tecnicos.
- Decompilacion de binarios a codigo C legible, con soporte declarado para objetivos ARM, Thumb, MIPS y x86.
- Programacion en C99 estricto (sin warnings), Python, algoritmos y estructuras de datos de sistemas.
- Matematicas: teoria de numeros, aritmetica modular, combinatoria, logica bit a bit y problemas de punto fijo.
- Ciberseguridad: auditoria de vulnerabilidades en binarios, revision de desbordamientos de enteros y comprobaciones de limites, parsing de protocolos endurecido y analisis criptografico en tiempo constante.
- Ejecucion local sin conexion a internet tras la descarga, en CPU y GPU.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Decompilacion asistida de binarios heredados: el modelo puede recibir un listado de ensamblador o pseudocodigo de un binario ARM o x86 y devolver una propuesta de C99 compilable, util para recuperar codigo fuente de software antiguo sin documentacion. La verificacion con compilador es imprescindible porque el modelo puede producir codigo sintacticamente valido pero semanticamente incorrecto.
- Auditoria de seguridad autorizada: revision de funciones concretas en busca de desbordamientos de enteros, errores de limites de buffer o comparaciones no constantes en rutinas criptograficas, como primera pasada antes de una revision manual.
- Generacion de codigo C de sistemas en entornos con requisitos de privacidad: al ejecutarse en local sin API, es adecuado para equipos que no pueden enviar codigo propietario a servicios en la nube.
- Asistencia en problemas matematicos discretos: resolucion de ejercicios de aritmetica modular, combinatoria y logica bit a bit con explicaciones paso a paso, util como apoyo en docencia o en validacion de algoritmos.
- Analisis de archivos de juegos clasicos: la model card menciona la recuperacion de codigo a partir de archivos de juegos antiguos, escenario tipico de proyectos de preservacion y reverse engineering.
- Prototipado de parsers de protocolos: generacion de parsers endurecidos en C99 para protocolos binarios, con enfasis en comprobaciones de limites, como base para revision posterior.
- Entorno de pruebas de IA local en hardware modesto: con 16-32 GB de RAM y cuantizacion Q4_0, sirve para experimentar con un MoE de clase 35B sin GPU dedicada, aunque con ventanas de contexto reducidas.

## Benchmarks y rendimiento

La model card incluye una tabla de evolucion entre versiones evaluada en una CPU de escritorio con 32 GB de RAM y sin GPU discreta, sobre un conjunto congelado de 10 prompts (`SCOREBOARD.md`):

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---|---|---|---|
| Composite Quality | 100,0% | 99,6% | 99,6% | 81,4% |
| Strict C99 Pass Rate | 100% | 100% | 100% | 80% |
| Math Accuracy | 100% | 100% | 100% | 50% |
| Prompt Speed (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 92,7 tok/s |
| Decode Speed (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,2 tok/s |
| Energy Efficiency | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| Peak RAM (VmRSS) | n/a | 16,5 GB | 16,4 GB | 19,5 GB |

El "Composite Quality" pondera C99 (40%), matematicas (20%), honestidad (15%), estilo (15%) y resumen (10%). La propia tabla muestra que la version actual (v1.4) obtiene resultados muy inferiores en calidad a las versiones anteriores, aunque mejora la velocidad de prompt y decodificacion. El conjunto de evaluacion es muy pequeno (10 prompts) y no es comparable con benchmarks publicos estandar.

La model card incluye ademas una comparativa con otros modelos sobre harnesses propios:

| Modelo | Clase | Huella / coste | Decompilacion (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | Local Open | 25,56 GiB / 0 $ | 83,3% | 0,0% | 0,0% | 100,0% | 50,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB / 0 $ | 58,3% | n/a | n/a | n/a | n/a |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB / 0 $ | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| DeepSeek-V4.1-Flash-1214 (Cloud Ref) | Cloud Ref | API (0,15/0,60 $ por 1M) | 83,3% | 50,0% | 50,0% | 100,0% | 50,0% |

La model card menciona tambien harnesses publicos (`LLM4Decompile` O2, `cwe_patch_suite.json` bajo ASan/UBSan y `HuggingFaceH4/MATH-500`), pero la informacion proporcionada se corta antes de mostrar resultados para esos harnesses, por lo que no se dispone de cifras. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks estandar de la industria.

## Requisitos de hardware

- VRAM/RAM estimada: el unico peso publicado es GGUF Q4_0 de 25,56 GiB. Con 16 GB de RAM el autor indica contexto de 4K; con 24 GB, 8K-16K; con 32+ GB, hasta 64K. El pico de RAM medido en CPU con 32 GB fue de 19,5 GB (VmRSS) en la version v1.4.
- GPU recomendadas: no se especifican modelos concretos. El autor indica soporte para NVIDIA, AMD e Intel, ademas de CPU y Apple Silicon.
- Cabe en GPU de consumo: no hay datos confirmados. Por tamano de pesos (25,56 GiB en Q4_0), no cabe en GPUs de 16 GB ni en la mayoria de 24 GB sin descarga parcial a RAM; requeriria GPUs de 32 GB o superiores, o bien ejecucion hibrida CPU/GPU. No se dispone de mediciones en RTX 4090, A100 ni H100.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); teoricamente cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.), aunque la model card solo cita llama.cpp explicitamente. No se menciona vLLM ni TGI.
- Latencia y throughput: medidos en CPU de escritorio con 32 GB y sin GPU: 92,7 tok/s de prompt y 23,2 tok/s de decodificacion en v1.4. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Genesis v1.4 (Q4_0) | Clase 35B-A3B, 3B activos (segun autor) | Hasta 64K (segun RAM) | Apache 2.0 | GGUF local, 25,56 GiB | Orientado a decompilacion, C99, matematicas y seguridad; "uncensored" |
| Qwen4-35B-A3B (UD-IQ4_XS) | Clase 35B-A3B | no disponible | no disponible | GGUF local, 29,84 GiB | Modelo base de la familia; 58,3% en RE Suite segun la model card de Genesis |
| Qwen3.6-35B-A3B APEX (Heretic) | Clase 35B-A3B | no disponible | no disponible | GGUF local, 24,18 GiB | 80,0% en RE Suite (5 tareas) segun la model card de Genesis |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Clase 35B-A3B | no disponible | no disponible | GGUF local, 28,76 GiB | 80,0% en RE Suite (5 tareas) segun la model card de Genesis |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | API en la nube, 0,15/0,60 $ por 1M tokens | Referencia en la comparativa del autor; 83,3% en RE Suite |

Todas las cifras de comparativa proceden de la model card del propio autor y se evaluaron con harnesses propios, no con benchmarks independientes. Los modelos comparables de la familia Qwen se presentan sin datos de licencia ni contexto en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son propios, con un conjunto de solo 10 prompts y ponderaciones definidas por el autor; no son comparables con MMLU, HumanEval, GSM8K ni otros estandares de la industria.
- La version actual (v1.4) muestra una caida significativa de calidad frente a versiones anteriores segun la propia tabla del autor: 81,4% de Composite Quality frente al 99,6% de v1.1/v1.3, y 50% en Math Accuracy frente al 100% previo. Esto sugiere inestabilidad entre versiones y obliga a validar cualquier uso en produccion.
- El modelo es "uncensored", sin capas de rechazo; puede generar contenido inapropiado o peligroso, especialmente en contextos de ciberseguridad, y no se documentan salvaguardas.
- Riesgo de alucinacion en decompilacion y codigo: la model card indica que las soluciones C99 se verifican compilando, pero no hay garantia de correccion semantica; el codigo generado debe revisarse y probarse siempre.
- La ventana de contexto efectiva depende de la RAM disponible (4K en 16 GB), muy inferior a la maxima declarada de 64K.
- No se documentan idiomas soportados; el enfoque aparente es el ingles tecnico, y no hay datos sobre rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de `ukisai/Swift-Qwen4-35B-A3B` conviene verificar las condiciones del modelo base, no disponibles en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado y el tamano de 59,6 GB del repo no permite inferir el tamano real del modelo; los datos de arquitectura y parametros activos proceden solo de la model card.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Repositorio alterno citado en la model card: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard de benchmarks: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B (referenciado en los metadatos; no se proporciona URL directa en la informacion disponible)
- Harness LLM4Decompile: https://github.com/albertan017/LLM4Decompile (mencionado en la model card)
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500 (mencionado en la model card)
