# jolovicdev/ratchet-next-4b

## Resumen

Ratchet-Next 4B es un modelo de prediccion de proxima edicion (next-edit prediction) y autocompletado de codigo en linea, ajustado por fine-tuning a partir de `Qwen/Qwen3.5-4B-Base` por el desarrollador jolovicdev. Su funcion es predecir parches de diff anclados (`<path>:<line>\n-old\n+new`) sobre un fichero de codigo abierto, a partir del contexto de fragmentos vistos recientemente, el contenido actual del fichero, el historial de ediciones y la posicion del cursor. Cuando no procede ninguna edicion, devuelve cadena vacia.

El checkpoint es solo texto: se han eliminado los 297 tensores del codificador de vision del modelo base, quedando en 4.205.751.296 parametros reales (4,33B declarados por el autor). Conserva la cabeza nativa de Multi-Token Prediction (MTP) de una capa, entrenada conjuntamente para decodificacion especulativa rapida en vLLM y llama.cpp. La arquitectura subyacente es un transformer hibrido con atencion GQA completa combinada con Gated DeltaNet en proporcion 3:1, 32 capas, `hidden=2560` y vocabulario de 248.320 tokens.

Es relevante porque ocupa un nicho poco cubierto: asistencia de edicion local en el editor (estilo Tab autocomplete / Next Edit Suggestions) con licencia Apache 2.0, pesos GGUF de 2,62 GB (Q4_K_M) y 4,61 GB (Q8_0), y un rendimiento declarado de 273 tok/s p50 en una RTX 5070 Ti. El entrenamiento combina SFT con MTP conjunto y una segunda fase de RL verificable con Dr. GRPO sobre recompensas deterministas de validez de diff.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas con atencion 3:1 Gated DeltaNet + GQA completa; cabeza MTP nativa de 1 capa (`mtp_num_hidden_layers=1`) |
| Parametros totales | 4.205.751.296 (4,33B declarados; solo texto, sin codificador de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,62 GB) y Q8_0 (4,61 GB) publicados; BF16 para vLLM |
| Idiomas soportados | Ingles y codigo en Python, TypeScript, Go, Rust y Java |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors`); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3_5ForCausalLM`, un transformer hibrido de 32 capas que intercala atencion Gated DeltaNet con atencion GQA completa en proporcion 3:1, con `hidden=2560` y un vocabulario de 248.320 tokens. Se ha eliminado por completo el codificador de vision (297 tensores) para dejar un checkpoint estrictamente de texto, y se ha conservado la cabeza MTP de una capa del modelo base, que se entrena de forma conjunta y se almacena aparte en `model-mtp.safetensors`. Esta cabeza habilita decodificacion especulativa nativa en vLLM y llama.cpp.

El entrenamiento se realizo en dos fases sobre un dataset privado, estrictamente disjunto por repositorio, de 16.588 ejemplos (13.712 de entrenamiento, 1.364 de validacion y 1.512 de test retenido, repartidos en 654 repositorios; 58% ediciones y 42% no-op). La fase 1 consistio en SFT completo en BF16 durante 3 epocas (`lr=3e-5`, schedule coseno, loss solo sobre la completacion, `L = L_ce + 0.1 * L_mtp`, con aumento de ventana estrecha al 30%). La fase 2 aplico Dr. GRPO on-policy con rollouts en vLLM, normalizacion de longitud por constante fija, penalizacion KL Schulman k3 (`kl_coef=0.06`, `lr=2.5e-6`) y actualizaciones MTP coadaptadas sobre trayectorias de alta recompensa. Las recompensas deterministas puntuan la validez del diff anclado segun 17 reglas, la anti-reversion, la anti-borrado de cursor, la limpieza del AST de Python, la calibracion de no-op y el F1 de line-diff.

## Capacidades

