# nbKPS/Vellum-v3-GGUF

## Resumen

Vellum v3 es un ajuste fino (finetune) del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado de forma independiente por nbKPS (Kith Precision Services) y distribuido en formato GGUF. La arquitectura es del tipo MoE ligera con un bucle recurrente de tres pasadas (`inkling2_loop`, 24 capas × 3 pasadas) y un total de aproximadamente 27.000 millones de parametros, según los metadatos del Hub. Está orientado a generación de texto para tareas de programación, razonamiento y uso agéntico con llamadas a herramientas nativas.

El entrenamiento posterior se realizó sobre silicio de Apple (Metal) mediante la herramienta de código abierto Kith Incubator, con selección on-policy de turnos completos y destilación on-policy (OPD) a partir de `Inkwell v2`. El modelo se sirve con un runtime propio llamado Annul, que incorpora decodificación especulativa sin modelo borrador (SoloSpec), prefill INT4 y cuantización de KV cache en 4 bits (TQ4).

Su relevancia actual radica en que combina un tamaño de ~27.000 millones de parametros con cuantizaciones agresivas (IQ2_M y MXFP4) que permiten ejecutarlo en una GPU de consumo de 24 GB (RTX 3090) con ventanas de contexto declaradas de hasta 1M tokens, algo poco común en modelos de esta categoría. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE recurrente (24 capas × 3 pasadas, `inkling2_loop`) |
| Parametros totales | ~26.976.354.816 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (declarado por el autor con el runtime Annul y KV TQ4); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | GGUF `MXFP4`, GGUF `IQ2_M` (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; tensores expertos de fusión en F32 en el merge (pesos base en MXFP4 o IQ2_M) |

## Arquitectura y entrenamiento

El modelo deriva de `thinkingmachines/Inkling-2-Mini`, un transformer MoE con un mecanismo de bucle recurrente de 3 pasadas sobre 24 capas. Vellum v3 incorpora controladores de bucle nativos en los bloques 6 a 17 (`loop_msg_query`, `loop_q/k/v/ffn_ctrl_forget` y `loop_ffn_ctrl_gain`) y adaptadores LoRA en la salida de atención de los bloques 14 a 23 (`r=16`, alfa=32). El post-entrenamiento se hizo nativamente sobre Apple Silicon Metal con Kith Incubator, combinando selección on-policy de turnos completos (207 turnos de entrenamiento y 23 de validación en tareas de agéntico, coding, razonamiento y SWE, con `tool_calls` nativos) y OPD con av difuminada a cero (`adv_t = max(lp_Inkwell_v2 - lp_Vellum, 0)`) desde `Inkwell v2`. La fusión de los 118 tensores afectados se realizó en F32 exacto, manteniendo los tensores de expertos byte a byte idénticos a los de la cuantización original.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Programación y tareas de ingeniería de software (SWE) con énfasis explícito en el ajuste.
- Matemáticas y ciencia (destacadas en los resultados reportados por el autor).
- Uso agéntico con llamadas a herramientas (`tool_calls` nativos).
- Modo de razonamiento con etiquetas think (mencionado en la model card como parte del formato).
- Ejecución con contexto largo declarada (hasta 1M tokens con el runtime Annul y KV cuantizada).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en IDE: el modelo genera código en Python y otros lenguajes con type hints, aprovechando su ajuste específico en tareas de coding; el alcance de contexto de 1M tokens permite incluir archivos grandes o repositorios parciales en el prompt.
- Agentes autónomos con herramientas: soporta `tool_calls` nativos y turnos de razonamiento encadenados, adecuado para flujos como consulta a APIs, ejecución de comandos y verificación de resultados.
- Atención al cliente multi-turno: el contexto largo y la naturaleza conversacional permiten mantener sesiones extensas sin perder el hilo; se puede servir con múltiples slots si el proxy gestiona `scope_key` por usuario.
- Generación de documentación técnica: el modelo puede resumir y redactar a partir de ficheros de código extensos introducidos en el prompt.
- Automatización de tareas de mantenimiento de software (SWE): descripción de bugs, generación de parches y revisión de cambios integrables en CI/CD mediante el endpoint compatible con OpenAI.
- Prototipado y evaluación de modelos en hardware de consumo: con la cuantización IQ2_M cabe en una RTX 3090 de 24 GB, lo que permite experimentar localmente con un MoE de ~27.000 millones de parámetros sin clúster.

## Benchmarks y rendimiento

Los resultados son autoresportados por el creador sobre el tablero interno `full-904-v6` (configuración `EFFORT=low TEMP=0.85 TOP_P=1 TOP_K=0 MIN_P=0.05`), no son benchmarks públicos estandarizados.

| Conjunto | Resultado |
|---|---|
| Full 904-play board | 898/904 (99,34%) |
| Unseen (692/697) | 99,28% |
| Math | 171/171 (100,0%) |
| Science | 150/150 (100,0%) |
| Coding | 149/150 (99,3%) |
| SWE | 149/150 (99,3%) |
| Reasoning | 148/150 (98,7%) |
| Agentic | 131/133 (98,5%) |
| Tier hard | 60/60 (100,0%) |
| Formato válido | 738/738 (100,0%) |
| A/B 152-play vs Vellum-v1 | 152/152 (100,0%) frente a 151/152 (99,3%) |

No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 25,9 GB en total para todas las cuantizaciones; la variante IQ2_M cabe con KV TQ4 en una GPU de 24 GB según las instrucciones del autor (RTX 3090 con `0` spills en la prueba reportada).
- GPU recomendadas: NVIDIA RTX 3090 (Catalyst-CUDA `sm_86`), AMD Ryzen AI Max+ 395 / Strix Halo (128 GB de memoria unificada, Catalyst-AQL `gfx1151`) y Apple Silicon (Catalyst-Metal `arm64`).
- GPU consumer: sí, la RTX 3090 de 24 GB es el caso de referencia del autor; para cuantización MXFP4 no se detalla el requisito mínimo.
- Opciones de despliegue: runtime Annul (`annul_vellum_serve`, licencia Apache 2.0) con kernel CUDA, AQL o Metal; endpoint compatible con `/v1/chat/completions`. No se indican opciones con vLLM, llama.cpp ni Ollama.
- Throughput y latencia: se mencionan mediciones de throughput en vivo, pero el dato numérico queda cortado en la información disponible; no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vellum v3 (nbKPS) | ~27.000 M (MoE recurrente) | Hasta 1M (con Annul + TQ4) | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | ~27.000 M | no disponible | no disponible en la información | Rigging Face (base) |
| Vellum-v1 (Annul) | ~27.000 M | no disponible | no disponible en la información | citado por el autor, sin enlace en la información |
| Inkwell v2 (Thinking Machines) | no disponible | no disponible | no disponible en la información | citado como fuente de OPD |

La comparativa se limita a los modelos mencionados en la model card, ya que no se proporcionan datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- Las puntuaciones de rendimiento son autoresportadas sobre un tablero interno; no equivalen a benchmarks públicos verificados independientemente.
- Los parámetros activos no están disponibles, lo que dificulta estimar coste de inferencia real.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés no está garantizado.
- La decodificación SoloSpec requiere un adaptador no incluido en esta release; sin él hay que omitir las opciones `--solospec-`.
- Aviso de seguridad del autor: las versiones de Annul anteriores al commit `692ca88` permiten que la cabecera `X-Annul-Cache-Namespace` sobrescriba el campo de propietario; se recomienda compilar desde ese commit o posterior y limpiar la cabecera en el proxy si hay usuarios compartidos.
- En servidores compartidos, los clientes que no envían `scope_key` comparten la misma sesión de prompts reutilizados.
- Este es un derivado independiente de Inkling 2 Mini, no respaldado ni desarrollado por Thinking Machines Lab.
- Riesgo de alucinación: no se han publicado tasas específicas.
- Para uso comercial, la licencia Apache 2.0 del ajuste permite uso comercial, pero el estado de licencia del modelo base no se detalla en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Vellum-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta Kith Incubator: https://github.com/Kith-Precision-Services
- Nota de seguridad sobre `X-Annul-Cache-Namespace`: https://github.com/Kith-Precision-Services/annul/blob/main/docs/KEPT-PROMPTS-NOTE-2026-12-27.md
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
