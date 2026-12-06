# jeffespejo/roberta-base-goemotions-udea

## Resumen

RoBERTa-base fine-tuneado sobre el corpus GoEmotions para clasificación multi-etiqueta de emociones en textos cortos en inglés. Lo desarrolla Jefferson Espejo en el marco de un proyecto de curso de la Universidad de Antioquia (Fundamentos de Procesamiento de Lenguaje Natural), partiendo del checkpoint `FacebookAI/roberta-base` de 124,7 millones de parámetros. El modelo resuelve un problema concreto: asignar a un comentario breve una o varias de 27 emociones más la clase neutra, con un umbral de decisión independiente por etiqueta en lugar de una softmax única.

La relevancia práctica está en el enfoque multi-etiqueta con umbrales calibrados sobre el split de validación (almacenados en `thresholds.json`), que supera con claridad a una línea base clásica TF-IDF + regresión logística (macro-F1 0,523 frente a 0,420). Es un modelo pequeño, entrenado en fp16, con longitud máxima de 64 tokens y licencia Apache 2.0, lo que lo hace desplegable en hardware modesto para tareas de moderación, análisis de sentimiento fino o enrutado de conversaciones.

No es un modelo generativo ni un LLM: es un encoder de clasificación. Su utilidad está acotada al etiquetado de emociones en inglés sobre textos cortos de estilo Reddit, y sus capacidades lingüísticas fuera de ese dominio son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), cabeza de clasificación multi-etiqueta con salida sigmoide |
| Parametros totales | 124.667.164 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un `RobertaModel` estándar de 12 capas y 768 dimensiones ocultas con una cabeza `RobertaClassificationHead` adaptada a 28 salidas (27 emociones de GoEmotions más neutra). La función de pérdida es de entropía cruzada binaria por etiqueta, y la inferencia aplica sigmoide independiente a cada logit, permitiendo activación simultánea de varias emociones.

El entrenamiento parte del checkpoint preentrenado `FacebookAI/roberta-base` y se fine-tunea sobre el split `simplified` del dataset GoEmotions (43.400 comentarios de Reddit). Hiperparámetros: learning rate 5e-5, batch size 16, 4 épocas, longitud máxima 64 y precisión fp16; el learning rate y el batch size se seleccionaron mediante grid search sobre una muestra. La innovación técnica principal es el ajuste de un umbral de decisión por emoción sobre el split de validación, persistido en `thresholds.json` e indispensable para reproducir los resultados reportados. No se documenta uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés sobre textos cortos (hasta 64 tokens).
- Detección de 27 emociones (admiración, diversión, enfado, ansiedad, gratitud, tristeza, etc.) más la clase neutra.
- Salida de probabilidades calibradas por etiqueta mediante sigmoide y umbral específico.
- Manejo de textos con emociones simultáneas (p. ej. gratitud y admiración en un mismo comentario).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de comunidades en línea: clasificar comentarios de foros o redes con estética Reddit para detectar enfado, toxicidad indirecta o frustración y priorizar revisiones humanas. El modelo está entrenado exactamente sobre ese registro lingüístico.
- Enrutado de tickets de soporte: etiquetar mensajes de usuario con emociones como ansiedad o decepción para derivar a equipos de retención o soporte prioritario, usando las probabilidades por etiqueta como señal de severidad.
- Análisis de sentimiento fino en encuestas abiertas: sustituir un clasificador positivo/negativo por un vector de 28 emociones que permita informes más matizados sobre respuestas cortas de clientes.
- Investigación en psicología computacional: extraer distribuciones emocionales de corpus de texto breve en inglés para estudios de dinámica afectiva, aprovechando que los umbrales están calibrados y versionados.
- Filtrado previo en pipelines de anotación: usar el modelo como pre-etiquetador barato (124 M de parámetros, inferencia en CPU viable) antes de la revisión de anotadores humanos, reduciendo coste por muestra.
- Detección de gratitud y refuerzo positivo en plataformas: identificar mensajes de agradecimiento o admiración para alimentar sistemas de reputación o de reconocimiento interno entre usuarios.
- Clasificación por lotes en CPU: al ser un encoder de 124 M de parámetros con contexto de 64 tokens, permite procesar grandes volúmenes en infraestructura sin GPU, integrándose en jobs batch de Spark o similares.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test de GoEmotions (5.427 comentarios):

| Metrica | Valor |
|---|---|
| Micro-F1 (umbrales por emoción) | 0,603 |
| Macro-F1 (umbrales por emoción) | 0,523 |
| Macro-F1 (umbral único 0,35) | 0,509 |
| Baseline TF-IDF + regresión logística (macro-F1) | 0,420 |
| Baseline siempre "neutral" (macro-F1) | 0,018 |

No se han publicado comparaciones con otros modelos GoEmotions (p. ej. `SamLowe/roberta-base-go_emotions`) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones; en fp16, unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, T4, RTX 3060 o superior); también funciona en CPU.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 3060, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con PyTorch, `TextClassificationPipeline`, ONNX Runtime (previa exportación manual), TorchServe o FastAPI con batching. No hay versiones GGUF ni Ollama publicadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la longitud de secuencia (64 tokens) se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 GoEmotions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeffespejo/roberta-base-goemotions-udea | 124,7 M | 64 tokens | 0,523 | Apache 2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Baseline TF-IDF + regresión logística (referencia del autor) | no aplica | no aplica | 0,420 | no aplica | no aplica |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada; la comparación con alternativas de la misma categoría queda pendiente de evaluación propia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre comentarios de Reddit en inglés: el dominio y el registro condicionan el rendimiento fuera de ese contexto (textos formales, prensa, literatura).
- Las emociones poco frecuentes (grief, relief) siguen siendo difíciles de detectar, según reconoce el autor.
- Longitud máxima de 64 tokens: los textos más largos se truncan y pueden perder la emoción dominante.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos por umbral; los umbrales por emoción son parte del artefacto y deben cargarse para reproducir los resultados.
- Sin evaluación de sesgos publicada: puede heredar sesgos demográficos y culturales del corpus de Reddit.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base RoBERTa y el dataset GoEmotions tienen sus propias condiciones que conviene revisar.
- Proyecto de curso universitario con 70 descargas y sin mantenimiento documentado; no hay garantías de soporte ni de actualizaciones.
- No es un modelo generativo: no debe usarse para tareas de generación, resumen ni diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffespejo/roberta-base-goemotions-udea
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Repositorio de código del proyecto: https://github.com/AndiEspejo/emotions-skills-detox-nlp
