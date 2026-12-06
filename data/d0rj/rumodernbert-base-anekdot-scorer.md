# d0rj/RuModernBERT-base-anekdot-scorer

## Resumen

RuModernBERT-base-anekdot-scorer es un modelo de clasificación de texto en ruso desarrollado por el usuario d0rj, consistente en un ajuste fino (fine-tuning) del encoder deepvk/RuModernBERT-base. Su tarea concreta es puntuar chistes en ruso (anekdots) en una escala continua de 0 a 1, estimando la proporción suavizada de votos positivos que los lectores de anekdot.ru habrían otorgado a cada texto. No es un modelo generativo: se trata de un encoder con una cabeza de regresión lineal sobre el token CLS.

El modelo resuelve un problema de regresión de preferencia humana sobre contenido humorístico, un caso de uso poco habitual que combina clasificación de texto con modelado de votos agregados. Con 149 millones de parámetros y una ventana de 512 tokens, es lo bastante pequeño para ejecutarse en hardware de consumo y alcanzar velocidades superiores a 500 textos por segundo en una RTX 5070 Ti, según los datos declarados por el autor.

Su relevancia actual radica en que proporciona una línea base reproducible y medida frente a alternativas (kNN sobre embeddings, modelos grandes como Gemma en modo few-shot y encoders rusos de distinto tamaño) sobre un conjunto de test de 77 310 anekdots. La licencia Apache 2.0 facilita su reutilización, aunque requiere cargar código remoto para la cabeza personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza lineal de regresión sobre CLS |
| Parametros totales | 149 015 041 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado head+tail: primeros 128 + últimos 382 del cuerpo) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB), requiere trust_remote_code |

## Arquitectura y entrenamiento

El modelo parte de deepvk/RuModernBERT-base, un encoder de la familia ModernBERT adaptado al ruso, y le añade una cabeza lineal sobre la representación del token CLS que produce una puntuación escalar. El ajuste fino se realizó sobre el subconjunto textual "anekdots" del dataset d0rj/anekdot, con 618 470 ejemplos de entrenamiento, 77 308 de validación y 77 310 de test. Se usaron 3 épocas, learning rate 2e-5 y semilla 42, publicándose el checkpoint 19328 por ser el mejor en validación.

Una innovación operativa destacable es la estrategia de truncado head+tail para entradas largas: en lugar de recortar solo la cola, conserva los primeros 128 tokens y los últimos 382 del cuerpo, lo que preserva tanto el planteamiento como el remate del chiste, algo relevante en humor donde el desenlace concentra la carga cómica. El modelo expone un método score_texts que aplica esta lógica y ofrece calibración opcional mediante una transformación ajustada sobre el conjunto de validación (calibrated=True). El autor indica compatibilidad verificada con Transformers 5.17.0 y PyTorch 2.11.0.

## Capacidades

- Puntuación de chistes en ruso: devuelve un valor continuo entre 0 y 1 que estima la proporción de votos positivos.
- Regresión calibrada: opción de calibración sobre validación para ajustar la distribución de salidas.
- Procesamiento de textos largos mediante truncado head+tail (hasta 512 tokens efectivos).
- Clasificación por lotes con alto throughput (583 textos/s en RTX 5070 Ti según el autor).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de pensamiento.
- Multilingüe limitado: entrenado y evaluado únicamente en ruso.

## Casos de uso

- Moderación y filtrado de contenido humorístico: usar la puntuación para priorizar o descartar chistes en plataformas de contenido generado por usuarios, aprovechando su throughput de cientos de textos por segundo.
- Sistemas de recomendación de humor: integrar la puntuación como señal de ranking en un feed personalizado, combinándola con embeddings del mismo encoder.
- Evaluación automática de generadores de chistes: emplear el scorer como métrica de calidad para comparar salidas de modelos generativos en ruso sin necesidad de anotación humana continua.
- Investigación en humor computacional: disponer de una línea base medida sobre 77 310 ejemplos para estudiar sesgos y correlaciones entre votos humanos y características textuales.
- Curación de datasets: filtrar corpus de anekdots por puntuación estimada para construir subconjuntos de alta o baja calidad.
- Clasificación por lotes en pipelines de datos: procesar grandes volúmenes de texto ruso en CPU o GPU de consumo gracias a sus 149 millones de parámetros.
- Detección de contenido inapropiado disfrazado de humor: usar la puntuación junto con clasificadores de toxicidad para triaje previo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de d0rj/anekdot (77 310 anekdots). Para Spearman, mayor es mejor; para BCE, MAE y RMSE, menor es mejor. Los valores no están verificados de forma independiente.

