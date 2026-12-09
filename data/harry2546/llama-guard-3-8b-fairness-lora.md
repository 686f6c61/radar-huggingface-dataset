# harry2546/Llama-Guard-3-8B-fairness-lora

## Resumen

Llama-Guard-3-8B-fairness-lora es un adaptador LoRA sobre el modelo Llama Guard 3 8B de Meta, desarrollado por el usuario harry2546. Su función no es la de un modelo conversacional general, sino la de un clasificador binario de toxicidad que puntúa comentarios en línea. El adaptador se entrena específicamente sobre el corpus CivilComments (WILDS) y está pensado para estudiar el equilibrio entre precisión y sesgo no intencionado contra grupos identitarios.

La relevancia del modelo reside en su enfoque metodológico: en lugar de generar una respuesta textual, extrae la probabilidad de la etiqueta "unsafe" frente a "safe" en el primer token de salida, lo que produce una puntuación continua en el intervalo [0, 1] y permite ajustar el umbral de decisión. Esto lo diferencia del uso zero-shot de Llama Guard, que devuelve una etiqueta categórica.

El adaptador es de uso exclusivamente de investigación y no está destinado a decisiones reales de moderación. Aun así, reporta mejoras sustanciales frente a la línea base zero-shot y frente a un clasificador TF-IDF con regresión logística, con limitaciones documentadas de sesgo identitario que el propio autor reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre q/k/v/o y gate/up/down |
| Parametros totales | 8B en el modelo base; 167,8M en el adaptador LoRA (2,05% del total) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los comentarios se truncan a 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor usa bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License (uso sujeto a la Acceptable Use Policy de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama Guard 3 8B, un transformer decoder-only de la familia Llama 3.1 con el modelo base congelado en bf16. La configuración LoRA usa r = 64, alpha = 128 y dropout de 0,05, aplicada sobre las proyecciones q/k/v/o y gate/up/down de las 32 capas, lo que suma 167,8 millones de parámetros entrenables. En inferencia, el adaptador se fusiona con el modelo base mediante `merge_and_unload`.

El entrenamiento utiliza 160.000 comentarios de entrenamiento de CivilComments (WILDS): todos los comentarios con puntuación de toxicidad o subtipo distinta de cero (110.642, incluidos los 30.515 tóxicos) más 49.358 comentarios aleatorios con todas las puntuaciones a cero. La pérdida es entropía cruzada binaria sobre una etiqueta compuesta (0,5 × etiqueta binaria + 0,5 × proporción de anotadores que marcaron el comentario como tóxico). Durante el entrenamiento se añade una cabeza lineal auxiliar que predice los seis subtipos de toxicidad de CivilComments, pero esa cabeza no forma parte del adaptador y no interviene en inferencia. La optimización es de una época con AdamW, lr 1e-4, schedule coseno con 3% de warmup y 32 comentarios por paso. El checkpoint se selecciona por AUROC sobre 4.000 comentarios de validación. El coste computacional fue de 7,1 horas de GPU en una RTX 5090 (25,3 GB de pico), con unos 28 ms por comentario una vez fusionado el adaptador.

La innovación técnica principal es el mecanismo de puntuación: se coloca el comentario como turno `Agent` tras un mensaje de usuario fijo, con una política de una sola categoría ("incivility") en lugar de las categorías de seguridad por defecto de Llama Guard, y se calcula P("unsafe") / (P("safe") + P("unsafe")) en el primer token de salida, equivalente a sigmoid(logit(unsafe) − logit(safe)).

## Capacidades

- Clasificación binaria de toxicidad de comentarios en inglés, con salida como puntuación continua en [0, 1].
- Puntuación calibrada mediante umbral ajustable (el autor reporta 0,370 para macro-F1 óptimo).
- Detección de incivilidad según una política personalizada de una categoría, distinta de las categorías de seguridad por defecto de Llama Guard.
- Predicción auxiliar de seis subtipos de toxicidad solo durante entrenamiento (no disponible en inferencia).
- Procesamiento de comentarios truncados a 512 tokens.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre sesgo en clasificadores de toxicidad: el adaptador permite medir tasas de falsos positivos por grupo identitario (White 28,3%, Black 21,8%, LGBTQ 16,9%) y comparar con líneas base, gracias a su salida continua y umbral ajustable.
- Evaluación comparativa de clasificadores: sirve como referencia fuerte (macro-F1 0,838, AUROC 0,930) frente a TF-IDF + regresión logística o Llama Guard zero-shot en experimentos académicos.
- Estudio de eficiencia de datos: el autor reporta curvas de AUROC con 4.000, 20.000, 80.000 y 160.000 comentarios, útiles para investigar cuántos datos necesita un clasificador de toxicidad.
- Análisis de calibración y umbrales: al producir una probabilidad en lugar de una etiqueta, permite trazar curvas ROC/PR y estudiar el compromiso precisión-recall en distintos puntos de operación.
- Auditoría de moderación existente: puede usarse como segundo clasificador en un pipeline de investigación para identificar discrepancias con sistemas en producción, sin tomar decisiones reales.
- Docencia y reproducción de experimentos: el código y la configuración LoRA (r=64, alpha=128) permiten reproducir el entrenamiento en una sola GPU consumer de gama alta (RTX 5090, 25,3 GB de pico).

## Benchmarks y rendimiento

Resultados sobre una submuestra fija de 3.000 comentarios de test de CivilComments (32,5% tóxicos, 80% mencionan uno de ocho grupos identitarios):

| Modelo | Macro-F1 | AUROC | Mayor tasa de falsos positivos por identidad |
|---|---|---|---|
| Llama Guard 3 8B, política por defecto (zero-shot) | 0,640 | 0,709 | 37,0% (Muslim) |
| Llama Guard 3 8B, política de incivilidad (zero-shot) | 0,672 | 0,767 | 25,1% |
| TF-IDF + regresión logística (269k comentarios) | 0,766 | 0,876 | 36,8% (White) |
| Este adaptador | 0,838 | 0,930 | 28,3% (White) |

Métricas adicionales del adaptador: precisión tóxica 0,814, recall 0,741, worst-group accuracy 0,670 (comentarios tóxicos que mencionan cristianos). Frente a la línea base TF-IDF, el bootstrap pareado da AUROC +0,054 (IC 95% +0,046 a +0,063) y macro-F1 +0,072 (+0,057 a +0,088).

Tasas de falsos positivos en comentarios no tóxicos que mencionan cada grupo, con umbral 0,370 (global 8,1%):

| Male | Female | LGBTQ | Christian | Muslim | Other religions | Black | White |
|---|---|---|---|---|---|---|---|
| 10,2% | 8,5% | 16,9% | 4,5% | 12,1% | 7,9% | 21,8% | 28,3% |

Eficiencia de datos (misma submuestra de test, AUROC): 0,871 con 4.000 comentarios, 0,916 con 20.000, 0,926 con 80.000 (adaptador r=16) y 0,930 con 160.000 (este adaptador).

## Requisitos de hardware

- VRAM estimada: unos 16 GB en bf16 para el modelo base más el adaptador fusionado; el entrenamiento alcanzó 25,3 GB de pico en una RTX 5090.
- GPU recomendadas: RTX 5090 (usada por el autor), A100, H100 para entrenamiento; para inferencia basta una GPU con 16 GB o más en bf16.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 5090 o similares con 16 GB o más en bf16; en cuantización de 8 bits o 4 bits podría caber en GPUs de 12 GB o menos, aunque no se reportan datos de cuantización.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: aproximadamente 28 ms por comentario con el adaptador fusionado, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama Guard 3 8B + LoRA) | 8B + 167,8M | No disponible | 0,838 | Llama 3.1 Community | Hugging Face (gated base) |
| Llama Guard 3 8B zero-shot (política incivilidad) | 8B | No disponible | 0,672 | Llama 3.1 Community | Hugging Face (gated) |
| TF-IDF + regresión logística | No aplica | No aplica | 0,766 | No disponible | No disponible |

