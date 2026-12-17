# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ3e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ3e-ngram-mtp es una cuantización mixta en formato MLX de un modelo de la familia Qwen4 con arquitectura MoE (35B de parámetros totales y 3B activos, según el nombre del repositorio), publicada por el usuario chimpanzeetaxidriver. El checkpoint ha sido generado con la herramienta oQ de oMLX (v0.8.6rc2), que aplica cuantización de precisión mixta por tensor y grupo, e incluye componentes adicionales: una tabla de embeddings N-gram de gran tamaño, una torre de visión y una cabeza MTP (multi-token prediction).

El interés del artefacto reside en su estrategia de compresión: el modelo de lenguaje ocupa solo 15,531 GiB gracias a una mezcla de cuantizaciones affine de 3, 4, 5, 6 y 8 bits, mientras que la tabla N-gram se mantiene en BF16 y concentra 38,148 GiB del total. El checkpoint completo pesa 59,022 GB (54,969 GiB) y promedia 8,310 bits por peso, aunque el modelo de lenguaje efectivo promedia 3,976 bits por peso excluyendo la tabla N-gram.

Se trata de un artefacto orientado a ejecución local en Apple Silicon mediante MLX, no de un modelo base con documentación de entrenamiento. La model card no aporta información sobre datos de entrenamiento, benchmarks, licencia ni idiomas, por lo que esta ficha se limita a describir lo que el repositorio declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de visión y cabeza MTP; inferencia vía MLX |
| Parametros totales | 56,823B en el checkpoint (35,038B en el modelo de lenguaje; 20,480B en embeddings N-gram; 0,447B en visión; 0,859B en cabeza MTP) |
| Parametros activos | 3B (según el nombre del repositorio; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 3-bit (grupo 64), 4-bit (grupo 64), 5-bit (grupo 64), 6-bit (grupo 64), 8-bit (grupo 64 y grupo 128), BF16 e I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo MoE de la familia Qwen4, con 35,038B de pesos lógicos en el modelo de lenguaje y una cabeza MTP (multi-token prediction) de 0,859B que permite decodificación especulativa o predicción de varios tokens por paso. Se incluye además una torre de visión de 0,447B, lo que indica capacidades multimodales de entrada de imagen, y una tabla de embeddings N-gram de 20,480B que actúa como memoria léxica o de recuperación de secuencias.

La cuantización se realizó con oQ (oMLX v0.8.6rc2) en precisión mixta: el 56,688% de los pesos lógicos (32,212B) se almacena en affine 3-bit con grupo 64 (3,50 bits efectivos por peso), mientras que el 36,869% (20,950B) permanece en BF16 a 16 bits por peso, correspondiente en su mayor parte a la tabla N-gram de 38,148 GiB. El resto se reparte entre affine 4, 5, 6 y 8 bits. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje (35B lógicos, 3B activos por token en arquitectura MoE).
- Procesamiento de imágenes mediante la torre de visión incluida (0,447B de parámetros).
- Predicción multi-token (MTP) para acelerar la decodificación mediante especulación.
- Recuperación léxica o de secuencias mediante la tabla de embeddings N-gram de 20,480B.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible; el nombre "ThinkingCap" sugiere una variante con razonamiento, pero la model card no lo documenta.

## Casos de uso

- Ejecución local en Apple Silicon: el checkpoint está en formato MLX y puede cargarse con la librería `mlx` en equipos con memoria unificada suficiente (el repo ocupa 59,0 GB), lo que permite inferencia privada sin GPU dedicada.
- Prototipado de modelos MoE cuantizados: útil para evaluar el impacto de la cuantización mixta oQ (3-bit dominante en el LM, BF16 en la tabla N-gram) sobre la calidad de generación frente al modelo original.
- Decodificación especulativa con MTP: la cabeza MTP incluida permite experimentar con predicción multi-token para reducir la latencia por token en generación autoregresiva.
- Tareas multimodales de entrada de imagen: la torre de visión de 0,447B habilita escenarios de descripción de imágenes o preguntas visuales, siempre que el pipeline MLX lo exponga.
- Investigación sobre embeddings N-gram: la tabla de 20,480B en BF16 puede estudiarse como mecanismo de memoria o recuperación de secuencias en modelos de lenguaje.
- Evaluación de requisitos de memoria en producción: el desglose por componente (LM 15,531 GiB, N-gram 38,148 GiB, visión 0,832 GiB, MTP 0,458 GiB) permite planificar despliegues y decidir qué componentes cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 59,022 GB (54,969 GiB) en disco; la carga completa requiere al menos esa cantidad de memoria unificada o VRAM. El modelo de lenguaje por sí solo ocupa 16,677 GB (15,531 GiB).
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está orientado a Apple Silicon (M-series) con memoria unificada.
- Cabe en GPU de consumo: no disponible; con 59 GB de checkpoint completo no cabe en GPUs de consumo de 24 GB, aunque el LM aislado (15,531 GiB) podría aproximarse a GPUs de 24 GB si se omite la tabla N-gram.
- Opciones de despliegue: MLX (librería declarada `mlx`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ3e-ngram-mtp | 56,823B totales (35,038B LM, 3B activos según nombre) | no disponible | no disponible | MLX safetensors | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | safetensors | no disponible en la información |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos; la información proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial del checkpoint ni del modelo base subyacente.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Sin benchmarks: no hay evidencia publicada de la degradación de calidad introducida por la cuantización mixta (3-bit dominante en el LM).
- Tamaño elevado: 59,0 GB de checkpoint completo, con 38,148 GiB concentrados en la tabla N-gram en BF16, lo que limita el despliegue a equipos con memoria unificada amplia.
- Repositorio sin descargas ni likes (0/0) y con fecha de creación y actualización el mismo día (2026-12-17), lo que sugiere un artefacto no validado por la comunidad.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir del nombre del repositorio.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Dependencia de MLX: el formato no es directamente portable a ecosistemas CUDA sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ3e-ngram-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
