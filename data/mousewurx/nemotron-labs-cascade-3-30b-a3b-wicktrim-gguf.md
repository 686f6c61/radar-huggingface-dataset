# MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF es una cuantización GGUF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un modelo de mezcla de expertos (MoE) de 30.000 millones de parámetros totales con 3.000 millones activos por token. El modelo original es obra de NVIDIA, entrenado a partir de Nemotron-3-Nano-30B-A3B-Base con aprendizaje por refuerzo Cascade y destilación on-policy multidominio sobre cerca de un millón de entornos de programación agéntica. Esta variante concreta la publica MouseWurX bajo el método propietario WickTrim, que redistribuye bits entre capas de expertos para reducir el tamaño del archivo manteniendo la fidelidad respecto al modelo BF16 original.

La ficha se centra en la cuantización distribuida en el repositorio, que ofrece dos variantes (WICK-M y WICK-F) orientadas a despliegue en GPU de consumo mediante llama.cpp. La relevancia actual radica en que permite ejecutar un MoE de 30B con capacidades de programación agéntica en tarjetas de 16-24 GB, algo inviable en BF16 (que requeriría más de 60 GB de VRAM). El repositorio ocupa 30,0 GB y acumula 350 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Nemotron-H (23 capas MoE con 128 expertos cada una, 6 activos por token; capas Mamba y de atención) |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | ~3 B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 en capas no expertas; expertos en MXFP4, Q2_0, IQ4_NL, Q5_0 o Q8_0 según planificador WickTrim |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida Nemotron-H que combina capas Mamba (state space models) con capas de atención y 23 capas de mezcla de expertos. Cada capa MoE contiene 128 expertos con dimensión 2688 × 1856, de los cuales se activan 6 por token, lo que explica la relación 30B totales / 3B activos. El entrenamiento posterior al preentrenamiento combina Cascade RL y destilación on-policy multidominio sobre cerca de un millón de entornos de programación agéntica, lo que orienta el modelo hacia tareas de codificación con herramientas.

La cuantización WickTrim parte de MXFP4 y aplica un planificador que mueve cada tensor de experto hacia abajo (Q2_0) o hacia arriba (IQ4_NL, Q5_0, Q8_0) según el coste de deriva (divergencia KL respecto al BF16) por byte. Las dimensiones de los expertos (2688 × 1856) no son divisibles por 256, por lo que no admiten tipos IQ3, IQ4_XS ni K de llama.cpp; de ahí la elección de MXFP4, Q2_0, IQ4_NL, Q4_0, Q5_0 y Q8_0. Las capas Mamba, atención, partes compartidas, tabla de tokens y cabeza se mantienen en Q8_0 porque son pequeñas y las lee cada token. No se ha eliminado ningún experto en estas variantes.

## Capacidades

- Generación de texto y razonamiento en el dominio de programación agéntica.
- Programación y uso de herramientas (tool calling / function calling), con entrenamiento específico sobre entornos agénticos.
- Razonamiento multi-paso y ejecución de tareas de agente con llamadas encadenadas a herramientas.
- Capacidades conversacionales (el modelo está etiquetado como `conversational` en el Hub).
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; la cuantización es solo de texto.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en IDE local: el modelo puede autocompletar y refactorizar código con llamadas a herramientas (ejecutar tests, leer archivos) en una GPU de 16-24 GB usando la variante WICK-M de 17,98 GB o, si se acepta mayor deriva, un archivo Q2_0 más pequeño.
- Agente de CI/CD para revisión de pull requests: con soporte de tool calling y entrenamiento en entornos agénticos, puede inspeccionar diffs, ejecutar linters y proponer parches dentro de un pipeline automatizado.
- Automatización de tareas de desarrollo multi-paso: el modelo encadena lecturas de repositorio, ediciones y ejecuciones de comandos, aprovechando su entrenamiento sobre entornos de programación agéntica.
- Chat técnico multi-turno en estación de trabajo: el MoE de 3B activos ofrece latencia baja por token, adecuada para conversaciones interactivas con contexto largo si la ventana lo permite (longitud de contexto no disponible).
- Evaluación comparativa de cuantizaciones: los archivos WICK-M y WICK-F permiten a investigadores medir el impacto de la cuantización en tareas agénticas reales mediante la métrica de KLD sobre respuestas propias.
- Despliegue de bajo coste en servidores con GPU consumer: la variante WICK-M (17,98 GB) cabe en una RTX 4090 de 24 GB o en una GPU de 16 GB con offload parcial, permitiendo servir un MoE de 30B sin infraestructura de datacenter.
- Prototipado de agentes de código en local: útil para desarrolladores que quieren probar flujos agénticos sin depender de APIs externas ni de GPUs de 80 GB.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL respecto al BF16 en wikitext-2) en lugar de benchmarks de tareas estándar como MMLU o HumanEval:

