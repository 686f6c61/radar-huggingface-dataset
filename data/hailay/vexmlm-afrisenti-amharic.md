# Hailay/VEXMLM-AfriSenti-Amharic

## Resumen

VEXMLM-AfriSenti-Amharic es un checkpoint de clasificación de sentimiento en amárico publicado por Hailay Kidu Teklehaymanot (Universidad de Hannover, grupo L3S) sobre su modelo base VEXMLM, una variante de XLM-R con vocabulario extendido para lenguas de escritura ge'ez. El modelo resuelve una tarea concreta: clasificar texto en amárico en tres categorías (negativo, neutro, positivo) siguiendo el split amárico del corpus AfriSenti-SemEval 2023.

Arquitectónicamente es un `XLMRobertaForSequenceClassification` de 12 capas y 278 millones de parámetros, con un vocabulario ampliado de 280.002 subtokens (30.000 tokens ge'ez añadidos al SentencePiece original) tras un preentrenamiento MLM continuado. Se publican cinco checkpoints independientes, uno por semilla (42 a 46), y la métrica oficial es la media ± desviación estándar sobre esas cinco ejecuciones.

Su relevancia es doble. Por un lado, documenta un caso de estudio reproducible de expansión de vocabulario para lenguas africanas de bajos recursos. Por otro, el propio autor advierte de que la accuracy de 49,78 en tres clases es débil y que el checkpoint debe tratarse como una reproducción de la evaluación del paper, no como un clasificador de sentimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de clasificación de secuencia |
| Parametros totales | No disponible de forma explícita; el modelo base XLM-R base tiene 278 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en fine-tuning) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | Amárico (`am`); el modelo base cubre también tigriña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos: vocabulario de 280.002 subtokens, 3 etiquetas (`negative`, `neutral`, `positive`), tamaño del repositorio 6,1 GB (cinco subcarpetas de semilla), pipeline `text-classification`.

## Arquitectura y entrenamiento

El modelo base VEXMLM parte de XLM-R y amplía su vocabulario en 30.000 tokens ge'ez fusionados en el modelo SentencePiece, seguido de un preentrenamiento MLM continuado. El checkpoint de clasificación añade una cabeza lineal sobre la representación del token de clasificación, con todas las capas entrenadas (sin congelación). La entrada se trunca a 256 tokens.

