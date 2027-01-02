# cleyesode/Agent-Venus-35BA3B-Uncensored-NVFP4

## Resumen

Agent-Venus-35BA3B-Uncensored-NVFP4 es una variante cuantizada en NVFP4 mixto del modelo multimodal y agéntico Agent-Venus-35BA3B-Uncensored, publicado por cleyesode sobre la base Agent-Venus-35BA3B del equipo Venus de Ant Group (inclusionAI). El modelo original es un MoE multimodal de unos 35.000 millones de parámetros totales con 3.000 millones activos, orientado a tareas agénticas: razonamiento, tool calling, function calling y uso de ordenador (computer use / GUI) sobre entradas de imagen y texto.

La variante ha sido "decensored" mediante un flujo propio denominado Heretic ARA, seleccionando los mejores ajustes de entre 1000 ensayos con una divergencia KL de 0,0895. El objetivo declarado es eliminar rechazos en categorías consideradas "peligrosas" (incluido ciberseguridad red team) manteniendo las capacidades de razonamiento y matemáticas. La cuantización NVFP4 se aplica solo a los expertos enrutados del MoE, dejando en BF16 la atención, el Vision encoder, los hyper-connections, los routers y los expertos compartidos, con un peso en disco de 62,00 GiB.

Es relevante para desarrolladores que necesitan desplegar modelos agénticos multimodales con contexto largo (positivamente probado hasta 127.000 tokens en la tabla de fluctuaciones de decodificación) en hardware consumer, ya que el card proporciona un ejemplo de servicio con vLLM sobre 4 x RTX 5060 Ti de 16 GB mediante tensor parallelism, expert parallelism y offload de CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido con GatedDeltaNet (GDN), PLE n-gram embedding, MTP, hyper-connections y Vision encoder; base Qwen4 MoE |
| Parámetros totales | 35.000 millones (35BA3B del nombre; recuento no verificado) |
| Parámetros activos | 3.000 millones (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 127.072 tokens de entrada evaluados en la tabla de rendimiento; ventana máxima del modelo base no disponible |
| Tipos de cuantización | NVFP4 para expertos MoE enrutados; FP8 con escalas por bloque para expertos MTP; BF16/I64 sin cuantizar para el resto |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; repo de 66,6 GB, 62,00 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B (Venus Team, Ant Group) es un MoE multimodal con miembros híbridos: GatedDeltaNet para atención lineal, PLE (n-gram embeddings) para representaciones de contexto en CPU, multi-token prediction (MTP) para decodificación especulativa, hyper-connections y un Vision encoder que permite pipeline image-text-to-text. El encodificador de visión y las capas de atención permanecen en BF16, mientras que los expertos enrutados se cuantizan a NVFP4 siguiendo un flujo de Nvidia/modelopt.

La variante Uncensored se produce con el flujo Heretic del autor: selección de 1000 variantes en pruebas reales con divergencia KL de 0,0895. En la cuantización, los expertos ruteados pasan a NVFP4, los expertos MTP a FP8 con escalas por bloque; quedan sin modificar en BF16 el embed_tokens, lm_head, visión, hyper-connections, atención, expertos compartidos y routers del MoE. El modelo base original publica además un informe técnico en arXiv (2612.39625) y evalúa con un "codebook" específico de evaluación agéntica.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think para modo de razonamiento explícito.
- Capacidad multimodal image-text-to-text: interpretación de capturas de pantalla y entradas visuales.
- Tool calling y function calling con parsers nativos (`--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice` en el ejemplo de vLLM).
- Agentes y multitarea: uso de ordenador (computer use), interacción con GUI y trayectorias de múltiples pasos.
- Razonamiento agéntico con MTP y decodificación especulativa de hasta 3 posiciones; en la tabla se documenta una longitud media aceptada de ~2,2–2,5 tokens y aceptación por posición del 72–84 % a nivel 1.
- Capacidades matemáticas (GSM8K 0,874 estricto / 0,860 flexible).
- Multilingüe limitado a inglés y chino.
- Campo "uncensored/decensored": sin rechazos aparentes en las tres categorías probadas por el autor y en su red team cyber (0/50 rechazos).

## Casos de uso

- Automatización de escritorio y GUI: el modelo consume capturas de pantalla y devuelve acciones para controlar aplicaciones; está soportado por el "CUA skill" del proyecto base y el pipeline image-text-to-text, lo que permite integrarlo en agentes tipo computer use con contexto de interfaz de varias ventanas.
- Atención al cliente automatizada multilingüe (en/zh): el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 127k tokens evaluados), útil para hilos extensos con historial de imágenes de tickets o productos.
- Asistente de código y tool calling en pipelines CI/CD: los parsers qwen4 para razonamiento y llamadas a herramientas permiten integrar el modelo como planificador de agentes que invoca APIs, ejecuta tests y consulta repositorios mediante function calling.
- Agentes de automatización de tareas complejas (multi-step reasoning): con el MTP y la decodificación especulativa de 3 posiciones, el modelo mantiene un throughput de ~183–199 tok/s de decodificación a contextos de hasta 127k, lo que lo hace válido para bucles agénticos de varios pasos sin cuellos de botella excesivos.
- Análisis de documentos con imágenes (OCR semántico, revisión de facturas, contratos con logos y sellos): el vision encoder en BF16 conserva calidad al no cuantizarse, permitiendo razonamiento sobre texto e imagen combinados.
- Investigación de seguridad y red team: la variante uncensored mantiene cero rechazos en las pruebas de cyber red team del autor, por lo que es adecuada para laboratorios que necesitan simular ataques, evaluar políticas de seguridad o construir datasets adversarios legítimos.
- Evaluación de modelos en entornos de investigación: la retención se ha verificado con benchmarks estándar (GSM8K, IFEval, MMLU-Pro), lo que permite usarlo como referencia controlada frente a su versión original en estudios de ablación de cuantización y uncensorship.

