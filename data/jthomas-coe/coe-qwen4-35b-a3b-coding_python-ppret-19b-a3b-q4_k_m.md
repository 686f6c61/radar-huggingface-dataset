# JThomas-CoE/coe-qwen4-35b-a3b-coding_python-ppret-19b-a3b-q4_k_m

## Resumen

`coe-qwen4-35b-a3b-coding_python-ppret-19b-a3b-q4_k_m` es un modelo derivado de Qwen/Qwen4-35B-A3B especializado en código Python, desarrollado por JThomas-CoE dentro del programa College of Experts (CoE) Qwen4. Se construye mediante poda guiada por dominio de los expertos enrutados (MoE) del modelo padre: se reducen de 256 a 128 expertos por capa en las 41 capas MoE (40 del tronco más la capa MTP), lo que reduce la huella de 35,17 GB a 24,78 GB (−29,6%), y después se reentrena en tres épocas la atención y los expertos compartidos con LoRA de rango 16, fusionado directamente en la rejilla de cuantización Q4_K_M sin aumento de tamaño de archivo.

El resultado es una versión afinada (variante `mixed_r16_v2_e3`, "attention+shared trained") del especialista Python podado, pensada para emitir código correcto con menos bucles de generación que la versión sin entrenar (de 15 intentos con bucle en HumanEval-164 se pasa a 0). Es relevante ahora porque demuestra que es viable ejecutar un MoE grande de 35B en una APU de consumo (Ryzen AI Max con Radeon 8060S) mediante poda estructural más reparación de cuantización, y porque sirve como punto de partida para experimentos posteriores de destilación, DAgger y SFT de expertos enrutados del programa.

