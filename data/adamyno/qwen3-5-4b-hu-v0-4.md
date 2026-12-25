# Adamyno/Qwen3.5-4B-hu-v0.4

## Resumen
`Adamyno/Qwen3.5-4B-hu-v0.4` es un adaptador LoRA en húngaro para el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario Adamyno. Su objetivo es reforzar las capacidades en lengua húngara y, muy especialmente, la fiabilidad en la toma de decisiones de uso de herramientas (tool-use), manteniendo al mismo tiempo las capacidades externas del modelo base. Se trata de una versión etiquetada como `v0.4` (`calib_sft_v4`), distinta de la rama principal (`main`, etiqueta `v0.7`, `calib_sft_v7`), que prioriza una conversación más natural en húngaro.

El modelo parte de dos rondas de entrenamiento continuado (CPT) en textos húngaros y de una ronda de SFT verificada externamente, con un LoRA de rango 64 (`lr=2e-6`, ~239 pasos). Las evaluaciones reportadas por el autor muestran una mejora notable en ToolWorld v3.1 (52,08 % frente al 32,29 % del modelo base) y ligeras ganancias en MMLU-Pro a 4096 tokens (67,86 % frente a 67,32 %), si bien pierde rendimiento en IFEval strict y en matemática GSM en húngaro.

El proyecto se publica como edición experimental comunitaria con licencia Apache-2.0, coherente con la licencia del base `Qwen/Qwen3.5-4B`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer `Qwen/Qwen3.5-4B` |
| Parametros totales | No disponible (recuento de parámetros sin verificar; el autor desaconseja inferir tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) o no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes publicadas en el repositorio); cuantizaciones específicas no detalladas |
| Idiomas soportados | Húngaro (hu), Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (librería `peft`, `r=64`, `alpha=64`, `lr=2e-6`, ~239 pasos) aplicado sobre el modelo base `Qwen/Qwen3.5-4B`. El entrenamiento se hizo en dos etapas: primero dos pasos de entrenamiento continuado (CPT) sobre textos en húngaro y, después, una ronda de SFT con datos verificados externamente. No se incluyeron en el entrenamiento salidas no verificadas del propio modelo, ni datos personales de empresas o individuos.