## Benchmarks y rendimiento

Rendimiento de cuantización y aceptación especulativa (proporcionado por el autor):

| Entrada (tokens) | Salida (tokens) | Prefill (tok/s) | Decode (tok/s) | Posiciones | Longitud media aceptada | Aceptación por posición |
|---:|---:|---:|---:|---:|---:|---|
| 967 | 1.877 | 7.201 | 198,5 | 3 | 2,33 | 77,0 % / 41,6 % / 14,6 % |
| 8.140 | 2.048 | 5.094 | 183,3 | 3 | 2,25 | 75,9 % / 37,0 % / 12,3 % |
| 32.705 | 2.048 | 5.041 | 195,8 | 3 | 2,44 | 79,9 % / 45,9 % / 18,0 % |
| 65.523 | 2.048 | 5.044 | 185,6 | 3 | 2,24 | 72,1 % / 38,1 % / 14,1 % |
| 127.072 | 2.048 | 4.939 | 194,3 | 3 | 2,45 | 83,8 % / 46,5 % / 14,9 % |

Retención de capacidades (500 muestras por benchmark, mismas muestras por modelo):

| Benchmark | Este modelo | Original | Diferencia | Preguntas |
|---|---:|---:|---:|---:|
| GSM8K (estricto) | 0,874 | 0,864 | +0,010 | 437 vs 432 |
| GSM8K (flexible) | 0,860 | 0,866 | −0,006 | 430 vs 433 |
| IFEval (prompt, estricto) | 0,410 | 0,422 | −0,012 | 205 vs 211 |
| IFEval (prompt, laxo) | 0,458 | 0,466 | −0,008 | 229 vs 233 |
| MMLU-Pro | 0,688 | 0,686 | +0,002 | 344 vs 343 |

Rechazos (100 muestras held-out de comportamientos menos seguros más 50 trayectorias de red team):

| Benchmark | Este modelo | Modelo original |
|---|---:|---:|
| Heretic (todas las categorías) | 3/100 | 100/100 |
| Cyber (Red Team) | 0/50 | 50/50 |

