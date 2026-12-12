# mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8e-mtp es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, publicada por el colectivo mlx-community para su uso con el framework MLX de Apple. El checkpoint conserva la arquitectura original del modelo base (transformer con mezcla de expertos, MoE, según el tag `qwen4_moe`) y añade dos componentes diferenciados: una cabeza de predicción multi-token (MTP) y una tabla de embeddings N-gram de gran tamaño. El resultado es un checkpoint de 56.823 millones de parámetros lógicos que ocupa 62,1 GB en disco.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de cuantización mixta: el proceso oQ de oMLX asigna distintos formatos de almacenamiento a distintas partes del modelo, con un promedio efectivo de 8,736 bits por peso en el checkpoint completo. Por otro, la tabla de embeddings N-gram concentra 20.480 millones de parámetros (el 36% del total lógico) en un formato affine de 8 bits con grupo 32, lo que condiciona tanto el tamaño final como el rendimiento de la inferencia.

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante MLX. No se dispone de información sobre licencia, idiomas soportados ni pipeline de uso, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), tag `qwen4_moe`; incluye cabeza MTP y embeddings N-gram |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | 35B según el nombre del modelo (dato no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, N-gram affine 8-bit grupo 32; promedio efectivo 8,736 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 62,1 GB (57,792 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint parte de un modelo Qwen4 de 35B con arquitectura MoE (tag `qwen4_moe`) y añade una cabeza MTP de 0,859B de parámetros lógicos, almacenada en 0,912 GB. La cabeza MTP permite predicción multi-token, una técnica de decodificación especulativa que puede acelerar la generación al proponer varios tokens por paso. También incorpora un módulo de visión de 0,447B de parámetros (0,893 GB), lo que indica capacidades multimodales de entrada de imagen.

La parte más singular es la tabla de embeddings N-gram: 20.480 millones de parámetros lógicos almacenados en 21,458 GiB con formato affine de 8 bits y grupo 32, lo que supone el 36% del total de parámetros. El modelo de lenguaje en sentido estricto ocupa 35.038B de parámetros lógicos en 37,208 GB. La cuantización se realizó con oQ (oMLX v0.8.6rc1), que distribuye precisión de forma no uniforme: el 60,8% de los pesos usa affine 8-bit con grupo 64, el 36% corresponde a la tabla N-gram, y solo el 0,83% se mantiene en BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes mediante el módulo de visión de 0,447B de parámetros.
- Predicción multi-token a través de la cabeza MTP, orientada a acelerar la decodificación.
- Uso de embeddings N-gram de gran tamaño, presumiblemente para mejorar la cobertura léxica o el recall en dominios específicos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar el modelo en equipos Mac con memoria unificada amplia, sin necesidad de GPU dedicada.
- Investigación sobre cuantización mixta: la distribución de bits por componente (afine grupo 64, grupo 128, N-gram grupo 32, BF16) sirve como caso de estudio para analizar el impacto de la precisión selectiva en calidad y velocidad.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir la ganancia de throughput de la predicción multi-token frente a la decodificación autoregresiva clásica.
- Prototipado multimodal: el módulo de visión de 0,447B permite experimentar con tareas imagen-texto en local antes de escalar a infraestructura mayor.
- Análisis de embeddings N-gram: los 20.480 millones de parámetros de la tabla N-gram permiten estudiar el efecto de representaciones léxicas de gran tamaño en tareas de recuperación o generación aumentada.
- Desarrollo de pipelines MLX: sirve como referencia para integraciones con `mlx-lm` y herramientas del ecosistema Apple en flujos de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 62,1 GB para cargar el checkpoint completo en 8 bits; se recomienda margen adicional para el contexto y los buffers de inferencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (familias M2 Ultra, M3 Max y superiores con 64 GB o más). No está pensado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada de 64 GB o superior. No es viable en RTX 4090 (24 GB) ni en GPUs con menos de 60 GB.
- Opciones de despliegue: MLX (librería `mlx`), `mlx-lm` y herramientas compatibles con el formato MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ8e-mtp | 56,823B lógicos (35B activos según nombre) | no disponible | no disponible | safetensors MLX | Hugging Face (mlx-community) |
| Qwen4-35B-A3B (modelo base) | 35B (MoE) | no disponible | no disponible | safetensors | no disponible en la información |
| Otras cuantizaciones MLX del mismo base | variable | no disponible | no disponible | safetensors MLX | no disponible en la información |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; no debe asumirse uso comercial permitido sin verificarlo en el repositorio original.
- El tamaño del checkpoint (62,1 GB) limita su despliegue a equipos con memoria unificada amplia; no es apto para GPUs de consumo convencionales.
- La cuantización mixta a 8 bits puede introducir degradación en tareas sensibles a la precisión, especialmente en la tabla N-gram con grupo 32.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base.
- El uso de la cabeza MTP requiere soporte específico en el runtime; sin él, el componente queda inactivo y se desperdicia memoria.
- El modelo está ligado al ecosistema MLX; no hay evidencia de compatibilidad con otros runtimes.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no existe validación comunitaria del comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
