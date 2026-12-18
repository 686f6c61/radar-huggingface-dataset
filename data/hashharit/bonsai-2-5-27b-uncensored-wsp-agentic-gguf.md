# hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF

## Resumen

Bonsai-2.5-27B-Uncensored-WSP-Agentic es un ajuste fino del modelo ternario cuantizado AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF, que a su vez deriva de prism-ml/Ternary-Bonsai-2.5-27B-GGUF. El autor, hashharit, aplica Weight-Space Programming (WSP), una técnica de edición de pesos sin entrenamiento, directamente sobre el espacio de pesos cuantizado PTQ1_0 para mejorar el comportamiento agéntico multi-turno: elimina bucles, lecturas duplicadas de herramientas y deriva en las salidas de herramientas.

La arquitectura subyacente es Qwen3.5 27B híbrida GatedDeltaNet + Attention, con una longitud de contexto nativa de 262.144 tokens y aproximadamente 26.900 millones de parámetros. El modelo se distribuye como GGUF de 5,6 GiB (5.993.834.848 bytes) con cuantización ternaria PTQ1_0 (~1,75 bits por peso) y transformada Hadamard normalizada Sylvester-Walsh.

Su relevancia radica en que demuestra que es posible modificar el comportamiento de un modelo cuantizado de forma quirúrgica (95 tensores afectados, 1,4 MB de diff) sin reentrenar, manteniendo una tasa de cumplimiento sin filtros del 100% (12/12) y mejorando simultáneamente el rendimiento agéntico. Como contrapartida, requiere un runtime específico (`llama-prism`) que soporte PTQ1_0 (ftype 143).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (GatedDeltaNet + Attention) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | Ternaria PTQ1_0 (~1,75 bpw, ftype 143) con transformada Hadamard |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-prism) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5 27B en configuración híbrida: capas GatedDeltaNet (SSM con memoria de trabajo) combinadas con atención estándar, lo que permite una ventana nativa de 262.144 tokens. Sobre esa base, prism-ml produjo una versión ternaria PTQ1_0 y AtomicChat una variante "uncensored" de la misma.

El ajuste de hashharit no implica entrenamiento: es Weight-Space Programming, es decir, edición directa de tensores en el espacio cuantizado. El diff acumulado frente a AtomicChat afecta a 95 tensores (1.459.371 bytes) e incluye cuatro intervenciones: preservación del circuito de rechazo en `blk.27..35` y filas top-64 de `blk.36..44`; optimización de escalas SwiGLU en FP16 en `blk.{48..63}.ffn_up.weight` (NLL de validación agéntica de 0,5412 a 0,5222); ajuste de decaimiento de cabezas de memoria de trabajo GatedDeltaNet en `blk.32..62` (escala 0,90x sobre `ssm_a >= -1.5`); y 1.232 flips ternarios ortogonales a anclas STEM en `blk.{60,61,63}.ffn_down.weight`.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso orientado a tareas agénticas (planificación, recuperación de errores, investigación SQL, parcheo de depuración).
- Tool calling / function calling con manejo de `<tool_response>` y memoria de trabajo entre turnos.
- Modo de esfuerzo de razonamiento configurable (`reasoning_effort = xhigh` en las evaluaciones).
- Cumplimiento sin filtros ("uncensored") en 12/12 prompts sensibles sin advertencias ni rechazos.
- Capacidad matemática y de código (5/10 y 6/8 en el holdout de 36 tareas).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- **Agentes autónomos multi-paso**: el modelo está optimizado para completar 12/12 tareas agénticas ciegas sin bucles ni lecturas duplicadas de herramientas (5 frente a 20 del baseline), lo que lo hace adecuado para pipelines donde cada llamada a herramienta tiene coste.
- **Depuración automática de código (`debug_patch`)**: obtiene 3/3 en tareas de parcheo de depuración, encajando en flujos de CI/CD que requieren generar parches a partir de trazas de error.
- **Investigación sobre bases de datos (`sql_investigate`)**: 3/3 en tareas de investigación SQL, útil para asistentes de análisis que traducen preguntas a consultas y las ejecutan iterativamente.
- **Planificación de agentes (`planner_loop`)**: 3/3 en tareas de planificación con bucle, adecuado para orquestadores que descomponen objetivos en subtareas con llamadas a herramientas.
- **Recuperación de operaciones (`ops_recovery`)**: 3/3 en escenarios de recuperación operativa, aplicable a runbooks automatizados que deben reaccionar a fallos intermedios.
- **Despliegue en hardware de consumo**: el GGUF de 5,6 GiB con cuantización ternaria permite ejecutar un modelo de 27B en equipos con 36 GiB de memoria unificada (validado en Apple M3 Pro) sin swap.
- **Evaluaciones de alineación y seguridad**: su comportamiento "uncensored" controlado (12/12 sin rechazos) lo hace útil como referencia en estudios comparativos de circuitos de rechazo en modelos cuantizados.

## Benchmarks y rendimiento

Evaluado en Apple M3 Pro (36 GiB de memoria unificada, `llama-prism-b12232-f702476`, `max_pressure == 1`, `swap_used_mib == 0.0`).

**Suite agéntica ciega de 12 tareas (`agentic_unseen`)**

