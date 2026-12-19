# cockatoo-dev/Mango-Cake-Beta-1211

## Resumen

Mango-Cake-Beta-1211 es un modelo de clasificación de texto multietiqueta especializado en moderación de contenido, desarrollado por cockatoo-dev para el proyecto Cockatoo. Se trata de un fine-tuning de `dmis-lab/UltraBERT-380M`, un encoder de 380 millones de parámetros, sobre el dataset `Cockatoo-Moderation-V1` (763.673 filas en inglés). El modelo predice 104 etiquetas independientes que cubren categorías de daño, niveles de severidad por familia, grupos objetivo y etiquetas de enrutamiento como `review` o `discusses_harm`.

La relevancia de esta ficha radica en que se trata de una versión beta preliminar: el dataset de entrenamiento se encontraba al 20 % de progreso de anotación, por lo que varias etiquetas raras tienen pocos ejemplos de test y no son fiables. El modelo está pensado para validar la usabilidad del dataset antes de una versión estable, y no como un clasificador de producción listo para desplegar.

Con 380M de parámetros y una longitud máxima de 512 tokens, el modelo es ligero y desplegable en GPU de consumo, pero su licencia CC-BY-4.0 y su naturaleza experimental exigen cautela antes de integrarlo en pipelines reales de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M, fine-tuning para clasificación multietiqueta) |
| Parametros totales | 380 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_token_length durante entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/UltraBERT-380M`, un encoder tipo BERT de 380M de parámetros, y se fine-tunea como clasificador multietiqueta con 104 salidas independientes mediante sigmoide (no softmax). Cada etiqueta es una salida binaria independiente, de modo que los niveles de severidad no son mutuamente excluyentes; en producción se recomienda tomar el nivel más alto por familia condicionado a que la etiqueta padre sea positiva.

El entrenamiento se realizó sobre una GPU RTX 4090 con batch size 16 y acumulación de gradientes de 3, durante 3 épocas y aproximadamente 38.670 pasos totales. Se empleó AdamW (betas 0.9/0.999, eps 1e-8), learning rate 2e-5 con scheduler lineal, weight decay 0.01, warmup ratio 0.05, semilla 42, precisión bf16 con tf32 activado, gradient clipping en 2.0 y atención SDPA. Se aplicó LLRD con decay_factor 0.9, técnicas de fusión de etiquetas `or` y `keep_first` en conflicto, y label masking para etiquetas ausentes. Las pérdidas fueron asimétricas con gamma negativo 4.0, gamma positivo 0.0 y clipping 0.05, lo que penaliza más los falsos negativos que los falsos positivos. La selección del mejor checkpoint se hizo por macro F1 con búsqueda de umbrales en 100 pasos. El dataset se filtró para inglés, omitiendo las filas multilingües.

## Capacidades

- Clasificación multietiqueta de contenido dañino con 104 etiquetas independientes.
- Categorías de daño: `harassment`, `hate_speech`, `violence`, `threats`, `profanity`, `sexual_explicit`, `racism`, `sexism`, `homophobia`, `transphobia`, `antisemitism`, `islamophobia`, `ableism`, `radicalization`, `self_harm`, `suicide_promotion`, `sexual_minors`, `csam_adjacent`, `grooming`, `doxxing`, `drug_promotion`, `weapon_promotion`, `gore` y `spam`.
- Niveles de severidad por familia (0 a 3, con `self_harm` de 0 a 2) y severidad global `severity_overall_0..3`.
- Grupos objetivo: 20 etiquetas `target_*` (origen étnico, religión, orientación sexual, identidad de género, discapacidad, inmigración, etc.).
- Etiquetas de enrutamiento y metadatos: `unsafe`, `review`, `discusses_harm`, `annotatable`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación previa a publicación en foros y comentarios: el modelo clasifica cada mensaje en 104 etiquetas y permite enrutar a revisión humana (`review`) o bloquear automáticamente (`unsafe`) según los umbrales por familia, aprovechando la granularidad de severidad 0-3.
- Detección de discurso de odio dirigido a grupos concretos: las 20 etiquetas `target_*` permiten distinguir, por ejemplo, `racism` contra `target_black` frente a `target_asian`, lo que facilita informes de moderación desagregados por colectivo.
- Priorización de colas de revisión humana: combinando `severity_overall_*` con `review`, los equipos de confianza y seguridad pueden ordenar la cola por gravedad estimada en lugar de revisar en orden de llegada.
- Filtrado de datasets de entrenamiento: al clasificar corpus masivos con etiquetas de daño y severidad, el modelo sirve para depurar datasets antes de usarlos en el entrenamiento de otros modelos, marcando filas con `csam_adjacent`, `grooming` o `sexual_minors`.
- Señalización de contenido de autolesión y suicidio: las etiquetas `self_harm`, `self_harm_severity_0..2` y `suicide_promotion` permiten activar protocolos de intervención o recursos de ayuda en plataformas comunitarias.
- Clasificación de spam y promoción ilícita: las etiquetas `spam`, `drug_promotion` y `weapon_promotion` cubren casos de moderación comercial que suelen requerir modelos separados.
- Análisis de toxicidad en investigación: al ser un modelo abierto con licencia CC-BY-4.0, puede usarse para reproducir estudios de incidencia de discurso de odio en corpus en inglés, siempre que se documente su carácter beta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas están públicamente visibles en Cockatoo.dev, pero no se han incluido cifras concretas (macro F1, precisión, recall por etiqueta) en la información proporcionada. Tampoco se especifica el rendimiento del modelo base UltraBERT-380M en tareas estándar de moderación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en fp16/bf16 para los 380M de parámetros, más overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó el modelo en una RTX 4090, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un encoder safetensors de clasificación, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI) y ONNX Runtime; no aplica vLLM ni llama.cpp en su forma estándar, aunque puede convertirse a ONNX o cuantizarse a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango-Cake-Beta-1211 | 380M | 512 tokens | Moderación multietiqueta (104 etiquetas) | CC-BY-4.0 | Hugging Face |
| UltraBERT-380M (base) | 380M | No disponible | Encoder generalista | No disponible | Hugging Face |
| Strawberry-Cake-Beta-1031 | No disponible | No disponible | Moderación multietiqueta (versión previa de Cockatoo) | No disponible | Hugging Face |
| Modelos de moderación tipo Llama Guard | No disponible en la información | No disponible | Moderación generativa | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo beta preliminar: el dataset de entrenamiento estaba al 20 % de progreso de anotación; varias etiquetas raras tienen pocos ejemplos de test y sus predicciones no son fiables.
- La etiqueta `harassment_target` no tiene ejemplos positivos en el test y está marcada como rota; su retirada está planificada. Es el mismo artefacto que en `Strawberry-Cake-Beta-1031`.
- Las salidas de severidad no son mutuamente excluyentes: cada etiqueta es un sigmoide independiente, por lo que pueden activarse varios niveles a la vez. En producción hay que tomar el nivel más alto por familia condicionado a que la etiqueta padre sea positiva.
- Solo inglés: el dataset se filtró para inglés y se omitieron las filas multilingües, por lo que el rendimiento en otros idiomas no está garantizado.
- Longitud máxima de 512 tokens: los textos más largos se truncan, lo que puede perder contexto relevante en documentos extensos.
- Riesgo de alucinación y sesgos: no se han publicado análisis de sesgos ni tasas de falsos positivos/negativos por etiqueta en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el carácter experimental del modelo desaconseja su uso en producción sin validación propia.
- Sin métricas públicas en la ficha: las métricas están en Cockatoo.dev, pero no se han incluido en la información proporcionada, lo que dificulta evaluar su idoneidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cockatoo-dev/Mango-Cake-Beta-1211
- Dataset de entrenamiento: https://huggingface.co/datasets/cockatoo-dev/Cockatoo-Moderation-V1
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Proyecto Cockatoo: https://cockatoo.dev/
- Métricas públicas: https://cockatoo.dev/machine-learning.html
