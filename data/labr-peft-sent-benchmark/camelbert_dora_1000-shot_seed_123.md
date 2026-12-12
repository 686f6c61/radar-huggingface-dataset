# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_123

## Resumen

CAMeLBERT_dora_1000-shot_seed_123 es un adaptador PEFT (LoRA con inicialización DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un artefacto de experimentación para ajuste fino eficiente de un encoder BERT en árabe, no de un modelo generativo completo. El repositorio contiene únicamente los pesos del adaptador, no los del modelo base, y su tamaño es de 0,0 GB según la información disponible.

El nombre del repositorio sugiere un ajuste con 1000 ejemplos (régimen few-shot) y semilla 123, probablemente orientado a una tarea de análisis de sentimiento, aunque la model card no lo confirma explícitamente. El modelo base, CAMeL-BERT mix, es un transformer encoder preentrenado sobre corpus árabes (MSA, dialectal y clásico) por CAMeL-Lab, con aproximadamente 110 millones de parámetros en su variante base.

La relevancia de esta ficha es acotada: sirve como referencia para quien quiera reproducir o auditar experimentos de ajuste fino con LoRA/DoRA sobre BERT árabe, pero no es un modelo listo para producción ni para uso directo sin el modelo base y una tarea claramente definida. La model card está prácticamente vacía (marcadores "[More Information Needed]"), por lo que buena parte de los datos técnicos no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con adaptador PEFT LoRA/DoRA |
| Parametros totales | no disponible (modelo base BERT-base: ~110 M; adaptador: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor típico de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (por el modelo base CAMeL-BERT mix); no confirmado en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre un encoder BERT. El modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix es un BERT-base (~110 M de parámetros, 12 capas, 768 de dimensión oculta) preentrenado por CAMeL-Lab sobre corpus árabes que combinan árabe estándar moderno, dialectos y árabe clásico. El adaptador se ha entrenado con la librería PEFT 0.22.0, y las etiquetas del repositorio indican el uso de LoRA; el nombre del repositorio menciona DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone el peso en magnitud y dirección.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros (rango, alpha, dropout, tasa de aprendizaje), régimen de precisión ni si hubo ajuste adicional. El sufijo "1000-shot" y "seed_123" sugiere un experimento few-shot con 1000 ejemplos y semilla fija, coherente con un benchmark de análisis de sentimiento, pero no se detalla.

## Capacidades

- Codificación de texto en árabe para tareas de clasificación (por el modelo base).
- Ajuste fino eficiente mediante adaptador LoRA/DoRA, lo que permite reutilizar el modelo base con múltiples adaptadores.
- Potencial uso en análisis de sentimiento (deducido del nombre del repositorio, no confirmado).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües: limitadas al árabe según el modelo base; no hay confirmación de otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos few-shot: cargar el adaptador junto con CAMeL-BERT mix para replicar el ajuste con 1000 ejemplos y semilla 123 en un benchmark de clasificación.
- Análisis de sentimiento en árabe (si se confirma la tarea): el encoder ajustado puede clasificar polaridad en reseñas o redes sociales, aunque requiere validación previa con datos propios.
- Evaluación de técnicas PEFT: comparar LoRA frente a DoRA sobre el mismo modelo base y el mismo conjunto de datos para medir diferencias de rendimiento.
- Investigación sobre robustez few-shot: analizar cómo varía el rendimiento con distintas semillas y tamaños de muestra, usando este adaptador como uno de los puntos de la curva.
- Base para ajuste posterior: partir del adaptador y continuar el entrenamiento con datos adicionales del dominio objetivo, aprovechando que los pesos del modelo base permanecen congelados.
- Auditoría de artefactos PEFT: inspeccionar el formato safetensors del adaptador y su integración con transformers para pipelines de MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-base en fp32 ocupa aproximadamente 440 MB; el adaptador añade una cantidad marginal (no disponible). En fp16, el modelo base ronda los 220 MB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es suficiente; también CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), ONNX Runtime tras exportación, o servicios de inferencia que soporten adaptadores PEFT. No se ha validado con vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles; para BERT-base en GPU moderna se espera un throughput de miles de secuencias por segundo en clasificación, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_dora_1000-shot_seed_123 (este) | Adaptador sobre BERT-base (~110 M) | 512 (típico) | no disponible | Hugging Face (repo de 0,0 GB) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 (típico) | no disponible en esta ficha | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~110 M | 512 (típico) | no disponible en esta ficha | Hugging Face |
| UBC-NLP/MARBERTv2 | ~110 M | 512 (típico) | no disponible en esta ficha | Hugging Face |

La comparación se limita a encoders BERT para árabe; no se dispone de datos de rendimiento comparativo para este adaptador concreto.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia.
- El repositorio contiene solo el adaptador; es imprescindible descargar el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix para poder usarlo.
- El nombre sugiere análisis de sentimiento, pero la tarea no está confirmada; usarlo en producción sin validación previa es arriesgado.
- Riesgo de sesgos heredados del corpus árabe de preentrenamiento (dialectos, dominios, desequilibrios de género o geográficos).
- Riesgo de sobreajuste al conjunto de 1000 ejemplos; el rendimiento fuera de ese dominio puede degradarse.
- No apto para generación de texto, razonamiento, tool calling ni tareas de agente.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor y al modelo base.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de LoRA (referenciado en tags): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