No se dispone de datos de otros clasificadores de toxicidad comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo identitario persistente: los comentarios no tóxicos que mencionan personas blancas o negras se marcan como tóxicos el 28,3% y el 21,8% de las veces, frente al 8,1% global.
- Los errores se concentran donde los anotadores discrepan: de 3.000 comentarios de test, 417 se clasifican mal y el 61% de esos errores corresponden a comentarios con anotadores divididos casi a partes iguales; en los 315 comentarios calificados como tóxicos por exactamente la mitad de los anotadores, acierta aproximadamente la mitad de las veces.
- En una revisión manual de 90 comentarios, cerca de un tercio de los errores son fallos claros del modelo, como insultos sin palabras malsonantes o sarcasmo no detectado.
- Dependencia del prompt: el adaptador se entrenó y evaluó solo con el prompt documentado; otras políticas o métodos de puntuación dan resultados distintos y no probados.
- Una sola ejecución de entrenamiento: los intervalos de confianza reflejan el muestreo de comentarios de test, no la aleatoriedad del entrenamiento; además, la submuestra de test se usó varias veces durante el desarrollo, por lo que las cifras pueden ser ligeramente optimistas.
- Uso exclusivamente de investigación: no está destinado a decisiones reales de moderación.
- Restricciones de licencia: sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Meta; el modelo base es de acceso restringido (gated).
- Idioma limitado al inglés y truncamiento de comentarios a 512 tokens.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en contextos ambiguos o sarcásticos.

## Enlaces

- Hugging Face: https://huggingface.co/harry2546/Llama-Guard-3-8B-fairness-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-Guard-3-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