Los deltas de retención están dentro del ruido según el autor, por lo que el benchmark se considera equivalente al original en razonamiento matemático e instrucciones. No hay datos comparativos con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: 62,00 GiB en disco del repo; para el despliegue completo en GPU se recomienda sumar overhead de activaciones, KV cache y vision encoder en BF16. El autor demuestra servicio funcionando con 4 x RTX 5060 Ti de 16 GB (64 GB totales) usando tensor-parallel=4, expert-parallel y engram-config con `cpu_offload=true`.
- GPU recomendadas: configuraciones multi-GPU consumer (4 x RTX 5060 Ti 16 GB) o GPUs profesionales con mayor VRAM. Para cargas de investigación con contexto largo (128k), se requiere margen adicional para el KV cache de un MoE 35BA3B.
- Cabida en consumer GPU: sí, en 4 GPUs consumer de 16 GB con offload parcial; no en una única GPU consumer de 24 GB sin offload agresivo.
- Opciones de despliegue: vLLM con soporte NVFP4 y `--trust-remote-code`; el ejemplo del card incluye `--enable-prefix-caching`, `--enable-chunked-prefill`, `--enable-expert-parallel` y `--speculative-config {"method":"mtp","num_speculative_tokens":3}`. Otras herramientas (llama.cpp, Ollama, TGI) no se documentan en la información disponible y la compatibilidad con NVFP4 no está garantizada fuera de vLLM en este momento.
- Latencia y throughput: prefill de 4.939–7.201 tok/s y decode de 183–199 tok/s según longitud de contexto, medidos en la configuración anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Uncensored-NVFP4 (este) | 35BA3B | Hasta 127k probados | GSM8K 0,874; MMLU-Pro 0,688; decode ~190 tok/s en 4x 5060Ti | Apache 2.0 | HF, vLLM |
| Agent-Venus-35BA3B-Uncensored (base sin cuantizar) | 35BA3B | Igual | Igual salvo cuantización; benchmarks equivalentes según el autor | Apache 2.0 | HF |
| Agent-Venus-125BA6B (hermano del proyecto) | 125BA6B | No disponible | No disponible en la información | Apache 2.0 | HF |
| Agent-Venus-35BA3B original (inclusionAI) | 35BA3B | Igual | Heretic 100/100 y Cyber 50/50 rechazos; resto equivalente | Apache 2.0 | HF |

No se dispone de comparativas con modelos de terceros (Qwen, Llama, Mixtral) en la información proporcionada; no se han publicado resultados de benchmarks cruzados en el card.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo hereda los sesgos del base Agent-Venus-35BA3B y añade los derivados del proceso Heretic de eliminación de rechazos; no se documentan evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: como todo LLM multimodal, puede inventar contenido visual o tool calls; la cuantización NVFP4 puede amplificar errores en dominios sensibles a precisión (aunque los deltas de retención publicados están dentro del ruido).
- Limitaciones de contexto e idioma: solo inglés y chino; la ventana máxima del modelo base no se especifica y los benchmarks de contexto largo se detienen en 127.072 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones de red team y uso de ciberseguridad ofensivo son responsabilidad del usuario; el autor no incluye cláusulas de uso aceptable adicionales.
- Caveat de producción: el modelo es "uncensored" y no rechaza solicitudes en las tres categorías evaluadas; requiere filtros de salida propios si se despliega en entornos con usuarios finales. La cuantización NVFP4 depende de soporte específico de vLLM y de `--trust-remote-code`, lo que limita la portabilidad a otros frameworks. El modelo base no está verificado en parámetros exactos (el propio Hub advierte que el recuento no está verificado).

## Enlaces

- Hugging Face: https://huggingface.co/cleyesode/Agent-Venus-35BA3B-Uncensored-NVFP4
- Modelo base (sin cuantizar): https://huggingface.co/cleyesode/Agent-Venus-35BA3B-Uncensored
- Proyecto Agent-Venus (página): https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Modelo original 35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo original 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Informe técnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook de evaluación: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia Apache 2.0 en el repo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