El adaptador se enmarca en la línea de trabajo del autor sobre Qwen3.5-4B en húngaro, compartiendo el mismo punto de partida (dos pasos de CPT) con la variante `v7` (etiqueta `main`), pero con una mezcla de SFT distinta orientada a la fiabilidad en decisiones de herramienta y a retener capacidades externas. El modelo se usa con la plantilla de chat de Qwen, el formato de herramienta `<tool_call>` y, en llama.cpp, con la opción `--jinja`. Para respuestas directas (non-thinking) se recomienda pasar `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades
- Generación de texto conversacional en húngaro e inglés.
- Toma de decisiones de uso de herramientas (tool-use) reforzada respecto al base: ToolWorld v3.1 pasa de 32,29 % a 52,08 %.
- Soporte de formato de herramienta `<tool_call>` con plantilla de chat de Qwen.
- Ejecución de código tipo Bash en sandbox: 30/40 (75,0 %) en Q8, igual que el base.
- Programación C++ con `g++`: 7/24 (29,2 %) en Q8, ligeramente por encima del base (6/24, 25,0 %).
- Razonamiento y compresión de conocimiento general: MMLU-Pro 67,86 % a 4096 tokens (base 67,32 %).
- Lógica en húngaro: 90,5 % en el conjunto de 200 preguntas (base 91,5 %).
- Modo thinking desactivable mediante `enable_thinking` en la plantilla de chat (en base Qwen).
- Capacidad multilingüe limitada al par húngaro-inglés; otras lenguas no están declaradas.

## Casos de uso
- **Asistentes conversacionales en húngaro**: el adaptador mejora la fluidez y corrección en húngaro respecto al base, y el `v4` produce respuestas concisas y directas, algo adecuado para agentes de atención al usuario en ese idioma con contexto de conversación multi-turno.
- **Automatización de agentes con tool-use**: la mejora de ToolWorld (52,08 % vs 32,29 %) lo hace útil en flujos que requieran elegir entre varias herramientas o invocar funciones externas siguiendo un esquema fijo.
- **Operación de tareas de línea de comandos**: con un 75,0 % en el sandbox de Bash y 29,2 % en C++, puede asistir en tareas de automatización de scripts y pipelines técnicos que no exijan cadenas de razonamiento muy profundas.
- **Copiloto de atención técnica en húngaro-inglés**: adecuado para empresas húngaras que necesiten asistencia bilingüe en soporte o documentación interna, con respuestas directas sin modo think.
- **Investigación lingüística y entrenamiento de modelos húngaros**: al publicarse como LoRA con procedimiento documentado (CPT + SFT con `r=64`), sirve como línea base reproducible para experimentos de ajuste fino en húngaro.
- **Evaluación comparativa de adaptadores LoRA**: dado que el autor publica métricas del base y de la variante `v7` frente a `v4`, este modelo es útil como referencia controlada para comparar estrategias de SFT en la misma familia.
- **Pipelines de razonamiento con MMLU-Pro**: para tareas de QA de conocimiento donde se requiere contexto de hasta 4096 tokens, mantiene el rendimiento del base y lo supera ligeramente.

## Benchmarks y rendimiento
Resultados reportados por el autor (comparativa `base` vs `v4`, greedy non-thinking, servidor propio, protocolo `local-variant`):

| Benchmark | `Qwen3.5-4B` base | `v4` (este modelo) |
|---|---:|---:|
| LiveCodeBench v6 (200) non-thinking pass@1 | 52,5 % | 51,0 % |
| IFEval prompt-level strict (541) | 82,44 % | 79,85 % |
| MMLU-Pro (560) max_tokens=1024 | 48,93 % | 51,61 % |
| MMLU-Pro (560) max_tokens=4096 | 67,32 % | 67,86 % |
| Lógica en húngaro (200, Q8) | 91,5 % | 90,5 % |
| GSM matemática húngara (200, Q8) | 82,0 % | 79,5 % |
| C++ `g++` (24, Q8) | 6/24 (25,0 %) | 7/24 (29,2 %) |
| Bash sandbox (40, Q8) | 30/40 (75,0 %) | 30/40 (75,0 %) |
| ToolWorld v3.1 total (Q8) | 32,29 % | 52,08 % |
| ToolWorld wildcard bash | 41,7 % | 50,0 % |
| Terminal-Bench 2.1 pilot (15 tareas) | 2/15 (15/15 trial) | solo 4 trials ejecutados; no comparable |

En el informe del autor se menciona además, en la descripción textual, un resultado de 61,11 % en "LCB36 a 32k thinking" como el más alto de su línea, aunque no se incluye en la tabla comparativa.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el recuento de parámetros no está verificado y el autor desaconseja inferir tamaño de pesos o VRAM a partir de él. El adaptador LoRA añade poca memoria sobre el base `Qwen3.5-4B`.
- La inferencia requiere cargar primero `Qwen/Qwen3.5-4B` (en `float16` en el ejemplo del autor) y enganchar el adaptador `PeftModel` desde la revisión `v0.4`.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPUs de consumo: no disponible como dato verificado. Existen pesos GGUF publicados en el repositorio, lo que permite usarlo con llama.cpp y Ollama, pero el documento no detalla requisitos concretos.
- Opciones de despliegue: `peft` (transformers), `llama.cpp` con `--jinja`, y GGUF (probablemente compatible con otros runners GGUF); uso con vLLM o TGI no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Params | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Adamyno/Qwen3.5-4B-hu-v0.4` (este) | No disponible (LoRA sobre Qwen3.5-4B) | No disponible | ToolWorld v3.1 52,08 %; MMLU-Pro 4096 67,86 % | Apache-2.0 | HF (Adamyno/Qwen3.5-4B-hu-v0.4) |
| `Qwen/Qwen3.5-4B` (base) | No disponible | No disponible | ToolWorld v3.1 32,29 %; MMLU-Pro 4096 67,32 % | Apache-2.0 | HF (Qwen) |
| `Adamyno/Qwen3.5-4B-hu` `v0.7` (`main`) | No disponible (LoRA sobre Qwen3.5-4B) | No disponible | ToolWorld v3.1 48,44 %; HU GSM 83,0 %; MMLU-Pro 4096 66,61 % | Apache-2.0 | HF (mismo repositorio) |
| Otras alternativas de la misma categoría (Qwen u otros) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han documentado en la información disponible comparativas con modelos de otros autores.

## Limitaciones y advertencias
- Modelo experimental comunitario; no se han publicado resultados propios de calibración o auditoría más allá de las métricas del autor.
- IFEval strict desciende frente al base (79,85 % vs 82,44 %): el seguimiento estricto de instrucciones en formato se degrada ligeramente.
- Matemática GSM en húngaro empeora frente al base (79,5 % vs 82,0 %, -2,5 puntos).
- LiveCodeBench v6 non-thinking no mejora (51,0 % vs 52,5 % del base).
- En tareas fuera de los simuladores de herramientas, el modelo puede alucinar hechos poco frecuentes o números de sección/§; ante incertidumbre tiende a dar recomendaciones genéricas en lugar de mostrar duda.
- El modelo no está verificado documento a documento; los resultados de Terminal-Bench 2.1 pilot no son comparables (solo se ejecutaron 4 trials).
- El recuento de parámetros del repositorio no está verificado, por lo que no se debe deducir tamaño de pesos ni requisitos de VRAM a partir de él.
- Capacidad limitada a húngaro e inglés; no declare soporte multilingüe adicional.
- Es una etiqueta `v0.4` dentro de un repositorio cuyo `main` apunta a `v0.7`; hay que fijar la revisión `v0.4` al cargar el adaptador para evitar cargar la versión equivocada.
- Licencia Apache-2.0, igual que el base, lo que permite uso comercial sin restricciones adicionales explícitas por parte del autor.
- El uso de "no-thinking" requiere pasar explícitamente `chat_template_kwargs: {"enable_thinking": false}`; el formato de herramienta debe ser `<tool_call>`.

## Enlaces
- Hugging Face: https://huggingface.co/Adamyno/Qwen3.5-4B-hu-v0.4
- Rama `main` / etiqueta `v0.7`: https://huggingface.co/Adamyno/Qwen3.5-4B-hu/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