Se publica como artefacto de investigación en formato GGUF (Q4_K_M), licencia Apache 2.0, solo en inglés y con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 41 capas MoE (40 de tronco + 1 MTP), 10 capas de atención completa y tabla Engram |
| Parametros totales | 39.857.162.112 segun metadatos del Hub (el nombre indica 19B-A3B tras poda) |
| Parametros activos | 3B (indicado por el sufijo A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible en la ficha (las evaluaciones de LiveCodeBench-75 se ejecutaron con ventana de 32k) |
| Tipos de cuantizacion | Q4_K_M (build `UD-Q4_K_M` de unsloth, con imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE con 40 capas de tronco y una capa MTP (`blk.40`) con cabezas `nextn.*`. La poda K128 reduce los expertos enrutados de 256 a 128 por capa en todas las 41 capas MoE. El criterio de selección se obtiene perfilando las activaciones de código en 5 dominios (1.067.453 tokens, 661 muestras): se conserva el top-128 con mayor masa de cómputo por capa y se sustituyen los 8 expertos de menor rango de tipo inclusive-only por los 8 mejores de tipo rank-0-only. Se retiene el 91,83% de la masa de pesos del router (media por capa 91,90%, mínimo 83,60% en L14, máximo 97,42% en L19). Los expertos compartidos, las tensores de atención, norma, cabezas MTP y la tabla Engram se mantienen a ancho completo.

La fase de entrenamiento ("Post-Pruned Repair & Enhance Trained") aplica LoRA de rango 16 (alpha/r calibrado a 0,7 LSB de cuantización) sobre 160 tensores Q8_0: atención `q/k/v/o` en las 10 capas de atención completa y `gate/up/down` de los expertos compartidos en las capas 0-39 (8.355.840 parámetros entrenables). El corpus consta de 496 filas (DS-1000: 253; LiveCodeBench: 121; BigCodeBench: 122; 276 reescrituras y 220 trazas passing nativas de Qwen4, sin solapamiento con conjuntos de evaluación). Se entrenaron dos épocas a LR 1,4e-4 (124 pasos) y una tercera a LR 2,1e-4 constante (62 pasos), totalizando 186 pasos y unas 12 h de tiempo de reloj en una APU de consumo AMD Ryzen AI Max (Radeon 8060S / Strix Halo). La fusión se hace índice por índice en la rejilla de cuantización base, sin LoRA en tiempo de ejecución y sin aumento de tamaño de archivo (13.269.794.912 + 11.520.258.240 bytes). Se aplica además una máscara de rail de 8 LSB y un tope de amplitud.

## Capacidades

- Generación de código Python: funciones, scripts y trazas de razonamiento con modo think activado (`reasoning_effort=high`).
- Razonamiento paso a paso en modo think dentro del bucle de generación.
- Conversación multi-turno (tag `conversational`).
- Especialización en tareas de HumanEval, DS-1000 (ciencia de datos en Python) y BigCodeBench.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.
- Soporte de endpoints compatibles según el tag `endpoints_compatible`.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de autocompletado y generación de funciones Python: el modelo está afinado sobre 496 trazas de código Python (DS-1000, LCB, BCB) y su modo think con `reasoning_effort=high` le permite produir soluciones con pasos intermedios; su ventana de 32k observada en las evaluaciones lo hace adecuado para ficheros de tamaño medio.
- Resolución de tareas de ciencia de datos con pandas/numpy/plotly similares a DS-1000: la mejora de pass@3 de 72,4% a 84,0% en DS-1000 holdout con menor mediana de tokens (605 frente a 821) indica un ajuste específico a APIs de ciencia de datos en Python.
- Evaluación de código en pipelines de CI/CD: puede ejecutarse como juez automatizado de soluciones candidatas en tareas de estilo HumanEval/BigCodeBench (pass@3 99,4% en HumanEval-164) usando llama-server como backend.
- Servicio local en hardware de consumo: el archivo Q4_K_M de 24,8 GB cabe en una APU Ryzen AI Max con 128 GB de memoria unificada, permitiendo desplegar un MoE de 3B activos sin GPU dedicada para tareas de programación en local.
- Generación de código de la librería estándar y scripts de automatización de sistemas: el specialize Python está orientado a corrección sintáctica y funcional; su uso con modo think suprime los bucles de repetición observados en la base sin entrenar (0 bucles frente a 15 intentos).
- Punto de partida para investigación: el modelo se documenta como checkpoint base para destilación posterior, DAgger y SFT de expertos enrutados en el programa College of Experts, útil para equipos que estudian compresión de MoE y reparación de cuantización.

## Benchmarks y rendimiento

Los datos proceden de la model card y se ejecutaron en modo think-on (`reasoning_effort=high`, `temperature=0.6`, 4 slots) con un harness `llama-server` emparejado. Todos los conjuntos están libres de solapamiento con el corpus de entrenamiento.

| Benchmark | Parent (sin poda, UD-Q4_K_M) | Base (K128, sin entrenar) | Trained (e3, este modelo) |
|---|---:|---:|---:|
| BCB clean354 pass@1 | 73,7% | 68,1% | **70,3%** |
| Tokens medianos BCB (pass: fail) | 1.189: 1.707 | 1.213: 1.497 | **1.034: 1.463** |
| DS-1000 pass@3 | 70,7% | 72,4% | **84,0%** |
| Tokens medianos DS-1000 (pass: fail) | 819: 1.136 | 821: 1.099 | **605: 1.046** |
| LCB-75 pass@3 | 84,0% | 78,7% | **76,0%** |
| Tokens medianos LCB-75 (pass: fail) | 326: 29.301 | 237: 9.383 | **213: 7.403** |
| HumanEval-164 pass@3 | 99,4% | 98,2% | **99,4%** |
| Bucles detectados (HumanEval) | 0 | 15 | **0** |
| Tokens medianos HumanEval (pass: fail) | 269: 400 | 371: 541 | **267: 538** |

Notas metodológicas de la model card: BCB clean354 tiene una única ejecución semilla 42 por brazo (por eso pass@1); DS-1000 es cum@3 por semilla promediado sobre semillas 42/43/44 (98/100 referencias holdout pass; qids 372 y 908 excluidos); LCB-75 a 32k es la unión de las semillas 42/43/44; HumanEval usa reintento solo de fallos (semilla 42 completa, 142 y 242 sobre el resto; HumanEval/145 sin resolver). El detector de bucles marca un intento si un sufijo de 200 caracteres se repite dentro de los 2.000 anteriores en salidas de al menos 2.400 caracteres; un intento con bucle cuenta como fallo en el protocolo directo.

## Requisitos de hardware

- Tamaño de archivo: 24,8 GB en Q4_K_M (13.269.794.912 + 11.520.258.240 bytes), con un incremento cero respecto al base podado.
- Inferencia en una APU de consumo: Ryzen AI Max (Radeon 8060S / Strix Halo) con memoria unificada; el autor entrenó durante unas 12 h y evaluó en ese mismo tipo de máquina.
- GPU dedicadas recomendables: 32 GB o más de VRAM para Q4_K_M a 8192+ de contexto (p. ej. A100 40/80 GB, H100, RTX A6000, RTX 5090 32 GB); 24 GB (RTX 4090, RTX 3090) deja poco margen y requiere offloading o contexto reducido. No hay medidas publicadas de throughput ni latencia.
- Opciones de despliegue: compatible con llama.cpp (`llama-server`, harness usado por el autor), Ollama y endpoints compatibles OpenAI por el tag `endpoints_compatible`. vLLM/TGI no se documentan para este GGUF Q4_K_M.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CoE Qwen4 coding Python K128 + PPRET) | 39,86B total (meta Hub) / ~19B declarados / 3B activos | 32k en evaluaciones (no confirmado en ficha) | HumanEval-164 pass@3 99,4%; DS-1000 84,0%; BCB 70,3%; LCB-75 76,0% | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| Base K128 sin entrenar (`coe-qwen4-35b-a3b-coding_python-k128-19b-a3b-q4_k_m`) | ~19B / 3B activos | 32k en evaluaciones | HumanEval-164 98,2% (15 bucles); DS-1000 72,4%; BCB 68,1%; LCB-75 78,7% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (padre, UD-Q4_K_M) | 35B / 3B activos | no disponible | HumanEval-164 99,4%; DS-1000 70,7%; BCB 73,7%; LCB-75 84,0% | Apache 2.0 | GGUF en Hugging Face y Unsloth |
| Alternativas comparables de otros fabricantes (DeepSeek-Coder, Qwen-Coder, CodeLlama cuantizados) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Lanzamiento beta: la model card lo describe explícitamente como artefacto de investigación, no listo para producción.
- Sin garantías de seguridad ni alineación: la cirugía de expertos retiene expertos por dominio de código y no identifica ni preserva expertos de alineación, ética o guardrails; el entrenamiento posterior solo optimiza corrección en Python.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en inglés y en datos de Python, puede degradarse en otros idiomas y dominios.
- Riesgo de alucinación y bucles: aunque se eliminan los bucles en HumanEval-164 (15 → 0), en LCB-75 la mediana de tokens en fallos es de 7.403, indicativa de generaciones largas erróneas; el modelo puede alucinar APIs no existentes.
- Regresión frente al padre: LCB-75 baja de 84,0% (padre) a 76,0% y BCB ya queda por debajo del padre (70,3% frente a 73,7%), por lo que no es un reemplazo uniforme.
- Ventana de contexto: no se documenta en la ficha; las evaluaciones de LCB usaron 32k y no hay garantías de más.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia, pero el autor no asume responsabilidad sobre el uso; el estado beta lo desaconseja para producción sin validación propia.
- Inconsistencia de metadatos: el Hub declara 39.857.162.112 parámetros totales mientras el nombre y la documentación hablan de 19B totales / 3B activos; conviene verificar el conteo real antes de planificar memoria.
- Modelo sin tracción verificada: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/JThomas-CoE/coe-qwen4-35b-a3b-coding_python-ppret-19b-a3b-q4_k_m
- Checkpoint base podado K128: https://huggingface.co/JThomas-CoE/coe-qwen4-35b-a3b-coding_python-k128-19b-a3b-q4_k_m
- Modelo padre: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
