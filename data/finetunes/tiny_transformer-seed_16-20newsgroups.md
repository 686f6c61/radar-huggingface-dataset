# finetunes/tiny_transformer-seed_16-20newsgroups

## Resumen

`tiny_transformer-seed_16-20newsgroups` es un clasificador de texto de 9,5 millones de parámetros desarrollado por el usuario `finetunes` y entrenado desde cero sobre el conjunto `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias en inglés. No es un modelo de propósito general: es un transformer mínimo, con dos capas de encoder, pensado para un experimento concreto de reproducibilidad y multiplicidad predictiva.

Forma parte de una serie de 20 ejecuciones (semillas 0-19) que solo difieren en la semilla aleatoria, de modo que el autor puede comparar cómo varían las predicciones entre modelos idénticos en arquitectura y datos. El modelo publicado corresponde a la semilla 16 y se distribuye con pesos en safetensors, licencia MIT y soporte únicamente para inglés.

Su relevancia es metodológica más que de rendimiento: ofrece una referencia barata (2,7 minutos de entrenamiento en una RTX 5070 Ti) para estudiar variabilidad entre semillas, calibración y desacuerdo entre modelos en una tarea de clasificación multiclase bien delimitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding de tokens + embedding posicional aprendido, 2 capas de encoder, mean pooling, clasificador lineal) |
| Parametros totales | 9.529.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado con `max_length=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental: `d_model` de 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. Tras las dos capas de encoder aplica mean pooling sobre la secuencia y una capa lineal de clasificación con 20 salidas. El tokenizador es un WordPiece sin mayúsculas tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin reutilizar sus pesos.

El entrenamiento usa `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), split `train` para entrenar y `test` para evaluar, con secuencias truncadas a 512 tokens, 20 épocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normalizaciones), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hay selección de modelo: se publica el estado tras la última época. No se documenta RLHF, DPO ni ajuste por preferencias, ni innovaciones como decodificación especulativa o atención lineal.

La reproducibilidad está documentada de forma explícita: semilla global 16 (Python, NumPy, PyTorch, inicialización, dropout y orden de datos), commit del repositorio `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, algoritmos deterministas activados y versiones fijadas (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0). La igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto multiclase en inglés con 20 etiquetas, correspondientes a las categorías de `20newsgroups`.
- Extracción de logits por ejemplo mediante el método `forward(input_ids, attention_mask)`, lo que permite análisis de confianza y calibración.
- Inferencia por lotes con truncado a 512 tokens.
- Reproducibilidad determinista bajo la configuración documentada.
- No dispone de generación de texto, razonamiento multi-paso, matemáticas, código, visión ni audio.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingüe: únicamente inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando las 20 semillas de la serie se pueden medir tasas de desacuerdo entre modelos con la misma arquitectura y datos, usando `eval_logits.npy` para comparar predicciones ejemplo a ejemplo.
- Análisis de calibración y confianza: los logits por ejemplo permiten ajustar temperatura o calcular métricas de calibración (ECE) en el split de test sin necesidad de reentrenar.
- Línea base de clasificación de noticias: para prototipos de enrutado de textos en 20 categorías, el modelo sirve como referencia mínima frente a la cual medir mejoras de modelos preentrenados.
- Docencia y experimentación con transformers: con 2 capas y 9,5 millones de parámetros, es adecuado para ilustrar el flujo completo de tokenización, encoder, pooling y cabeza de clasificación en un entorno de recursos limitados.
- Pruebas de infraestructura de despliegue: por su tamaño reducido permite validar pipelines de inferencia (servidores, contenedores, cuantización) antes de pasar a modelos mayores.
- Investigación sobre sensibilidad a hiperparámetros: al estar documentados semilla, commits y versiones exactas, sirve como punto de partida reproducible para variar learning rate, épocas o tamaño de batch y aislar el efecto.
- Detección de conjuntos de datos duplicados o fugas: comparando los logits de esta semilla con los de otras se pueden identificar ejemplos inestables o ambiguos del corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5558 |
| Macro F1 | 0,5477 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 9,5 millones de parámetros (aproximadamente 38 MB de pesos) más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil de gama media; también es viable en CPU.
- Opciones de despliegue: el modelo se carga con PyTorch y `transformers` mediante la clase `TinyTransformerClassifier` incluida en el repositorio (`training/models/tiny_transformer_text_classification/model.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Como referencia, el entrenamiento completo de 20 épocas tardó 2,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_16-20newsgroups | 9,5 M | 512 tokens | Accuracy 0,5558; macro F1 0,5477 | MIT | Hugging Face |
| Otras semillas de la misma serie (0-19) | 9,5 M | 512 tokens | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Modelos preentrenados tipo BERT base ajustados a 20newsgroups | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La comparación cuantitativa con alternativas preentrenadas no está disponible en la información proporcionada; el único contraste documentado es interno a la serie de 20 semillas.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5558 y macro F1 de 0,5477 en 20 clases, lejos de lo esperable en clasificadores basados en modelos preentrenados.
- Entrenado desde cero con solo 2 capas y 256 dimensiones: capacidad representacional limitada y sin conocimiento previo del lenguaje.
- Solo inglés; cualquier texto en otro idioma queda fuera de su dominio.
- Truncado a 512 tokens: los documentos más largos pierden información.
- Riesgo de sobreajuste al conjunto de entrenamiento: se publica el modelo de la última época sin selección ni validación.
- Sesgos: al derivar del corpus `20newsgroups`, puede heredar sesgos temáticos y de vocabulario propios de los grupos de noticias de los años noventa.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con confianza alta; conviene calibrar con los logits.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- Advertencia de producción: no está pensado como clasificador de producción; su finalidad es el estudio de variabilidad entre semillas y la reproducibilidad experimental.
- Los resultados del model-index están marcados como no verificados (`verified: false`).
- La igualdad bit a bit solo se garantiza en la misma GPU y pila de software documentadas; en otro hardware puede haber diferencias numéricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_16-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
