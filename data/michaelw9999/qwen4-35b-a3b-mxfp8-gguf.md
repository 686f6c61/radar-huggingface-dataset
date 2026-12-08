# michaelw9999/Qwen4-35B-A3B-MXFP8-GGUF

## Resumen

Qwen4-35B-A3B-MXFP8-GGUF es una cuantización experimental en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario michaelw9999. El nombre indica una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, aunque los metadatos reales de safetensors del repositorio registran 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta.

La particularidad del repositorio es el uso del formato MXFP8 (Microscaling FP8, especificación OCP), una cuantización de 8 bits con escalas compartidas por bloques de 32 elementos, en lugar del clásico Q8_0 de llama.cpp. El autor indica que el modelo es experimental y no está finalizado, y que requiere un fork propio de llama.cpp con soporte `mxfp8_cuda` para ejecutarse.

El interés actual del repositorio es doble: por un lado, permite probar un modelo de la familia Qwen4 en un formato de cuantización de 8 bits de nueva generación; por otro, sirve como banco de pruebas para el soporte MXFP8 en llama.cpp. Con 2.575 descargas y un tamaño de repositorio de 60,1 GB, es un artefacto de nicho orientado a usuarios con GPU NVIDIA y conocimientos de compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, según nomenclatura del nombre del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 según safetensors; el nombre del modelo indica 35B (discrepancia no aclarada) |
| Parametros activos | Aproximadamente 3B según el sufijo A3B del nombre; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (Microscaling FP8, bloques de 32 elementos con escala E8M0); no se listan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 60,1 GB); el modelo base se distribuye presumiblemente en safetensors |
| Requisito de runtime | Fork `mxfp8_cuda` de llama.cpp del autor; no funciona en llama.cpp upstream según la model card |

## Arquitectura y entrenamiento

La model card no aporta información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni el proceso de alineación (RLHF, DPO u otro). El nombre del modelo sugiere una arquitectura MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos, patrón habitual en la familia Qwen (por ejemplo, Qwen3-30B-A3B), pero no hay confirmación en el repositorio.

La innovación técnica del repositorio no está en el modelo sino en el formato de cuantización: MXFP8 agrupa los pesos en bloques de 32 elementos que comparten una escala de exponente E8M0, lo que reduce el error de cuantización frente a esquemas por tensor o por canal y acerca el rendimiento a FP8 nativo. El autor publica un fork de llama.cpp con backend CUDA (`mxfp8_cuda`) para poder cargar estos pesos; la compilación se realiza con `cmake -B build -DGGML_CUDA=ON`. También aparecen las etiquetas `imatrix` y `conversational`, lo que sugiere que la cuantización se calibró con una matriz de importancia y que el modelo está orientado a diálogo, aunque no se detalla el procedimiento.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica ajuste para diálogo multi-turno, aunque no se documentan evaluaciones.
- Razonamiento y código: no confirmado en la model card; dependería de las capacidades del modelo base Qwen4-35B-A3B, no descritas.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en GPU NVIDIA mediante el fork `mxfp8_cuda` de llama.cpp.

## Casos de uso

- Evaluación de cuantización MXFP8: el repositorio sirve para medir la pérdida de calidad de MXFP8 frente a FP8 o BF16 en un modelo MoE de gran tamaño, comparando perplejidad y calidad de generación con el modelo base.
- Desarrollo y depuración del soporte MXFP8 en llama.cpp: útil para contribuir al fork `mxfp8_cuda`, probar kernels CUDA y reportar problemas de compatibilidad.
- Inferencia local de un MoE de gran tamaño en una sola GPU: con 60,1 GB de pesos en disco, un MoE con 3B activos puede ejecutarse con latencia de decodificación baja en GPUs de 80 GB (A100, H100) o en configuraciones multi-GPU consumer, siempre que el fork cargue correctamente los tensores MXFP8.
- Experimentación académica con formatos de microescalado: permite reproducir estudios sobre el impacto de bloques de 32 elementos y escalas E8M0 en la calidad de modelos conversacionales.
- Prototipado de asistentes conversacionales autoalojados: si el modelo base rinde como se espera de la familia Qwen, podría usarse para chatbots internos con requisitos de privacidad, aunque la falta de documentación sobre contexto e idiomas limita su uso en producción.
- Benchmarking de hardware: comparar throughput de MXFP8 frente a Q4_K_M o Q8_0 en la misma GPU para decidir qué formato conviene en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de perplejidad, y tampoco se aportan comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 60,1 GB en disco; en VRAM se necesita un mínimo de ~60 GB para cargar todos los tensores, más overhead de contexto y caché KV. Con contexto largo, prever 70-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (2× RTX 4090 de 24 GB, 2× RTX 3090). Una única RTX 4090 de 24 GB no es suficiente para cargar el modelo completo.
- Cabe en GPU consumer: solo en configuraciones multi-GPU; no en una sola tarjeta de 24 GB o 32 GB.
- Opciones de despliegue: exclusivamente el fork `mxfp8_cuda` de llama.cpp del autor con compilación CUDA (`-DGGML_CUDA=ON`). No hay soporte documentado en vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: no disponibles; al tratarse de un MoE con ~3B activos, la decodificación debería ser relativamente rápida para su tamaño, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-GGUF (este) | 56,4B según safetensors (nombre: 35B-A3B) | No disponible | MXFP8 | No disponible | GGUF experimental, fork propio de llama.cpp |
| Qwen3-30B-A3B (referencia de la familia) | 30,5B totales, 3,3B activos | 32K-128K según variante | GGUF, AWQ, FP8 | Apache 2.0 (variantes) | llama.cpp, vLLM, Ollama |
| Modelos MoE de ~30-35B activos de otras familias | Variable | Variable | Variable | Variable | Variable |

La comparación con Qwen3-30B-A3B se incluye solo como referencia de categoría (MoE de ~30B con ~3B activos); no se dispone de datos que confirmen que Qwen4-35B-A3B sea su sucesor ni de benchmarks comparativos. Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Estado experimental: el autor declara explícitamente que el modelo "no está finalizado" y que seguirá cambiando; no es apto para producción.
- Dependencia de un fork: requiere el fork `mxfp8_cuda` de llama.cpp; no funciona en llama.cpp upstream, vLLM, TGI ni Ollama, lo que complica el mantenimiento y la integración.
- Discrepancia de parámetros: el nombre indica 35B-A3B pero los safetensors registran 56,4B totales; conviene verificar la arquitectura real antes de planificar hardware.
- Falta de documentación: sin licencia, idiomas, contexto, benchmarks ni detalles de entrenamiento; imposible evaluar sesgos, alucinación o calidad de forma rigurosa.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; tratar como no apto para uso comercial hasta verificarlo con el modelo base original.
- Riesgo de alucinación y sesgos: no evaluado; al ser una cuantización de 8 bits, la degradación debería ser pequeña, pero no hay mediciones.
- Sin soporte de la comunidad: 0 likes y un único autor; la resolución de incidencias depende de él.
- Repositorio de 60,1 GB: descarga y almacenamiento costosos; verificar el espacio antes de clonar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/michaelw9999/Qwen4-35B-A3B-MXFP8-GGUF
- Fork de llama.cpp con soporte MXFP8 CUDA: https://github.com/michaelw9999/llama.cpp/tree/mxfp8_cuda
- Repositorio principal de llama.cpp: https://github.com/ggml-org/llama.cpp
- Especificación OCP MX (Microscaling Formats): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
