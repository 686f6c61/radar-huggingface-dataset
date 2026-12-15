# Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de bajísimo bit (1,73-1,75 bits por peso) del modelo MoE DeepSeek-V4.1-Flash-1017, redistribuida por el usuario Harsha001. Su objetivo es ejecutar una versión sin rechazos (uncensored/abliterated) del modelo en un único AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, apuntando a una ventana de contexto de 64K tokens, mediante poda de expertos (se conservan 312 o 320 de los 384 expertos por capa) y cuantización ROCmIQ/GSQ-RCO.

La ficha técnica del modelo base (parámetros totales, arquitectura exacta, datos de entrenamiento) no está disponible en la información proporcionada; el modelo deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1017` y de varios derivados comunitarios (Infatoshi, pqhaz, ISTA-DASLab, AtomicChat). El repositorio pesa 875 GB en total, pero cada build individual ronda los 215 GB de descarga, de los cuales unos 97,3 GiB se cargan en memoria de GPU y la tabla Engram (110,6 GB) permanece en SSD con lectura bajo demanda.

Es relevante ahora porque demuestra que un MoE de gran tamaño puede ejecutarse en hardware consumer de gama alta con memoria unificada, usando decodificación especulativa (drafter DStrix) y formatos de cuantización personalizados (ROCmIQ) orientados a Vulkan/ROCm. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags; detalles de capas no disponibles) |
| Parámetros totales | No disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parámetros activos | No disponible |
| Longitud de contexto | 64K tokens (objetivo declarado, `-c 65536`) |
| Tipos de cuantización | ROCmIQ1_S + ROCmIQ2_XXS (1,73 bit), GSQ-RCO IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX, IQ4_NL (Engram), Q8_0 (resto de tensores) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build; shard 4 = tabla Engram) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) derivada de DeepSeek-V4.1-Flash-1017, con 384 expertos por capa según los datos de poda (se conservan 312 en el build E312 y 320 en el E320). La cuantización se realizó con importance matrix (calibración con texto de agente y código) a partir de los expertos MXFP4 nativos, y la poda de expertos usó la puntuación REAP calculada sobre el modelo completo; el build E312 conserva el 96,4 % del peso de enrutamiento.

La componente "uncensored" proviene de ediciones de rechazo (abliteration) aplicadas en capas de atención y tensores concretos: el build E320 añade la edición de AtomicChat a 82 tensores (salida de atención, down de expertos compartidos, valor de Engram). Se incluye además un drafter de decodificación especulativa llamado DStrix, basado en el drafter DSpark de DeepSeek (3 capas MTP), con escalas de tensor ROCmFPX y matriz de importancia recogida durante decodificación especulativa real.

## Capacidades
- Generación de texto en un MoE de gran escala, con modo de razonamiento (thinking) activable.
- Decodificación especulativa mediante drafter DStrix (hasta ~2,65 tokens aceptados por pasada del modelo principal).
- Ejecución en memoria unificada de GPU con tabla Engram en SSD (`-lm mmap`).
- Capacidades de agente y código (la calibración incluyó texto de agente y programación).
- Comportamiento sin rechazos (uncensored) según los derivados base; no medido de forma independiente en el build E312.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Inferencia local de un MoE grande en un único equipo Strix Halo: el modelo cabe en ~97,3 GiB de memoria de GPU (unos 102 GiB con drafter) con contexto de 64K, lo que permite ejecutar un modelo de clase servidor en un mini-PC con 128 GB de memoria unificada.
- Asistente de programación local con decodificación especulativa: el drafter DStrix acelera la generación de código al aceptar ~2,65 tokens por pasada, útil en flujos de autocompletado y revisión de código sin depender de la nube.
- Experimentación con cuantización de bajísimo bit: el repositorio permite comparar builds (IQ1_S ROCmIQ-E312 frente a IQ1_M-E320) con métricas de divergencia KL y perplejidad publicadas, útil para investigación en compresión de MoE.
- Despliegue de un modelo sin rechazos para investigación de seguridad y jailbreaks: los derivados reportan reducciones de rechazo (JailbreakBench del 98 % al 3 %, XSTest del 8,4 % al 0 %) para estudiar comportamiento de modelos abliterated.
- Servidor local compatible con API OpenAI: se ejecuta con `llama-server` y `--jinja`, lo que permite integrarlo como endpoint en herramientas que esperan la API de OpenAI.
- Evaluación de decodificación especulativa en hardware AMD: el autor pide resultados de `llama-bench` (pp512/tg128) con y sin drafter, por lo que el modelo sirve como banco de pruebas de rendimiento en Strix Halo.

## Benchmarks y rendimiento
Calidad frente al modelo completo (wikitext-2, 32 fragmentos de 2048 tokens, CPU; menor KL es mejor):

| Build | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4 % | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Otras métricas reportadas:
- Drafter DStrix con IQ1_S_ROCMIQ-E312 (6 prompts fijos, greedy, CPU): 55,5-56,1 % de tokens aceptados frente al 56,0 % del drafter original, ~2,65 tokens por pasada del modelo principal.
- Build E320: JailbreakBench de 98 % a 3 % de rechazos, XSTest de 8,4 % a 0 %, KL de 0,012 respecto al build regular, GSM8K 196/200.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware
- VRAM/memoria de GPU: ~97,3 GiB para el modelo; ~102 GiB con el drafter IQ2_XXS_ROCMIQ (4,4 GiB adicionales).
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada; es necesario configurar ~100-102 GiB de memoria gráfica en BIOS o elevar el límite GTT en Linux.
- Almacenamiento: SSD NVMe rápido, ya que la tabla Engram (110,6 GB) se lee bajo demanda con `-lm mmap`.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.); requiere hardware de memoria unificada o GPUs de centro de datos con >100 GB.
- Despliegue: fork ROCmFPX de llama.cpp (build `bb36a5fdb` o posterior para ROCmIQ; `5442b0714` o posterior para el drafter); compilación con `-DGGML_VULKAN=ON`. Los tipos ROCmIQ están pensados para GPU vía Vulkan; en CPU funcionan pero lentamente.
- Latencia y throughput: no disponibles; el autor solicita mediciones de `llama-bench` a la comunidad.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en GPU | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| IQ1_S_ROCMIQ-E312 (este) | 1,73 bit | 97,3 GiB | 64K | MIT | 312/384 expertos, drafter DStrix |
| IQ1_M-E320 (mismo repo) | 1,75 bit | 97,3 GiB | 64K | MIT | 320/384 expertos, edición de rechazo en 82 tensores |
| Modelo completo Infatoshi MXFP4 | MXFP4 nativo | No disponible | No disponible | MIT (base) | Perplejidad 2,28 en wikitext-2 |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a ~1,7 bits degrada la calidad: la perplejidad sube de 2,28 a 3,43-3,54 y la divergencia KL frente al modelo completo es de 0,52-0,55.
- La poda de expertos (312-320 de 384) puede afectar a dominios poco representados en la matriz de importancia.
- El modelo está "uncensored": puede generar contenido que el modelo original rechazaría; el autor advierte que con thinking activado el modelo puede planificar extensamente antes de responder a peticiones que el original declinaría, por lo que conviene ajustar el presupuesto de tokens.
- La medición de rechazos del build E312 no la ha realizado el autor; los datos de abliteration proceden de las fichas de Infatoshi y pqhaz.
- Los formatos ROCmIQ requieren el fork ROCmFPX; upstream llama.cpp no soporta DeepSeek-V4.1 todavía.
- El drafter DStrix y el build ROCmIQ-E312 no se han probado aún en un Strix Halo real según el autor.
- Idiomas soportados no disponibles; sesgos conocidos no disponibles.
- Licencia MIT: permite uso comercial, pero el comportamiento sin rechazos traslada la responsabilidad de moderación al operador.

## Enlaces
- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Nuevo checkpoint DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Discusiones de la comunidad: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions
- Referencias arXiv citadas en tags: arxiv:2604.18556, arxiv:2605.00649
