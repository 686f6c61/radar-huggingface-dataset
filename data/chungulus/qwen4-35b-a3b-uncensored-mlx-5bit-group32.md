# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit-Group32

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-5bit-Group32 es una cuantizacion en formato MLX de 5 bits (con agrupacion de 32) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). Lo publica el usuario Chungulus en Hugging Face y esta pensado especificamente para ejecutarse en hardware Apple Silicon mediante el framework MLX y la libreria MLX-VLM. El modelo conserva el codificador de vision del modelo original y el pipeline image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

El modelo base declara 35B de parametros nominales con 3B activos por token (de ahi el sufijo A3B), aunque el inventario real de safetensors asciende a 55.964.637.075 parametros, coherente con un MoE que incluye multiples expertos y un codificador de vision. Esta version cuantizada ocupa 44,3 GB en el repositorio. La licencia es Apache 2.0, lo que facilita su redistribucion y uso comercial segun los terminos del modelo base.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una variante "uncensored" (sin los filtros de rechazo tipicos de los modelos alineados), soporte multimodal y una cuantizacion optimizada para Mac. No obstante, la informacion publicada por el autor es muy escasa: no hay model card detallada, ni benchmarks, ni lista de idiomas, por lo que buena parte de las especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con codificador de vision; familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 55.964.637.075 (segun safetensors); nominal 35B con 3B activos |
| Parametros activos | 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits con agrupacion de 32 (MLX-5bit-Group32); ajustes registrados en `config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |
| Tamano del repositorio | 44,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Drafter MTP | incluido en `mtp-drafter/` (decodificacion especulativa nativa) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts de tipo transformer con 35B de parametros nominales y 3B activos por token, e incorpora un codificador de vision que lo habilita para tareas image-text-to-text. Esta version concreta es una conversion cuantizada a 5 bits con agrupacion de 32 mediante MLX, que preserva tanto el codificador de vision como el drafter MTP (Multi-Token Prediction) nativo, ubicado en el subdirectorio `mtp-drafter/`. El drafter MTP permite decodificacion especulativa, lo que puede reducir la latencia de generacion respecto a una decodificacion autoregresiva estandar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. Tampoco se detalla el proceso de "descensura" aplicado por OpenUncensored al modelo original. El autor de la cuantizacion indica que verifico el inventario de parametros y los checksums de los ficheros subidos, y que el tokenizer original usa Python del checkpoint fuente fijado.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto.
- Razonamiento y generacion de codigo, heredados de la familia Qwen4 (no verificado con benchmarks en esta ficha).
- Decodificacion especulativa mediante el drafter MTP incluido, orientada a mejorar el throughput.
- Variante "uncensored": el modelo base elimina los filtros de rechazo tipicos, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX-5bit-Group32 esta optimizado para el framework MLX, por lo que permite ejecutar un MoE multimodal de gran tamano en equipos con memoria unificada amplia (por ejemplo, Mac Studio con 64 GB o mas) sin depender de GPU dedicadas.
- Prototipado de aplicaciones multimodales: al conservar el codificador de vision y el pipeline image-text-to-text, sirve para experimentar con descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados en un entorno de desarrollo local.
- Investigacion sobre alineacion y censura: la variante uncensored permite estudiar el comportamiento del modelo ante prompts que los modelos alineados rechazan, util para analisis de sesgos, robustez y seguridad.
- Generacion de codigo asistida en local: hereda las capacidades de codigo de Qwen4 y puede integrarse en editores o scripts de automatizacion que corran sobre MLX, evitando enviar codigo a servicios en la nube.
- Chat conversacional privado: al ejecutarse en local, los datos no salen del dispositivo, lo que resulta adecuado para conversaciones con informacion sensible.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido permite medir el impacto del speculative decoding en latencia y throughput sobre hardware Apple, como banco de pruebas para tecnicas de aceleracion.
- Experimentacion con cuantizacion de MoE: util para comparar la calidad de una cuantizacion de 5 bits con agrupacion de 32 frente al modelo en precision completa en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 44,3 GB en 5 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead de inferencia (KV cache, activaciones). En la practica, se recomienda un minimo de 64 GB de memoria unificada.
- Hardware recomendado: equipos Apple Silicon con memoria unificada amplia, como Mac Studio (M2 Ultra o M3 Ultra con 64-192 GB) o MacBook Pro de gama alta con 64-128 GB. No esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- GPU consumer: no aplica en el sentido tradicional (RTX 4090, etc.); el formato MLX no se ejecuta en CUDA. En Apple Silicon, cabe en configuraciones de 64 GB o superiores.
- Opciones de despliegue: MLX y MLX-VLM (con soporte Qwen4, segun el enlace del autor). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles. La presencia del drafter MTP sugiere mejoras por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-5bit-Group32 (este) | 55,96B reales (3B activos) | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B nominales (3B activos) | no disponible | safetensors (precision completa) | Apache 2.0 (segun este repo) | Hugging Face |
| Modelos Qwen4 MoE oficiales | 35B (3B activos) | no disponible | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje Qwen4 porque no se dispone de datos de rendimiento de alternativas equivalentes en la informacion proporcionada. No se pueden comparar metricas de calidad al no haber benchmarks publicados.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluacion publicada que permita estimar la perdida de calidad introducida por la cuantizacion de 5 bits frente al modelo base.
- Variante uncensored: el modelo base elimina filtros de rechazo, lo que puede producir contenido ofensivo, ilegal o peligroso. No es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Sesgos: no documentados, pero heredados del dataset de entrenamiento original, que no se detalla.
- Riesgo de alucinacion: no cuantificado; como todo LLM, puede generar informacion falsa con aparente seguridad.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a `LICENSE` para los terminos de redistribucion; conviene verificar la licencia del modelo base original de Qwen.
- Compatibilidad: solo funciona con MLX/MLX-VLM en Apple Silicon; no es portable a CUDA ni a frameworks estandar de servidor.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Tokenizer: el autor advierte que el tokenizer original usa Python del checkpoint fuente fijado, lo que puede requerir `trust-remote-code` y revision manual del codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit-Group32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision fijada del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
