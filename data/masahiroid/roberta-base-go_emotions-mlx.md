# masahiroid/roberta-base-go_emotions-mlx

## Resumen

`masahiroid/roberta-base-go_emotions-mlx` es una conversión a formato MLX del modelo `SamLowe/roberta-base-go_emotions`, un clasificador de emociones en inglés con 28 etiquetas basado en RoBERTa-base. El autor de la conversión es masahiroid; el modelo original fue desarrollado por Sam Lowe y entrena sobre el dataset GoEmotions de Google Research. El objetivo de esta versión es permitir la inferencia nativa en Apple Silicon mediante el framework MLX, sin depender de PyTorch.

No se trata de un modelo generativo ni de un LLM: es un encoder RoBERTa-base de 124,7 millones de parámetros que produce logits independientes para 28 emociones, que deben interpretarse con activación sigmoide (no softmax), ya que varias emociones pueden aplicar simultáneamente a un mismo texto. La conversión es una réplica numérica fiel del checkpoint original: el autor reporta una diferencia absoluta máxima de 2,98e-05 y una similitud coseno mínima de 0,9999999 frente a la implementación PyTorch en seis casos deterministas.

La relevancia actual es acotada pero específica: cubre el nicho de clasificación de emociones en local sobre Macs con chip Apple Silicon, con licencia MIT y un runtime propio incluido en el repositorio. No incorpora fine-tuning adicional ni cuantización de 4 bits; es una línea base en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.667.164 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | límite original del modelo base (no especificado en la información disponible) |
| Tipos de cuantizacion | F32 (línea base); no es una cuantización de 4 bits |
| Idiomas soportados | inglés (entrenamiento); pruebas de conversión incluyen texto en japonés |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime MLX); también existen exportaciones Core ML, Core AI y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es RoBERTa-base, un transformer encoder con 12 capas y aproximadamente 125 millones de parámetros, preentrenado por Facebook AI y afinado por Sam Lowe sobre el dataset GoEmotions para clasificación multietiqueta de 28 emociones. La cabeza de clasificación produce 28 logits independientes; la decisión de qué emociones están presentes se toma aplicando sigmoide por etiqueta y umbralizando (habitualmente 0,5), no mediante softmax.

Esta ficha corresponde exclusivamente a la conversión a MLX, que no añade entrenamiento nuevo. El autor indica explícitamente que no hay fine-tuning ni checkpoint de reemplazo: se preservan los nombres de tensor del modelo de inferencia original y se incluye un runtime MLX propio (`runtime_mlx.py`) que no es compatible con mlx-lm como modelo de generación de texto. La validación numérica se realizó contra la implementación PyTorch original en seis casos deterministas (emociones en inglés, texto neutro, japonés, entrada vacía y truncamiento), con los resultados de paridad ya citados. Las versiones de referencia del entorno son PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4 y NumPy 1.26.4.

## Capacidades

- Clasificación multietiqueta de 28 emociones en inglés (por ejemplo, admiración, diversión, enfado, ansiedad, gratitud, tristeza, neutral, etc.).
- Puntuaciones independientes por etiqueta mediante sigmoide, permitiendo detectar emociones coocurrentes en un mismo texto.
- Procesamiento de entradas de longitud variable hasta el límite del modelo original (el runtime MLX preserva la longitud máxima de contexto original).
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch en tiempo de inferencia.
- Exportaciones alternativas disponibles: Core ML y Core AI (con formas fijas de batch 1 y longitud 128, requieren padding/truncado a 128) y GGUF.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador, no un LLM.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas de producto: clasificar cada reseña en las 28 emociones y agregar la distribución para detectar problemas de satisfacción concretos (por ejemplo, alta proporción de "decepción" frente a "gratitud").
- Moderación de comunidades en inglés: detectar señales de enfado, disgusto o tristeza en comentarios y priorizar la revisión humana de los mensajes con mayor puntuación en emociones negativas.
- Enrutado de tickets de soporte: usar la emoción dominante como señal adicional (junto a la categoría) para derivar casos de frustración a agentes senior o a un flujo de atención prioritaria.
- Investigación en psicología computacional o análisis de discurso: etiquetar corpus en inglés con emociones a nivel de frase para estudios cuantitativos, aprovechando la licencia MIT y la ejecución local.
- Preprocesado para pipelines de NLP más grandes: enriquecer documentos con metadatos emocionales antes de un análisis de tema o de un resumen.
- Prototipado local en Mac: validar rápidamente un producto que clasifique emociones sin depender de APIs externas ni de GPU dedicada, con un runtime MLX ligero y un repositorio de 0,5 GB.
- Aplicaciones de bienestar o diario personal en inglés: etiquetar entradas de texto del usuario con emociones para ofrecer retroalimentación o visualizaciones, siempre con supervisión y avisos claros de que no es un diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (F1, precisión, recall por emoción) en la información disponible. El autor solo documenta pruebas de paridad numérica de la conversión:

