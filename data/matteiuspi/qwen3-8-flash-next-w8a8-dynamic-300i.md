# matteiuspi/Qwen3.8-Flash-Next-W8A8-DYNAMIC-300i

## Resumen

Qwen3.8-Flash-Next W8A8 Dynamic para Ascend 300I es una conversión cuantizada del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario matteiuspi. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint experimental que aplica cuantización W8A8 dinámica mediante Ascend ModelSlim sobre los pesos del modelo base, con el objetivo de ejecutarlo en hardware Ascend de Huawei, en concreto dos tarjetas Atlas 300I Duo expuestas como cuatro dispositivos Ascend 310P3 con paralelismo tensorial entre los cuatro.

El checkpoint conserva la arquitectura experimental Qwen4 del modelo base: 48 capas de decodificador, 512 expertos enrutados (MoE), atención híbrida Gated DeltaNet/Qwen Sparse Attention, embeddings PLE de n-gramas, un codificador de visión y pesos MTP (multi-token prediction). El repositorio ocupa 240 GB y el pipeline declarado es image-text-to-text, por lo que cubre entrada de texto e imagen.

Su relevancia es acotada y muy específica: demuestra que es posible servir un modelo MoE multimodal de gran tamaño en aceleradores Ascend 310P con cuantización INT8 de pesos por canal y activaciones cuantizadas dinámicamente por token dentro del matmul agrupado. El propio autor advierte que es un checkpoint experimental validado localmente, no una versión final, y que requiere un runtime de desarrollo personalizado basado en los forks públicos OpenSensor de vLLM y vLLM Ascend; no funciona como modelo drop-in en el vLLM Ascend estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados, atencion hibrida Gated DeltaNet/Qwen Sparse Attention, embeddings PLE de n-gramas, codificador de vision y pesos MTP (arquitectura Qwen4 experimental) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados; numero de expertos activos no especificado) |
| Longitud de contexto | 160.000 tokens configurados (correctitud y velocidad de decodificacion a 160K no validadas) |
| Tipos de cuantizacion | W8A8 Dynamic: pesos de expertos INT8 per-output-channel; activaciones FP16 de entrada cuantizadas dinamicamente por token INT8 dentro del matmul agrupado |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Pesos cuantizados INT8 para Ascend ModelSlim con metadatos de loader propios; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Qwen4 experimental que combina atención híbrida Gated DeltaNet con Qwen Sparse Attention, 48 capas de decodificador y una capa MoE con 512 expertos enrutados. Incluye además embeddings PLE de n-gramas, un codificador de visión para entrada de imagen y pesos MTP para decodificación multi-token. Esta conversión no entrena el modelo: parte del checkpoint Qwen/Qwen3.8-Flash-Next fijado en la revisión de4b8e4d43b917e7706784d8bb445c9af86a3540 y aplica cuantización post-entrenamiento.

La innovación técnica de este checkpoint es la ruta de cuantización para el acelerador Ascend 310P. Los pesos de los expertos se almacenan en INT8 con escala por canal de salida, mientras que la ruta de activación del experto acepta tensores FP16 y los cuantiza dinámicamente por token dentro del matmul agrupado, de ahí la denominación W8A8_DYNAMIC. El autor aclara que el borrador MTP del 26 de septiembre usaba matmuls de expertos W8A16 weight-only con activaciones FP16, lo que no altera la ruta W8A8 del modelo objetivo. La revisión de runtime del 30 de septiembre (opensensor/vllm-ascend@d4d2c42f1 junto con opensensor/vllm@3ab5dda29) mantiene este checkpoint en el backend W8A8 existente y añade un backend nativo W4A8 independiente seleccionado por metadatos W4 y política explícita de runtime, sin redirigir los modelos W8 por los kernels W4.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat.
- Entrada multimodal image-text-to-text: procesamiento de imágenes mediante el codificador de visión integrado.
- Razonamiento de varios pasos y modo de razonamiento extendido, evidenciado por respuestas que agotan el límite de 8.192 tokens de salida mientras siguen razonando en las pruebas del checkpoint W4 compañero.
- Decodificación multi-token (MTP) con paridad de calidad provisional pendiente de comparación.
- Atención dispersa (Qwen Sparse Attention) combinada con Gated DeltaNet para gestionar contextos largos de hasta 160.000 tokens configurados.
- Embeddings PLE de n-gramas con hashing trasladado a espejos de tokens en CPU y epílogo PLE fusionado para 310P en la revisión integrada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal sobre hardware Ascend: el caso principal es servir un modelo MoE con visión en dos Atlas 300I Duo (cuatro Ascend 310P3) con TP4, aprovechando la cuantización INT8 para reducir la huella de memoria de un repositorio de 240 GB en un entorno sin GPUs NVIDIA.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o diagramas junto con instrucciones textuales, usando el codificador de visión del modelo base.
- Investigación en cuantización para aceleradores no NVIDIA: el checkpoint sirve como banco de pruebas reproducible para estudiar el impacto de W8A8 dinámico frente a W4A16/W4A8 en calidad y throughput sobre Ascend 310P, con estudios controlados de decodificación W8 documentados por el autor.
- Evaluación comparativa de precisión de cuantización: el protocolo de replay GPQA Diamond de 198 preguntas empleado en el checkpoint W4 compañero (puntuación 140/198, 70,71%) es reutilizable para completar la comparación de calidad W8 pendiente.
- Prototipado de asistentes conversacionales con contexto largo: la ventana configurada de 160.000 tokens permite mantener historiales extensos o corpus documentales largos en una sola sesión, siempre que se acepte que la correctitud a plena longitud aún no está validada.
- Validación de runtimes personalizados: equipos que mantengan forks de vLLM Ascend pueden usar este repositorio para verificar la integración de kernels agrupados INT8, epílogos PLE fusionados y decodificación especulativa MTP en 310P antes de adoptar cambios en producción.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Velocidad de decodificacion W8 | 19,22 tokens/s | Completado de 512 tokens, estudio del 26 de septiembre, prompts cortos |
| Velocidad de decodificacion W8 (referencia) | ~19 tokens/s | Estudio de decodificacion del 26 de septiembre |
| Contexto configurado | 160.000 tokens | Mismo hardware; correctitud y velocidad a 160K no validadas |
| GPQA Diamond (checkpoint W4 compañero, no este W8) | 140/198 (70,71%) | Replay de 198 preguntas en cuatro Ascend 310P3, protocolo estilo AISBench |
| GPQA Diamond, respuestas con respuesta correcta (W4) | 114/198 Ascend frente a 120/198 RTX 6000 Pro IQ4_XS | Muchas respuestas alcanzaron el limite de 8.192 tokens de salida |
| Throughput W4 compañero (MTP agrupado) | 29,74 tok/s mediana c1; 60,88 tok/s agregado c4 | Mediciones nativas en dos tarjetas del checkpoint W4 |

