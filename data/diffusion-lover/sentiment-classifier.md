# diffusion-lover/sentiment-classifier

## Resumen

`sentiment-classifier` es un modelo de clasificación de texto obtenido mediante fine-tuning de `google-bert/bert-base-cased`, publicado en Hugging Face por el usuario `diffusion-lover` el 23 de agosto de 2024. El modelo resuelve la tarea genérica de clasificación de sentimiento, aunque la model card no especifica el conjunto de datos de entrenamiento ni las etiquetas concretas que predice. Se trata, por tanto, de un experimento de ajuste fino más que de un modelo de producción documentado.

Arquitectónicamente es un transformer encoder de tipo BERT en su variante cased (sensible a mayúsculas y minúsculas), con 108.311.810 parámetros totales según los pesos en safetensors, lo que coincide con la configuración estándar de BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). La longitud de contexto heredada del modelo base es de 512 tokens.

Su relevancia práctica es limitada: apenas 75 descargas, cero likes, una única época de entrenamiento y una precisión de validación declarada del 0,48, que sugiere un ajuste todavía incompleto. Resulta útil como ejemplo reproducible de pipeline `Trainer` de Transformers o como punto de partida para reentrenar con datos propios, pero no como clasificador fiable listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, variante cased) |
| Parametros totales | 108.311.810 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (heredada de bert-base-cased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,0 GB, incluye checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `bert-base-cased`, un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y vocabulario cased de aproximadamente 28.996 tokens. Sobre la representación del token `[CLS]` se sitúa una cabeza de clasificación, cuyo número de etiquetas no se documenta en la model card.

El entrenamiento se realizó con el `Trainer` de Transformers durante una sola época, con `learning_rate` 5e-05, `train_batch_size` 8, `eval_batch_size` 8, semilla 42, optimizador AdamW fused, scheduler lineal y 25 pasos totales. El conjunto de datos es desconocido ("unknown dataset" según la propia model card). No se documenta ninguna innovación técnica: no hay RLHF, DPO, decodificación especulativa ni atención lineal; es un ajuste supervisado convencional de clasificación.

## Capacidades

- Clasificación de texto por secuencia completa (pipeline `text-classification`), presumiblemente sentimiento positivo/negativo, aunque las etiquetas no están documentadas.
- Razonamiento semántico limitado al encoder de BERT-base; no genera texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base está entrenado principalmente en inglés.
- Sin modo thinking, visión ni audio.
- Compatible con `endpoints_compatible` según los tags del repositorio, lo que permite desplegarlo en Hugging Face Inference Endpoints.

## Casos de uso

- Clasificación de sentimiento en reseñas o tuits en inglés: el modelo puede etiquetar secuencias de hasta 512 tokens, aunque la precisión declarada de 0,48 hace recomendable validar con datos propios antes de usarlo.
- Filtrado de comentarios en foros o secciones de noticias: como clasificador binario rápido en CPU, sirve para prefiltrar grandes volúmenes antes de una revisión humana.
- Análisis de encuestas de satisfacción (NPS, CSAT): útil para agregar respuestas abiertas cortas en inglés, siempre que se reentrene o evalúe con el dominio concreto.
- Base para experimentos académicos: sirve como punto de partida reproducible para comparar estrategias de fine-tuning de BERT en tareas de sentimiento.
- Prototipado de pipelines de NLP: integrable en `transformers.pipeline("text-classification")` para demos rápidas en notebooks o APIs internas.
- Etiquetado asistido (active learning): puede generar etiquetas preliminares que un anotador humano corrige, reduciendo el coste inicial de creación de un dataset.
- Moderación de contenido ligera: como primera capa de un sistema de moderación en inglés, combinado con reglas y modelos más grandes.

## Benchmarks y rendimiento

La model card declara un `model-index` vacío (`results: []`), por lo que no hay benchmarks publicados (MMLU, GLUE, SST-2, etc.). El único dato de rendimiento disponible es el de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss | 0,7486 |
| Accuracy (validacion) | 0,48 |
| Epocas | 1 |
| Pasos totales | 25 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos (108 M parametros × 4 bytes), más activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16/bf16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPUs consumer e integradas; también corre en CPU con latencias de milisegundos por secuencia corta.
- Opciones de despliegue: `transformers` (pipeline nativo), Hugging Face Inference Endpoints, ONNX Runtime, TorchScript, y exportación a GGUF mediante `llama.cpp` no está soportada de forma nativa para BERT.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera un throughput alto en GPU (miles de secuencias por segundo en batch) y decenas por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion-lover/sentiment-classifier | 108 M | 512 | Clasificacion de sentimiento | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 | Clasificacion de sentimiento (SST-2) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 514 | Sentimiento en redes sociales | MIT | Hugging Face |
| google-bert/bert-base-cased (base) | 108 M | 512 | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |

Frente a alternativas consolidadas como DistilBERT SST-2 o RoBERTa Twitter, este modelo carece de documentación sobre el dataset y de métricas publicadas, lo que dificulta una comparación rigurosa de rendimiento. Su ventaja es la licencia permisiva y el tamaño reducido; su desventaja, la falta de validación y la baja precisión declarada.

## Limitaciones y advertencias

- Precisión de validación de 0,48, lo que indica un ajuste insuficiente (una sola época, 25 pasos) y un rendimiento cercano al azar en clasificación binaria.
- Dataset de entrenamiento desconocido: no se puede evaluar el sesgo ni la distribución de las etiquetas.
- Etiquetas de salida no documentadas: la model card no especifica cuántas clases ni sus nombres.
- Riesgo elevado de alucinación en el sentido de predicciones erróneas o poco calibradas, dado el escaso entrenamiento.
- Idiomas no documentados; probablemente limitado al inglés por el modelo base.
- Contexto máximo de 512 tokens, insuficiente para documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación hace desaconsejable su uso en producción sin reentrenamiento y evaluación.
- Repo de 3,0 GB con checkpoints intermedios: conviene descargar solo los pesos finales.
- No apto para tareas generativas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diffusion-lover/sentiment-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Documentación de Transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Repositorio de Transformers: https://github.com/huggingface/transformers