| Modelo | k (kNN) | Spearman | BCE | MAE | RMSE | Textos/s |
|---|---:|---:|---:|---:|---:|---:|
| RuModernBERT-base finetuned (esta modelo) | — | 0,4933 | 0,6686 | 0,1343 | 0,1666 | 583,30 |
| USER2-base finetuned · kNN | 83 | 0,4881 | 0,6704 | 0,1360 | 0,1690 | — |
| RuModernBERT-base finetuned · kNN | 193 | 0,4879 | 0,6724 | 0,1368 | 0,1714 | — |
| USER2-base finetuned | — | 0,4847 | 0,6680 | 0,1361 | 0,1658 | 591,40 |
| BERTA finetuned | — | 0,4656 | 0,6716 | 0,1389 | 0,1709 | 1212,65 |
| rubert-large-uncased-sts finetuned | — | 0,4588 | 0,6788 | 0,1433 | 0,1794 | 903,01 |
| rubert-tiny-turbo finetuned | — | 0,4010 | 0,6745 | 0,1433 | 0,1750 | 3096,27 |
| Gemma4-E4B-it (5-shot) | — | 0,2845 | 0,7005 | 0,1629 | 0,2033 | 16,02 |
| Gemma4-E4B-it (zero-shot) | — | 0,1398 | 0,7524 | 0,2035 | 0,2521 | 10,53 |
| Media de train (constante) | — | — | 0,6863 | 0,1598 | 0,1908 | — |

El modelo encabeza el leaderboard del autor, con una mejora de aproximadamente 0,009 puntos de Spearman sobre el siguiente mejor sistema (USER2-base finetuned con kNN). Frente a la constante de la media de entrenamiento, reduce el MAE de 0,1598 a 0,1343 y el RMSE de 0,1908 a 0,1666. La velocidad medida (583 textos/s) es inferior a la de modelos más pequeños como rubert-tiny-turbo (3096 textos/s) pero muy superior a la de Gemma en modo few-shot (16 textos/s).

## Requisitos de hardware

- VRAM estimada: en fp32, unos 0,6 GB de pesos; en fp16/bf16, alrededor de 0,3 GB; el consumo real depende del tamaño de lote y de la longitud de secuencia (512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes moderados; el autor midió throughput en una RTX 5070 Ti.
- Cabe en GPU de consumo: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por la cabeza personalizada); text-embeddings-inference aparece como tag de compatibilidad, aunque la tarea es de clasificación; no se documentan variantes GGUF ni soporte explícito en llama.cpp u Ollama.
- Latencia y throughput: 583,30 textos/s en RTX 5070 Ti según el autor, tras calentamiento; no se publican latencias por petición individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RuModernBERT-base-anekdot-scorer | 149 M | 512 | 0,4933 | Apache 2.0 | Hugging Face |
| USER2-base finetuned | no disponible | no disponible | 0,4847 | no disponible | Hugging Face (deepvk) |
| BERTA finetuned | no disponible | no disponible | 0,4656 | no disponible | Hugging Face |
| rubert-tiny-turbo finetuned | no disponible (modelo tiny) | no disponible | 0,4010 | no disponible | Hugging Face |

La comparación se limita al corpus y la tarea del autor (puntuación de anekdots); los modelos alternativos son encoders rusos de propósito general ajustados específicamente para esta tarea por el propio autor, por lo que los resultados no son extrapolables a otras tareas de clasificación en ruso.

## Limitaciones y advertencias

- Especialización estrecha: solo predice preferencia sobre chistes rusos; no sirve como clasificador general ni como generador.
- Sesgo de la fuente: aprende de los votos de anekdot.ru, por lo que hereda los sesgos demográficos y culturales de esa comunidad.
- Riesgo de alucinación no aplica en sentido generativo, pero la puntuación puede ser poco fiable en textos fuera de distribución (humor de otros géneros, sarcasmo, textos no humorísticos).
- Limitación de contexto: entradas superiores a 512 tokens se truncan con la estrategia head+tail, lo que puede perder información intermedia.
- Solo ruso: no se ha evaluado su comportamiento en otros idiomas.
- Requiere trust_remote_code=True, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Correlación moderada: un Spearman de 0,4933 indica capacidad predictiva limitada; no debe usarse como único criterio en decisiones sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base deepvk/RuModernBERT-base debe verificarse por separado (el autor declara Apache 2.0 para el conjunto).
- Resultados de benchmarks no verificados de forma independiente (verified: false en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0rj/RuModernBERT-base-anekdot-scorer
- Descripción en inglés: https://huggingface.co/d0rj/RuModernBERT-base-anekdot-scorer/blob/main/README.en.md
- Modelo base: https://huggingface.co/deepvk/RuModernBERT-base
- Dataset: https://huggingface.co/datasets/d0rj/anekdot
- Metadatos de entrenamiento: https://huggingface.co/d0rj/RuModernBERT-base-anekdot-scorer/blob/main/training_metadata.json
- Resultados de evaluación: https://huggingface.co/d0rj/RuModernBERT-base-anekdot-scorer/blob/main/evaluation_results.json
- USER2-base (modelo comparado): https://huggingface.co/deepvk/USER2-base
- rubert-tiny-sts-v2 (modelo comparado): https://huggingface.co/sergeyzh/rubert-tiny-sts-v2
- rubert-large-uncased-sts (modelo comparado): https://huggingface.co/sergeyzh/rubert-large-uncased-sts
