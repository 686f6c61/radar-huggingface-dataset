# finetunes/modernbert-seed_7-20newsgroups

## Resumen

`modernbert-seed_7-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al ajustar `answerdotai/ModernBERT-base` sobre el conjunto `SetFit/20_newsgroups`, una tarea de clasificación de noticias en 20 categorías. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos e hiperparámetros que solo difieren en la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas. Esta ejecución concreta usa la semilla 7.

El modelo tiene 149.620.244 parámetros (ModernBERT-base más una cabeza lineal de clasificación de 20 clases), una ventana de contexto de 512 tokens aplicada por truncamiento durante el entrenamiento y un tamaño de repositorio de 0,6 GB en formato safetensors. Su relevancia es metodológica más que de producto: al publicar los logits (`eval_logits.npy`) y las representaciones de la última capa (`eval_embeddings.npy`) de todo el split de test, permite analizar cuánto cambia la predicción de un clasificador ajustado únicamente por la semilla, algo poco documentado en modelos de clasificación pequeños.

Los resultados declarados en el split de test son 0,7260 de accuracy y 0,7175 de macro F1. La ficha se publica el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención de contexto largo y alternancia local/global); cabeza de clasificación lineal de 20 clases |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (el base ModernBERT soporta ventanas mayores, no se indica su uso aquí) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`, un encoder transformer moderno que sustituye el positional encoding clásico por rotary embeddings y combina capas de atención local y global para aumentar la eficiencia en secuencias largas. Sobre ese backbone se añade una cabeza lineal de clasificación para 20 clases, inicializada y entrenada con la semilla 7.

El ajuste se realizó sobre `SetFit/20_newsgroups` en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`, usando el split `train` para entrenar y `test` para evaluar, con truncamiento a 512 tokens, 4 épocas, batch de 8 con 2 acumulaciones (batch efectivo de 16), AdamW con learning rate 5e-05, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18; las versiones de dependencias quedan fijadas en el `uv.lock` del repositorio (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5).

En cuanto a reproducibilidad, se habilitaron algoritmos deterministas y se documenta que la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software. Un detalle técnico relevante: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa también los lotes de evaluación por longitud, de modo que los logits se guardaron en el orden del `LengthGroupedSampler`; el archivo publicado se reordenó al orden del split de test invirtiendo ese sampler con semilla, y su accuracy coincide con la de `metrics.json`. Las versiones posteriores del código de entrenamiento guardan directamente en orden de dataset.

## Capacidades

- Clasificación de texto en inglés en 20 categorías de noticias (jerarquía de grupos de `20newsgroups`: temas como tecnología, ciencia, política, religión, deportes o hardware).
- Salida de logits por clase (20 valores), útil para umbrales, análisis de confianza o calibración.
- Extracción de representaciones: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para cada ejemplo de test, aprovechable para análisis de separabilidad y embeddings de frases cortas.
- Procesamiento de secuencias de hasta 512 tokens, con truncamiento del texto más largo.
- Integración directa con `pipeline("text-classification")` de `transformers` y compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y endpoints.
- No se documenta soporte de tool calling, function calling, uso como agente, multi-step reasoning, modo de razonamiento ni capacidades de visión o audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar los logits y embeddings publicados con los de las otras 19 ejecuciones de la serie para cuantificar la varianza del ajuste fino y estimar intervalos de confianza en métricas de clasificación. Es el uso previsto explícito del autor.
- Enrutamiento de correo y boletines: clasificar mensajes de listas de distribución o buzones compartidos en categorías temáticas para derivar a equipos o etiquetas de CRM, aprovechando que 512 tokens cubren la mayoría de correos truncados.
- Etiquetado de catalogo documental o de titulares: preclasificar artículos de prensa, avisos o fichas en un conjunto fijo de temas para alimentar un buscador o un sistema de recomendación.
- Filtrado y moderación temática: detectar contenido de categorías sensibles (religión, política, armas) con umbrales ajustados sobre los logits, antes de un revisor humano.
- Análisis de opinión y volumen por tema: clasificar miles de mensajes de foros o redes con un modelo de 149 M de parámetros que cabe en una GPU consumer, obteniendo distribuciones por tema a bajo coste.
- Baseline de investigación reproduccible: servir de referencia verificable en experimentos de NLP cuando se necesita un clasificador entrenado con semilla documentada, hardware y versiones fijadas.
- Extracción de embeddings para búsqueda semántica a corta escala: usar la salida del encoder (antes de la cabeza lineal) como representación para similitud entre textos de hasta 512 tokens.
- Docencia y pruebas de pipelines de despliegue: validar integraciones con Text Embeddings Inference o endpoints con un modelo pequeño, de licencia permisiva y entrenamiento documentado en 3,7 minutos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card para el split `test` de `SetFit/20_newsgroups` (métricas no verificadas, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7260 |
| Macro F1 | 0,7175 |
| Dataset / split | SetFit/20_newsgroups / test |
| Tarea | Clasificación de texto (20 clases) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en fp32/bf16: en torno a 1,2 GB de VRAM para los 149,6 M de parámetros en fp32 y unos 0,6 GB en bf16/fp16, más el pico de activaciones para 512 tokens (habitualmente menos de 1,5 GB adicionales con batch pequeño).
- Cabe holgadamente en GPU consumer: cualquier tarjeta con 4 GB o más (RTX 3050, GTX 1660 Super, RTX 4060, RTX 4090, RTX 5070 Ti usada en el entrenamiento) y en CPU para lotes pequeños, con latencias de decenas de milisegundos por ejemplo.
- GPU de centro de datos (A100, H100, L40S): no son necesarias para inferencia; se justifican solo para evaluar conjuntos muy grandes con lotes grandes.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (declarado en tags, `endpoints_compatible`) y exportación a otros runtimes de ONNX/GPU si se necesita latencia menor; no se documenta soporte específico de vLLM, llama.cpp u Ollama, y por ser un encoder de clasificación no es el formato natural de vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia indirecta, el ajuste completo de 4 épocas consumió 3,7 minutos en una RTX 5070 Ti, lo que indica un coste de inferencia muy bajo.
- Disco: 0,6 GB de repositorio, incluidos `eval_logits.npy` y `eval_embeddings.npy`, que no son necesarios para servir el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy 20newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_7-20newsgroups` | 149,6 M | 512 tokens (entrenamiento) | 0,7260 (macro F1 0,7175) | Apache 2.0 | Hugging Face, 0 descargas |
| `answerdotai/ModernBERT-base` | no disponible en esta ficha (base del anterior) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (según el modelo base citado) | Hugging Face |
| Otras 19 ejecuciones de la misma serie `finetunes` (semillas distintas) | 149,6 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Clasificadores basados en BERT-base ajustados a 20newsgroups | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible | no disponible |

