# Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF es una cuantización extrema y modificada del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. Se trata de una variante "uncensored" (con los rechazos eliminados mediante edición de pesos) y podada a nivel de expertos, diseñada específicamente para ejecutarse en un único sistema AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, apuntando a una ventana de contexto de 64K. El objetivo es hacer viable un modelo de arquitectura MoE de gran tamaño en hardware de consumo integrado mediante cuantización de 1 a 2 bits y poda de expertos.

El modelo conserva aproximadamente 312 de los 384 expertos por capa (96,4% del peso de enrutamiento) y cuantiza los expertos a 1,73 bits con formatos propietarios ROCmIQ, mientras que el resto de tensores se mantienen en Q8_0. Incluye además una tabla Engram de 110 GB que permanece en SSD y se lee bajo demanda. El repositorio incorpora un drafter de decodificación especulativa (DStrix) basado en las capas MTP de DeepSeek.

La relevancia actual radica en que demuestra una técnica de compresión agresiva (poda de expertos + cuantización de muy bajo bit + decodificación especulativa) para llevar modelos MoE grandes a hardware integrado AMD, aunque con pérdida de calidad medible (perplejidad 3,43 frente a 2,28 del modelo completo) y dependencia de un fork no oficial de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, con capas MTP para decodificación especulativa; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 14.225.362.923 (dato de safetensors del modelo base); el modelo completo original tiene un tamaño mayor, no disponible con precisión |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (objetivo de diseño, configurado con `-c 65536`) |
| Tipos de cuantizacion | ROCmIQ1_S (gate/up) + ROCmIQ2_XXS (down) a 1,73 bit; GSQ-RCO IQ1_M a 1,75 bit; resto Q8_0; Engram IQ4_NL; drafter en IQ2_XXS_ROCMIQ, Q4_0_STRIX y Q8_0_ROCMFPX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 de modelo + 1 de tabla Engram) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (Mixture of Experts), según indican las etiquetas y la descripción del repositorio. La variante aquí publicada aplica varias transformaciones sobre los pesos originales: poda de expertos por capa según la puntuación REAP calculada sobre el modelo completo (312 de 384 expertos conservados en la build recomendada, 320 en la alternativa), cuantización de muy bajo bit de los expertos desde los pesos nativos MXFP4 con una importance matrix calibrada con texto de agentes y código, y edición de rechazos (abliteration) en las capas de atención. La build `IQ1_M-E320` incorpora la edición de rechazos de AtomicChat en 82 tensores (salida de atención, down del experto compartido y valor Engram).

