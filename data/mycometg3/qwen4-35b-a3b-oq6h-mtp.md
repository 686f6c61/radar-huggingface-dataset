# mycometg3/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario mycometg3. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia en hardware Apple Silicon mediante la librería MLX. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.5) incorporando correcciones de varias pull requests, y combina distintos niveles de precisión según el tipo de tensor.

El checkpoint ocupa 48,7 GB y contiene 31.389.186.707 parámetros lógicos. Llama la atención la distribución interna: el 65,2 % de los pesos corresponde a una tabla de embeddings N-gram cuantizada a 6 bits (grupo 32), mientras que el modelo de lenguaje propiamente dicho apenas suma 9,604B parámetros. El checkpoint incluye además un componente de visión (0,447B) y una cabeza MTP (multi-token prediction) de 0,859B, lo que sugiere que el modelo base es multimodal y soporta decodificación especulativa.

La información publicada es escasa: no hay model card descriptiva del modelo original, ni datos de entrenamiento, benchmarks, licencia o idiomas. Esta ficha se limita, por tanto, a lo que puede deducirse de los metadatos y de la tabla de cuantización proporcionada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); detalles del modelo base no disponibles |
| Parametros totales | 31.389.186.707 (31,389B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 6-bit grupo 32; media efectiva 12,399 bits/peso (22,536 excluyendo embeddings N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), quantized |
| Tamano del repo | 48,7 GB (45,309 GiB) |
| Componentes | LM 9,604B; embeddings N-gram 20,480B; vision 0,447B; cabeza MTP 0,859B |
| Libreria | mlx |

## Arquitectura y entrenamiento

El tag `qwen4_moe` indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE). La nomenclatura "35B-A3B" del nombre sugiere un total de 35B parámetros con aproximadamente 3B activos por token, aunque el recuento real de safetensors es de 31,389B, presumiblemente porque parte de los parámetros del modelo original no se materializan como tensores separados o porque la cuantización altera el recuento lógico. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal de este checkpoint es la cuantización mixta por tipo de tensor. Los embeddings N-gram (20,480B, el 65,2 % de los pesos) se almacenan a 6 bits con grupo 32, lo que reduce su coste a 7,00 bits/peso efectivos. El modelo de lenguaje combina capas en 6-bit grupo 64, 8-bit grupo 128 y 8-bit grupo 64, con una fracción en BF16 (0,973B). Los tensores U32 (6,275B) ocupan 23,375 GiB y corresponden probablemente a escalas y sesgos de cuantización. La presencia de una cabeza MTP (multi-token prediction) de 0,859B apunta a decodificación especulativa para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento: el componente de lenguaje de 9,604B parámetros soporta las capacidades del modelo base Qwen4, aunque no se detallan en la información disponible.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0,447B parámetros, lo que indica capacidad multimodal de entrada de imágenes.
- Decodificación especulativa: la cabeza MTP permite predecir varios tokens por paso para acelerar la inferencia.
- Tool calling y agentes: no disponible en la información publicada.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un modelo de 31B lógicos en equipos con memoria unificada de 64 GB o superior, algo inviable con los pesos en BF16.
- Prototipado de aplicaciones multimodales: el módulo de visión permite experimentar con tareas imagen-texto en local sin depender de APIs externas.
- Investigación sobre cuantización: la tabla de distribución de bits por tensor sirve como referencia para estudiar el impacto de la cuantización mixta en la calidad de un MoE.
- Aceleración de generación con MTP: la cabeza de multi-token prediction puede aprovecharse para reducir la latencia en tareas de generación larga.
- Evaluación comparativa de checkpoints cuantizados: útil para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y código.
- Despliegue en estaciones de trabajo Mac para desarrollo de agentes: la ventana de contexto y el soporte de herramientas dependerán del modelo base, no verificados aquí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 45,309 GiB, por lo que se necesita al menos 48 GB de memoria disponible; en la práctica, 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (M2 Ultra, M3 Max con 64 GB, M4 Max con 64 GB o superior). No es compatible con CUDA de forma nativa al estar en formato MLX.
- GPU de consumo: no cabe en GPUs consumer con 24 GB o menos; requiere equipos Apple de gama alta.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para el modelo de lenguaje; el soporte de visión y MTP dependerá de la implementación concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp | 31,389B | no disponible | no disponible | MLX safetensors | Cuantización mixta, incluye visión y MTP |
| Qwen4-35B-A3B (original) | ~35B | no disponible | no disponible | safetensors | Pesos sin cuantizar; requiere más memoria |
| Otras cuantizaciones MLX de Qwen MoE | variable | no disponible | según autor | MLX safetensors | Precisión y tamaño variables |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión respecto a los pesos originales; el impacto en calidad no está documentado.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base Qwen4 antes de usarlo en producción.
- El checkpoint está en formato MLX y no es directamente utilizable en CUDA, vLLM, TGI o llama.cpp.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-05; no hay evidencia de validación por la comunidad.
- Los parámetros activos y la longitud de contexto no están confirmados; la interpretación de "A3B" como 3B activos es una inferencia, no un dato verificado.
- El tamaño de 48,7 GB limita su uso a equipos con memoria unificada alta.

## Enlaces

- Hugging Face: https://huggingface.co/mycometg3/Qwen4-35B-A3B-oQ6h-mtp
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada.
