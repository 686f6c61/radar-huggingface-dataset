# Hooshaai/bert-decay-linear-attention-sst2

## Resumen

`Hooshaai/bert-decay-linear-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (110 M de parámetros), en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `decay_linear_attention` de la librería NeuralOps. El objetivo es validar experimentalmente si una atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²)) puede destilarse hasta un rendimiento razonable en tareas de comprensión de lenguaje, en concreto la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento).

El modelo se entrenó con el protocolo de destilación por representaciones cacheadas de NeuralOps (alineamiento de subespacios ocultos en una primera etapa y KL sobre logits más entropía cruzada de tarea en la segunda), ejecutado en una única NVIDIA GeForce RTX 3090 de 24 GB durante 48,2 segundos y 90 pasos de optimización. El resultado es un estudiante que alcanza un 68,58 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased` y al 52,98 % del estudiante antes de la destilación.

Su relevancia es fundamentalmente metodológica: demuestra un flujo de trabajo reproducible para sustituir atención cuadrática por variantes lineales con decaimiento en modelos BERT preentrenados, publicando únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB) en lugar del modelo completo. No es un modelo listo para producción: es un artefacto de investigación con una caída de 23 puntos porcentuales respecto al profesor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `decay_linear_attention` (subcuadrática) en las 12 capas |
| Parámetros totales | 110 M (base `bert-base-uncased`); los pesos publicados en el repo son solo de atención y cabeza de clasificación |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | FP16 para los pesos de atención publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere código remoto (`trust_remote_code=True`) para reconstruir el modelo sobre `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un encoder transformer de 12 capas y 110 M de parámetros, y reemplaza en todas las capas la atención multi-cabeza softmax estándar por `decay_linear_attention`, un mecanismo de atención lineal con decaimiento que reduce la complejidad operativa de O(N²) a O(N) u O(N log N) según la implementación. Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el Hub; el repositorio solo distribuye los parámetros de atención entrenados y el adaptador de clasificación (`attention_weights.safetensors`, FP16, ~55 MB), lo que explica que el tamaño del repo sea de 0,5 GB pese a no contener el modelo completo.

El entrenamiento siguió el protocolo de destilación por representaciones cacheadas de NeuralOps, con dos etapas: alineamiento de subespacios ocultos (Stage 1) y combinación de KL sobre logits del profesor con entropía cruzada de la tarea (Stage 2). Se ejecutó en una RTX 3090 de 24 GB con 90 pasos de optimización, 48,2 segundos de duración, un throughput efectivo de 15 287,6 tokens/s y un pico de VRAM de 13 512 MB, sin asignación de VRAM para el profesor gracias al cacheado offline de representaciones. No se documentan el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/SST-2, ni detalles de regularización o hiperparámetros.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de 2 clases (0 = negativo, 1 = positivo).
- Inferencia sobre secuencias tokenizadas con el tokenizador de `bert-base-uncased`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert` con `attention_type="decay_linear_attention"`) o mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Atención subcuadrática que, en teoría, permite escalar a secuencias más largas que la atención cuadrática con menor coste computacional.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación en atención subcuadrática: servir como punto de partida reproducible para comparar mecanismos de atención lineal con decaimiento frente a softmax en tareas GLUE, cargando el checkpoint y midiendo accuracy y latencia en SST-2.
- Análisis de sentimiento en reseñas de productos o comentarios en inglés: el modelo clasifica polaridad binaria en una sola pasada; su accuracy del 68,58 % lo hace adecuado solo para prototipos o para estudios comparativos, no para decisiones de negocio.
- Docencia y formación: ejemplo práctico de destilación de conocimiento con cacheado offline de representaciones, útil para explicar cómo se sustituye un bloque de atención en un transformer preentrenado sin reentrenar desde cero.
- Benchmarking de eficiencia: medir throughput y VRAM de una atención O(N) frente a O(N²) en la misma arquitectura base, usando el protocolo de 90 pasos y 15 287,6 tokens/s como referencia reproducible en una RTX 3090.
- Pruebas de integración de la librería NeuralOps: validar el flujo `load_pretrained_bert` y la carga de pesos modulares (`attention_weights.safetensors`) en pipelines propios antes de adoptar la librería en otros modelos.
- Generación de datasets etiquetados de baja confianza: usar las predicciones como etiquetas preliminares en corpus grandes en inglés, con revisión humana posterior dado el margen de error del 31,42 %.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,98 % | 68,58 % | +15,60 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,6326 | Convergió |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos más activaciones; el pico de entrenamiento documentado fue de 13 512 MB en una RTX 3090 de 24 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento o destilación, una RTX 3090 de 24 GB o superior (A100, H100) según el tamaño de lote.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 15 287,6 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-decay-linear-attention-sst2` | 110 M (base) | No disponible | 68,58 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| Modelos BERT afinados en SST-2 (p. ej. `textattack/bert-base-uncased-SST-2`) | 110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor y a la categoría general de BERT afinado en SST-2; no se dispone de datos de otros mecanismos de atención lineal para comparar directamente.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: 68,58 % frente a 91,63 % en SST-2, una caída de 23,05 puntos porcentuales; no es apto para producción sin un afinado adicional.
- Entropía cruzada de validación de 0,6326 frente a 0,2428 del profesor, lo que indica probabilidades mal calibradas.
- Solo inglés y solo clasificación binaria de sentimiento; no admite otras tareas sin reentrenar la cabeza.
- Requiere `trust_remote_code=True` y la librería NeuralOps para reconstruir el modelo, lo que añade una dependencia de código de terceros y riesgo de ejecución de código remoto.
- Los pesos publicados son solo de atención y cabeza de clasificación; el modelo base se descarga en tiempo de carga, por lo que el repositorio no es autocontenido.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Sesgos: no se documentan análisis de sesgo; al heredar el preentrenamiento de `bert-base-uncased` y entrenarse solo en SST-2, es probable que arrastre sesgos del corpus de reseñas de películas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2.
- Entrenamiento muy corto (90 pasos, 48,2 segundos) y sin datos de tokens ni composición del dataset; la reproducibilidad depende del protocolo de NeuralOps, no documentado en detalle en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-decay-linear-attention-sst2
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
