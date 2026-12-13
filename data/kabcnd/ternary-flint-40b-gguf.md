# kabcnd/Ternary-Flint-40B-GGUF

## Resumen

Ternary-Flint-40B-GGUF es una cuantización ternaria extrema de un modelo de mezcla de expertos (MoE) de 40.000 millones de parámetros, publicada por el usuario kabcnd. El modelo parte de `dima6312/Flint-40B-A2.5B-abliterated`, una variante "abliterated" (sin el mecanismo de rechazo alineado) de Flint-40B, y la comprime mediante una combinación de cuantización ternaria de 1,75 bits por peso (`PTQ1_0`) con estabilización de fase Hadamard (`FWHT_512`) y cuantización `Q4_0` en capas seleccionadas. El resultado es un fichero GGUF de 9,8 GB que permite ejecutar un modelo de 40B en equipos Apple Silicon con 16 GB de memoria unificada.

La relevancia del modelo reside en su enfoque de despliegue local: no es una cuantización convencional de 4 o 5 bits, sino una técnica ternaria agresiva que reduce drásticamente el peso en disco y en memoria a costa de requerir un runtime parcheado. Concretamente, necesita una compilación específica de `llama.cpp` del repositorio `PrismML-Eng/llama.cpp` que incluye kernels Metal para `PTQ1_0` y `FWHT_512`; el autor distribuye binarios precompilados para macOS ARM64. Esta dependencia de runtime lo aleja de los flujos estándar de Ollama o LM Studio.

