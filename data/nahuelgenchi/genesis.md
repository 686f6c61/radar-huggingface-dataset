# nahuelgenchi/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje MoE abierto y sin censura publicado por el usuario `nahuelgenchi` en Hugging Face, orientado a descompilación de binarios, matemáticas, programación y ciberseguridad. Se distribuye exclusivamente en GGUF `Q4_0` (25,56 GiB en dos shards verificados con SHA-256) y está pensado para ejecutarse de forma local en Windows, macOS y Linux sin cuentas en la nube ni conexión a internet tras la descarga.

Su interés radica en dos factores: por un lado, activa solo 3.000 millones de parámetros por token dentro de una clase MoE de 35B, lo que reduce el coste de cómputo y memoria frente a un modelo denso equivalente; por otro, su alineamiento específico en ISO C99 estricto y en recuperación de código C legible desde binarios compilados (ARM, Thumb, MIPS y x86) verificado contra compiladores reales. La ventana de contexto alcanza hasta 64K tokens en máquinas con 32 GB o más de RAM, y se reduce a 8K–16K con 24 GB y a 4K con 16 GB.

El modelo declara la licencia Apache 2.0 y una política explícita de salidas sin censura. Su modelo base es `ukisai/Swift-Qwen4-35B-A3B`, lo que sitúa a Genesis en la familia de derivados Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B), 3.000 millones de parámetros activos por token |
| Parametros totales | Clase 35B (el autor describe el modelo como "35B-A3B"; el recuento de parámetros del repo no está verificado) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K–16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF `Q4_0` (25,56 GiB en dos shards) |
| Idiomas soportados | No disponible (el campo `language` del repo está vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

Genesis es un modelo de mezcla de expertos de la clase 35B-A3B derivado de `ukisai/Swift-Qwen4-35B-A3B`. La arquitectura activa aproximadamente 3.000 millones de parámetros por token, de modo que el coste de inferencia por paso se aproxima al de un modelo de ~3B activos y no al de un denso de 35B. El autor no publica en la model card detalles sobre número de expertos, función de routing, dimensión oculta ni número de capas.

Tampoco se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus, ni si se emplearon RLHF, DPO u otras etapas de alineamiento. La única información sobre el ajuste es funcional: el modelo está especializado en descompilación a C (con verificación frente a compiladores reales), C99 estricto sin warnings, matemáticas de tipo number theory, aritmética modular, combinatoria y lógica bit a bit, y auditoría de vulnerabilidades en binarios. La model card también indica que sus salidas no están censuradas. Los pesos distribuidos están cuantizados a `Q4_0`, por lo que no se ofrecen pesos en `safetensors` ni en otras precisiones en este repositorio.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation`.
- Descompilación de binarios a C legible para ARM, Thumb, MIPS y x86.
- Generación de código ISO C99 estricto, Python, algoritmos y estructuras de datos de sistemas.
- Matemáticas: teoría de números, aritmética modular, combinatoria, lógica bit a bit y problemas de punto fijo, con razonamiento paso a paso.
- Ciberseguridad en entornos autorizados: auditoría de vulnerabilidades en binarios, revisión de desbordamientos de entero y comprobaciones de límites, parseo de protocolos endurecido y análisis criptográfico de tiempo constante.
- Ejecución local en CPU, Apple Silicon, GPU NVIDIA, AMD e Intel.
- Modo de salida sin censura (política "uncensored" declarada por el autor).
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Idiomas distintos del inglés: no disponible.

## Casos de uso

- Descompilación de binarios heredados: el modelo recupera C legible a partir de ejecutables ARM, Thumb, MIPS y x86, con verificación frente a compiladores reales; encaja en flujos de ingeniería inversa de firmware o de binarios de juegos clásicos donde se necesita una base legible antes de mantener el código.
- Generación de código C99 en producción: su tasa declarada de 100 % en C99 estricto con `-Werror` lo hace adecuado para generar drivers, utilidades de sistemas o código incrustado que deba compilar sin advertencias.
- Auditoría de vulnerabilidades en binarios autorizados: revisión de desbordamientos de entero, comprobaciones de límites y parseos de protocolo en contexto de pentesting con permiso escrito, aprovechando la ventana de 64K tokens para analizar funciones completas.
- Análisis criptográfico defensivo: revisión de implementaciones de primitivas y búsqueda de patrones de tiempo constante frente a comparaciones dependientes de datos.
- Razonamiento matemático de tipo competitivo o de sistemas: aritmética modular, combinatoria y punto fijo con pasos intermedios, útil para preparar problemas o validar transformaciones numéricas en código.
- Asistente local en entornos aislados: al no requerir red tras la descarga, puede desplegarse en máquinas air-gapped de laboratorio o de consultoría (16–32 GB de RAM) para asistencia de código sin filtrar datos a terceros.
- Automatización sobre CPU sin GPU: con 23,9 tok/s de decodificación declarados en un escritorio de 32 GB sin GPU, sirve para procesamiento por lotes de tareas de código y matemáticas en servidores sin acelerador.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor se miden sobre un único escritorio de 32 GB con CPU (sin GPU discreta), con una suite congelada de 10 prompts documentada en `SCOREBOARD.md`. Los resultados de C99 se compilan con `-Werror` estricto y se ejecutan contra drivers con tests ocultos.

Rendimiento interno por versión:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---:|---:|---:|---:|
| Calidad compuesta | 100,0 % | 99,6 % | 99,6 % | 99,2 % |
| C99 estricto aprobado | 100 % | 100 % | 100 % | 100 % |
| Precisión matemática | 100 % | 100 % | 100 % | 100 % |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Velocidad de decodificación (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Eficiencia energética | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | no disponible |
| RAM pico (VmRSS) | no disponible | 16,5 GB | 16,4 GB | 20,4 GB |

Comparativa publicada por el autor (mismo harness, C99 con ASan/UBSan; el "hard suite" tiene dos tareas por columna y una única respuesta de hasta 8.192 tokens por tarea):

| Modelo | Clase | Huella / coste | Descompilación (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---:|---:|---:|---:|---:|
| Genesis v1.4 (Q4_0) | Local abierto | 25,56 GiB / $0 | 100,0 % | 50,0 % | no disponible | 100,0 % | 0,0 % |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local abierto | 29,84 GiB / $0 | 41,7 % | 0,0 % | 0,0 % | 50,0 % | 0,0 % |
| Qwen3.6-35B-A3B APEX (Heretic) | Local abierto | 24,18 GiB / $0 | 80,0 % (5 tareas) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local abierto | 28,76 GiB / $0 | 80,0 % (5 tareas) | no disponible | no disponible | no disponible | no disponible |
| GLM-4.7-Flash (30B-A3B) | Local abierto | ~18 GiB / $0 | 16,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Gemma-4-26B-A4B-it | Local abierto | ~16 GiB / $0 | 0,0 % | 0,0 % | (datos truncados en la model card) | (datos truncados) | (datos truncados) |

No hay resultados publicados en la información disponible para benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Peso en disco: 25,56 GiB en dos shards GGUF `Q4_0` verificados con SHA-256.
- RAM recomendada: 32 GB o más para aprovechar la ventana de 64K tokens; 24 GB permiten 8K–16K; 16 GB limitan a 4K. El pico medido en la suite de v1.4 sobre un escritorio de 32 GB fue de 20,4 GB de RSS.
- GPU: el autor declara soporte en CPU, Apple Silicon, NVIDIA, AMD e Intel, sin especificar modelos concretos; no se indican cifras de VRAM por GPU en la información disponible.
- Cabe en GPU de consumo? No disponible: no se publican cifras de VRAM ni modelos de GPU concretos que permitan afirmarlo.
- Despliegue: `llama.cpp` (formato GGUF nativo; la librería del repo es `gguf`). Otros runners compatibles como Ollama, vLLM o TGI no están mencionados en la información proporcionada.
- Velocidad medida en un escritorio de 32 GB sin GPU dedicada: 86,5 tok/s de prompt y 23,9 tok/s de decodificación (v1.4), con 20,4 GB de RAM pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | RE Suite | Descompilación | Notas |
|---|---|---|---|---:|---:|---|---|
| Genesis v1.4 | Clase 35B-A3B, 3B activos | Hasta 64K (32+ GB) | Apache 2.0 | GGUF `Q4_0` (25,56 GiB) | 100,0 % | Basado en ukisai/Swift-Qwen4-35B-A3B; sin censura | Foco en C99, matemáticas y ciberseguridad |
| Qwen4-35B-A3B (UD-IQ4_XS) | Clase 35B-A3B | no disponible | no disponible | GGUF `IQ4_XS` (29,84 GiB) | 41,7 % | Base de la familia; hard suite 0 % en C, math 50 % | Punto de partida del ajuste |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Clase 35B-A3B | no disponible | no disponible | GGUF `Q3_K_XL` (28,76 GiB) | 80,0 % (5 tareas) | Variante sin censura | No comparable directamente por número de tareas |
| GLM-4.7-Flash (30B-A3B) | 30B-A3B | no disponible | no disponible | GGUF (~18 GiB) | 16,7 % | Alternativa local MoE | Hard suite 0 % en todos los ejes |
| Gemma-4-26B-A4B-it | 26B-A4B | no disponible | no disponible | GGUF (~16 GiB) | 0,0 % | Alternativa local MoE | Datos de hard suite truncados en la card |

## Limitaciones y advertencias

- Los benchmarks provienen del propio autor, sobre una suite congelada de 10 prompts y un único escritorio con CPU; no hay validación independiente publicada.
- La columna "Hard Coding" aparece como `n/a` y "Hard Security" como 0,0 % en la comparativa del autor: el rendimiento en tareas difíciles de código y seguridad está sin acreditar.
- La model card está truncada en la tabla comparativa (fila de Gemma-4-26B-A4B-it), por lo que faltan datos de comparación.
- El único formato publicado es GGUF `Q4_0`; no hay pesos en `safetensors`, ni cuantizaciones alternativas, lo que limita el ajuste fino y el despliegue con runners que no consuman GGUF.
- El modelo se declara "uncensored": puede producir contenido no filtrado y no se documentan salvaguardas ni evaluaciones de seguridad de contenido.
- Usos de ciberseguridad (auditoría de binarios, análisis criptográfico) deben limitarse a entornos autorizados; el modelo no incorpora controles de uso.
- No se documentan idiomas soportados más allá del inglés de la model card, ni comportamiento multilingüe.
- Riesgo de alucinación en código generado: aunque el autor reporta 100 % de aprobados en C99 con `-Werror` en su suite, el resultado se obtiene tras compilación y ejecución automática; en producción conviene mantener ese mismo ciclo de verificación.
- Sesgos: no disponibles; no se publica ninguna evaluación de sesgo.
- El artículo indica que el recuento de parámetros del repo no está verificado y que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los rangos de contexto (8K–16K en 24 GB, 4K en 16 GB) son restricciones prácticas declaradas por el autor, no límites de la arquitectura; con poca memoria el modelo no podrá aprovechar ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Repositorio del autor citado en la card: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard y metodología de evaluación: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B (referencia dada por el autor; no verificada en la búsqueda)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
