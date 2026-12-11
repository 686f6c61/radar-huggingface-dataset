# mg37121/ruroberta-nli-wanli-v2

## Resumen

ruroberta-nli-wanli-v2 es un modelo de clasificación de texto en ruso obtenido por ajuste fino (fine-tuning) del modelo base ai-forever/ruRoberta-large, publicado por el usuario mg37121 en Hugging Face. Su propósito, a juzgar por el nombre, es la inferencia de relación textual (NLI, Natural Language Inference) entrenada sobre el corpus WANLI, aunque la model card no lo confirma explícitamente: el autor indica "unknown dataset" en la descripción del conjunto de entrenamiento.

El modelo cuenta con 355.362.819 parámetros en formato safetensors (aproximadamente 355 millones), lo que corresponde a la variante large de la arquitectura RoBERTa adaptada al ruso. Se distribuye como un repositorio de 1,4 GB bajo la librería transformers y la pipeline text-classification, e incluye la etiqueta generated_from_trainer, lo que indica que fue producido con el Trainer de Hugging Face y su model card se generó de forma automática.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación con escasa documentación, cero descargas y cero likes en el momento de la consulta, y sin resultados declarados en el model-index. Resulta útil como ejemplo de ajuste fino de ruRoberta-large para NLI en ruso, pero su adopción en producción exigiría validación adicional por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder-only), base ai-forever/ruRoberta-large |
| Parámetros totales | 355.362.819 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no declarada por el autor) |
| Idiomas soportados | no disponible (por el modelo base y el nombre, orientado a ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de sberbank-ai/ruRoberta-large, un encoder RoBERTa adaptado al ruso. Al tratarse de una tarea de clasificación de texto, la cabeza de modelado original se sustituye por una cabeza de clasificación (probablemente de tres clases si la tarea es NLI: implicación, contradicción y neutralidad), aunque la model card no detalla la configuración exacta de la cabeza ni el número de etiquetas.

El entrenamiento se realizó con el Trainer de Hugging Face durante 3 épocas, con learning rate 1e-05, batch de entrenamiento de 16, batch de evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 % de los pasos y precisión mixta nativa (AMP). El conjunto de datos no se especifica ("unknown dataset") y no se documenta la composición del corpus ni si hubo etapas de RLHF o DPO, algo por otra parte impropio de un encoder de clasificación. No se declaran innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta a un par o fragmento de texto, presumiblemente en una tarea de inferencia de relación textual (NLI).
- Razonamiento sobre relaciones semánticas: por el nombre y el corpus WANLI, cabría esperar capacidad para distinguir implicación, contradicción y neutralidad, aunque no está confirmado en la documentación.
- Procesamiento de ruso: hereda del modelo base ruRoberta-large la competencia lingüística en ruso.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso: carece de capacidad generativa.
- Capacidades multilingües: no disponibles; el modelo base está orientado al ruso.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Detección de contradicciones en documentación: usar el modelo para clasificar pares de frases y detectar inconsistencias entre secciones de un mismo documento en ruso, aprovechando su entrenamiento orientado a NLI.
- Verificación de hechos en pipelines de curación de datos: integrar el clasificador como filtro para descartar pares de afirmaciones contradictorias en conjuntos de datos rusos antes de usarlos en otros entrenamientos.
- Enrutamiento de consultas en atención al cliente: clasificar si la consulta del usuario implica una petición, una queja o una consulta neutral respecto a una respuesta de referencia, para dirigir el ticket al equipo adecuado.
- Moderación de contenido asistida: comparar mensajes de usuario con políticas internas y señalar posibles contradicciones o implicaciones problemáticas, siempre con revisión humana.
- Evaluación de paráfrasis y equivalencia semántica: usar la salida del clasificador como señal auxiliar para puntuar la similitud lógica entre pares de frases en tareas de anotación.
- Investigación académica en NLI para ruso: servir como punto de partida o línea base en experimentos de inferencia textual, dado que es un fine-tuning reproducible con hiperparámetros documentados.
- Filtrado en sistemas de recuperación aumentada (RAG): comprobar si el pasaje recuperado implica o contradice la pregunta del usuario antes de pasarlo a un modelo generador.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,4055 |
| Accuracy | 0,8507 |
| F1 macro | 0,8421 |

El model-index del repositorio no contiene resultados adicionales. No se han publicado resultados en benchmarks estándar (MMLU, GLUE, RussianSuperGLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,4 GB solo para pesos, más overhead de activaciones; en la práctica, entre 2 y 3 GB con batch pequeño.
- VRAM estimada en FP16/BF16: alrededor de 0,7 GB para pesos, con margen para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante).
- Opciones de despliegue: transformers con pipeline text-classification, Text Embeddings Inference (el repo incluye la etiqueta text-embeddings-inference y endpoints_compatible), y exportación a ONNX si se requiere. No se declara soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruroberta-nli-wanli-v2 | 355 M | no disponible | Clasificación / NLI en ruso | no disponible | Hugging Face |
| sberbank-ai/ruRoberta-large (base) | ~355 M | no disponible | Modelo base encoder ruso | no disponible en la información | Hugging Face |
| Modelos NLI rusos de referencia (p. ej. RuNLI, DeepPavlov) | variable | no disponible | NLI en ruso | variable | Hugging Face / repositorios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: la model card está generada automáticamente y no describe el conjunto de datos, las etiquetas ni el uso previsto, lo que impide conocer con certeza la tarea exacta.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor antes de cualquier despliegue en producción.
- Sin resultados en el model-index: los únicos datos son las métricas de evaluación del autor (accuracy 0,8507, F1 macro 0,8421) sobre un conjunto no identificado, por lo que no son comparables con benchmarks públicos.
- Riesgo de sobreajuste o inestabilidad: el historial de entrenamiento muestra oscilaciones notables en accuracy y F1 a lo largo de las épocas, con un pico de F1 macro en el paso 2000 y valores intermedios dispares.
- Sesgos: no documentados; al derivar de ruRoberta-large, podría heredar sesgos del corpus ruso de entrenamiento del modelo base.
- Riesgo de alucinación: bajo en sentido generativo (es un clasificador), pero puede producir clasificaciones erróneas o sobreconfiadas en dominios distintos al de entrenamiento.
- Limitaciones de idioma: presumiblemente limitado al ruso; no se declara soporte multilingüe.
- Advertencia de producción: al no haber descargas ni validación comunitaria, se recomienda evaluar el modelo en el dominio objetivo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mg37121/ruroberta-nli-wanli-v2
- Modelo base: https://huggingface.co/sberbank-ai/ruRoberta-large
- Modelo base alternativo citado en tags: https://huggingface.co/ai-forever/ruRoberta-large
- Paper de WANLI (referencia del corpus indicado en el nombre): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
