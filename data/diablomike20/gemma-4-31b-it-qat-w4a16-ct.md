# diablomike20/gemma-4-31B-it-qat-w4a16-ct

## Resumen

Gemma 4 31B-it QAT w4a16-ct es una versión cuantizada del modelo denso de 31B de la familia Gemma 4 de Google DeepMind, serializada en el formato compressed-tensors con esquema w4a16 (pesos a 4 bits, activaciones a 16 bits) para inferencia optimizada con vLLM. El checkpoint del que deriva se ha sometido a Quantization-Aware Training (QAT), de modo que la pérdida de calidad frente a bfloat16 es mínima, mientras que el espacio necesario para cargar el modelo se reduce de forma drástica. El repositorio ocupa 23,3 GB y contiene 32.682.375.020 parámetros reales según los safetensors.

El modelo base es multimodal (entrada de texto e imagen, salida de texto), con una ventana de contexto de 256K tokens, vocabulario de 262K entradas y soporte declarado de más de 140 idiomas. Emplea una arquitectura transformer densa de 60 capas con atención híbrida: intercala atención local de ventana deslizante (1024 tokens) con atención global, garantizando que la última capa sea siempre global, y aplica Proportional RoPE (p-RoPE) junto con claves y valores unificados en las capas globales para contener el coste de memoria en contextos largos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B con requisitos de VRAM propios de un 7-8B en bf16, manteniendo razonamiento configurable, function calling nativo y comprensión de imágenes. Es una opción realista para despliegue en una sola GPU de 24 GB o en dos GPU de consumo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + global), p-RoPE y KV unificados en capas globales |
| Parametros totales | 32.682.375.020 (30,7B en el modelo base; incluye encoder de visión de ~550M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | w4a16 en formato compressed-tensors (checkpoint derivado de QAT Q4_0) |
| Idiomas soportados | Más de 140 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 60 capas con vocabulario de 262K tokens y atención híbrida: la mayoría de capas usan atención local con ventana deslizante de 1024 tokens y un subconjunto emplea atención global, siempre con la capa final en modo global. Las capas globales comparten claves y valores y aplican Proportional RoPE para reducir el consumo de memoria en contextos largos. El modelo incorpora un encoder de visión de aproximadamente 550M de parámetros; la variante de 31B no incluye audio (a diferencia de E2B, E4B y 12B). Dispone de modo de razonamiento configurable y soporte nativo del rol `system`.

El checkpoint del que deriva esta versión se ha entrenado con Quantization-Aware Training sobre el modelo original, de forma que los pesos a 4 bits conservan una calidad próxima a bfloat16. Esta versión concreta no es un entrenamiento nuevo: es una reserialización del checkpoint QAT Q4_0 no cuantizado (`google/gemma-4-31B-it-qat-q4_0-unquantized`) al esquema w4a16 de compressed-tensors, pensado para inferencia nativa y optimizada en vLLM. No se dispone de detalles sobre el volumen de tokens de entrenamiento ni sobre la composición exacta del dataset en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (thinking) configurables.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de coding respecto a la generación anterior.
- Function calling nativo y soporte para flujos agénticos de varios pasos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Decodificación especulativa mediante modelos assistant (drafter), con la restricción de que el assistant debe ser también un checkpoint QAT de la misma precisión.
- Procesamiento de contexto largo de hasta 256K tokens.

## Casos de uso

- Atención al cliente automatizada: la ventana de 256K tokens permite mantener historiales de conversación extensos y documentación de producto en contexto sin truncar, con el rol `system` fijando tono y políticas.
- Análisis de documentos e imágenes combinados: al aceptar texto e imagen con resolución variable, puede extraer datos de facturas, capturas o diagramas y responder preguntas sobre ellos en una sola pasada.
- Generación de código en producción: el function calling nativo permite integrarlo en pipelines de CI/CD como agente que consulta APIs, ejecuta tests y propone parches dentro de un bucle multi-paso.
- Agentes autónomos de investigación: el modo de razonamiento configurable y el soporte de tool calling lo hacen adecuado para descomponer tareas, invocar herramientas externas y sintetizar resultados.
- Asistente multilingüe: con más de 140 idiomas declarados, sirve para soporte global o traducción contextual sin cambiar de modelo.
- Despliegue en una sola GPU de 24 GB: gracias a w4a16, un equipo con RTX 4090 puede servir el modelo con vLLM para prototipos, demos internas o entornos de desarrollo.
- Procesamiento de corpus largos: resumen y extracción de información sobre contratos, expedientes o bases de conocimiento que superan ampliamente los 128K tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 18-20 GB solo para pesos en w4a16 (23,3 GB de repositorio incluyen overhead de formato); el consumo real depende de la longitud de contexto y del tamaño de caché KV.
- Caché KV: crece con el contexto; a 256K tokens puede requerir decenas de GB adicionales, por lo que conviene limitar la ventana efectiva o usar cuantización de caché en despliegues de producción.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 para contextos largos; una sola RTX 4090 (24 GB) es viable con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con contextos cortos, en GPUs de 24 GB en general.
- Opciones de despliegue: vLLM es la vía nativa recomendada al usar compressed-tensors w4a16; también es posible servir el modelo base QAT en GGUF Q4_0 con llama.cpp u Ollama si se prefiere ese ecosistema.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 31B-it QAT w4a16-ct (esta ficha) | 30,7B (32,7B con visión) | 256K | Texto + imagen | Apache 2.0 | compressed-tensors w4a16 |
| Gemma 4 31B-it QAT Q4_0 (GGUF) | 30,7B | 256K | Texto + imagen | Apache 2.0 | GGUF |
| Gemma 4 26B A4B | 26B (MoE) | 256K | Texto + imagen | Apache 2.0 | safetensors / QAT |
| Gemma 4 12B Unified | 11,95B | 256K | Texto + imagen + audio | Apache 2.0 | safetensors / QAT |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparación se limita a especificaciones y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Sesgos potenciales heredados de los datos de entrenamiento del modelo base; no se documentan evaluaciones de sesgo específicas para esta versión cuantizada.
- La cuantización w4a16 puede introducir degradaciones sutiles frente a bfloat16 en tareas sensibles a la precisión numérica, aunque el QAT está diseñado para minimizarlas.
- La decodificación especulativa exige que el modelo assistant sea también QAT de la misma precisión; mezclar precisiones puede romper la compatibilidad.
- El contexto de 256K es nominal: el coste de memoria de la caché KV puede hacer inviable esa longitud en GPUs de consumo sin técnicas adicionales.
- La variante de 31B no admite audio; para audio hay que usar E2B, E4B o 12B.
- Licencia Apache 2.0, pero la model card enlaza a la licencia específica de Gemma 4; conviene revisar los términos de uso comercial y las cláusulas de atribución antes de desplegar en producción.
- Repositorio con 0 descargas y creado recientemente: no hay evidencia comunitaria de validación de la conversión; verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diablomike20/gemma-4-31B-it-qat-w4a16-ct
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Colección QAT Q4_0 de Gemma 4: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT para Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