No se han publicado resultados de benchmarks de calidad para este checkpoint W8A8 en la información disponible; la comparación completa de 198 preguntas GPQA para W8 sigue pendiente según el autor.

## Requisitos de hardware

- Hardware objetivo: dos tarjetas Atlas 300I Duo, expuestas como cuatro dispositivos Ascend 310P3, con paralelismo tensorial sobre los cuatro dispositivos.
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 240 GB, lo que condiciona el despliegue a configuraciones multi-tarjeta.
- GPU recomendadas: Ascend 310P3 en Atlas 300I Duo. No se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint está orientado exclusivamente a Ascend.
- Opciones de despliegue: runtime personalizado basado en los forks OpenSensor de vLLM y vLLM Ascend, en las revisiones opensensor/vllm-ascend@d4d2c42f1 y opensensor/vllm@3ab5dda29. No es compatible como drop-in con el vLLM Ascend estándar. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,22 tokens/s para un completado de 512 tokens con prompts cortos (26 de septiembre). El checkpoint W4 compañero alcanza 60,88 tokens/s agregados en concurrencia c4 con MTP agrupado; no son cifras comparables entre configuraciones de servicio distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next W8A8 Dynamic 300I (este) | no disponible (MoE, 512 expertos) | 160.000 configurados | W8A8 Dynamic | qwen-community-1.0 | Ascend 310P3 (Atlas 300I Duo) |
| Qwen3.8-Flash-Next W4A16 G128 300I | no disponible (mismo base) | no disponible | W4A16 / W4A8 nativo | qwen-community-1.0 | Ascend 310P3 (Atlas 300I Duo) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible (MoE, 512 expertos) | no disponible | Sin cuantizar (FP16/BF16 presumiblemente) | qwen-community-1.0 | GPU de datacenter |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales cuantizados para GPU NVIDIA) no está disponible en la información proporcionada. El único punto de comparación documentado es el checkpoint W4 del mismo autor, con mayor throughput medido y una evaluación de calidad GPQA completada que el W8 aún no tiene.

## Limitaciones y advertencias

- Checkpoint experimental validado localmente, no una versión final; el autor lo declara explícitamente como tal.
- No es drop-in en vLLM Ascend estándar: requiere un runtime de desarrollo personalizado basado en los forks OpenSensor.
- La correctitud y la velocidad de decodificación a la longitud completa de 160.000 tokens no están validadas; las mediciones de 19,22 tokens/s usan prompts cortos.
- La paridad de calidad de MTP es provisional y está pendiente de comparación.
- La comparación completa de calidad W8 con las 198 preguntas de GPQA Diamond sigue pendiente; no hay datos de MMLU, HumanEval ni GSM8K para este checkpoint.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el comportamiento del modelo base, no evaluado aquí.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, dado que la licencia se etiqueta como "other" en Hugging Face.
- El checkpoint W8 no se volvió a ejecutar durante la optimización posterior de kernels W4, por lo que las cifras W8 corresponden al 26 de septiembre y no reflejan las mejoras de PLE de la revisión integrada.
- La proyección PLE dinámica W8A8 de 2560 a 12800 es una opción explícita de metadatos W4 y no se activa silenciosamente para este checkpoint W8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matteiuspi/Qwen3.8-Flash-Next-W8A8-DYNAMIC-300i
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540
- Checkpoint W4 G128 compañero: https://huggingface.co/matteiuspi/Qwen3.8-Flash-Next-W4A16-G128-300i
- Fork vLLM Ascend (OpenSensor), revisión del 30 de septiembre: https://github.com/opensensor/vllm-ascend/commit/d4d2c42f1
- Fork vLLM (OpenSensor), revisión emparejada: https://github.com/opensensor/vllm/commit/3ab5dda29acabea01f6a63d0806bdbbb4a27bde5
