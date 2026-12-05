# AdeelK93/gpttrace-v8s-1b-mlx-int8

## Resumen

GPTTrace v8s 1B MLX INT8 es una conversión cuantizada a 8 bits del detector de texto generado por IA GPTTrace v8s, desarrollado originalmente por Andrew Nakas. El modelo base es un fine-tuning de Ettin-1B, el encoder de JHU CLSP, y esta adaptado para ejecutarse en Apple Silicon mediante el framework MLX. El repositorio lo publica AdeelK93 como conversión no oficial bajo licencia CC BY-SA 4.0.

La tarea del modelo es clasificación binaria de texto: recibe un documento y devuelve una puntuación que indica si el texto ha sido generado por un modelo de lenguaje, junto con la decisión respecto a un umbral fijo. No es un modelo generativo ni un asistente conversacional; es un clasificador de una sola pasada sobre la secuencia de entrada.

Es relevante porque ofrece una alternativa ligera (1,10 GB de pesos) para detección de contenido sintético en local sobre hardware Apple, con un contexto de hasta 7.999 tokens y una estabilidad numérica validada frente a la versión FP16. La contrapartida es que el autor advierte explícitamente de que no debe confiarse en los resultados para textos de menos de unas 150 palabras y de que esta variante no se ha recalibrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin-1B) con cabeza de clasificación |
| Parametros totales | 1.031.267.330 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 7.999 tokens (incluyendo tokens especiales); error a partir de 8.000 |
| Tipos de cuantizacion | INT8 afín con grupos de 64 en lineales del encoder y embeddings; normas y cabeza de scoring en FP16; mean pooling acumulado en FP32 |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY-SA 4.0 (conversión no oficial) |
| Formato de pesos | safetensors (MLX), repositorio de 1,1 GB; pesos de 1,10 GB |

## Arquitectura y entrenamiento

El modelo base es Ettin-1B de JHU CLSP, un encoder de la familia ModernBERT con 1.031 millones de parámetros. Sobre esa base, el autor original (Andrew Nakas / GPTTrace) realizó un fine-tuning para la tarea de detección de texto generado por IA, que produce una puntuación a partir de un margen de logits de 9,3 y una decisión binaria respecto a un umbral. La conversión MLX cuantiza a 8 bits los pesos lineales y de embedding con grupos afines de tamaño 64, mantiene las capas de normalización y la cabeza de scoring en FP16 y acumula el mean pooling en FP32 para preservar la estabilidad numérica.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no aparecen en la model card. La innovación técnica destacable de esta variante es la propia cuantización INT8 para MLX, cuya benchmark frente a FP16 sobre 23 textos sintéticos reporta una diferencia máxima de puntuación de 0,000830 sin cambios en las decisiones de umbral, si bien esa medición es anterior a las correcciones de entrada completa y pooling.

## Capacidades

- Clasificación de texto: asigna una puntuación de "probabilidad de ser generado por IA" y una decisión binaria según umbral.
- Detección sobre documentos largos: procesa la entrada completa hasta 7.999 tokens, incluyendo tokens especiales.
- Salida estructurada: devuelve JSON con la puntuación de IA, la decisión de umbral, el recuento de tokens y el tiempo de inferencia.
- Procesamiento por lotes: la validación cubre lotes con padding.
- Ejecución local en Apple Silicon mediante MLX y el script `gpttrace.py` del repositorio.
- Modos de uso: puntuación de texto directo, lectura de fichero UTF-8 (`--file`) y modo interactivo con el modelo cargado (`--interactive`).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en foros y comunidades: puntuar publicaciones antes de su publicación para marcar posibles textos generados por IA y derivarlos a revisión humana, aprovechando que el modelo cabe en 1,1 GB y se ejecuta en local sin enviar datos a terceros.
- Detección en pipelines editoriales: integrar el script `gpttrace.py score --file` en un paso de CI o en un pre-commit hook que marque documentos sospechosos antes de aceptar un pull request de contenido.
- Análisis forense de documentación: procesar informes o artículos de hasta 7.999 tokens completos para obtener una puntuación con recuento de tokens y tiempo de inferencia registrables en un informe de auditoría.
- Investigación sobre detección de texto sintético: usar la variante INT8 como referencia ligera frente a FP16 para estudiar el impacto de la cuantización en las puntuaciones, dado que la benchmark reporta diferencias por debajo de 0,001.
- Filtrado previo en datasets de entrenamiento: aplicar el clasificador por lotes sobre corpus de texto para separar muestras potencialmente sintéticas antes de un proceso de curación, con la cautela de que el autor desaconseja fiarse de textos cortos.
- Herramientas de escritorio para macOS: empaquetar el modelo en una aplicación nativa de Apple Silicon que evalúe textos del portapapeles o de ficheros locales, gracias al soporte de MLX y al reducido tamaño de pesos.
- Verificación en flujos de atención al cliente: comprobar mensajes entrantes de cierta longitud para detectar respuestas automatizadas no declaradas, siempre que el texto supere el umbral de ~150 palabras recomendado por el autor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de detección como AUROC o exactitud). Solo se documentan pruebas de validación internas:

