# melii0239/bert-turkish-ttc4900-text-classification

## Resumen

bert-turkish-ttc4900-text-classification es un modelo de clasificación de texto en turco desarrollado por el usuario melii0239 (Hugging Face), resultado del ajuste fino (fine-tuning) del modelo base dbmdz/bert-base-turkish-uncased (BERTurk) sobre el conjunto de datos TTC4900 de noticias en turco. El modelo clasifica textos en 7 categorías periodísticas: tecnología, economía, salud, política, cultura, deporte y mundo. Se trata de un trabajo académico realizado en el marco de una asignatura universitaria de fine-tuning para clasificación de texto, entrenado en Google Colab con GPU gratuita.

Arquitectura BERT estándar (encoder transformer bidireccional) con 110.622.727 parámetros totales, derivada de BERTurk base, que emplea un vocabulario y tokenizador específicos para turco. El modelo opera sobre un máximo de 256 tokens de entrada y está diseñado exclusivamente para clasificación de noticias en turco, no para generación de texto ni tareas generativas.

Su relevancia radica en ofrecer un clasificador ligero y de código abierto (licencia MIT) con métricas sólidas en el conjunto de test (accuracy 0,9442, F1 macro 0,9452 sobre 681 ejemplos), útil como referencia para tareas de clasificación de noticias en turco y como ejemplo reproducible de fine-tuning de BERTurk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional) |
| Parametros totales | 110.622.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base fine-tuneado para clasificación de secuencias. Parte de dbmdz/bert-base-turkish-uncased (BERTurk), un modelo uncased con tokenizador adaptado al turco, y añade una cabeza de clasificación sobre la representación del token [CLS] con 7 clases de salida. La longitud máxima de entrada durante el entrenamiento fue de 256 tokens.

El entrenamiento se realizó sobre el dataset savasy/ttc4900, con una partición estratificada del 70 % para entrenamiento, 15 % para validación y 15 % para test (seed=42). El preprocesado incluyó sustitución de guiones bajos por espacios, conversión a minúsculas según reglas turcas (I→ı, İ→i), limpieza de espacios redundantes y eliminación de textos duplicados. Hiperparámetros: 4 épocas, learning rate 2e-05, batch de entrenamiento 16, batch de evaluación 32, weight decay 0,01, warmup de 79 pasos, 199 pasos por época (796 pasos totales), precisión fp16, optimizador AdamW, scheduler linear, selección del mejor modelo por F1 macro. No se documenta uso de RLHF, DPO ni innovaciones arquitectónicas adicionales.

## Capacidades

- Clasificación de texto en turco en 7 categorías de noticias: tecnología, economía, salud, política, cultura, deporte y mundo.
- Inferencia mediante pipeline de transformers (`text-classification`).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Clasificación automática de noticias en turco: el modelo asigna una de las 7 categorías a titulares o cuerpos de noticia de hasta 256 tokens, adecuado para agregadores y portales de contenido que necesiten etiquetado temático rápido.
- Enrutamiento de contenido en redacciones: integrado en un CMS, permite dirigir cada noticia al editor o sección correspondiente (deporte, economía, política, etc.) de forma automática.
- Moderación y organización de archivos periodísticos: clasificación retrospectiva de hemerotecas digitales en turco para facilitar búsquedas por temática.
- Análisis de tendencias mediáticas: procesar lotes de noticias y contar la distribución de categorías por periodo para estudios de cobertura informativa.
- Filtrado temático en pipelines de datos: como paso previo en la construcción de datasets específicos (por ejemplo, extraer solo noticias de salud o tecnología) antes de otros procesos de NLP.
- Prototipado y docencia: modelo ligero (110 M de parámetros) que cabe en GPU de consumo y sirve como referencia reproducible para prácticas de fine-tuning de BERTurk en turco.
- Clasificación de titulares en aplicaciones de recomendación: etiquetar artículos para sugerir contenido por categoría en aplicaciones móviles o newsletters.

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto de test (681 ejemplos):

| Metrica | Macro | Weighted |
|---|---|---|
| Accuracy | 0,9442 | 0,9442 |
| Precision | 0,9459 | 0,9448 |
| Recall | 0,9456 | 0,9442 |
| F1-Score | 0,9452 | 0,9439 |

Resultados por clase:

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| tecnologia | 0,9192 | 0,9381 | 0,9286 | 97 |
| economia | 0,9057 | 0,9231 | 0,9143 | 104 |
| saglik | 0,9684 | 0,9684 | 0,9684 | 95 |
| siyaset | 0,9167 | 0,9519 | 0,9340 | 104 |
| kultur | 0,9651 | 0,9765 | 0,9708 | 85 |
| spor | 0,9794 | 1,0000 | 0,9896 | 95 |
| dunya | 0,9667 | 0,8614 | 0,9110 | 101 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (110 M de parámetros) y menos de 0,5 GB en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, endpoints compatibles; también es viable exportarlo a ONNX o cuantizarlo para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera baja latencia en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-turkish-ttc4900-text-classification | 110,6 M | 256 tokens | Clasificación de noticias en turco (7 clases) | MIT | Hugging Face |
| dbmdz/bert-base-turkish-uncased (BERTurk) | ~110 M | 512 tokens | Modelo base sin ajuste, no clasificador | MIT | Hugging Face |
| savasy/bert-base-turkish-sentiment-cased | ~110 M | 512 tokens | Análisis de sentimiento en turco | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce 7 categorías de noticias; textos de otras temáticas o dominios recibirán una etiqueta forzada entre esas 7 clases.
- Entrenado con el lenguaje periodístico de la década de 2010; el rendimiento puede degradarse en textos de otras épocas, registros o dominios.
- Solo se utilizan los primeros 256 tokens del texto; la información posterior se descarta.
- Modelo uncased: se recomienda convertir el texto a minúsculas según reglas turcas antes de la inferencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o fuera de distribución.
- No se documentan sesgos específicos, aunque al derivar de noticias turcas puede reflejar sesgos del corpus original.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset TTC4900 y del modelo base.
- Modelo de carácter académico con 56 descargas y sin validación externa; para producción conviene evaluarlo sobre datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/melii0239/bert-turkish-ttc4900-text-classification
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-uncased
- Dataset: https://huggingface.co/datasets/savasy/ttc4900
