# Antinimus/Qim-5B

## Resumen

Qim-5B es un modelo de lenguaje de 4,83 mil millones de parámetros desarrollado por el usuario independiente Antinimus, especializado en generación de código C++20, arquitectura de interfaces con Dear ImGui 1.93.1, matemáticas y razonamiento paso a paso. Se trata de un ajuste fino (SFT más alineamiento por preferencias) construido a partir de Qim-4B, que a su vez deriva de Qwen3-4B-Instruct-2507. El modelo se distribuye con licencia Apache 2.0 y pesos fusionados en BF16, además de cuantizaciones GGUF listas para usar.

La innovación estructural principal es la expansión de la red de 36 a 44 capas transformer mediante inyección de 8 capas residuales inicializadas a cero, lo que preserva la identidad funcional del modelo base mientras aumenta la capacidad. El resultado es un modelo bilingüe inglés-ruso con una ventana de contexto nativa de 262.144 tokens, orientado a tareas de programación de sistemas y diseño de UI nativa.

El modelo es relevante para desarrolladores que trabajan con C++ moderno y Dear ImGui, ya que su conjunto de entrenamiento está deliberadamente equilibrado (30% ImGui, 30% matemáticas, 30% C++20 y arquitectura, 10% chat bilingüe) y su evaluación se realiza sobre un benchmark ejecutable propio (EIPB) con compilación real y tests unitarios headless.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA 32Q / 8KV, hidden size 2560, 44 capas) |
| Parametros totales | 4,83 mil millones (4.83B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), rope_theta 5.000.000 |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 (36 capas) y se escala a 44 capas mediante expansión de bloques que preserva la identidad: se insertan 8 capas residuales con inicialización a cero, de modo que la función original no se altera al inicio del entrenamiento. La arquitectura mantiene Grouped Query Attention con 32 cabezas de consulta y 8 de clave/valor, dimensión oculta de 2560 y RoPE con theta de 5.000.000 para soportar el contexto de 256K tokens.

El entrenamiento combina SFT multietapa sobre una mezcla curada de 20.000 muestras (30% Dear ImGui 1.93.1 con estilos personalizados, 30% matemáticas y lógica paso a paso, 30% C++20, arquitectura y corrección de bugs, 10% chat bilingüe RU/EN) con alineamiento por preferencias verificado por compilador. Los adaptadores LoRA y las filas de embedding y LM-head calibradas para las etiquetas think ya están fusionadas en los pesos BF16 publicados, por lo que no requiere cargar LoRA por separado. Las cuantizaciones GGUF se generan directamente desde esos pesos fusionados.

## Capacidades

- Generación de código C++20, con énfasis en patrones modernos (RAII, wrappers, gestión de recursos).
- Diseño y arquitectura de interfaces con Dear ImGui 1.93.1, incluyendo docking y estilos personalizados.
- Razonamiento bajo demanda mediante etiquetas think, activable o desactivable según la tarea.
- Matemáticas y lógica paso a paso.
- Depuración y corrección de bugs en código C++.
- Conversación multilingüe en inglés y ruso.
- Generación de texto general y conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible explícitamente; el razonamiento paso a paso está presente pero no se documenta un framework de agentes.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Desarrollo de interfaces nativas con Dear ImGui: el modelo genera código de widgets, layouts, popups y estilos personalizados compatible con la versión 1.93.1 y con IMGUI_DISABLE_OBSOLETE_FUNCTIONS, lo que reduce el trabajo de adaptación manual en proyectos de herramientas internas y editores.
- Corrección de bugs en C++20: dado un fragmento de código y una descripción del fallo, el modelo propone parches y explica el razonamiento paso a paso, adecuado para revisiones asistidas en entornos de desarrollo de sistemas.
- Generación de código de arquitectura C++: creación de wrappers RAII, gestores de recursos y estructuras de clases con semántica correcta de Begin/End, útil en proyectos que requieren disciplina de recursos.
- Asistencia matemática y lógica: resolución de problemas con desglose paso a paso, apropiado para documentación técnica, tutoriales o herramientas educativas en inglés y ruso.
- Chat bilingüe inglés-ruso para soporte técnico: el modelo mantiene fluidez en ambos idiomas gracias al 10% de la mezcla de entrenamiento dedicada a conversación, lo que permite atender consultas de desarrollo en ruso sin degradar el inglés.
- Prototipado rápido de herramientas de depuración: generación de paneles de inspección, ventanas de log y controles de depuración con ImGui para integrar en aplicaciones de escritorio durante el desarrollo.
- Automatización de tareas de refactorización en C++: el modelo puede reescribir fragmentos para adoptar patrones modernos y explicar los cambios, integrándose en revisiones de código asistidas.

## Benchmarks y rendimiento