| Prueba | Resultado |
|---|---|
| Diferencia máxima de puntuación INT8 vs FP16 (23 textos sintéticos) | 0,000830 |
| Cambios en decisiones de umbral (misma prueba) | 0 |
| Pruebas de contexto (27, 600, 1.024 y 7.999 tokens) | Superadas (manejo de entrada y estabilidad numérica) |
| Rechazo a 8.000 tokens | Verificado |
| Lotes con padding | Verificado |

No se han publicado resultados de benchmarks de precisión de detección en la información disponible. Las pruebas de contexto validan el manejo de entrada y la estabilidad numérica, no la exactitud sobre documentos largos.

## Requisitos de hardware

- VRAM/unified memory estimada: en torno a 1,1-1,5 GB para los pesos más overhead de activaciones; el repositorio ocupa 1,1 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso con 8 GB de memoria unificada.
- Despliegue: script `gpttrace.py` del repositorio ejecutado con `uv`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX y la tarea es clasificación, no generación.
- Latencia y throughput: no disponibles; la salida JSON incluye el tiempo de inferencia medido en cada ejecución, pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GPTTrace v8s 1B MLX INT8 (este) | 1.031 M | 7.999 tokens | MLX safetensors INT8 | CC BY-SA 4.0 | Conversión no oficial, solo Apple Silicon |
| GPTTrace v8s 1B MLX FP16 | 1.031 M | 7.999 tokens | MLX safetensors FP16 | CC BY-SA 4.0 | 2,06 GB, misma familia, mayor precisión |
| GPTTrace v8s 1B original (nakas) | 1.031 M | no disponible | safetensors | no disponible en la información | Modelo base del fine-tuning |
| Ettin-1B (jhu-clsp) | 1.031 M | no disponible | safetensors | MIT | Encoder base sin fine-tuning para detección |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la diferencia de puntuación INT8 vs FP16 reportada.

## Limitaciones y advertencias

- El autor desaconseja confiar en los resultados para textos de menos de aproximadamente 150 palabras.
- Esta variante no se ha recalibrado tras la cuantización; las puntuaciones no son probabilidades calibradas.
- Solo soporta inglés; el rendimiento en otros idiomas no está validado.
- Límite duro de 7.999 tokens: entradas de 8.000 o más provocan un error.
- Las pruebas de contexto validan estabilidad numérica, no exactitud de detección en documentos largos; no hay evidencia publicada de precisión en ese régimen.
- Riesgo de falsos positivos y negativos inherente a un clasificador con umbral fijo de margen de logits de 9,3; no se documentan métricas de error.
- La benchmark de cuantización es anterior a las correcciones de entrada completa y pooling, por lo que puede no reflejar el comportamiento actual.
- Licencia CC BY-SA 4.0: impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integración en productos propietarios.
- Es una conversión no oficial; el soporte y el mantenimiento dependen del autor de la conversión, no del autor original.
- Dependencia exclusiva de MLX y Apple Silicon; no es portable a otros backends sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AdeelK93/gpttrace-v8s-1b-mlx-int8
- Modelo base del fine-tuning: https://huggingface.co/nakas/gpttrace-v8s-1b
- Versión FP16 de la conversión: https://huggingface.co/AdeelK93/gpttrace-v8s-1b-mlx-fp16
- Encoder base Ettin-1B: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Documentación de uv: https://docs.astral.sh/uv/
- Ficheros de validación citados en la model card: `context-validation.json`, `quantization-benchmark.md`, `validation.json`, `NOTICE.md`, `LICENSE.md` (en el repositorio de Hugging Face)