El repositorio incluye una tabla Engram de 110,6 GB que actúa como memoria de búsqueda y permanece en SSD, leyéndose bajo demanda mediante mmap. El drafter DStrix se construye a partir de las capas MTP (Multi-Token Prediction) propias de DeepSeek presentes en los pesos de Infatoshi, con escalas de tensor ROCmFPX e importance matrix recogida durante decodificación especulativa real. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo base soporta generación de texto; la variante conserva el modo "thinking" (planificación extensa antes de responder).
- Código: la calibración de la importance matrix incluyó texto de código y agentes, lo que sugiere capacidades de programación en el modelo base.
- Matemáticas: se reporta una puntuación de GSM8K de 196/200 en la build `IQ1_M-E320`.
- Decodificación especulativa: soporte nativo mediante el drafter DStrix (capas MTP), con aproximadamente 2,65 tokens aceptados por pasada del modelo principal.
- Ejecución en hardware integrado AMD: diseñado para GPU integrada Strix Halo con memoria unificada.
- Modo "uncensored": los rechazos se han reducido drásticamente (JailbreakBench del 98% al 3%, XSTest del 8,4% al 0% en la build `IQ1_M-E320`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Inferencia local en hardware integrado AMD: el modelo está específicamente optimizado para ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo desplegar un MoE grande en una máquina de sobremesa o portátil sin GPU dedicada de datacenter.
- Investigación en compresión de modelos: sirve como caso de estudio de poda de expertos (REAP) combinada con cuantización de 1,73 bits e importance matrix, útil para investigadores que estudien los límites de la compresión extrema en MoE.
- Evaluación de decodificación especulativa: el drafter DStrix y su integración con llama.cpp permiten medir aceleraciones reales en hardware integrado, con métricas reproducibles mediante `llama-bench`.
- Generación de código en local: gracias a la calibración con texto de código y agentes, puede usarse en entornos de desarrollo aislados donde no se quiera enviar código a la nube, siempre que se acepte la pérdida de calidad frente al modelo completo.
- Experimentación con modelos sin censura: para investigadores que necesiten estudiar el comportamiento de modelos con rechazos eliminados en entornos controlados y con las salvaguardas legales correspondientes.
- Pruebas de despliegue con llama.cpp/ROCmFPX: permite validar pipelines de inferencia con mmap de tablas grandes en SSD, útil para ingenieros que diseñen sistemas de inferencia con memoria limitada.
- Análisis de calidad de cuantización: la tabla de divergencia KL y perplejidad permite comparar builds y tomar decisiones sobre el equilibrio calidad/tamaño en despliegues reales.

## Benchmarks y rendimiento

| Build | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4% | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7% | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Mediciones de calidad sobre wikitext-2, 32 fragmentos de 2048 tokens, en CPU. Para la build `IQ1_M-E320` se reporta además GSM8K de 196/200 y reducción de rechazos en JailbreakBench (98% a 3%) y XSTest (8,4% a 0%). El drafter DStrix acepta entre el 55,5% y el 56,1% de tokens redactados (frente al 56,0% del drafter original), con aproximadamente 2,65 tokens por pasada del modelo principal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 97,3 GiB para el modelo en GPU; unos 4,4 GiB adicionales con el drafter IQ2_XXS_ROCMIQ (unos 102 GiB en total).
- GPU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada; requiere poder asignar unos 100 GiB a la GPU (unos 102 GiB con drafter) mediante BIOS o límite GTT en Linux.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño de memoria requerido.
- Almacenamiento: se necesita un SSD NVMe rápido para la tabla Engram de 110,6 GB, que se lee bajo demanda con mmap.
- Despliegue: fork ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON`), usando `llama-server`, `llama-cli` o `llama-bench`. Es imprescindible mantener `-lm mmap`.
- Latencia y throughput: no disponibles; el autor solicita a la comunidad que comparta resultados de `llama-bench` pp512/tg128, lo que indica que no se han medido aún en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF (este) | 14,2B (safetensors base); MoE podado a 312/384 expertos | 64K | Perplejidad 3,43 (build recomendada) | MIT | Hugging Face, requiere fork ROCmFPX |
| DeepSeek-V4.1-Flash-1017 (modelo completo, MXFP4) | no disponible con precisión | no disponible | Perplejidad 2,28 | no disponible | Hugging Face (Infatoshi) |
| DeepSeek-V4.1-Flash-1017-Uncensored-GGUF (AtomicChat) | no disponible | no disponible | no disponible | MIT (según base) | Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad sube de 2,28 (modelo completo) a 3,43 en la build recomendada, con divergencia KL de 0,524.
- Modelo "uncensored": responde a peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento legal.
- Dependencia de un fork no oficial de llama.cpp (ROCmFPX); llama.cpp upstream no soporta DeepSeek-V4.1.
- Las builds recomendadas (IQ1_S_ROCMIQ-E312 y DStrix) no se han ejecutado aún en Strix Halo según el autor, por lo que el rendimiento real es desconocido.
- Requiere configuración específica de memoria gráfica (BIOS o GTT) y el flag `-lm mmap`; sin él, la tabla Engram no cabe en RAM en GPUs integradas.
- El modo "thinking" puede planificar extensamente antes de responder a peticiones que el original rechazaría, consumiendo muchos tokens.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Los formatos ROCmIQ están pensados para GPU (Vulkan); en CPU funcionan lentamente.
- Riesgo de alucinación no cuantificado en la información disponible; la cuantización extrema a 1,73 bits puede agravar errores en tareas de precisión.
- La licencia MIT se hereda del repositorio, pero deben verificarse las condiciones de los modelos base y de las ediciones de terceros (Infatoshi, pqhaz, AtomicChat, ISTA-DASLab).

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos uncensored de Infatoshi: https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored
- Edición heretic de pqhaz: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Uncensored de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Tabla de comunidad: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions
