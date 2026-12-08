# CobuildX-AI/cbx-indim-profanity-detector-32M

## Resumen

cbx-indim-profanity-detector-32M es un clasificador de texto multietiqueta especializado en detectar contenido ofensivo en 12 idiomas de la India (hindi, bengalí, maratí, tamil, telugu, kannada, malayu, guyaratí, panyabí, odia, asamés y urdu) además de inglés. Lo desarrolla CobuildX-AI como un ajuste fino del modelo base InDIM-small, un encoder de tipo ModernBERT de 31,5 millones de parámetros. El modelo resuelve un problema concreto: la moderación de contenido en plataformas que operan en el subcontinente indio, donde abunda el texto romanizado y el code-mixing (mezcla de idiomas en una misma frase).

La relevancia actual del modelo reside en su relación tamaño/rendimiento: con solo 32M de parámetros es capaz de procesar un comentario corto en aproximadamente 6 ms en CPU con 8 hilos, lo que lo hace viable para moderación en tiempo real a gran escala sin necesidad de GPU. Además, ofrece una granularidad útil al separar cuatro categorías (`profanity`, `insult`, `hate`, `sexual`) más una etiqueta global `offensive` que actúa como el indicador más fiable.

El modelo se distribuye en formato safetensors y ONNX, con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su ventana de contexto es de 256 tokens, suficiente para comentarios y mensajes, pero no para documentos largos (aunque incluye un método `classify_document` que trocea el texto en fragmentos de 256 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 31.493.381 (32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | ONNX fp32 (incluido); cuantizaciones adicionales no disponibles |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (12 idiomas indios + inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | CobuildX-AI/InDIM-small |
| Tarea | Clasificación de texto multietiqueta (feature-extraction) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de InDIM-small, un encoder ModernBERT de 32M de parámetros. ModernBERT incorpora mejoras sobre el transformer clásico como atención con rotación posicional (RoPE), activaciones GeGLU y una arquitectura optimizada para eficiencia en CPU. El ajuste fino se realizó con fine-tuning plano, seleccionando la tasa de aprendizaje mediante validación y ajustando los umbrales de decisión también en validación. Se trata de un clasificador multietiqueta con cinco cabezas de salida: cuatro etiquetas específicas (`profanity`, `insult`, `hate`, `sexual`) y una etiqueta global `offensive`.

Los datos de entrenamiento no se detallan en la información disponible en cuanto a número de tokens o composición exacta del corpus. El conjunto de test gold contiene 3.980 textos nunca vistos en entrenamiento: aproximadamente 300 comentarios de redes sociales por idioma (excepto guyaratí, panyabí, odia y asamés, que no tienen datos de comentarios etiquetados) y unos 107 pasajes web por idioma indio. El etiquetado se realizó con dos LLMs independientes siguiendo una guía escrita, con un tercero resolviendo desacuerdos; ningún humano revisó las etiquetas gold. No se menciona el uso de RLHF o DPO (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificación multietiqueta de texto ofensivo con cinco salidas: `profanity`, `insult`, `hate`, `sexual` y `offensive`.
- Detección de texto en escritura nativa, romanizada y code-mixed (mezcla de idiomas en una misma frase).
- Procesamiento de comentarios, mensajes y pasajes cortos de hasta 256 tokens.
- Método `classify_document` para textos largos, que trocea en fragmentos de 256 tokens y toma la puntuación máxima por etiqueta.
- Inferencia en CPU con latencia de aproximadamente 6 ms por comentario corto (8 hilos).
- Compatibilidad con ONNX Runtime, con decisiones idénticas a PyTorch en 1.000 de 1.000 textos gold según la model card.
- Soporte de `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No tiene capacidades de visión, audio ni modo thinking.

## Casos de uso

- Moderación de comentarios en tiempo real en plataformas de redes sociales: el modelo procesa cada comentario en aproximadamente 6 ms en CPU, lo que permite filtrar millones de comentarios al día con infraestructura mínima. La etiqueta `offensive` (recall 0,91) sirve como primer filtro y las cuatro etiquetas específicas indican el motivo.
- Filtrado de toxicidad en foros y comunidades de habla hindi, tamil o bengalí: el soporte de texto romanizado y code-mixed cubre el uso real de estas comunidades, donde los usuarios mezclan escritura latina y nativa.
- Pre-moderación de reseñas de productos y comercio electrónico: detección de insultos y lenguaje sexual en reseñas antes de su publicación, con la ventaja de que el modelo distingue entre una palabra malsonante usada como profanity y contenido sexual explícito.
- Moderación de chats en vivo y streams: la baja latencia (6 ms) permite evaluar mensajes en el momento en que se envían, y la etiqueta `insult` detecta ataques dirigidos a otros usuarios.
- Cumplimiento normativo en plataformas que operan en India: el modelo cubre 12 idiomas oficiales, lo que facilita cumplir requisitos legales de moderación de contenido en múltiples regiones lingüísticas con un solo modelo.
- Análisis retrospectivo de corpus y auditoría de contenido: `classify_document` permite procesar documentos largos por fragmentos, útil para revisar archivos de soporte al cliente, transcripciones o bases de datos de comentarios históricos.
- Enrutamiento inteligente en sistemas de atención al cliente: clasificar mensajes entrantes para derivar los que contienen abuso a un equipo especializado, usando la etiqueta `offensive` como criterio de derivación.

## Benchmarks y rendimiento

Resultados en el conjunto de test gold (3.980 textos) según la model card del autor. F1 por etiqueta para este checkpoint concreto (mejor run de validación):

| Etiqueta | Precision | Recall | F1 | PR-AUC |
|---|---:|---:|---:|---:|
| `profanity` | 0,95 | 0,53 | 0,68 | 0,87 |
| `insult` | 0,86 | 0,46 | 0,60 | 0,82 |
| `hate` | 0,38 | 0,46 | 0,42 | 0,39 |
| `sexual` | 0,90 | 0,82 | 0,86 | 0,92 |
| `offensive` | 0,85 | 0,91 | 0,88 | 0,95 |

Comparativa con modelos de mayor tamaño (media de 3 runs, misma receta de entrenamiento):

| Modelo | Parámetros | Macro F1 | Textos limpios marcados | HateCheck-hi hate F1 / PR-AUC |
|---|---:|---:|---:|---:|
| InDIM-small (base de este modelo) | 32M | 0,703 | 5,9% | 0,31 / 0,749 |
| mmBERT-small | 140M | 0,725 | 5,3% | 0,36 / 0,742 |
| mmBERT-base (1 run) | 307M | 0,742 | 3,9% | 0,53 / 0,759 |
| IndicBERT v2 | 278M | 0,722 | 4,7% | 0,41 / 0,744 |

Este checkpoint concreto obtiene un macro F1 de 0,688 en gold, marca el 7,7% de textos limpios y tiene un recall de hate de 0,26 en HateCheck-hi. Según el autor, InDIM-small está unos 2 puntos de macro F1 por debajo de los modelos más grandes, principalmente en la etiqueta `hate`.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (32M de parámetros); en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, etc.). Para lotes grandes, una RTX 4090 o A100 aportan margen de sobra.
- Cabe en cualquier GPU consumer y en CPU. El autor reporta aproximadamente 6 ms por comentario corto en CPU con 8 hilos.
- Opciones de despliegue: PyTorch (transformers), ONNX Runtime (incluido en el repo), text-embeddings-inference, endpoints compatibles. No se menciona soporte explícito de vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificación).
- Throughput estimado: no disponible de forma agregada, pero la latencia de 6 ms por comentario en CPU sugiere un throughput de aproximadamente 160 comentarios por segundo por núcleo de CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (gold) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| cbx-indim-profanity-detector-32M | 32M | 256 | 0,688 | Apache 2.0 | Hugging Face |
| mmBERT-small | 140M | no disponible | 0,725 | no disponible | Hugging Face |
| mmBERT-base | 307M | no disponible | 0,742 | no disponible | Hugging Face |
| IndicBERT v2 | 278M | no disponible | 0,722 | no disponible | Hugging Face |

El modelo de 32M sacrifica aproximadamente 2-5 puntos de macro F1 frente a alternativas de 140M-307M, pero ofrece una latencia en CPU muy inferior y un tamaño de despliegue mínimo. La etiqueta `hate` es claramente el punto débil frente a mmBERT-base (F1 0,42 frente a 0,505), mientras que `sexual` y `offensive` están muy cerca de los modelos grandes.

## Limitaciones y advertencias

- Las etiquetas gold fueron generadas por LLMs sin revisión humana, por lo que contienen errores que afectan a la fiabilidad de las métricas reportadas.
- La etiqueta `hate` tiene precisión muy baja (0,38) y F1 de 0,42; no es fiable como único criterio para detectar discurso de odio.
- Las etiquetas específicas tienen recall bajo (`profanity` 0,53, `insult` 0,46): pierden muchos casos. La etiqueta `offensive` es la más fiable (recall 0,91) y debe usarse como filtro principal.
- El modelo marca el 7,7% de textos limpios en este checkpoint (falsos positivos), superior al 3,9% de mmBERT-base.
- Contexto limitado a 256 tokens: textos más largos se truncan, lo que puede perder contenido ofensivo al final de un pasaje.
- El modelo juzga el texto de forma aislada: no ve la conversación, la imagen ni el vídeo a los que se refiere el comentario, lo que puede generar falsos positivos o negativos en contextos conversacionales.
- No hay datos de entrenamiento para guyaratí, panyabí, odia y asamés en el conjunto de comentarios, por lo que el rendimiento en estos idiomas es menos fiable.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no representados en el corpus de entrenamiento.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o que mencionan palabras ofensivas sin usarlas (el modelo intenta tratar estos casos como limpios, pero no siempre lo consigue).

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indim-profanity-detector-32M
- Modelo base InDIM-small: https://huggingface.co/CobuildX-AI/InDIM-small
- Hindi HateCheck (Röttger et al. 2022): no disponible en la información proporcionada
