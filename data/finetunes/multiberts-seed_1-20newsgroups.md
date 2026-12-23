# finetunes/multiberts-seed_1-20newsgroups

## Resumen

`multiberts-seed_1-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_1` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías temáticas de grupos de noticias. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (seeds 1 a 5) diseñadas para estudiar la variación entre semillas: la ejecución `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y también la semilla `k` en el ajuste fino.

El modelo es un BERT base de 109.497.620 parámetros con ventana de contexto de 512 tokens, licencia Apache 2.0 y pesos en formato safetensors. Su interés no es tanto el rendimiento absoluto como la reproducibilidad: la model card documenta versiones exactas de librerías, commits del repositorio, hardware y semillas, de modo que sirve como referencia controlada para medir cuánta varianza introduce el azar en el ajuste fino de clasificadores BERT.

En la partición de test de 20newsgroups obtiene una accuracy de 0,7079 y un macro F1 de 0,6945. Es, por tanto, una pieza de investigación más que un clasificador listo para producción, y su uso previsto es el análisis de estabilidad entre semillas y la comparación de metodologías de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder bidireccional), base |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa; admite cuantización estándar de transformers/bitsandbytes no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: 12 capas de encoder, atención multi-cabeza bidireccional y activación GELU, con una cabeza de clasificación de 20 clases añadida sobre el token `[CLS]`. El preentrenamiento proviene de `google/multiberts-seed_1` (commit `fc707bb7657051cf7d3ac47eecfbcad470de3206`), un checkpoint de la familia MultiBERTs entrenado con la semilla 1.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando la partición `train` y evaluando en `test`. Hiperparámetros: `max_length` de 512 con truncado, 4 épocas, batch de 8 con 2 pasos de acumulación, AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint de la última época. El entrenamiento completo duró 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` está instalado. La pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. Para reproducir bit a bit hay que usar la misma revisión del kernel; con `USE_HUB_KERNELS=0` los resultados varían ligeramente. El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio, con algoritmos deterministas activados.

## Capacidades

- Clasificación de texto en inglés en 20 clases temáticas de grupos de noticias (política, deportes, informática, ciencia, religión, etc.).
- Extracción de representaciones contextuales del encoder BERT, aprovechables para tareas descendentes.
- Inferencia mediante la pipeline `text-classification` de `transformers` y compatibilidad con Text Embeddings Inference y endpoints.
- No incluye generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe limitada al inglés, idioma del preentrenamiento y del conjunto de datos.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de varianza entre semillas: comparar las cinco ejecuciones de la serie para cuantificar cuánto cambian accuracy y macro F1 por efecto del azar en preentrenamiento y ajuste fino, y decidir cuántas semillas reportar en un artículo.
- Línea base reproducible en investigación de clasificación de texto: al fijar commits, versiones de librerías y hardware, sirve como referencia para validar que una modificación del pipeline de entrenamiento produce diferencias reales y no ruido.
- Enrutado temático de documentación interna: clasificar noticias, boletines o hilos de foro en 20 categorías para dirigirlos a los equipos correspondientes, aceptando la precisión moderada del modelo.
- Filtrado y etiquetado previo de corpus: asignar una categoría aproximada a grandes volúmenes de texto en inglés antes de una revisión humana, reduciendo el coste de anotación.
- Detección de desviaciones en pipelines de datos: usar el modelo como clasificador de referencia y marcar como sospechosos los documentos cuya predicción cambia respecto a ejecuciones anteriores.
- Docencia y formación en ajuste fino: el entrenamiento de 2,5 minutos en una GPU de consumo lo convierte en un ejemplo práctico para enseñar ajuste fino de BERT, gestión de semillas y determinismo.
- Validación de infraestructura de inferencia: probar despliegues con Text Embeddings Inference o endpoints de Hugging Face usando un modelo pequeño y de licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | SetFit/20_newsgroups, test | 0,7079 |
| Macro F1 | SetFit/20_newsgroups, test | 0,6945 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,22 GB. Cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de decenas de milisegundos por muestra. En GPU, cualquier modelo desde una GTX 1650 en adelante es más que suficiente.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc. El entrenamiento documentado se hizo en una RTX 5070 Ti.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference, endpoints de Hugging Face, ONNX Runtime y exportación a otros runtimes de inferencia; también es viable servirlo con TorchServe o FastAPI.
- Latencia y throughput: no disponibles de forma oficial. El entrenamiento completo (4 épocas sobre 20newsgroups) tardó 2,5 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_1-20newsgroups | 109,5 M | 512 | 0,7079 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_1 (base sin ajustar) | 109,5 M | 512 | no disponible (requiere cabeza de clasificación) | Apache 2.0 | Hugging Face |
| bert-base-uncased afinado en 20newsgroups | 109,5 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 2 a 5) | 109,5 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación directa más útil es con las otras cuatro ejecuciones de la misma serie, que comparten arquitectura, datos e hiperparámetros y solo difieren en las semillas; la model card no publica sus métricas.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,7079 y macro F1 de 0,6945 en un problema de 20 clases, insuficiente para decisiones automáticas de alto impacto sin revisión humana.
- Sesgos heredados del preentrenamiento de MultiBERTs y del corpus de grupos de noticias de los años 90, que refleja vocabulario, temas y sesgos de esa época.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas confiadas en textos ambiguos o de dominios alejados del corpus.
- Solo inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será pobre.
- Contexto limitado a 512 tokens con truncado: documentos largos pierden información.
- Sin selección de modelo: se publica el checkpoint de la última época, lo que puede no ser el mejor punto de la curva de validación.
- Reproducibilidad bit a bit condicionada al mismo modelo de GPU, pila de software y revisión del kernel GELU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo no está pensado ni validado para producción.
- El uso previsto declarado es el estudio de variación entre semillas; emplearlo como clasificador de producción exige ajuste y evaluación propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