No se han incluido cifras de terceros porque la información proporcionada solo contiene las métricas de esta ejecución. La comparación útil y verificable dentro de esta ficha es la de las 20 ejecuciones de la serie, que comparten base, datos e hiperparámetros y difieren solo en la semilla.

## Limitaciones y advertencias

- Rendimiento moderado: 0,7260 de accuracy y 0,7175 de macro F1 en 20 clases implican un margen amplio de error; el macro F1 inferior a la accuracy sugiere clases con peor desempeño. Conviene medir por clase antes de usarlo en producción.
- Sin selección de modelo ni validación: se publica el checkpoint de la última época, sin búsqueda de hiperparámetros ni conjunto de validación documentado; no hay garantía de que 4 épocas y lr 5e-05 sean el óptimo para esta tarea.
- Truncamiento a 512 tokens: los documentos más largos pierden información; los mensajes de `20newsgroups` pueden superar esa longitud.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas; su uso multilingüe no está soportado.
- Dominio estrecho: es un clasificador de 20 temas de noticias de los años 90; el vocabulario y la distribución temática no reflejan textos actuales ni otras taxonomías. No generaliza a etiquetas fuera de su conjunto.
- No es un modelo generativo: no puede responder preguntas ni razonar; cualquier uso debe ser de clasificación o extracción de embeddings.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de asignar una clase con alta confianza a entradas fuera de distribución; se recomienda calibración y umbral de rechazo sobre los logits.
- Sesgos de los datos: `20newsgroups` contiene sesgos de género, religión, origen y política propios de foros de la época; el clasificador puede amplificarlos al etiquetar.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales, pero el modelo base y el dataset tienen sus propias condiciones que deben respetarse.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software (CUDA 13.2, cuDNN 92801, `torch` 2.16.0, `transformers` 5.27.1).
- Orden de los archivos `.npy`: `eval_logits.npy` está en orden del split de test tras invertir el `LengthGroupedSampler`; no debe asumirse ese orden en ejecuciones propias con versiones distintas del código.
- Ficha con poca tracción: 0 descargas y 0 likes, métricas marcadas como no verificadas por el autor. No procede tratarlo como modelo validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_7-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código, configuración y `uv.lock` de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_7-20newsgroups/tree/main/training)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
