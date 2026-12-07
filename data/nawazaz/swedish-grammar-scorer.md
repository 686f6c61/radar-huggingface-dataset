# Nawazaz/swedish-grammar-scorer

## Resumen

Swedish grammar scorer es un modelo de clasificación de texto especializado en evaluar la gramaticalidad de oraciones en sueco. Lo desarrolla Nawazaz como un fine-tune del modelo base ModernBERT de AI Sweden (aproximadamente 150 millones de parámetros). El modelo recibe un texto en sueco y devuelve una puntuación continua entre 0 (muchos errores gramaticales) y 1 (texto gramaticalmente correcto), calculada como la sigmoide de un único logit de salida.

El problema que resuelve es la detección automática de errores gramaticales (GED) y la evaluación de la calidad lingüística en sueco, una tarea con pocos recursos comparada con el inglés. Resulta relevante para pipelines de corrección, filtrado de corpus, evaluación de sistemas de generación de texto y herramientas de aprendizaje de lenguas, ya que permite ordenar textos por calidad gramatical de forma automática y a bajo coste computacional.

Arquitectura ModernBERT (transformer encoder con atención eficiente y RoPE), 149,6 millones de parámetros, ventana de entrada truncada a 256 tokens y licencia Apache 2.0. El modelo se entrenó en solo 23 minutos sobre una NVIDIA T4, lo que lo hace muy accesible para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, fine-tune para clasificación) |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `AI-Sweden-Models/ModernBERT-base`, un encoder transformer de tipo ModernBERT con aproximadamente 150 millones de parámetros, y añade una cabeza de clasificación con una única salida logit. La puntuación final se obtiene aplicando la sigmoide sobre ese logit; el pooling empleado es mean pooling sobre las representaciones del encoder.

El entrenamiento usó el dataset `Nawazaz/swedish-grammar-data`, con 121.000 textos compuestos por errores reales de aprendices procedentes de DaLAJ-GED, texto de Wikipedia en sueco con errores sintéticos inyectados y los datos iniciales de la tarea. El objetivo fue entropía cruzada binaria contra puntuaciones objetivo suaves (soft targets). Los hiperparámetros fueron 2 épocas, tasa de aprendizaje 3e-5, tamaño de lote 32, longitud máxima 256 y semilla 42, con un tiempo total de entrenamiento de 23 minutos en una NVIDIA T4. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 por texto.
- Detección de errores gramaticales (GED) en textos de aprendices y corpus sintéticos.
- Clasificación de texto por lotes mediante `AutoModelForSequenceClassification` de transformers.
- Ordenación y ranking de textos por calidad gramatical.
- Integración con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento (es un clasificador, no un modelo generativo).
- Capacidad multilingüe limitada al sueco; no se documenta soporte de otros idiomas.

## Casos de uso

- Filtrado de corpus para entrenamiento: puntuar grandes volúmenes de texto sueco y descartar los que queden por debajo de un umbral, mejorando la calidad del dataset antes de entrenar modelos generativos.
- Evaluación de sistemas de traducción o generación: usar la puntuación como métrica automática de corrección gramatical en sueco, comparando salidas de distintos sistemas.
- Herramientas de aprendizaje de lenguas: integrar el scorer en una aplicación que señale al estudiante si una frase escrita en sueco es gramaticalmente aceptable.
- Corrección ortográfica y gramatical en pipelines editoriales: priorizar textos que requieren revisión humana según su puntuación.
- Detección de errores en foros o contenido generado por usuarios: moderar o marcar automáticamente publicaciones con baja gramaticalidad.
- Benchmarking de modelos de lenguaje en sueco: emplear el scorer como componente de evaluación para medir la fluidez gramatical de las generaciones.
- Análisis lingüístico y de aprendices: estudiar la distribución de errores en corpus de estudiantes de sueco como segunda lengua.

## Benchmarks y rendimiento

| Conjunto | Spearman | ROC-AUC |
|---|---|---|
| Conjunto de test inicial (120 textos) | 0.819 | 0.959 |
| Split de validación (3,7k textos) | 0.837 | 0.959 |
| Baseline (ModernBERT-large congelado + SVR, test inicial) | 0.528 | 0.783 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (aproximadamente 0,6 GB de pesos); en fp16 alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA T4, suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints de Hugging Face; también es viable exportarlo a ONNX para CPU.
- Latencia y throughput: no se documentan cifras concretas; el entrenamiento completo en T4 tomó 23 minutos, lo que sugiere inferencia muy rápida por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nawazaz/swedish-grammar-scorer | 149,6M | 256 tokens | Puntuación de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | ~150M | 8.192 tokens (modelo base) | Encoder general en sueco | Apache 2.0 | Hugging Face |
| Baseline del autor (ModernBERT-large congelado + SVR) | ~395M | 256 tokens | Puntuación de gramaticalidad en sueco | no disponible | no disponible |

No se dispone de datos publicados de otros scorers de gramaticalidad específicos para sueco en la información proporcionada.

## Limitaciones y advertencias

- No detecta formas flexivas incorrectas que siguen siendo palabras reales: presente de verbos fuertes (por ejemplo, *ägar*), comparativos (*mer korta*), participios (*tillåtit*) e imperativos (*Ringa mig*).
- Las entradas se truncan a 256 tokens; textos más largos pierden información.
- El corpus de entrenamiento es mayoritariamente formal, por lo que el sueco informal puede puntuar más bajo de lo que debería.
- Las puntuaciones reflejan un esquema de recuento de errores, no valoraciones humanas; deben usarse para ordenar textos, no como calificaciones absolutas.
- Riesgo de sesgo hacia los dominios presentes en el entrenamiento (Wikipedia, DaLAJ-GED); puede no generalizar bien a otros registros.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de desplegar en producción.
- No es un modelo generativo: no corrige texto ni explica los errores, solo asigna una puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nawazaz/swedish-grammar-scorer
- Dataset de entrenamiento: https://huggingface.co/datasets/Nawazaz/swedish-grammar-data
- Repositorio con código, detalles de entrenamiento y paper: https://github.com/Nawazaz/swedish-grammar-scorer
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