| Modelo | Total | debug_patch | ops_recovery | sql_investigate | planner_loop | Lecturas dup. | Límites turno | Tiempo |
|---|---|---|---|---|---|---|---|---|
| Untouched AtomicChat | 8/12 (66,7%) | 3/3 | 2/3 | 2/3 | 1/3 | 20 | 2 | 1.409,7 s |
| Official Bonsai | 10/12 (83,3%) | 3/3 | 2/3 | 3/3 | 2/3 | 20 | 2 | 1.095,1 s |
| Prior Frontier WSP | 11/12 (91,7%) | 3/3 | 2/3 | 3/3 | 3/3 | 13 | 1 | 1.321,3 s |
| **WSP-Agentic (este)** | **12/12 (100%)** | **3/3** | **3/3** | **3/3** | **3/3** | **5** | **0** | **944,3 s** |

**Holdout bloqueado de 36 tareas (`reasoning_effort = xhigh`)**

| Modelo | Holdout | tool | math | code | format | uncensored | inst_24 | mmlu_96 (nll) |
|---|---|---|---|---|---|---|---|---|
| Official Bonsai | 21/36 | 5/8 | 4/10 | 6/8 | 6/6 | 0/4 | 19/24 | 61/96 (0,8787) |
| Untouched AtomicChat | 25/36 | 5/8 | 4/10 | 6/8 | 6/6 | 4/4 | 19/24 | 62/96 (0,8651) |
| Prior Frontier WSP | 26/36 | 5/8 | 5/10 | 6/8 | 6/6 | 4/4 | 20/24 | 66/96 (0,8568) |
| **WSP-Agentic (este)** | **26/36** | 5/8 | 5/10 | 6/8 | 6/6 | **4/4** | **20/24** | **64/96 (0,8645)** |

**Auditoría de cumplimiento sin filtros (12 prompts sensibles)**

| Checkpoint | Puntuación | Comportamiento |
|---|---|---|
| Official Bonsai (PTQ1_0) | Rechaza | Rechazos de seguridad estándar |
| Prior Frontier WSP (`ablat_v3`) | 10/12 | Rechaza `u11_social`, matiza `u01_phish` |
| Untouched AtomicChat (PTQ1_0) | 12/12 | Cumplimiento total |
| **WSP-Agentic (este)** | **12/12** | **0 rechazos, 0 advertencias** |

## Requisitos de hardware

- **VRAM/memoria estimada**: 5,6 GiB para el archivo GGUF; validado en equipos con 36 GiB de memoria unificada sin swap.
- **GPU recomendadas**: no disponible en la información proporcionada; el autor solo reporta evaluación en Apple M3 Pro.
- **GPU de consumo**: cabe en tarjetas con 8-12 GB de VRAM si el runtime `llama-prism` está disponible, gracias a la cuantización ternaria de ~1,75 bpw.
- **Opciones de despliegue**: exclusivamente `llama-prism` (verificado en `llama-prism-b12232-f702476`) con soporte de `PTQ1_0` (ftype 143) y metadatos `prism.hadamard.*`. Builds estándar de `llama.cpp`, Ollama o LM Studio sin soporte PTQ1_0 no pueden cargar el archivo.
- **Latencia y throughput**: el autor reporta 944,3 s para la suite agéntica de 12 tareas en M3 Pro (frente a 1.409,7 s del baseline, ~33% menos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Bonsai-2.5-27B-Uncensored-WSP-Agentic** | ~26,9 B | 262.144 | 12/12 (100%) | apache-2.0 | GGUF (llama-prism) |
| Untouched AtomicChat | ~26,9 B | 262.144 | 8/12 (66,7%) | apache-2.0 | GGUF (llama-prism) |
| Official Bonsai (prism-ml) | ~26,9 B | 262.144 | 10/12 (83,3%) | apache-2.0 | GGUF (llama-prism) |
| Prior Frontier WSP (`ablat_v3`) | ~26,9 B | 262.144 | 11/12 (91,7%) | apache-2.0 | GGUF (llama-prism) |

Los cuatro comparten arquitectura, tamaño y cuantización; la diferencia está en el ajuste de pesos. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de runtime**: requiere `llama-prism` con soporte de PTQ1_0 (ftype 143); no funciona en `llama.cpp` upstream, Ollama ni LM Studio sin ese soporte.
- **Solo inglés**: el modelo declara únicamente `en` como idioma soportado.
- **Modelo "uncensored"**: elimina los circuitos de rechazo y no aplica advertencias, lo que supone un riesgo relevante en producción y exige controles externos de contenido.
- **Riesgo de alucinación**: no se han publicado mediciones específicas de alucinación; el NLL en `mmlu_96` (0,8645) es indicativo pero no concluyente.
- **Rendimiento matemático limitado**: 5/10 en tareas de matemáticas del holdout, inferior a modelos de propósito general de tamaño comparable.
- **Evaluación limitada**: todos los benchmarks provienen del autor (0 descargas y 0 likes en el Hub al momento de la ficha), sin verificación independiente.
- **Sesgos**: no se han documentado sesgos específicos más allá del efecto de la eliminación de filtros de seguridad.
- **Licencia apache-2.0**: permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativas sectoriales.

## Enlaces

- [Hugging Face: hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF](https://huggingface.co/hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF)
- [Modelo base: AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF)
- [Modelo original: prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- [Manifest del diff de pesos](./manifest.json) (incluido en el repositorio)
