# lovetech-ai/text-classifier-large

## Resumen

`lovetech-ai/text-classifier-large` es un encoder de 149 millones de parámetros desarrollado por LoveTech AI, diseñado específicamente para tareas de clasificación de texto supervisada en inglés. A diferencia de los encoders clásicos como BERT, RoBERTa o DeBERTa, que se preentrenan con objetivos de modelado de lenguaje enmascarado, este modelo está orientado desde su concepción a la clasificación discriminativa de extremo a extremo, cubriendo clasificación monoetiqueta, multiclase, multietiqueta, ordinal, verificación de pares de texto y clasificación de documentos extensos.

El modelo destaca por su eficiencia en etiquetado: con solo 1.000 ejemplos etiquetados alcanza un Macro-F1 de 65,7 en una suite de 28 tareas, un resultado cercano al que obtienen BERT-base y ModernBERT-base con 5.000 ejemplos. Emplea atención global completa en todas las capas (sin ventanas deslizantes locales), lo que le permite procesar contextos de hasta 8.184 tokens arquitectónicos, aunque su entrenamiento y evaluación se han verificado a longitud 2.048. Su licencia Apache-2.0 y su tamaño compacto lo hacen adecuado para despliegues en producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con atención global completa y RoPE (8.192 posiciones menos 8 registros internos) |
| Parametros totales | 149.023.492 (110,3M tronco transformer + 38,7M embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.184 tokens arquitectónicos; post-entrenado y verificado en benchmarks a L = 2.048 |
| Tipos de cuantizacion | fp32 (596 MB), bf16 (298 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (requiere atribución mediante fichero NOTICE) |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 149 millones de parámetros con atención global completa en todas las capas, sin ventanas deslizantes locales de 128 tokens. Esta decisión arquitectónica elimina las máscaras de ventana local y permite kernels uniformes de FlashAttention/SDPA, lo que se traduce en una velocidad 1,52 veces superior a ModernBERT-base y 1,63 veces superior a Ettin-150M a longitud 2.048. La longitud máxima arquitectónica es de 8.184 tokens (8.192 posiciones RoPE menos 8 registros internos), aunque el post-entrenamiento y la verificación en benchmarks se realizaron a L = 2.048.

El modelo está entrenado con un enfoque "classification-first": sus representaciones producen separación isotrópica de clases desde el primer momento, de modo que el ajuste fino se realiza con un bucle estándar de AdamW y una cabeza lineal, sin necesidad de R-Drop, multi-sample dropout ni decaimiento de learning rate por capas. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Clasificación de texto monoetiqueta y multiclase.
- Clasificación multietiqueta.
- Clasificación ordinal.
- Verificación de pares de texto (text-pair verification).
- Clasificación de documentos extensos (hasta 2.048 tokens verificados, 8.184 máximos arquitectónicos).
- Clasificación en dominios técnicos diversos (la suite de evaluación cubre 10 dominios técnicos ciegos, 8 tareas de prosa/pares/longitud no vistas, 6 benchmarks clásicos y 4 canarios de estrés).
- Probabilidades bien calibradas sin post-procesado: ECE de 0,0998 en 22 benchmarks multiclase a N = 5.000, mejor que BERT-base (0,1080) y RoBERTa-base (0,1043).
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es exclusivamente un encoder de clasificación.

## Casos de uso

- Moderación de contenido en producción: el modelo puede clasificar textos de hasta 2.048 tokens en una sola pasada con atención global completa, lo que permite detectar categorías de contenido sensible en publicaciones largas sin truncar a 512 tokens. Su calibración nativa (ECE 0,0998) facilita fijar umbrales de decisión sin temperature scaling.
- Clasificación de documentos legales o patentes: la suite de evaluación incluye tareas como Full-Text US Patents, donde el modelo supera a DeBERTa-v3-base con 5.000 etiquetas usando solo 1.000. Es adecuado para pipelines de etiquetado de documentos extensos con presupuesto de anotación reducido.
- Filtrado y enrutamiento de tickets de soporte: con 1.000 ejemplos etiquetados por categoría se obtiene un Macro-F1 de 65,7 en la suite de 28 tareas, suficiente para enrutar incidencias a equipos especializados. El ajuste fino con AdamW estándar reduce el coste de mantenimiento del pipeline.
- Verificación de afirmaciones (fact-checking): la tarea FEVEROUS aparece en la evaluación del modelo, donde supera a DeBERTa-v3-base. Puede integrarse en sistemas de verificación de pares de texto (afirmación-evidencia) con contexto largo.
- Clasificación multietiqueta de artículos científicos: la tarea ArXiv Titles está incluida en la suite, con una mejora de +2,9 frente a DeBERTa-v3-base. Adecuado para indexación temática automática de publicaciones.
- Análisis de reseñas y opiniones con múltiples aspectos: el soporte multietiqueta y la calibración de probabilidades permiten extraer simultáneamente varios atributos (sentimiento, tema, urgencia) de un mismo texto.
- Despliegue en CPU para servicios de bajo volumen: el modelo procesa 22,1 documentos por segundo en CPU pura (45 ms por documento), lo que permite servir clasificaciones en entornos sin GPU con latencia aceptable para lotes pequeños.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) corresponden a la suite "Locked 28-Task English Classification Suite" con solapamiento cero respecto a los datos de entrenamiento:

| Metrica | N = 1.000 | N = 5.000 |
|---|---|---|
| Macro-F1 (28 tareas, todas) | 65,68 | 70,71 |
| Macro-F1 (18 tareas OOD difíciles) | 58,51 | 64,93 |
| Macro-F1 (4 tareas de documento largo, L = 2048) | 58,94 | 68,03 |

La model card declara además tasas de victoria frente a baselines con receta de ajuste fino "Peak" (layerwise LR decay + R-Drop + 5× Multi-Sample Dropout + multi-layer attention pooling), mientras el modelo se evaluó con ajuste fino estándar: vence a ModernBERT-base en 25/28 tareas, BERT-base en 24/28, RoBERTa-base en 22/28, DeBERTa-v3-base en 20/28 y Ettin-150M en 26/28 (a N = 1.000).

Rendimiento declarado en RTX 5090 con bf16: 1.719 docs/s a L = 128, 698 docs/s a L = 512 y 148,5 docs/s a L = 2.048. En CPU pura: 22,1 docs/s (45 ms/doc).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300 MB en bf16 y 600 MB en fp32 para los pesos; el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta mediciones en RTX 5090. El modelo cabe holgadamente en GPUs consumer como RTX 4090, RTX 3090 o inferiores.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU (22,1 docs/s).
- Opciones de despliegue: la model card indica `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Dado que es un encoder de clasificación, el despliegue típico sería mediante `transformers` o un servidor de inferencia compatible con modelos de clasificación.
- Latencia y throughput: 45 ms por documento en CPU; 1.719 / 698 / 148,5 docs/s en RTX 5090 bf16 a longitudes 128 / 512 / 2.048 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 28 tareas (1k / 5k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lovetech-ai/text-classifier-large | 149M | 8.184 (verificado 2.048) | 65,7 / 70,7 | Apache-2.0 | Hugging Face |
| ModernBERT-base | no disponible en la informacion | no disponible | inferior en 25/28 tareas (1k) | no disponible | no disponible |
| BERT-base | no disponible en la informacion | no disponible | inferior en 24/28 tareas (1k) | no disponible | no disponible |
| RoBERTa-base | no disponible en la informacion | no disponible | inferior en 22/28 tareas (1k) | no disponible | no disponible |
| DeBERTa-v3-base | no disponible en la informacion | no disponible | inferior en 20/28 tareas (1k) | no disponible | no disponible |
| Ettin-150M | 150M | no disponible | inferior en 26/28 tareas (1k) | no disponible | no disponible |

Los datos de los baselines provienen únicamente de la model card del autor; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); la suite de evaluación es personalizada y no un benchmark estándar de la comunidad.
- La longitud de contexto verificada es 2.048 tokens, aunque la arquitectura admita hasta 8.184; el rendimiento más allá de 2.048 no está documentado.
- El modelo requiere `custom_code` en `transformers`, lo que implica confiar en código remoto del repositorio y puede complicar la integración en entornos con restricciones de seguridad.
- La licencia Apache-2.0 exige atribución mediante el fichero NOTICE incluido en el repositorio; es necesario conservarlo en despliegues derivados.
- Al ser un encoder de clasificación, no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; no debe emplearse para tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios fuera de la distribución de entrenamiento; la tasa de acierto en tareas OOD difíciles baja a 58,5 (N = 1.000).
- El repositorio tiene solo 4 descargas y 0 likes en el momento de la consulta; es un modelo reciente con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/text-classifier-large
- Fichero NOTICE (atribución de licencia): https://huggingface.co/lovetech-ai/text-classifier-large/blob/main/NOTICE
- Imagen del leaderboard de benchmarks: https://huggingface.co/lovetech-ai/text-classifier-large/blob/main/assets/leaderboard_28tasks.png
