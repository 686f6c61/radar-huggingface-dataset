# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram, lo que eleva el total del checkpoint a 56.823B parámetros lógicos. La cuantización ha sido realizada por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), que aplica precisión mixta por tensor en lugar de un esquema uniforme. El resultado es un checkpoint de 31.8 GB con un promedio efectivo de 4.171 bits por peso (excluyendo la tabla N-gram) o 4.470 bits por peso para el conjunto completo.

El modelo incorpora además un cabezal MTP (multi-token prediction) de 0.859B parámetros y un módulo de visión de 0.447B parámetros, lo que sugiere capacidades multimodales y decodificación especulativa. El formato es MLX, orientado a inferencia en hardware Apple Silicon, y los pesos se distribuyen en safetensors.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta agresiva que reduce un modelo MoE de gran tamaño a menos de 32 GB manteniendo componentes críticos en FP16/FP32; por otro, advierte de que se trata de un artefacto derivado sin model card completa, sin licencia declarada y sin benchmarks publicados, lo que limita su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabezal MTP y módulo de visión |
| Parametros totales | 56.823.261.843 (56.823B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8-bit (grupo 64 y 128), FP16, FP32, N-gram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 4.171 (sin N-gram) / 4.470 (checkpoint completo) |
| Tamano del repo | 31.8 GB (29.568 GiB de pesos) |
| Libreria | mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos denominado qwen4_moe, con 35.038B parámetros en el modelo de lenguaje y 20.480B en una tabla de embeddings N-gram cuantizada a 4-bit con grupo 32. Esta tabla N-gram representa el 36.042% de los pesos lógicos y 11.921 GiB de almacenamiento, lo que indica un mecanismo de recuperación léxica o memorización de secuencias que complementa a los expertos. El checkpoint incluye un cabezal MTP de 0.859B parámetros, asociado típicamente a decodificación especulativa o predicción multi-token, y un módulo de visión de 0.447B parámetros almacenado en FP32 (1.664 GiB), lo que confirma capacidades multimodales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del artefacto cuantizado no los documenta. La innovación técnica documentada es exclusivamente la cuantización mixta de oQ: el 56.688% de los pesos lógicos (32.212B) se almacena en affine 3-bit con grupo 64, mientras que capas sensibles se preservan en 4, 5, 6 y 8-bit, y los módulos de visión y una fracción de 0.447B parámetros se mantienen en FP32. Esta asignación no uniforme busca minimizar la degradación en capas críticas a costa de un mayor tamaño de almacenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE de gran tamaño orientado a tareas de razonamiento, aunque no hay evaluación publicada de esta cuantización concreta.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0.447B parámetros en FP32, lo que habilita entrada de imágenes.
- Predicción multi-token: el cabezal MTP de 0.859B parámetros sugiere soporte de decodificación especulativa o generación multi-token.
- Recuperación N-gram: la tabla de embeddings N-gram de 20.480B parámetros añade un mecanismo de memorización de secuencias léxicas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX y 31.8 GB puede cargarse en equipos con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro M3/M4 Max), permitiendo ejecutar un MoE de 35B con visión sin GPU dedicada.
- Prototipado de asistentes multimodales: el módulo de visión en FP32 permite construir demos de descripción de imágenes o extracción de información de documentos en local, sin depender de APIs externas.
- Investigación sobre cuantización mixta: el artefacto sirve como caso de estudio para medir la degradación de un MoE al aplicar 3-bit en el 56% de los pesos y preservar capas selectivas en mayor precisión.
- Evaluación de decodificación especulativa: el cabezal MTP permite experimentar con técnicas de predicción multi-token y medir su impacto en latencia sobre hardware Apple.
- Generación de texto asistida por recuperación léxica: la tabla N-gram de 20.480B parámetros puede explotarse en tareas de continuación de secuencias largas o recuperación de patrones frecuentes.
- Benchmarking de reproducibilidad: al ser un artefacto derivado sin benchmarks, resulta útil para que investigadores comparen la calidad de esta cuantización frente al modelo original o frente a esquemas GGUF/AWQ equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la distribución de bits y el tamaño de almacenamiento, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparación con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 32 GB para cargar los pesos (29.568 GiB) más overhead de activaciones y caché KV; se recomienda 64 GB para contexto largo.
- Hardware objetivo: Apple Silicon con memoria unificada (M2 Ultra, M3 Max, M4 Max, M4 Ultra). El formato MLX no es compatible con CUDA.
- GPU dedicadas: no aplicable en su formato actual; requeriría conversión a otro formato (GGUF, safetensors estándar) para A100, H100 o RTX 4090.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090) en este formato; en GPUs de 48 GB (RTX 6000 Ada, A6000) sería posible solo tras conversión y con cuantización adicional.
- Opciones de despliegue: MLX (mlx-lm) es la vía nativa; llama.cpp, Ollama, vLLM y TGI no soportan directamente el formato MLX y requerirían conversión.
- Latencia y throughput: no disponibles; dependen del ancho de banda de memoria del chip Apple y del grado de activación de expertos del MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16-mtp | 56.823B (35.038B LM + 20.480B N-gram) | no disponible | MLX safetensors | no disponible | Hugging Face |
| Qwen4-35B-A3B (original) | ~35B LM | no disponible | safetensors | no disponible | no confirmado en la información |
| Cuantizaciones GGUF 4-bit de MoE similares | variable | variable | GGUF | según modelo base | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del modelo base original en la información proporcionada, por lo que la comparación cuantitativa no es posible. La comparativa se limita a parámetros y formato.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo base ni de la cuantización, lo que impide confirmar si el uso comercial está permitido.
- Sin benchmarks: no hay métricas que cuantifiquen la pérdida de calidad frente al modelo original; el 56.688% de los pesos en 3-bit puede degradar tareas de razonamiento y código.
- Artefacto derivado sin model card completa: faltan datos de entrenamiento, idiomas, contexto y pipeline, lo que dificulta la reproducibilidad.
- Riesgo de alucinación: no evaluado en esta cuantización; la cuantización agresiva puede ampliar el error en tareas de facto.
- Compatibilidad limitada: el formato MLX restringe el despliegue a Apple Silicon; no es directamente utilizable en CUDA, ROCm ni en servidores x86 convencionales.
- Sesgos: no documentados; se heredan los del modelo base, que no se especifican.
- Contexto e idiomas: desconocidos; no se puede garantizar soporte multilingüe ni ventanas largas.
- Autor único sin historial verificable: 0 descargas y 0 likes en el momento de la consulta; conviene validar el checkpoint antes de usarlo en producción.
- Fecha de creación futura (2026-12-04): el artefacto podría ser preliminar o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