- Prediccion de proxima edicion (Next Edit Suggestions) sobre ficheros abiertos, emitiendo parches anclados con formato `<path>:<line>` seguido de lineas `-old` y `+new`.
- Autocompletado tipo Tab en el editor, con priorizacion de ediciones cercanas al cursor.
- Edicion en linea multi-parche: puede emitir una secuencia ordenada de cambios por prioridad y flujo.
- Calibracion de no-op: devuelve cadena vacia cuando no procede editar, evitando sugerencias espurias.
- Soporte de cinco lenguajes de programacion: Python, TypeScript, Go, Rust y Java.
- Uso de historial de diffs para evitar revertir el ultimo cambio del desarrollador (anti-revert) y para no borrar el cursor (anti-cursor-wipe).
- Razonamiento sobre contexto multi-fichero: recibe fragmentos de codigo vistos recientemente y puede sugerir ediciones en ficheros distintos del actual (recall cross-file declarado del 43,5%).
- Decodificacion especulativa mediante cabeza MTP nativa, compatible con vLLM y llama.cpp.
- No dispone de capacidades de vision (codificador eliminado), audio ni tool calling declaradas en la informacion disponible.

## Casos de uso

- Autocompletado Tab en IDE: el modelo recibe el fichero actual con numeros de linea y la posicion del cursor al final del prompt para reutilizar la cache KV, y devuelve el parche de edicion mas probable. Es adecuado por su baja latencia (43,3 ms por peticion en H100 con batching) y su calibracion de no-op.
- Sugerencias de proxima edicion en editores tipo VS Code o Zed: tras cada cambio del desarrollador, se envia el historial de diffs reciente y el modelo propone la siguiente edicion coherente, priorizando lineas adyacentes al cursor.
- Refactorizacion asistida en linea: dado un fichero con un error evidente (por ejemplo, un operador aritmetico incorrecto), el modelo emite el parche anclado que corrige la linea; su validez estricta de parche declarada es del 96,0% con las 17 reglas.
- Correccion de errores de sintaxis en Python: la recompensa de limpieza de AST durante el RL favorece ediciones que mantienen el codigo parseable (91,6% de AST limpio en test), lo que lo hace util para sugerencias que no rompan el arbol sintactico.
- Despliegue local en estaciones de trabajo de desarrollador: con GGUF Q4_K_M de 2,62 GB cabe en GPUs de consumo de 4 a 8 GB de VRAM y corre en llama.cpp a 273 tok/s p50 en una RTX 5070 Ti, sin dependencia de servicios en la nube.
- Edicion multi-fichero en monorepos: el modelo puede sugerir cambios en ficheros distintos del abierto a partir de los fragmentos vistos recientemente (recall cross-file del 43,5% frente al 0,0% de Zeta 2.1 en el mismo encuadre), util para actualizaciones de API que afectan a varios modulos.
- Integracion en pipelines de CI de revision de codigo: los parches anclados son parseables y verificables, lo que permite validarlos automaticamente antes de aplicarlos o de presentarlos como sugerencia al revisor.

## Benchmarks y rendimiento

Evaluacion sobre 1.512 filas de test retenido en 38 repositorios no vistos, en BF16 con vLLM. Zeta 2.1 (8B, basado en Seed-Coder-8B-Base) se evaluo en el mismo encuadre de tarea, convertido a su formato nativo de prompt multi-region; el autor advierte que los resultados reflejan esta distribucion de edicion y no la suite interna de Zed.

