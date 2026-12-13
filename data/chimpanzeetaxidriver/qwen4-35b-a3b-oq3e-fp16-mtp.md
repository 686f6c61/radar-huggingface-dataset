# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-fp16-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimpanzeetaxidriver en Hugging Face. Se trata de un checkpoint de 56.823 millones de parámetros totales (incluyendo la tabla de embeddings N-gram y la torre de visión) empaquetado en formato MLX safetensors con una media efectiva de 4,471 bits por peso, lo que reduce el almacenamiento a unos 29,6 GiB frente a los aproximadamente 113 GB que ocuparía el modelo en FP16.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B de parámetros en el modelo de lenguaje y 3B activos por token, según se deduce de la nomenclatura A3B, e incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta versión cuantizada emplea la herramienta oQ de oMLX v0.8.6rc1 con precisión mixta: la mayoría de pesos del transformer se almacenan en 3 bits afín (grupo 64), mientras que capas sensibles se conservan en 4, 5, 6 y 8 bits, y la tabla de embeddings N-gram se mantiene en 4 bits.

Su relevancia práctica radica en que permite ejecutar un modelo multimodal de 35B con contexto y tool calling en hardware Apple Silicon con memoria unificada moderada, algo imposible con el checkpoint original en FP16. La licencia Apache 2.0 facilita su uso comercial, aunque la cuantización agresiva a 3 bits implica una degradación de calidad que conviene evaluar empíricamente antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (35,038B LM + 20,480B embeddings N-gram + 0,447B visión + 0,859B MTP) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín mixta: 3, 4, 5, 6 y 8 bits (grupo 64/128), FP16, FP32; media efectiva 4,471 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización afín oQ |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repo | 53,5 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B de parámetros en el modelo de lenguaje y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incluye una torre de visión de 0,447B de parámetros que habilita la entrada de imágenes (pipeline image-text-to-text) y una cabeza MTP de 0,859B que permite multi-token prediction, técnica habitual para acelerar la decodificación especulativa en inferencia.

La cuantización aplicada por oQ (oMLX v0.8.6rc1) es de precisión mixta y asigna bits según la sensibilidad de cada tensor: el 56,7% de los pesos lógicos (32,2B) se almacenan en 3 bits afín con grupo 64, mientras que capas críticas se preservan en 4, 5, 6 y 8 bits, y algunos tensores en FP16/FP32. La tabla de embeddings N-gram (20,48B de pesos lógicos, el 36% del total) se mantiene en 4 bits afín con grupo 32, lo que explica que el checkpoint completo ocupe solo 29,574 GiB pese a sus 56,8B de parámetros. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imágenes además de texto.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Tool calling y function calling: capacidad presumible del modelo base, no verificada en la model card.
- Razonamiento multi-paso y uso como agente: presumible del modelo base, no verificado.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repo).
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 29,6 GiB cabe en equipos con 36-64 GB de RAM unificada, permitiendo ejecutar un MoE multimodal de 35B sin GPU dedicada.
- Asistente multimodal de escritorio: al aceptar imágenes y texto, puede usarse para describir capturas, analizar documentos escaneados o responder preguntas sobre diagramas en un flujo local.
- Prototipado de agentes con tool calling: la cabeza MTP acelera la generación y el formato MLX se integra con frameworks de agentes en macOS, útil para validar pipelines antes de migrar a un despliegue en servidor.
- Evaluación de cuantización: sirve como referencia para medir la pérdida de calidad de una cuantización mixta a 3-4 bits frente al modelo original, comparando respuestas en tareas de razonamiento y código.
- Generación de código asistida en local: un MoE con 3B activos ofrece latencia baja por token, adecuado para autocompletado en editores sobre hardware Apple.
- Investigación en decodificación especulativa: la inclusión de la cabeza MTP permite experimentar con multi-token prediction y medir su impacto en throughput sin necesidad de infraestructura de datacenter.
- Procesamiento de documentos con imágenes en entornos con requisitos de privacidad: al ejecutarse localmente, evita enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 29,574 GiB de pesos en el checkpoint; con overhead de contexto y caché KV, se recomienda al menos 36-48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con MLX; no está pensado para GPUs CUDA.
- Cabe en consumer GPU: no de forma directa, ya que el formato es MLX (Apple Silicon); en GPUs NVIDIA requeriría conversión a otro formato, no soportada por este repo.
- Opciones de despliegue: MLX y oMLX (librería de cuantización); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16-mtp | 56,8B totales (35B LM, 3B activos) | no disponible | MLX safetensors cuantizado | Apache 2.0 | Hugging Face (162 descargas) |
| Qwen4-35B-A3B (base) | 35B LM (3B activos) | no disponible | safetensors FP16/BF16 | Apache 2.0 | Hugging Face (oficial Qwen) |
| Alternativas MoE equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: el 56,7% de los pesos del transformer está en 3 bits, lo que puede degradar el razonamiento, el código y la fidelidad multimodal respecto al modelo original.
- Repo de terceros: no es una publicación oficial de Qwen; el autor es un usuario individual y no hay garantías de mantenimiento o corrección de errores.
- Idiomas no declarados: no se especifica qué lenguas soporta ni su calidad en castellano.
- Contexto desconocido: no se indica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Solo MLX: no es portable a vLLM, llama.cpp ni GPUs NVIDIA sin conversión manual.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización puede incrementarlo en tareas de precisión numérica.
- Sesgos: no documentados en la model card; se heredan los del modelo base, no evaluados aquí.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento antes de desplegar.
- Fecha de creación futura (2026-12-04) y actualización (2026-12-12): metadatos que conviene contrastar con la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ/oMLX: https://github.com/jundot/omlx