| Prueba | Resultado |
|---|---|
| Diferencia absoluta máxima frente a PyTorch | 2,9802322e-05 |
| Similitud coseno mínima frente a PyTorch | 0,9999999 |
| Casos deterministas evaluados | 6 |

Estas cifras miden fidelidad de conversión, no calidad de clasificación ni latencia.

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon (requisito del runtime MLX incluido).
- VRAM/unified memory estimada: el modelo tiene 124,7 M de parámetros en F32, lo que supone aproximadamente 0,5 GB de pesos; con overhead del runtime, cabe holgadamente en cualquier Mac con Apple Silicon (8 GB de memoria unificada o más).
- GPU dedicadas (A100, H100, RTX 4090): no aplican a esta conversión MLX; para CUDA habría que usar el checkpoint original en PyTorch o la exportación GGUF con un runtime compatible.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en cualquier Mac moderno con memoria unificada; no está pensado para GPU NVIDIA.
- Opciones de despliegue: runtime MLX propio incluido en el repositorio (`runtime_mlx.py`); exportaciones Core ML y Core AI para integración en apps Apple; GGUF para runtimes compatibles. No es compatible con mlx-lm como modelo de generación.
- Latencia y throughput: no disponibles; el autor no publica benchmarks de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/roberta-base-go_emotions-mlx | 124,7 M | límite del base (no especificado) | Clasificación de 28 emociones (multietiqueta) | MIT | MLX, Core ML, Core AI, GGUF |
| SamLowe/roberta-base-go_emotions | ~125 M | límite del base | Clasificación de 28 emociones (multietiqueta) | MIT | PyTorch (Transformers) |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | límite del base | Clasificación de 7 emociones | MIT (verificar en el repo) | PyTorch (Transformers) |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | límite del base | Clasificación de 6 emociones | verificar en el repo | PyTorch (Transformers) |

La comparación se limita a la categoría de clasificadores de emoción en inglés; no hay datos de rendimiento de tarea publicados en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Entrenado principalmente en inglés; el rendimiento en otros idiomas (incluido el japonés usado en las pruebas de conversión) no está validado como calidad de tarea.
- Las etiquetas son multietiqueta: usar softmax en lugar de sigmoide produce resultados incorrectos.
- Riesgo de sesgo heredado del dataset GoEmotions y del preentrenamiento de RoBERTa; no hay evaluación de sesgos publicada en la información disponible.
- No es un sistema de diagnóstico ni de seguridad certificado; el autor lo indica explícitamente.
- Las exportaciones Core ML y Core AI usan formas fijas (batch 1, longitud 128) y requieren padding/truncado a 128; la versión MLX preserva la longitud máxima original.
- Compatibilidad de versiones garantizada solo en el entorno probado (PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4, NumPy 1.26.4); fuera de él no está asegurada.
- Licencia MIT en pesos y en el código de conversión/runtime, pero sin certificación de seguridad ni licencia comercial adicional implícita; conviene revisar el archivo `LICENSE` del repositorio para los términos upstream.
- El repositorio tiene pocas descargas (104) y ningún like en el momento de la consulta; es una conversión de comunidad, no un artefacto oficial del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/roberta-base-go_emotions-mlx
- Modelo base original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Revisión del modelo base usada en la conversión: https://huggingface.co/SamLowe/roberta-base-go_emotions/tree/d75048347613a25d77de8cf6412eaae9fa7b26be
- Exportación Core ML: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreml
- Exportación Core AI: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreai
- Exportación GGUF: https://huggingface.co/masahiroid/roberta-base-go_emotions-gguf
- README en japonés: https://huggingface.co/masahiroid/roberta-base-go_emotions-mlx/blob/main/README.ja.md
- Framework MLX: https://github.com/ml-explore/mlx
- Dataset GoEmotions (Google Research): https://github.com/google-research/google-research/tree/master/goemotions