| Archivo | Tamano | KLD vs BF16 (wikitext-2) | Misma palabra top | KLD en respuestas propias | Veredicto |
|---|---|---|---|---|---|
| WICK-F-Q2_0 | 11,97 GB | 1,071 | 59,1 % | 0,307 | Roto, archivo eliminado |
| WICK-M-MXFP4 | 17,98 GB | 0,074 | 88,0 % | 0,016 | Empate con MXFP4 estándar |
| Q2_0 estándar (referencia) | 10,64 GB | 1,565 | no disponible | 0,802 | — |
| MXFP4 estándar (referencia) | 17,98 GB | 0,074 | no disponible | 0,017 | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que la velocidad en tarjetas de consumo y las puntuaciones en tareas no están verificadas en su laboratorio.

## Requisitos de hardware

- VRAM estimada: WICK-M (17,98 GB de pesos) requiere unos 18-20 GB de VRAM para inferencia con contexto moderado; WICK-F (11,97 GB) fue retirado por estar roto, aunque el tamaño objetivo era caber en 16 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para WICK-M; GPUs de 16 GB solo con offload parcial o cuantizaciones más agresivas (no validadas en esta release).
- Cabe en GPU consumer: sí, WICK-M en tarjetas de 24 GB; el archivo Q2_0 estándar (10,64 GB) cabe en 16 GB pero con KLD 1,565 y llamadas a herramientas en bucle según la model card.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); también compatible con servidores que consuman GGUF como Ollama o LM Studio, aunque no se mencionan explícitamente en la información.
- Latencia y throughput: no disponibles de forma verificada; la model card menciona 107 palabras por segundo para expertos IQ4_NL frente a 212 para un archivo que cabe en 16 GB, pero no aporta cifras para WICK-M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 31,6 B (3 B activos) | no disponible | Referencia (KLD 0) | openmdw-1.1 | Hugging Face (NVIDIA) |
| WICK-M-MXFP4 (esta ficha) | 31,6 B (3 B activos) | no disponible | KLD 0,074 en wikitext-2 | openmdw-1.1 | Hugging Face (MouseWurX) |
| MXFP4 estándar de llama.cpp | 31,6 B (3 B activos) | no disponible | KLD 0,074 en wikitext-2 | openmdw-1.1 | Generable localmente |
| Q2_0 estándar de llama.cpp | 31,6 B (3 B activos) | no disponible | KLD 1,565, llamadas en bucle | openmdw-1.1 | Generable localmente |

La comparativa se limita a variantes de cuantización del mismo modelo base; no se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La variante WICK-F-Q2_0 estaba rota (no completaba "The capital of France is" con París y acertaba la palabra top del modelo completo solo el 59 % de las veces) y ha sido eliminada; no debe usarse.
- WICK-M-MXFP4 no mejora al MXFP4 estándar de llama.cpp al mismo tamaño (mismo KLD 0,074); la model card reconoce que la página afirmó inicialmente lo contrario.
- La cuantización es solo de texto; no se conservan capacidades multimodales si el modelo base las tuviera.
- Riesgo de alucinación inherente al modelo base y acentuado en cuantizaciones agresivas; el archivo Q2_0 estándar provoca llamadas a herramientas en bucle según mediciones previas.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/ y no detalla restricciones.
- Velocidad y puntuaciones en tareas no verificadas por el autor de la cuantización.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada; conviene consultar la model card de NVIDIA para el modelo base.
- No se ha aplicado poda de expertos (HOPE/REAP) en esta release, por lo que el tamaño no puede reducirse más sin técnicas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Blog de NVIDIA sobre Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Vídeo explicativo de WickTrim: https://www.youtube.com/watch?v=-PIdIcnToFA
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Referencias arXiv citadas en las etiquetas: arxiv:2505.22988, arxiv:2406.11235, arxiv:2402.04396, arxiv:2307.13304, arxiv:2611.26157, arxiv:2210.17323, arxiv:2604.18556, arxiv:2605.00649, arxiv:2510.13999, arxiv:2609.18916, arxiv:2406.11717, arxiv:1609.07843