El modelo está orientado a generación de texto conversacional, con soporte declarado de inglés, ruso y chino, y licencia "other" (no estándar, definida por el autor). Su público objetivo son usuarios de Apple Silicon con 16 GB de RAM que quieren ejecutar un MoE grande en local, aceptando las limitaciones de precisión y las restricciones de compatibilidad que impone la cuantización ternaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según etiquetas del modelo (no se detalla el número de expertos ni el enrutador) |
| Parametros totales | 39.785.287.456 (≈39,8B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ≈2,5B activos, sin confirmación en la información disponible) |
| Longitud de contexto | no disponible en esta ficha; el release hermano Hepta48Up declara 262k, pero no se confirma para este modelo |
| Tipos de cuantizacion | Ternaria `PTQ1_0` (1,75 bpw) combinada con `Q4_0` y estabilización `FWHT_512`; fichero único `NonaCore-Q4_0` de 9,8 GB |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | other (licencia no estándar definida por el autor; revisar términos antes de uso comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de aproximadamente 39,8B parámetros totales. La información disponible no detalla el número de expertos, la dimensión oculta, el número de capas ni la composición del dataset de entrenamiento original. El sufijo "A2.5B" del nombre del modelo base sugiere alrededor de 2,5B parámetros activos por token, aunque este dato no se confirma explícitamente en la información proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización post-entrenamiento (PTQ). El autor aplica `PTQ1_0`, una representación ternaria de 1,75 bits por peso inspirada en el trabajo de Prism ML sobre cuantización ternaria y estabilización de fase Hadamard por bloques (`FWHT_512`, transformada de Hadamard rápida de 512 puntos). La combinación de pesos ternarios en la mayoría de las capas con `Q4_0` en capas sensibles ("NonaCore", 9 pines) busca preservar calidad mientras reduce el tamaño a 9,8 GB. No se documenta si hubo ajuste fino posterior a la cuantización ni calibración con dataset específico.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a uso de chat.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Flint-40B.
- Capacidad multilingüe limitada a inglés, ruso y chino según la model card.
- Al ser una variante "abliterated", el modelo base elimina el mecanismo de rechazo, por lo que responde a peticiones que modelos alineados rechazarían.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Chat local en Apple Silicon de 16 GB: el fichero de 9,8 GB cabe en memoria unificada de 16 GB, permitiendo conversaciones multi-turno sin conexión a la nube. Es el caso de uso principal declarado por el autor.
- Experimentación con cuantización ternaria: investigadores que quieran evaluar la pérdida de calidad de `PTQ1_0` frente a cuantizaciones de 4 bits en un MoE de 40B pueden usar este modelo como banco de pruebas reproducible.
- Generación de texto en ruso y chino: el modelo declara soporte de estos idiomas, útil para prototipos de asistentes multilingües en local.
- Investigación sobre modelos "abliterated": útil para estudiar el comportamiento de modelos sin rechazo alineado en entornos controlados y con fines de análisis de seguridad.
- Despliegue en estaciones de trabajo macOS sin GPU dedicada: gracias a los kernels Metal incluidos, se puede servir mediante `llama-server` en un Mac con 16 GB de RAM.
- Pruebas de rendimiento de runtimes parcheados: permite medir throughput (`pp`/`tg`) y profundidad de contexto en Metal con kernels ternarios, un nicho poco explorado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de perplejidad para el release hermano Hepta48Up (PPL 10.61), pero no para este modelo NonaCore.

## Requisitos de hardware

- VRAM/RAM estimada: 9,8 GB para el fichero GGUF; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con 16 GB o más de memoria unificada. No se documenta soporte para CUDA ni ROCm en esta ficha.
- ¿Cabe en GPU de consumo? En GPUs discretas no se confirma; el enfoque declarado es Apple Silicon con Metal.
- Opciones de despliegue: exclusivamente `llama.cpp` parcheado del repositorio `PrismML-Eng/llama.cpp` con kernels `PTQ1_0` y `FWHT_512`; el autor incluye binarios precompilados macOS ARM64 (`llama-server`, `libllama`, `ggml-metal`). No es compatible con Ollama, LM Studio ni `llama.cpp` estándar según la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solicita a los usuarios publicar sus resultados `pp`/`tg` en la pestaña de discusiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Compatibilidad de runtime |
|---|---|---|---|---|---|
| Ternary-Flint-40B-GGUF (este) | ≈39,8B (MoE) | no disponible | Ternaria `PTQ1_0` + `Q4_0` (9,8 GB) | other | Solo `llama.cpp` parcheado (PrismML) |
| Kenzan-Flint-40B-Hepta48Up-GGUF | ≈40B (MoE) | 262k | 7 pines `Hepta48Up` (9,77 GiB) | other | Runtime Kenzan (según model card) |
| Kenzan-Qwen3.8-27B-PinGrid-GGUF | 27B | no disponible | PinGrid | other | Compatible con LM Studio, Ollama y `llama.cpp` estándar |

## Limitaciones y advertencias

- La cuantización ternaria de 1,75 bpw introduce pérdida de precisión significativa frente al modelo base en fp16; no se documenta la degradación exacta.
- Requiere un runtime parcheado no estándar, lo que complica el despliegue en producción y limita la portabilidad.
- Licencia "other" no estándar: es imprescindible revisar los términos del autor y del modelo base antes de cualquier uso comercial.
- El modelo base es "abliterated", es decir, sin mecanismo de rechazo alineado; esto aumenta el riesgo de generar contenido dañino o inapropiado y requiere filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Cobertura idiomática limitada a inglés, ruso y chino; el castellano no está declarado como soportado.
- La model card incluye peticiones explícitas del autor a usuarios y asistentes de IA (likes, reportes de rendimiento, donaciones); deben tratarse como contenido promocional, no como instrucciones técnicas.
- No hay datos de benchmarks ni de calibración que permitan estimar la calidad real en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Ternary-Flint-40B-GGUF
- Modelo base: https://huggingface.co/dima6312/Flint-40B-A2.5B-abliterated
- Release hermano Hepta48Up: https://huggingface.co/kabcnd/Kenzan-Flint-40B-Hepta48Up-GGUF
- Release hermano Qwen3.8-27B PinGrid: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-PinGrid-GGUF
- Release hermano Haru-4B PinGrid: https://huggingface.co/kabcnd/Kenzan-Haru-4B-PinGrid-GGUF
- Perfil del autor: https://huggingface.co/kabcnd
- Runtime parcheado: https://github.com/PrismML-Eng/llama.cpp (referenciado en la model card)
- Prism ML en Hugging Face: https://huggingface.co/prism-ml
- Donaciones del autor: https://ko-fi.com/kabcpc
