# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, publicado por el usuario chimpanzeetaxidriver en Hugging Face. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.5) en precisión mixta, orientada a la librería MLX de Apple para su ejecución en hardware Apple Silicon. El checkpoint resultante ocupa 28,2 GB y almacena 27.142.453.907 parámetros reales en safetensors.

El interés de esta ficha reside en que se trata de una cuantización muy agresiva (media efectiva de 8,298 bits por peso sobre el checkpoint completo, o 18,437 bits por peso excluyendo la tabla de embeddings N-gram) que combina múltiples formatos de almacenamiento en un mismo artefacto: affine 4-bit y 8-bit, FP16, FP32, U32 y una tabla de embeddings N-gram en 4-bit con grupo 32. No es un modelo base nuevo, sino un artefacto de despliegue derivado del Qwen4-35B-A3B original, con cabeza MTP (multi-token prediction) y torre de visión incluidas.

No se dispone de información sobre la model card original de Qwen4-35B-A3B, su licencia, idiomas o benchmarks en la información proporcionada. Todo lo que sigue se basa exclusivamente en los metadatos y la model card del repositorio de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y torre de visión; empaquetado para MLX |
| Parametros totales | 27.142.453.907 (reales en safetensors); nominal 35B-A3B según nombre del modelo |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, I64, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 8,298 sobre el checkpoint completo; 18,437 excluyendo la tabla N-gram |
| Tamano del repositorio | 28,2 GB (26,220 GiB de tensores) |
| Libreria de despliegue | MLX |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El artefacto es una cuantización del modelo Qwen4-35B-A3B, cuya arquitectura subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, según indica el propio nombre del repositorio. El checkpoint incluye además una cabeza MTP (multi-token prediction) de 0,859B de parámetros lógicos, una torre de visión de 0,447B y una tabla de embeddings N-gram de 20,480B de parámetros lógicos. Esta última domina el recuento (75,455% de los pesos) y se almacena en affine 4-bit con grupo 32, lo que explica que la media efectiva de bits por peso sea tan baja para el checkpoint completo.

La cuantización se ha realizado con oQ (oMLX v0.8.5) en modo mixto, asignando precisiones distintas por componente: el modelo de lenguaje ocupa 13,082 GB, los embeddings N-gram 12,800 GB, la visión 1,786 GB y la cabeza MTP 0,485 GB. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados, ni si hubo fases de RLHF o DPO. Tampoco se documenta en la información disponible ninguna innovación de entrenamiento más allá de la presencia de la cabeza MTP y la tabla N-gram, que sugieren un diseño orientado a decodificación especulativa y a la explotación de memorización léxica.

## Capacidades

- Generación de texto autoregresiva mediante el modelo de lenguaje de 5,357B de parámetros lógicos.
- Razonamiento multi-paso y decodificación especulativa gracias a la cabeza MTP (multi-token prediction) incluida en el checkpoint.
- Procesamiento de visión: el checkpoint incluye una torre de visión de 0,447B de parámetros, lo que habilita tareas de imagen a texto.
- Tool calling y function calling: no confirmado en la información disponible, aunque es esperable en la familia Qwen; no se puede afirmar sin la model card original.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Memoria léxica y de secuencias frecuentes: la tabla N-gram de 20,480B de parámetros lógicos sugiere un mecanismo de recuperación de patrones locales, aunque su función exacta no se documenta.
- Ejecución en Apple Silicon mediante MLX: el formato safetensors empaquetado para MLX está pensado para `mlx-lm` y `mlx-vlm`.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está empaquetado en safetensors para MLX y ocupa 28,2 GB, por lo que puede cargarse en equipos con 32 GB o 64 GB de memoria unificada usando `mlx-lm` o `mlx-vlm`, sin necesidad de GPU dedicada.
- Prototipado de asistentes multimodales en local: la torre de visión incluida permite experimentar con tareas de imagen a texto en un portátil o Mac Studio, útil para demos y validación de conceptos antes de pasar a producción en servidor.
- Decodificación especulativa con MTP: la cabeza MTP de 0,859B permite implementar decodificación multi-token y medir aceleraciones de throughput en pipelines de generación de texto sobre MLX.
- Investigación sobre cuantización mixta: el checkpoint es un caso de estudio de cómo oQ distribuye precisiones (4-bit, 8-bit, FP16, FP32, U32) por componente, útil para evaluar el impacto de cada formato en la calidad final.
- Recuperación de patrones léxicos y secuencias frecuentes: la tabla N-gram de 20,480B parámetros lógicos puede emplearse en tareas donde la memorización de secuencias comunes (código, plantillas, dominios cerrados) aporta valor, aunque su comportamiento exacto no está documentado.
- Evaluación comparativa de cuantizaciones: al publicarse con 0 descargas y sin benchmarks, sirve como referencia para comparar el rendimiento de oQ frente a otras herramientas (GGUF, AWQ, GPTQ) sobre el mismo modelo base, siempre que se ejecuten las evaluaciones oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de calidad tras la cuantización, y el repositorio no tiene descargas ni valoraciones que permitan inferir rendimiento.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 28,2 GB de almacenamiento en disco; en memoria, el checkpoint completo requiere al menos 28-32 GB de memoria unificada en Apple Silicon para cargarse en FP16/mezcla, más overhead de activaciones y caché KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1/M2/M3/M4 Pro, Max o Ultra). El formato MLX no está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Mac con 32 GB o más de memoria unificada; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (librería MLX); no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de si se explota la cabeza MTP para decodificación especulativa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) que permitan una comparación rigurosa. El modelo base Qwen4-35B-A3B no se documenta en la información disponible, y no se conocen cuantizaciones alternativas del mismo modelo con métricas publicadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Sin benchmarks: no hay evidencia publicada de la degradación de calidad introducida por la cuantización mixta, especialmente en la tabla N-gram a 4-bit y en los pesos U32/FP32.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que impide validar la reproducibilidad del artefacto por terceros.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingüe aceptable sin la model card original.
- Formato MLX exclusivo: no es portable a ecosistemas NVIDIA/AMD sin conversión, lo que limita su uso en servidores convencionales.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta cuantización; la tabla N-gram podría amplificar la reproducción de secuencias memorizadas incorrectas.
- Sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de usar el modelo en dominios sensibles.
- Contexto no disponible: se desconoce la longitud máxima de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Cabeza MTP y visión incluidas pero no documentadas: su comportamiento y precisión tras la cuantización no están descritos, por lo que su uso en producción requiere validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2h-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