Evaluación sobre Europa ImPlus BenchMark (EIPB): 100 tareas ejecutables de C++20 / Dear ImGui 1.93.1 en 8 categorías (31 fáciles, 45 medias, 24 difíciles), con pesos de dificultad 1/2/3 y máximo de 193 puntos. Protocolo local: Windows 11, MinGW-W64 WinLibs g++ 16.2.0, decodificación greedy (temperature 0.0).

| Modelo | Compilado | Resueltas (pass@1) | Strict (EIPB Score) | Partial (EIPB Partial) |
|---|---|---|---|---|
| Qim-1.5B | 25/100 | 1/100 (1,0%) | 0,52% | 1,99% |
| Qwen3-4B-Instruct-2507 (base) | 28/100 | 4/100 (4,0%) | 2,59% | 5,79% |
| Qim-4B | 42/100 | 7/100 (7,0%) | 4,66% | 7,69% |
| Qim-5B | 30/100 | 8/100 (8,0%) | 5,18% | 7,94% |
| Claude Opus 5.5 (referencia) | 94/100 | 89/100 (89,0%) | 88,08% | 90,07% |

Desglose por categoría (Partial% / Strict% / resueltas):

| Categoría (tareas / puntos máx.) | Qim-1.5B | Qwen3-4B-Instruct-2507 | Qim-4B | Qim-5B | Claude Opus 5.5 |
|---|---|---|---|---|---|
| Core Widgets (15/19) | 11,4% (5,3%, 1/15) | 27,2% (21,1%, 3/15) | 49,1% (31,6%, 5/15) | 36,8% (26,3%, 5/15) | 100,0% (100,0%, 15/15) |
| Input & Popups (15/31) | 2,2% (0,0%, 0/15) | 12,4% (3,2%, 1/15) | 7,5% (3,2%, 1/15) | 10,8% (3,2%, 1/15) | 100,0% (100,0%, 15/15) |
| Layout & ... (datos truncados en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo declara mejoras de 3x en Architecture C++ (partial de 2,3% a 6,9%), 2x en Debugging (3,1% a 6,2%) e Input & Popups (7,5% a 10,8%) respecto a Qim-4B, y resuelve la tarea [073] de wrappers RAII con semántica Begin/End correcta (2/2). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 9,7 GB solo para pesos; Q8_0 alrededor de 5,1 GB; Q5_K_M alrededor de 3,4 GB; Q4_K_M alrededor de 2,9 GB (estimaciones a partir del tamaño de parámetros, sin margen de contexto ni caché KV).
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o Q8_0 con contexto amplio.
- Cabe en GPU de consumo: sí; Q4_K_M y Q5_K_M caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y Q8_0 en 8-12 GB. El contexto de 256K exige mucha más VRAM por la caché KV, por lo que en consumo conviene limitar la ventana.
- Opciones de despliegue: transformers (BF16), llama.cpp (GGUF, probado con b12843 mediante llama-cli -ngl 99 -st), y por compatibilidad de formato Qwen3 también vLLM, TGI y Ollama (no verificado explícitamente en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EIPB Solved | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qim-5B | 4,83B | 262.144 | 8/100 (8,0%) | Apache 2.0 | Hugging Face, GGUF |
| Qim-4B | ~4B | no disponible | 7/100 (7,0%) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | ~4B | no disponible | 4/100 (4,0%) | Apache 2.0 | Hugging Face |
| Qim-1.5B | ~1,5B | no disponible | 1/100 (1,0%) | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Qim y su base Qwen3-4B, únicos modelos con datos en la información disponible. Frente a su base, Qim-5B duplica las tareas resueltas en EIPB (8 frente a 4) y mejora el score estricto de 2,59% a 5,18%. No se dispone de comparación con otros modelos de código de tamaño similar (por ejemplo, variantes de Qwen2.5-Coder o CodeLlama) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en el benchmark propio: 8% de tareas resueltas y 5,18% de score estricto, muy lejos de modelos frontera (Claude Opus 5.5 logra 89% y 88,08% en el mismo harness). No es adecuado para generación de código autónoma sin revisión.
- Regresión en Core Widgets respecto a Qim-4B (36,8% partial frente a 49,1%), lo que indica que el escalado no mejora todas las categorías.
- Entrenamiento SFT con corte de secuencia de 1.536 tokens: aunque el contexto nativo es de 256K, la calidad más allá de esa longitud no está validada y puede degradarse.
- Idiomas limitados a inglés y ruso; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en APIs de Dear ImGui y C++20, especialmente en funciones poco comunes o cambios recientes de versión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3-4B-Instruct-2507; conviene revisar el LICENSE enlazado en la model card.
- Proyecto de autor individual con 51 descargas y 0 likes en el momento de la consulta: soporte y mantenimiento limitados, sin garantías de actualizaciones.
- El repositorio indica tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que la información está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinimus/Qim-5B
- Modelo base Qim-4B: https://huggingface.co/Antinimus/Qim-4B
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Modelo Qim-1.5B (referencia comparativa): https://huggingface.co/Antinimus/Qim-1.5B
- Perfil del autor: https://huggingface.co/Antinimus
