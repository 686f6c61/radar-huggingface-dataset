# finetunes/modernbert-seed_16-20newsgroups

## Resumen

`modernbert-seed_16-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificación de noticias en 20 categorías. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, la semilla 16), con el objetivo explícito de estudiar la variación entre semillas.

Se trata de un encoder transformer de 149.620.244 parámetros con ventana de contexto de 512 tokens efectivos durante el entrenamiento (con truncado). El repositorio incluye artefactos de evaluación poco habituales: `eval_logits.npy` con las salidas para cada ejemplo del split de test y `eval_embeddings.npy` en float16 con la entrada de la capa lineal final, lo que facilita análisis de calibración, ensembles o estudios de varianza.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para medir cuánto varía un ajuste fino de clasificación según la semilla, y como punto de partida para comparar arquitecturas encoder modernas (ModernBERT) frente a baselines clásicos en 20 Newsgroups. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de contexto largo y RoPE); base `answerdotai/ModernBERT-base` con cabeza de clasificación lineal sobre 20 clases |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens efectivos (max_length 512 con truncado durante el entrenamiento); el modelo base soporta contextos más largos, no disponible el valor exacto en esta ficha |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas estándar de transformers/ONNX, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-base al que se ha añadido una cabeza de clasificación lineal para 20 clases. El ajuste fino se realizó sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) y se evaluó sobre `test`, con `max_length` de 512 tokens y truncado. El entrenamiento duró 4 épocas con batch 8 y acumulación de gradientes de 2 (batch efectivo 16), optimizador AdamW con learning rate 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint de la última época. El tiempo total de entrenamiento fue de 3,7 minutos.

La reproducibilidad está documentada con detalle: semilla de ajuste fino 16 (inicialización de la cabeza clasificadora, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 sobre Linux, y versiones exactas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software. El código completo de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio. Un detalle técnico relevante: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa también los lotes de evaluación por longitud, por lo que los logits publicados se reordenaron al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; la exactitud recalculada coincide con la de `metrics.json`.

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas de noticias (grupos de Usenet).
- Generación de logits por clase y de embeddings de la penúltima capa (entrada de la capa lineal final), publicados para todo el split de test.
- Integración directa con `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference (`text-embeddings-inference` aparece en los tags) y con endpoints compatibles.
- No es un modelo generativo: no produce texto libre, no hace razonamiento multi-paso, no soporta tool calling ni function calling y no tiene modo de pensamiento ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés, según el campo `language`.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de 20 ejecuciones con idénticos datos e hiperparámetros; comparando métricas y logits entre semillas se cuantifica cuánta varianza introduce la inicialización y el orden de datos en un ajuste fino de clasificación.
- Ensemble de clasificadores: los logits de esta ejecución pueden promediarse con los de las otras 19 semillas para reducir la varianza de predicción en tareas de clasificación de noticias.
- Análisis de calibración y temperaturas: al publicarse `eval_logits.npy` para todo el test, se puede ajustar una temperatura o aplicar técnicas de calibración (temperatura scaling, Platt) y medir el efecto sobre la fiabilidad de las probabilidades.
- Detección de duplicados y agrupación de documentos: los embeddings de `eval_embeddings.npy` (float16) permiten construir índices vectoriales para búsqueda semántica o clustering sobre el corpus de 20 Newsgroups.
- Clasificación de contenido en pipelines de ingestión de noticias: el modelo puede etiquetar artículos en las 20 categorías con un coste de inferencia bajo (encoder de 150 M de parámetros, 512 tokens), adecuado para procesos por lotes en CPU o GPU modestas.
- Filtrado previo en sistemas de moderación o enrutamiento de soporte: como primera capa de clasificación (por ejemplo, separar consultas en áreas temáticas) antes de pasar a un LLM generativo más caro.
- Investigación sobre eficiencia de encoders: sirve como baseline reproducible para comparar ModernBERT con BERT-base o RoBERTa-base en la misma tarea y mismo protocolo de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero) sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7242 |
| Macro F1 | 0.7156 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K u otras). Tampoco se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en fp32 (pesos de ~150 M de parámetros), ~0,3 GB en fp16/bf16 y menos en cuantización de 8 bits o 4 bits mediante herramientas estándar; no se documentan cifras exactas en la ficha del autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3060, RTX 4090 y, en servidor, A100 o H100; también es viable en CPU para carga por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; incluso en CPU la inferencia por lotes es razonable para 512 tokens.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (por el tag `text-embeddings-inference`), endpoints compatibles, y exportación a ONNX o cuantización con herramientas estándar no documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato temporal es el tiempo de entrenamiento (3,7 minutos en una RTX 5070 Ti).
- Hardware de referencia del autor: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en 20 Newsgroups |
|---|---|---|---|---|---|
| `modernbert-seed_16-20newsgroups` (este) | 149,6 M | 512 tokens (entrenamiento) | Apache 2.0 | Hugging Face, 0 descargas | Accuracy 0.7242, macro F1 0.7156 (test) |
| `answerdotai/ModernBERT-base` (modelo base) | ~149 M | Contexto largo (no disponible el valor exacto en esta ficha) | Apache 2.0 | Hugging Face | No disponible |
| BERT-base / RoBERTa-base | ~110-125 M | 512 tokens | Apache 2.0 / MIT según variante | Hugging Face | No disponible (no hay datos comparativos en la información proporcionada) |

No hay más comparaciones cuantitativas disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: solo clasifica en las 20 categorías de 20 Newsgroups; fuera de ese dominio su precisión no está caracterizada y no debe asumirse.
- Solo inglés: el campo `language` es `en`; no hay garantía de comportamiento en otros idiomas.
- Contexto efectivo de 512 tokens con truncado: documentos más largos pierden información; para textos extensos hay que trocear y agregar predicciones.
- Riesgo de sesgo y alucinación: al ser un clasificador, no alucina texto, pero puede heredar sesgos del corpus 20 Newsgroups (textos de los años 90, temas controvertidos, desequilibrio entre clases), lo que puede sesgar la distribución de predicciones.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor en validación; las métricas podrían no ser representativas del mejor rendimiento alcanzable con esta configuración.
- Varianza por semilla: es una de 20 ejecuciones; su accuracy (0.7242) debe interpretarse junto con la variabilidad de las otras semillas, no como el resultado canónico del modelo base.
- Determinismo limitado: la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y versiones exactas de librerías.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con obligación de conservar el aviso de licencia; el modelo base también es Apache 2.0, por lo que no hay conflicto.
- Los artefactos `eval_logits.npy` y `eval_embeddings.npy` dependen del orden del split de test y de la versión de `transformers` (5.27.1); reutilizarlos con otra versión puede desalinearlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_16-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
