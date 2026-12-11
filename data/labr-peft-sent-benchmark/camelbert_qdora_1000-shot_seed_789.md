# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_1000-shot_seed_789

## Resumen

Este repositorio contiene un adaptador PEFT (LoRA con variante QDoRA) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer tipo BERT especializado en árabe desarrollado por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El adaptador forma parte de un benchmark de clasificación de sentimiento en árabe (Sent-Benchmark) mantenido por el usuario LABR-PEFT-Sent-Benchmark, y corresponde a una ejecución concreta: 1000 ejemplos de entrenamiento (1000-shot) y semilla 789.

El modelo no es un modelo generativo ni un LLM conversacional: es un adaptador de ajuste fino para una tarea de clasificación (análisis de sentimiento) sobre un encoder BERT de 12 capas. Su relevancia es experimental y académica: sirve para reproducir y comparar resultados de técnicas PEFT (LoRA, QDoRA) en escenarios de pocos ejemplos sobre árabe, no para despliegue en producción general.

La información publicada es mínima: la model card es una plantilla sin rellenar, el repositorio pesa 0.0 GB (probablemente solo contiene los pesos del adaptador), no tiene descargas ni likes, y no se declaran licencia, idiomas ni resultados de evaluación. Cualquier uso requiere consultar el modelo base y el repositorio del benchmark para obtener contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QDoRA) sobre BERT-base (transformer encoder, 12 capas) |
| Parametros totales | No disponible (el modelo base CAMeLBERT-mix tiene ~110M; el adaptador añade un número no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT acepta típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base está especializado en árabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0, transformers |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tipo de tarea | Clasificación (análisis de sentimiento) |
| Configuracion de entrenamiento | 1000-shot, seed 789 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeLBERT-mix, un BERT-base (12 capas, 768 dimensiones ocultas, ~110M parámetros) preentrenado por CAMeL Lab con datos árabes heterogéneos (mix de corpus clásicos, dialectales y modernos). Sobre esta base se ha realizado un ajuste fino con PEFT, concretamente con la variante QDoRA (Quantized Weight-Decomposed Low-Rank Adaptation), que descompone los pesos en magnitud y dirección y aplica cuantización de bajo rango para reducir el coste de memoria.

Los detalles de entrenamiento no están publicados: no se especifican hiperparámetros (rango LoRA, alpha, dropout, learning rate, épocas), composición del dataset de sentimiento, ni si hubo validación o búsqueda de hiperparámetros. El nombre del repositorio indica un escenario de 1000 ejemplos por clase o en total (no se aclara) y una semilla fija (789), lo que sugiere un experimento de reproducibilidad dentro de un benchmark más amplio. No hay información sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación de sentimiento en árabe (positivo, negativo, neutro, según el dataset de entrenamiento no especificado).
- Ajuste fino eficiente en parámetros: solo se entrena un subconjunto reducido de pesos, lo que permite ejecutar el adaptador sobre el modelo base con recursos limitados.
- No es un modelo generativo: no produce texto libre, no razona, no escribe código ni resuelve matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado al árabe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en PEFT: reproducir el experimento 1000-shot con seed 789 para comparar QDoRA frente a LoRA estándar en clasificación de sentimiento árabe.
- Benchmarking de adaptadores: integrar este adaptador en una suite de evaluación que mida la degradación del rendimiento al reducir el número de ejemplos de entrenamiento.
- Análisis de sentimiento en árabe con recursos limitados: desplegar el adaptador sobre el modelo base en un servidor con una sola GPU consumer para clasificar reseñas o tuits, siempre que se valide previamente la calidad con un conjunto propio.
- Estudio de reproducibilidad: comparar resultados entre semillas dentro del mismo repositorio LABR-PEFT-Sent-Benchmark para estimar la varianza del ajuste fino con pocos datos.
- Prototipado académico: usar el adaptador como línea base en trabajos sobre dialectos árabes o dominio específico antes de entrenar un modelo propio.
- Docencia: ejemplo práctico de cómo se aplica un adaptador PEFT con la librería `peft` y `transformers` sobre un encoder BERT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-base en fp32 ocupa ~440 MB; en fp16 ~220 MB. El adaptador QDoRA añade una cantidad no especificada, probablemente decenas de MB. En la práctica, menos de 2 GB de VRAM en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente (GTX 1650, RTX 3060, T4). Para entrenamiento del adaptador, una RTX 3090 o A100 acelera el proceso, pero no es necesario.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador con `PeftModel.from_pretrained`), exportación a ONNX, o integración en servicios de inferencia ligeros. No se recomienda vLLM ni TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. Para BERT-base en una T4 se suele obtener un throughput de cientos a miles de secuencias por segundo en clasificación, pero no hay datos publicados para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_1000-shot_seed_789 (este) | BERT-base + adaptador | No disponible (base 512) | Clasificación de sentimiento árabe | No disponible | Hugging Face (0 descargas) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110M | 512 | Representaciones de árabe (fine-tuning) | No disponible en la informacion | Hugging Face (modelo base ampliamente usado) |
| aubmindlab/bert-base-arabertv02 | ~135M | 512 | Representaciones de árabe | Apache 2.0 (según el autor) | Hugging Face |
| UBC-NLP/MARBERT | ~110M | 512 | Representaciones de árabe | No disponible en la informacion | Hugging Face |

No se dispone de resultados de rendimiento comparables para este adaptador concreto, por lo que la comparativa se limita a parámetros, contexto y licencia del modelo base.

## Limitaciones y advertencias

- Model card vacía: no se documentan sesgos, datos de entrenamiento ni evaluación, lo que impide valorar su calidad de forma rigurosa.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sin calibración conocida.
- Entrenado con solo 1000 ejemplos y una única semilla: alta probabilidad de sobreajuste y de resultados no representativos.
- El dominio y la etiqueta del dataset de sentimiento no están especificados; puede no generalizar a otros dominios o dialectos árabes.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su funcionamiento.
- El repositorio pesa 0.0 GB, lo que puede indicar que los pesos del adaptador no están subidos o son de tamaño despreciable; conviene verificar los archivos antes de usarlo.
- No es un modelo generativo: no debe emplearse para tareas de generación de texto, código o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_1000-shot_seed_789
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de QDoRA (referencia del método): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Documentación de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