| Metrica | Ratchet-Next 4B (SFT) | Ratchet-Next 4B (SFT + Dr. GRPO) | Zeta 2.1 (8B) |
|---|---:|---:|---:|
| Parametros | 4,33B | 4,33B | 8,0B |
| Critical Patch Validity | 98,9% | 98,9% | 100,0% |
| Strict 17-Rule Validity | 96,2% | 96,0% | no disponible |
| No History Revert | 99,93% | 99,93% | no disponible |
| No Cursor Wipe | 99,21% | 99,21% | no disponible |
| Python AST Clean | 90,1% | 91,6% | no disponible |
| Edit Anchor Acc (+-1 linea) | 81,2% | 82,2% | no disponible |
| Edit Exact Match (877 ediciones) | 18,5% | 18,8% | 16,6% |
| Missed Edits as No-Op (menor es mejor) | 13,3% | 11,9% | 41,8% |
| Edit Line-Diff F1 (single-file, 831 ediciones) | 44,5% | 45,6% | 33,9% |
| Edit Line-Diff F1 (todas las 877 ediciones) | 42,3% | 43,3% | 34,5% |
| No-Op F1 (precision / recall) | 85,5% (82,8 / 88,5) | 86,0% (84,3 / 87,7) | 76,8% (63,0 / 98,3) |
| Cross-File Edit Recall (46 filas) | 43,5% | 43,5% | 0,0% |
| Avg Output Tokens (p90) | 61,0 (164) | 62,3 (168) | 111,8 (328) |
| Latencia en H100 con batching | 43,2 ms/pet | 43,3 ms/pet | 60,7 ms/pet |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,62 GB de pesos y Q8_0 4,61 GB; el autor indica que el modelo cabe en 4 a 8 GB de VRAM en formato GGUF.
- GPU recomendadas: RTX 5070 Ti para el rendimiento declarado de 273 tok/s p50 en llama.cpp; H100 para despliegue con batching (43,3 ms por peticion). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-8 GB de VRAM para las cuantizaciones GGUF publicadas.
- Opciones de despliegue: vLLM (con decodificacion especulativa MTP), llama.cpp (GGUF con MTP nativo embebido) y transformers (pesos safetensors). No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 273 tok/s p50 en RTX 5070 Ti con llama.cpp; 43,3 ms por peticion en H100 con batching y vLLM. La salida media es de 62,3 tokens (p90 de 168), lo que limita el coste por sugerencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ratchet-Next 4B | 4,33B (solo texto) | no disponible | Next-edit prediction e inline edit, 5 lenguajes, MTP nativo | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Zeta 2.1 | 8,0B | no disponible | Next-edit prediction (base Seed-Coder-8B-Base) | no disponible | Hugging Face (`zed-industries/zeta-2.1`) |
| Qwen3.5-4B-Base | 4B (con vision) | no disponible | Modelo base generalista multimodal | no disponible | Hugging Face (`Qwen/Qwen3.5-4B-Base`) |

Frente a Zeta 2.1, Ratchet-Next 4B obtiene mejor F1 de line-diff (43,3% frente a 34,5%), mucho menor porcentaje de ediciones perdidas tratadas como no-op (11,9% frente a 41,8%) y recall cross-file positivo (43,5% frente a 0,0%), con la mitad de parametros y menor latencia (43,3 frente a 60,7 ms por peticion). Zeta 2.1 mantiene ventaja en validez critica de parche (100,0% frente a 98,9%). No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre Python, TypeScript, Go, Rust y Java; otros lenguajes quedan fuera del entrenamiento declarado.
- El modelo esta entrenado unicamente en ingles y codigo; no se garantiza un comportamiento correcto con prompts en castellano u otros idiomas naturales.
- El dataset de entrenamiento es privado y no se publica, lo que impide auditar la composicion y los sesgos de los repositorios de origen.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el tamano de las ventanas de fichero e historial en produccion.
- La validez estricta de parche es del 96,0%, por lo que aproximadamente 1 de cada 25 sugerencias puede no cumplir las 17 reglas de formato o seguridad; es necesario validar los parches antes de aplicarlos automaticamente.
- El exact match de edicion es bajo (18,8%), por lo que el modelo es mas adecuado como sugerencia asistida que como aplicador automatico de cambios.
- El porcentaje de ediciones reales clasificadas como no-op es del 11,9%, es decir, el modelo omite sugerencias validas en ese porcentaje de casos.
- Los benchmarks proceden del propio autor y usan un encuadre de tarea convertido al formato de Zeta 2.1; no equivalen a la evaluacion interna de Zed ni a una comparacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE.md` del repositorio por posibles atribuciones adicionales.
- El modelo no incluye vision ni audio; cualquier caso de uso multimodal requiere el modelo base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jolovicdev/ratchet-next-4b
- GGUF cuantizados: https://huggingface.co/jolovicdev/ratchet-next-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo comparado Zeta 2.1: https://huggingface.co/zed-industries/zeta-2.1
