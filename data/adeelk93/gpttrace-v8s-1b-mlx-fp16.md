# AdeelK93/gpttrace-v8s-1b-mlx-fp16

## Resumen

GPTTrace v8s MLX FP16 es una conversión del detector de texto generado por IA GPTTrace v8s, desarrollado originalmente por Andrew Nakas y publicado en el repositorio `nakas/gpttrace-v8s-1b`. Esta versión, mantenida por AdeelK93, adapta los pesos al formato MLX en precisión FP16 para su ejecución nativa en Apple Silicon, manteniendo el tokenizador, la normalización y el umbral de decisión del modelo original. Se trata de un clasificador de texto (pipeline `text-classification`) construido sobre la arquitectura Ettin-1B del JHU CLSP, una variante de ModernBERT de 1.031 millones de parámetros.

El modelo resuelve una tarea concreta: asignar una puntuación de "probabilidad de ser generado por IA" a un texto de entrada, devolviendo un JSON con la puntuación, la decisión respecto al umbral, el recuento de tokens y el tiempo de inferencia. No es un modelo generativo, sino un encoder clasificador. Su relevancia actual reside en la creciente necesidad de herramientas de detección de contenido sintético en entornos editoriales, académicos y de moderación, y en que esta conversión permite ejecutarlo localmente en Macs con chip Apple sin depender de servicios en la nube.

La ventana de entrada está limitada a 7.999 tokens (incluyendo tokens especiales); entradas más largas provocan un error. El autor advierte explícitamente que no se debe confiar en los resultados para textos de menos de aproximadamente 150 palabras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base Ettin-1B |
| Parámetros totales | 1.031.267.330 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens (incluyendo tokens especiales); error por encima de 8.000 |
| Tipos de cuantización | FP16 (esta versión); existe versión INT8 de 1,10 GB |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY-SA 4.0 (conversión no oficial); modelo base Ettin-1B bajo MIT |
| Formato de pesos | safetensors (MLX), FP16 |
| Tamaño de pesos | 2,06 GB (repo de 2,1 GB) |
| Pipeline | text-classification |
| Modelo base | nakas/gpttrace-v8s-1b |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una adaptación de Ettin-1B (JHU CLSP), con 1.031 millones de parámetros. Al ser un clasificador, no genera texto: procesa la secuencia de entrada y produce una puntuación de logit que se compara con un umbral de corte de 9,3 de margen de logit para decidir si el texto es de origen IA. La conversión mantiene el tokenizador y la normalización originales, y emplea mean pooling con acumulación en FP32 para evitar desbordamiento numérico aunque los pesos estén en FP16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card únicamente indica que la conversión conserva el comportamiento del detector original y que las pruebas de conversión compararon nueve casos contra la versión FP32 en ONNX, con una diferencia máxima de puntuación de 0,000832. Esa validación y el benchmark de cuantización son anteriores a las correcciones de entrada completa y de pooling.

## Capacidades

- Clasificación binaria de texto como generado por IA o humano, mediante puntuación de logit y umbral de decisión.
- Procesamiento de entradas de hasta 7.999 tokens, con rechazo explícito de entradas de 8.000 o más.
- Salida estructurada en JSON con puntuación, decisión respecto al umbral, número de tokens e tiempo de inferencia.
- Ejecución local en Apple Silicon mediante la librería MLX.
- Modo interactivo (`--interactive`) para mantener el modelo cargado entre consultas.
- Procesamiento por lotes con padding (validado en las pruebas de contexto).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Moderación de contenido en foros y plataformas: el modelo puntúa publicaciones para marcar posibles textos generados por IA, con la ventaja de ejecutarse localmente en un Mac y no enviar datos a terceros.
- Verificación editorial en medios: revisión de artículos recibidos de colaboradores externos para detectar contenido sintético antes de publicar, usando el umbral de 9,3 como criterio de corte.
- Auditoría académica de trabajos: análisis de ensayos y memorias con la advertencia de que textos por debajo de 150 palabras no son fiables, por lo que se limita a documentos de extensión media o larga.
- Detección en pipelines de ingestión de datos: filtrado de corpus scrapeados antes de usarlos para entrenamiento, descartando documentos con alta puntuación de IA.
- Investigación sobre detección de texto sintético: uso del modelo como línea base reproducible en experimentos, con la ventaja de que los pesos FP16 y el tokenizador original están disponibles.
- Herramienta de escritorio para periodistas y editores: integración en un script local que procese archivos de texto (`--file document.txt`) y devuelva el JSON de decisión sin conexión.
- Evaluación de estabilidad numérica: las pruebas de contexto incluidas (27, 600, 1.024 y 7.999 tokens) permiten validar el manejo de entradas largas y lotes con padding en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de validación de la conversión: nueve casos comparados con FP32 ONNX con diferencia máxima de puntuación de 0,000832, y pruebas de contexto en 27, 600, 1.024 y 7.999 tokens, además del rechazo a 8.000 y lotes con padding. Estas pruebas verifican el manejo de entrada y la estabilidad numérica, no la precisión de detección.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 2,1 GB para los pesos FP16, más overhead de activaciones y del runtime MLX.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y sucesivos) con memoria unificada; el modelo está pensado para ejecutarse en Mac.
- GPU NVIDIA: no es el objetivo de esta conversión; para CUDA habría que usar el modelo original o la versión ONNX.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada, dado el tamaño reducido de los pesos.
- Despliegue: librería MLX con el script `gpttrace.py` incluido en el repositorio, ejecutable mediante `uv run python gpttrace.py score --model . --text "..."`. También existe una versión INT8 de 1,10 GB para reducir huella.
- Latencia y throughput: no disponibles en la información proporcionada; el JSON de salida incluye el tiempo de inferencia por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTTrace v8s MLX FP16 (este) | 1.031 M | 7.999 tokens | Detección de texto IA | CC BY-SA 4.0 | Hugging Face, MLX |
| GPTTrace v8s original (nakas) | 1.031 M | no disponible | Detección de texto IA | no disponible | Hugging Face |
| Ettin-1B (jhu-clsp) | 1.000 M aprox. | no disponible | Encoder base | MIT | Hugging Face |
| Versión INT8 de esta conversión | 1.031 M | 7.999 tokens | Detección de texto IA | CC BY-SA 4.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor desaconseja confiar en los resultados para textos de menos de aproximadamente 150 palabras.
- Las puntuaciones no son probabilidades calibradas; son márgenes de logit comparados con un umbral fijo de 9,3.
- Entradas de 8.000 tokens o más provocan un error; no hay truncado automático.
- Solo soporta inglés, lo que limita su uso en castellano u otros idiomas.
- Es un clasificador, no un generador: no produce texto, no razona y no soporta herramientas ni agentes.
- Riesgo de falsos positivos y negativos inherente a la detección de texto IA; la model card no documenta métricas de precisión o recall.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial; el modelo base Ettin-1B es MIT, pero la conversión no oficial tiene licencia distinta.
- Las pruebas de validación y el benchmark de cuantización son anteriores a las correcciones de entrada completa y pooling, por lo que pueden no reflejar el comportamiento actual.
- Conversión no oficial: el autor original del detector es Andrew Nakas; conviene verificar el NOTICE.md y LICENSE.md antes de redistribuir.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/AdeelK93/gpttrace-v8s-1b-mlx-fp16
- Modelo base original: https://huggingface.co/nakas/gpttrace-v8s-1b
- Versión INT8: https://huggingface.co/AdeelK93/gpttrace-v8s-1b-mlx-int8
- Ettin-1B (JHU CLSP): https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Documentación de uv: https://docs.astral.sh/uv/
