# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1`) es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por el usuario motherbyte en Hugging Face bajo licencia Apache 2.0. Con 56,38 mil millones de parámetros totales y aproximadamente 3,0 mil millones activos por token, está especializado en descompilación de binarios, matemáticas, programación en C99 y ciberseguridad. Se distribuye exclusivamente en formato GGUF cuantizado en Q4_0 (25,56 GiB repartidos en dos shards verificados con SHA-256), lo que permite ejecutarlo de forma local en CPU, Apple Silicon y GPU NVIDIA, AMD o Intel.

El modelo se presenta como una alternativa "uncensored" orientada a uso privado sin cuentas en la nube ni conexión a internet tras la descarga. Su ventana de contexto alcanza hasta 64K tokens en equipos con 32 GB o más de RAM, reduciéndose a 8K-16K en 24 GB y a 4K en 16 GB. La relevancia actual radica en su enfoque verticalizado: en lugar de competir en capacidades generalistas, apunta a tareas de ingeniería inversa y auditoría de código compilado, un nicho poco cubierto por modelos abiertos de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 56.376.690.560 (~56,38B) |
| Parametros activos | ~3,0B por token |
| Longitud de contexto | Hasta 64K tokens (32+ GB RAM); 8K-16K en 24 GB; 4K en 16 GB |
| Tipos de cuantizacion | Q4_0 (GGUF, 25,56 GiB en dos shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts de la clase 35B-A3B: el modelo contiene 56,38 mil millones de parámetros totales, pero solo activa aproximadamente 3,0 mil millones por token, lo que reduce el coste computacional y el uso de memoria en inferencia. El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card menciona dos perfiles de uso sobre los mismos pesos: un modo "Reasoning" para descompilación, matemáticas y programación complejas, y un modo "Direct" para respuestas rápidas sin tokens de razonamiento (etiquetas think). También se documentan parámetros de muestreo recomendados distintos para cada modo (temperatura 0,6 y top_p 0,95 en Reasoning; 0,7 y 0,80 en Direct). No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Descompilación de binarios a C legible en objetivos ARM, Thumb, MIPS y x86, con verificación frente a compiladores reales.
- Generación de código ISO C99 estricto y sin warnings, además de Python, algoritmos y estructuras de datos de sistemas.
- Razonamiento matemático: teoría de números, aritmética modular, combinatoria, lógica bit a bit y problemas de punto fijo.
- Ciberseguridad: auditoría de vulnerabilidades en binarios autorizados, revisión de desbordamientos de enteros y comprobaciones de límites, análisis de criptografía de tiempo constante.
- Modo de razonamiento explícito (etiquetas think) y modo directo sin tokens de pensamiento.
- Salidas sin censura ("uncensored"), según declara el autor.
- Generación de texto conversacional y respuestas multi-turno.
- No se documenta soporte explícito de tool calling, function calling ni capacidades multimodales (visión o audio).

## Casos de uso

- Ingeniería inversa de binarios legacy: el modelo puede recibir fragmentos de ensamblador o pseudocódigo de objetivos ARM, MIPS o x86 y devolver C legible, útil en proyectos de preservación de software o análisis de firmware.
- Auditoría de seguridad de código compilado: en revisiones autorizadas, permite localizar patrones de desbordamiento de enteros, errores de límites o fallos en parsers de protocolos antes de desplegar un binario.
- Generación de código C99 en producción: su enfoque en C estricto y sin warnings lo hace adecuado para escribir drivers, bibliotecas de sistemas o rutinas embebidas que deben compilar con `-Werror`.
- Análisis criptográfico: puede revisar implementaciones de primitivas de tiempo constante y señalar rutas con fugas por canal lateral, siempre en contextos de auditoría autorizada.
- Asistencia matemática para investigación aplicada: resuelve problemas de aritmética modular, combinatoria y punto fijo con razonamiento paso a paso, útil en prototipado de algoritmos.
- Despliegue local en estaciones de trabajo sin GPU: con 16-32 GB de RAM y llama.cpp, el modelo corre íntegramente en CPU (según el autor, ~16,6 tok/s de decodificación en un equipo de 32 GB), lo que permite uso en entornos aislados o air-gapped.
- Integración en pipelines de CI para verificación de código generado: el modelo puede compilar y ejecutar sus propias soluciones C99 contra drivers de prueba, según describe la metodología del scoreboard.

## Benchmarks y rendimiento

El autor publica un scoreboard propio (no benchmarks estándar como MMLU o HumanEval) evaluado sobre una suite congelada de 10 prompts en una CPU de escritorio con 32 GB de RAM y sin GPU dedicada:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Current |
|---|---|---|---|
| Composite Quality | 100,0% | 99,6% | 99,6% |
| Strict C99 Pass Rate | 100% | 100% | 100% |
| Math Accuracy | 100% | 100% | 100% |
| Prompt Speed (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s |
| Decode Speed (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s |
| Energy Efficiency | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok |
| Peak RAM (VmRSS) | n/a | 16,5 GB | 16,4 GB |

La métrica "Composite Quality" pondera C99 (40%), Math (20%), Honesty (15%), Style (15%) y Summary (10%). Cada solución C99 se compila con flags de warning-as-error y se ejecuta contra drivers de prueba ocultos. No se han publicado resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 25,56 GiB de pesos en Q4_0; el autor reporta un pico de 16,4 GB de VmRSS en CPU con carga parcial. Se recomienda al menos 16 GB de RAM y 27 GB de SSD libre.
- Contexto según memoria: 64K tokens con 32+ GB de RAM; 8K-16K con 24 GB; 4K con 16 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte para NVIDIA (CUDA), AMD (ROCm), Intel y Apple Silicon (Metal), además de Vulkan.
- Cabe en GPU de consumo: no confirmado explícitamente, pero con 25,56 GiB en Q4_0 requeriría GPUs de 24 GB o más (por ejemplo, RTX 3090/4090) solo si se usa offload parcial o se reduce el contexto; en 16 GB no cabe completo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl auto`), Ollama (`ollama run hf.co/motherbyte/genesis`), LM Studio y cualquier aplicación compatible con GGUF. El servidor de llama.cpp expone una API compatible con OpenAI.
- Latencia y throughput: en CPU de 32 GB, 43,6 tok/s de prompt y 16,6 tok/s de decodificación (datos del autor). No hay datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con modelos de la misma categoría (MoE de ~35B con 3B activos) ni de datos de benchmarks estándar que permitan una comparación rigurosa. La model card no cita alternativas. Por tanto, la comparativa con otros modelos MoE abiertos (por ejemplo, de la familia Qwen o Mixtral) queda como **no disponible**.

## Limitaciones y advertencias

- El modelo se declara "uncensored": puede generar contenido que otros modelos rechazarían, lo que exige controles de uso en producción.
- Riesgo de alucinación no cuantificado: no hay evaluación en benchmarks estándar de la comunidad que permita estimar su fiabilidad fuera de las tareas declaradas.
- Idiomas soportados no disponibles: la model card no especifica cobertura multilingüe; probablemente esté orientado al inglés.
- Los benchmarks publicados son una suite propia de 10 prompts con pesos definidos por el autor, no una evaluación independiente; deben interpretarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" y las aplicaciones de ciberseguridad pueden implicar obligaciones legales o éticas adicionales según la jurisdicción.
- La cuantización Q4_0 es la única distribuida oficialmente; no se ofrecen versiones en mayor precisión ni safetensors.
- El contexto máximo de 64K depende de la memoria disponible; en equipos de 16 GB se limita a 4K tokens.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines agénticos.
- La fecha de creación del repositorio (2026-12-13) y el número reducido de likes (1) sugieren un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/motherbyte/genesis
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelfile para Ollama: https://huggingface.co/motherbyte/genesis/blob/main/Modelfile
- Árbol de archivos: https://huggingface.co/motherbyte/genesis/tree/main
