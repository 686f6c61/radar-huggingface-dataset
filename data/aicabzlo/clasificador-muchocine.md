# aicabzlo/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado de mrm8488/electricidad-base-discriminator, un transformer tipo Electra de 109,85 millones de parámetros entrenado originalmente sobre corpus en español. El autor, aicabzlo, lo ha ajustado sobre el dataset rubrix/frases_muchocine, un conjunto de frases etiquetadas del ámbito cinematográfico, para una tarea concreta de clasificación de secuencias.

El modelo resuelve un problema acotado: asignar una etiqueta categórica a frases cortas relacionadas con el cine (probablemente reseñas, comentarios o descripciones). Su relevancia es limitada y muy específica: se trata de un artefacto de fine-tuning con licencia no declarada, sin idiomas documentados y sin resultados de benchmarks publicados más allá de la accuracy declarada en el conjunto de evaluación del propio autor (0,9984). No está pensado como modelo generalista ni como base para aplicaciones fuera de su dominio.

Arquitectura Electra base (discriminador), 109,85 M de parámetros, formato safetensors, compatible con la librería transformers y con endpoints de Hugging Face. La longitud de contexto no está documentada en la información disponible, aunque al derivar de un Electra base es previsible que se limite a 512 tokens, dato que no puede confirmarse con la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (discriminador), transformer encoder |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según repo) |
| Idiomas soportados | no disponible (modelo base entrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Dataset de ajuste | rubrix/frases_muchocine |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de mrm8488/electricidad-base-discriminator, un Electra base adaptado al español. Electra emplea un esquema de preentrenamiento con discriminador generador: un generador pequeño produce tokens sustituidos y el discriminador (la parte que se conserva) aprende a detectar cuáles son originales y cuáles reemplazados. Esto da lugar a un encoder transformer de 109,85 M de parámetros con representaciones densas útiles para tareas de clasificación de secuencias.

El ajuste se realizó sobre rubrix/frases_muchocine con los siguientes hiperparámetros declarados por el autor: learning rate 5e-5, batch de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, 3 épocas. El entrenamiento consta de 1.962 pasos. La pérdida de validación descendió de 0,6351 (época 1) a 0,0198 (época 3), y la accuracy de validación pasó de 0,9842 a 0,9984. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO (no aplicable en un clasificador supervisado de este tipo). No se declara ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto en frases cortas del dominio cinematográfico (asignación de una etiqueta por secuencia).
- Inferencia mediante pipeline `text-classification` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es de español, pero el autor no documenta idiomas.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- No es un modelo generativo: no produce texto libre, solo etiquetas.

## Casos de uso

- Moderación o filtrado de comentarios cinematográficos: el modelo puede etiquetar frases de reseñas o comentarios de usuarios para separar categorías (por ejemplo, positivas/negativas u otras etiquetas del dataset de ajuste), con un coste de inferencia muy bajo al ser un encoder de 110 M de parámetros.
- Enrutamiento de reseñas en plataformas de cine: clasificar automáticamente frases entrantes hacia colas de revisión o secciones temáticas, aprovechando la velocidad de un modelo pequeño frente a un LLM generativo.
- Análisis de sentimiento acotado a frases de películas: si la etiqueta del dataset corresponde a polaridad, puede integrarse en un pipeline de analítica de opiniones sobre catálogo cinematográfico.
- Etiquetado asistido en anotación de corpus: usar el modelo como preanotador en herramientas tipo Rubrix/Argilla para acelerar el etiquetado humano de frases de cine, revisando después las predicciones.
- Prototipado rápido de clasificadores de dominio: al ser un fine-tuning reproducible con hiperparámetros documentados, sirve como plantilla para experimentos de clasificación en español sobre Electra.
- Filtrado previo en pipelines de datos: descartar o marcar frases irrelevantes antes de pasarlas a un modelo mayor, reduciendo coste computacional en un sistema por etapas.

## Benchmarks y rendimiento

El model-index del autor no declara resultados (`results: []`). Los únicos datos disponibles son los de validación durante el entrenamiento, declarados en la model card:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Training loss | 0,6351 | 0,0779 | 0,0198 |
| Validation loss | 0,0648 | 0,0166 | 0,0113 |
| Accuracy | 0,9842 | 0,9972 | 0,9984 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de 0,9984 corresponde al conjunto de evaluación del propio autor y no es comparable con benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para 110 M de parámetros; menos de 0,5 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, T4, A10, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline `text-classification`), Hugging Face Inference Endpoints, ONNX Runtime, y en general cualquier runtime compatible con safetensors. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, es previsible una latencia de milisegundos por frase en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,85 M | no disponible | Clasificación de frases de cine | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base español (encoder) | no disponible en esta ficha | Hugging Face |
| BETO (bert-base-spanish-wwm-cased) | ~110 M | 512 | Modelo base español (encoder) | no disponible en esta ficha | Hugging Face |

La comparación con BETO y con el propio modelo base es estructural; no hay resultados de benchmarks publicados que permitan comparar rendimiento en la misma tarea.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las condiciones de redistribución. Es un riesgo relevante para producción.
- Idiomas no documentados: aunque el modelo base es de español, el autor no especifica el alcance lingüístico del ajuste.
- Dominio muy restringido: entrenado sobre rubrix/frases_muchocine; es previsible un rendimiento degradado fuera de frases cortas del ámbito cinematográfico.
- Riesgo de sobreajuste: la accuracy de validación de 0,9984 con solo tres épocas y sin datos de test independientes sugiere una evaluación poco exigente o un dataset pequeño y homogéneo.
- Sin benchmarks externos: no hay resultados en conjuntos estándar que permitan validar la calidad de forma independiente.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con secuencias largas.
- Sesgos: no documentados por el autor; al derivar de un corpus en español, es previsible que herede sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no aplica en sentido estricto (no es generativo), pero sí puede producir etiquetas erróneas con alta confianza en entradas fuera de distribución.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicabzlo/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de ajuste: https://huggingface.co/datasets/rubrix/frases_muchocine
- Repositorio de Rubrix/Argilla: https://github.com/argilla-io/argilla