El fine-tuning se realizó sobre el split amárico de AfriSenti-SemEval 2023 con una única configuración: batch de 32, 4 épocas, learning rate 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, clipping de gradiente 1,0, AdamW (β₁ 0,9, β₂ 0,999, ε 1e-8) y precisión bf16 sobre una A100 de 40 GB. Se repitió cinco veces con semillas 42 a 46 y se activó determinismo completo (`enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `dataloader_num_workers=0`), de modo que las ejecuciones son reproducibles bit a bit. No se realizó búsqueda de hiperparámetros ni se aplicaron técnicas de RLHF o DPO, al tratarse de una tarea discriminativa.

## Capacidades

- Clasificación de sentimiento en amárico en tres clases: negativo, neutro y positivo.
- Procesamiento de texto en escritura ge'ez gracias al vocabulario extendido del modelo base.
- Salida de logits por clase, lo que permite umbrales y calibración posteriores a nivel de aplicación.
- Ejecución en CPU o GPU de gama media por el tamaño reducido del encoder.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- No cubre otras lenguas de escritura ge'ez distintas del amárico en su fine-tuning (el preentrenamiento incluyó amárico y tigriña).

## Casos de uso

- Reproducción de resultados académicos: cargar cada semilla con el argumento `subfolder` y recalcular la tabla de métricas con `evaluation/export_spm_results.py` para verificar la media y la desviación del paper.
- Investigación en expansión de vocabulario: usar el checkpoint como referencia de cómo afecta un vocabulario ampliado con tokens ge'ez al rendimiento en una tarea downstream concreta.
- Filtrado de reseñas en amárico como señal débil: aplicar el modelo para priorizar contenido negativo en una cola de moderación humana, asumiendo la baja precisión y revisando siempre el resultado.
- Análisis exploratorio de corpus: etiquetar grandes volúmenes de texto amárico para obtener una distribución aproximada de polaridad antes de un análisis manual más fino.
- Línea base en experimentos comparativos: servir como referencia de partida frente a modelos multilingües sin expansión de vocabulario en tareas de sentimiento de bajos recursos.
- Docencia y divulgación: ejemplo completo y reproducible de pipeline de fine-tuning con seeds múltiples, determinismo y exportación de métricas en un entorno de un solo GPU.
- Estudio de calibración y sesgo de priors: analizar cómo el desajuste entre la clase mayoritaria de entrenamiento y la de test degrada las predicciones, útil para investigar técnicas de reequilibrado.

## Benchmarks y rendimiento

Resultados sobre el split de test de AfriSenti-SemEval 2023 (amárico), media ± desviación estándar sobre cinco semillas:

| Metrica | Resultado |
|---|---|
| Accuracy | 49,78 ± 3,31 |
| Macro-F1 | 49,71 ± 1,93 |

El autor no publica comparaciones numéricas con otros modelos en la información disponible. El propio autor califica la accuracy como débil y atribuye parte del problema al cambio de clase mayoritaria entre entrenamiento y test, que descalibra sistemáticamente a los modelos que aprenden el prior de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en fp32 para los pesos del encoder de ~278 M de parámetros; aproximadamente 0,6 GB en fp16/bf16. El repositorio completo ocupa 6,1 GB por contener cinco checkpoints.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el fine-tuning se validó en una NVIDIA A100-PCIE-40GB, pero el entrenamiento cabe holgadamente en tarjetas de 8-16 GB con batch reducido.
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 y superiores, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch (vía `AutoModelForSequenceClassification`), TorchServe o FastAPI con batching, y exportación a ONNX Runtime para reducir latencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. Con 256 tokens de entrada y un encoder base, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM-AfriSenti-Amharic | ~278 M (base XLM-R) | 256 tokens | Sentimiento 3 clases en amárico | Apache 2.0 | Hugging Face |
| XLM-R base fine-tuneado en AfriSenti | ~278 M | 512 tokens (arquitectura) | Sentimiento multilingüe | MIT (XLM-R) | Disponible vía transformers |
| AfroXLMR base fine-tuneado en AfriSenti | ~278 M | 512 tokens (arquitectura) | Sentimiento en lenguas africanas | MIT / Apache 2.0 según checkpoint | Hugging Face |
| Modelos de sentimiento específicos de amárico | No disponible | No disponible | Sentimiento en amárico | No disponible | No disponible |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada; el paper del autor incluye comparaciones de línea base con una sola semilla, pero sus cifras no se detallan en la model card.

## Limitaciones y advertencias

- Rendimiento débil: accuracy de 49,78 en tres clases, insuficiente para uso en producción sin supervisión humana.
- Descalibración por cambio de prior: la clase mayoritaria difiere entre entrenamiento y test, lo que penaliza sistemáticamente las predicciones.
- Cobertura lingüística limitada: solo amárico; el fine-tuning no caracteriza otras lenguas ni otros dominios o esquemas de etiquetas.
- Origen del texto de preentrenamiento no documentado y con licencia desconocida; incluye traducciones religiosas junto a prosa web general, con sesgos potenciales derivados de esa distribución.
- Estudio de configuración única: sin búsqueda de hiperparámetros y con comparaciones de línea base de una sola semilla en el paper.
- Riesgo de alucinación no aplica como tal (modelo discriminativo), pero sí de predicciones erróneas con alta confianza por la mala calibración.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de rendimiento y de procedencia de los datos de preentrenamiento desaconsejan su explotación directa.
- El repositorio contiene cinco checkpoints; usar uno solo sin indicar la semilla no reproduce la métrica publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-AfriSenti-Amharic
- Modelo base VEXMLM: https://huggingface.co/Hailay/VEXMLM
- Repositorio oficial de implementación: https://github.com/hailaykidu/VEXMLM
- Paper citado: Teklehaymanot, Yadeta y Nejdl, "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", LM4UC Workshop, IJCAI 2026 (sin URL directa en la información disponible)
- Dataset AfriSenti-SemEval 2023: no disponible en la información proporcionada
