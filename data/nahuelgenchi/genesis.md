# nahuelgenchi/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de la clase 35B-A3B, con 3.000 millones de parámetros activos por token, desarrollado por el usuario `nahuelgenchi` (con referencias en la model card al repositorio `motherbyte/genesis`). Está especializado en descompilación de binarios, matemáticas, programación en C99 y ciberseguridad, y se distribuye en formato GGUF cuantizado en Q4_0 (25,56 GiB en dos shards verificados con SHA-256) para su ejecución local con llama.cpp.

El modelo parte del checkpoint base `ukisai/Swift-Qwen4-35B-A3B` y se presenta como una versión sin censura ("uncensored"), orientada a ejecución 100 % privada en Windows, macOS y Linux sobre CPU, Apple Silicon y GPU NVIDIA, AMD e Intel, sin cuentas en la nube ni tarifas de API. Su propuesta de valor es doble: por un lado, la eficiencia del MoE (solo 3B de parámetros activos por token) permite ventanas de contexto de hasta 64K tokens en máquinas con 32 GB o más de RAM; por otro, el ajuste específico en tareas de ingeniería inversa y código C estricto busca diferenciarse de los modelos generalistas de su misma clase.

El repositorio acumula 5.356 descargas y 2 likes, con licencia Apache 2.0 y un tamaño total de 59,6 GB. La model card incluye un marcador de evaluación propio (`SCOREBOARD.md`) con resultados en un conjunto congelado de 10 prompts ejecutado sobre una CPU de escritorio con 32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | Clase 35B (el recuento exacto no se detalla; la model card indica "35B-A3B class") |
| Parametros activos | 3,0B por token |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K–16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | Q4_0 (pesos publicados, 25,56 GiB en dos shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts de la clase 35B-A3B: de los aproximadamente 35.000 millones de parámetros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional y el ancho de banda de memoria durante la decodificación. El modelo base declarado es `ukisai/Swift-Qwen4-35B-A3B`, sobre el que se ha realizado un ajuste orientado a descompilación, matemáticas, código C99 y seguridad.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí detalla un procedimiento de verificación empírica: las soluciones C99 se compilan con flags estrictos de advertencia como error y se ejecutan contra drivers de test ocultos, y las tareas de descompilación se validan contra compiladores reales para objetivos ARM, Thumb, MIPS y x86. El conjunto de evaluación es un suite congelado de 10 prompts documentado en `SCOREBOARD.md`, con una métrica compuesta que pondera C99 (40 %), matemáticas (20 %), honestidad (15 %), estilo (15 %) y resumen (10 %).

## Capacidades

- Generación de texto conversacional y razonamiento paso a paso en dominios técnicos.
- Descompilación de binarios compilados y archivos de juegos clásicos a código C legible, para objetivos ARM, Thumb, MIPS y x86.
- Programación en ISO C99 estricto (sin advertencias), Python, algoritmos y estructuras de datos de sistemas.
- Matemáticas: teoría de números, aritmética modular, combinatoria, lógica bit a bit y problemas de punto fijo.
- Ciberseguridad: auditoría de vulnerabilidades en binarios autorizados, revisión de desbordamientos de entero y comprobaciones de límites, parsing de protocolos endurecido y análisis criptográfico de tiempo constante.
- Salidas sin censura ("uncensored model outputs"), según declara el autor.
- Ejecución local completamente privada, sin conexión a internet tras la descarga.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- **Descompilación de binarios heredados**: el modelo convierte ejecutables y archivos de juegos clásicos en C legible para ARM, Thumb, MIPS y x86, lo que facilita la recuperación de código fuente en proyectos de preservación o migración de sistemas antiguos.
- **Generación de código C99 en producción**: produce código ISO C99 estricto y sin advertencias, compilable con `-Werror`, adecuado para integrarse en pipelines de CI/CD con compilación y pruebas automáticas.
- **Auditoría de seguridad de binarios**: analiza desbordamientos de entero, comprobaciones de límites y parsing de protocolos en binarios autorizados, útil en equipos de seguridad que revisan software de terceros.
- **Análisis criptográfico**: revisa implementaciones para detectar patrones no constantes en el tiempo y proponer variantes endurecidas, aplicable a librerías criptográficas propias.
- **Asistencia en matemáticas discretas**: resuelve problemas de teoría de números, aritmética modular y combinatoria con razonamiento paso a paso, útil como apoyo en docencia o en validación de algoritmos.
- **Despliegue local en entornos air-gapped**: al ejecutarse íntegramente en local con llama.cpp y no requerir conexión tras la descarga, encaja en organizaciones con requisitos de privacidad estrictos que no pueden enviar código a APIs externas.
- **Prototipado de estructuras de datos de sistemas**: genera implementaciones de estructuras de datos y algoritmos en C y Python para prototipos rápidos antes de su integración en un proyecto mayor.

## Benchmarks y rendimiento

La model card publica resultados del suite congelado de 10 prompts, ejecutado en una CPU de escritorio con 32 GB de RAM y sin GPU dedicada:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---|---|---|---|
| Composite Quality | 100,0 % | 99,6 % | 99,6 % | 99,2 % |
| Strict C99 Pass Rate | 100 % | 100 % | 100 % | 100 % |
| Math Accuracy | 100 % | 100 % | 100 % | 100 % |
| Prompt Speed (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Decode Speed (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Energy Efficiency | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| Peak RAM (VmRSS) | n/a | 16,5 GB | 16,4 GB | 20,4 GB |

Comparativa publicada por el autor (código compilado y ejecutado con ISO C99 estricto + ASan/UBSan; el hard suite tiene dos tareas por columna):

| Modelo | Clase | Huella / coste | Decompilación (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | Local Open | 25,56 GiB / 0 $ | 100,0 % | 50,0 % | n/a | 100,0 % | 0,0 % |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB / 0 $ | 41,7 % | 0,0 % | 0,0 % | 50,0 % | 0,0 % |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB / 0 $ | 80,0 % (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB / 0 $ | 80,0 % (5 tareas) | n/a | n/a | n/a | n/a |
| GLM-4.7-Flash (30B-A3B) | Local Open | ~18 GiB / 0 $ | 16,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Gemma-4-26B-A4B-it | Local Open | ~16 GiB / 0 $ | 0,0 % | 0,0 % | no disponible | no disponible | no disponible |

Advertencia: todos estos datos proceden de la model card del propio autor y de su suite de evaluación, no de benchmarks independientes como MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: los pesos en Q4_0 ocupan 25,56 GiB; el pico de RAM medido en CPU es de 20,4 GB (VmRSS). En GPU se requiere capacidad equivalente a los 25,56 GiB de pesos más overhead de contexto.
- **Contexto según memoria**: hasta 64K tokens con 32+ GB de RAM; 8K–16K con 24 GB; 4K con 16 GB.
- **GPU recomendadas**: no se detallan modelos concretos; la model card indica soporte para NVIDIA, AMD e Intel GPUs, así como Apple Silicon y CPU.
- **Cabe en GPU de consumo**: sí, en tarjetas con 24 GB o más de VRAM (por ejemplo, RTX 3090/4090) ejecutando Q4_0 con contexto reducido (8K–16K); en tarjetas de 16 GB solo con contexto de 4K o cuantizaciones más agresivas no publicadas.
- **Opciones de despliegue**: llama.cpp (formato GGUF nativo); otras opciones como vLLM, Ollama o TGI no están confirmadas en la información proporcionada.
- **Latencia y throughput**: en CPU de escritorio con 32 GB de RAM, 86,5 tok/s de prompt y 23,9 tok/s de decodificación en la versión v1.4. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decompilación (RE Suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis v1.4 (Q4_0) | Clase 35B-A3B (3B activos) | Hasta 64K (según RAM) | 100,0 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (UD-IQ4_XS) | Clase 35B-A3B | No disponible | 41,7 % | No disponible | GGUF local |
| Qwen3.6-35B-A3B APEX (Heretic) | Clase 35B-A3B | No disponible | 80,0 % (5 tareas) | No disponible | GGUF local |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Clase 35B-A3B | No disponible | 80,0 % (5 tareas) | No disponible | GGUF local |
| GLM-4.7-Flash (30B-A3B) | Clase 30B-A3B | No disponible | 16,7 % | No disponible | GGUF local |
| Gemma-4-26B-A4B-it | Clase 26B-A4B | No disponible | 0,0 % | No disponible | GGUF local |

Los datos comparativos proceden exclusivamente de la tabla publicada por el autor de Genesis; no se dispone de evaluaciones independientes que los confirmen.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la información disponible; el modelo se declara "uncensored", lo que implica ausencia de filtros de seguridad en las salidas y traslada al operador la responsabilidad de moderar el contenido generado.
- **Riesgo de alucinación**: no se han publicado mediciones de tasas de alucinación; en tareas de descompilación y seguridad, el código generado debe validarse siempre con compiladores y pruebas reales.
- **Contexto e idioma**: los idiomas soportados no están declarados; la documentación está orientada a contenido técnico en inglés. El contexto efectivo depende de la memoria disponible (4K en 16 GB, 8K–16K en 24 GB, hasta 64K en 32+ GB).
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no obstante, el modelo base `ukisai/Swift-Qwen4-35B-A3B` tiene su propia licencia que debe verificarse antes de uso comercial.
- **Resultados de benchmark autoinformados**: todas las métricas provienen del suite propio del autor (10 prompts), con un rendimiento de 0,0 % en Hard Security y 50,0 % en Hard Decomp; no deben extrapolarse a evaluaciones generales.
- **Repositorio y trazabilidad**: la model card enlaza al repositorio `motherbyte/genesis`, mientras que el ID publicado es `nahuelgenchi/genesis`; conviene verificar la procedencia de los pesos antes de desplegarlos en producción.
- **Cuantización única**: solo se publica Q4_0; no hay versiones de mayor precisión para casos que requieran máxima fidelidad numérica.
- **Hardware**: con 16 GB de RAM el contexto queda limitado a 4K tokens, lo que restringe casos de uso que requieran contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Repositorio referenciado en la model card: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: `ukisai/Swift-Qwen4-35B-A3B` (no se proporciona URL directa en la información disponible)
