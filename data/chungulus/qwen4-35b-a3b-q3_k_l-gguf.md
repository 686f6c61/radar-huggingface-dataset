# Chungulus/Qwen4-35B-A3B-Q3_K_L-GGUF

## Resumen

Qwen4-35B-A3B-Q3_K_L-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una conversión directa realizada con llama.cpp a partir de los pesos originales del modelo base, empleando el esquema de cuantización Q3_K_L (aproximadamente 3 bits por peso con mezcla de precisiones). El resultado es un artefacto orientado a inferencia local con llama.cpp, no un modelo entrenado de novo.

El modelo base es Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text con arquitectura de mezcla de expertos (MoE) según su denominación "A3B" (aproximadamente 3 mil millones de parámetros activos por token). El nombre sugiere 35 mil millones de parámetros totales, aunque el recuento real de parámetros en safetensors reportado para este repositorio es de 20.480.458.752 (unos 20,5 mil millones). Esta discrepancia entre el nombre comercial y el recuento real debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva a 3 bits, con soporte de entrada de imagen a través del proyector multimodal (mmproj) y con un embedding n-gram de Qwen4 almacenado en un fichero separado para permitir su ubicación independiente en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text, según denominación del modelo base; detalles de capas no disponibles |
| Parametros totales | 20.480.458.752 (según safetensors del repositorio); el nombre indica 35B, dato no confirmado |
| Parametros activos | Aproximadamente 3B por token (según sufijo "A3B"); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_L (este repositorio); embedding n-gram en Q4_0; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards), más fichero separado de embedding n-gram y mmproj F16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con activación dispersa, según se deduce del sufijo "A3B" que indica aproximadamente 3 mil millones de parámetros activos por token sobre un total nominal de 35 mil millones. Es un modelo multimodal de tipo image-text-to-text, lo que implica un codificador visual y un proyector que traduce representaciones de imagen al espacio del modelo de lenguaje. La información disponible no detalla el número de capas, el número de expertos, la dimensión oculta ni la composición del dataset de entrenamiento.

Una particularidad técnica destacable es la presencia de un embedding n-gram propio de Qwen4, almacenado en un fichero GGUF independiente (ple-Qwen4-35B-A3B-Q4_0.gguf) para permitir su colocación separada en disco. Este tipo de embedding se asocia habitualmente a técnicas de decodificación especulativa o de prompt lookup, aunque la información proporcionada no especifica su función exacta. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de RLHF o DPO.

La cuantización Q3_K_L se generó con llama.cpp a partir de los pesos originales, verificándose las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos. El proceso preserva el proyector multimodal en F16 para la entrada de imágenes.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de entrada de imagen (image-text-to-text) mediante el fichero mmproj en F16, invocable con el flag `--image` en llama-cli.
- Modo de razonamiento configurable: la model card muestra el flag `--reasoning off`, lo que indica que el modelo base dispone de un modo de razonamiento activable.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: el modelo puede recibir imágenes y texto en llama.cpp con el proyector mmproj, adecuado para prototipos de análisis de documentos escaneados o capturas en entornos sin conexión.
- Despliegue en hardware de consumo: la cuantización Q3_K_L reduce el peso a unos 30,8 GB en total, lo que permite ejecutarlo en GPUs con 24 GB de VRAM mediante offload parcial de capas a CPU, o en sistemas con 32 GB de RAM unificada.
- Experimentación con modelos MoE multimodales: útil para investigadores que necesiten evaluar el comportamiento de un MoE de ~20,5 mil millones de parámetros totales con ~3 mil millones activos sin disponer de clústeres de GPU.
- Generación de descripciones y respuestas sobre imágenes: el pipeline image-text-to-text permite tareas de captioning, respuesta a preguntas visuales y extracción de información de figuras.
- Pruebas de decodificación especulativa: el embedding n-gram separado en Q4_0 permite experimentar con técnicas de aceleración de decodificación en llama.cpp.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de Q3_K_L frente a cuantizaciones mayores del mismo modelo base.
- Integración en pipelines de CI para validación de modelos: al ser un GGUF reproducible con digests SHA-256 verificados, puede usarse en pruebas automatizadas de regresión de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 30,8 GB en total (tres shards Q3_K_L más embedding Q4_0 y mmproj F16). La inferencia completa en GPU requiere del orden de 30-32 GB de VRAM; con offload parcial a CPU puede ejecutarse con menos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para carga completa en GPU. Para carga parcial, RTX 4090 (24 GB) con offload de capas a RAM del sistema.
- Cabe en GPU de consumo: sí, de forma parcial. En una RTX 4090 (24 GB) requerirá offload de parte de las capas a CPU; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) el offload será mayor y la latencia aumentará. En sistemas con memoria unificada (Apple Silicon con 32 GB o más) puede ejecutarse íntegramente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo, por lo que no se recomiendan.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con ~3B parámetros activos, el throughput por token debería ser superior al de un modelo denso de 20,5B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q3_K_L (este) | 20,5B (real) | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 20,5B (real) | ~3B | no disponible | Apache 2.0 | safetensors |
| Otras cuantizaciones del mismo base | 20,5B | ~3B | no disponible | Apache 2.0 | GGUF (Q4, Q5, Q8, etc.) |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE multimodal de ~20-35B) en la documentación proporcionada, por lo que la comparación con terceros queda como no disponible.

## Limitaciones y advertencias

- La cuantización Q3_K_L es agresiva (aproximadamente 3 bits por peso) y puede degradar la calidad respecto a los pesos originales en tareas de razonamiento complejo, matemáticas y código.
- Existe una discrepancia entre el nombre del modelo (35B) y el recuento real de parámetros (20,5B); conviene validar el comportamiento real antes de asumir capacidades de un modelo de 35B.
- El repositorio no declara idiomas soportados, por lo que el rendimiento multilingüe no está garantizado ni documentado.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B y el fichero LICENSE incluido en el repositorio.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado en la información disponible; el flag `--reasoning off` sugiere que existe un modo de razonamiento, pero su comportamiento no está documentado.
- Para producción, la inferencia con llama.cpp de un GGUF de 3 bits puede presentar menor estabilidad y mayor latencia que soluciones con vLLM sobre pesos safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q3_K_L-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
