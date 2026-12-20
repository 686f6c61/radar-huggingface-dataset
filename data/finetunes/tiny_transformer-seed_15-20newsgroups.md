# finetunes/tiny_transformer-seed_15-20newsgroups

## Resumen

`tiny_transformer-seed_15-20newsgroups` es un clasificador de texto basado en un transformer encoder pequeño entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificación de noticias en 20 categorías. El modelo tiene 9.529.876 parámetros y una arquitectura minimalista: embedding de tokens, embedding posicional aprendido, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificación.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria y que se publican para estudiar multiplicidad predictiva, es decir, cuánto varían las predicciones entre modelos entrenados con el mismo procedimiento pero distinta inicialización y orden de datos. El modelo se entrenó en 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso de estudio reproducible más que en un modelo de propósito general.

Su relevancia es metodológica: permite analizar la variabilidad de predicciones y calibrar incertidumbre en clasificación de texto con un coste computacional mínimo, y sirve como referencia para comparar estrategias de entrenamiento o de selección de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental con `d_model` de 256, 4 cabezas de atención, FFN de 1024 y normalización previa a cada subcapa (pre-LayerNorm). La entrada se construye con un embedding de tokens y un embedding posicional aprendido; tras las dos capas de encoder se aplica mean pooling sobre la secuencia y una capa lineal que proyecta a las 20 clases del dataset. El tokenizador es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` (solo el tokenizador, no los pesos).

El entrenamiento se realizó sobre el split `train` de `SetFit/20_newsgroups` con `max_length` 512, 20 épocas, tamaño de lote 32, AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente 1,0 y precisión fp32. No hubo selección de modelo: se publica el modelo resultante de la última época. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 15. El entrenamiento completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en 20 categorías de noticias (tarea `text-classification`).
- Generación de logits por ejemplo, almacenados en `eval_logits.npy` en el orden del split `test`.
- Procesamiento de textos en inglés con truncado a 512 tokens.
- Inferencia determinista y reproducible en el mismo entorno de hardware y software.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones de la serie para medir cuánto cambian las predicciones entre modelos con el mismo procedimiento de entrenamiento.
- Calibración de incertidumbre: usar la dispersión de logits entre semillas como señal de confianza en clasificación de noticias, útil para decidir cuándo derivar a revisión humana.
- Línea base de clasificación de texto: referencia rápida y de bajo coste (2,7 minutos de entrenamiento) para comparar contra modelos preentrenados ajustados o arquitecturas más grandes en 20newsgroups.
- Docencia y experimentación: ejemplo didáctico de un transformer encoder completo implementado desde cero, con código de entrenamiento, configuración y semillas documentadas.
- Validación de pipelines de reproducibilidad: verificar que un entorno de entrenamiento reproduce exactamente los pesos y métricas publicados en la misma GPU y stack de software.
- Filtrado de contenidos en inglés: clasificación aproximada de documentos en las 20 categorías de 20newsgroups en entornos con recursos muy limitados, aceptando una precisión moderada (0,558 de accuracy).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5580 |
| Macro F1 | 0,5497 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,5 millones de parámetros en fp32 los pesos ocupan aproximadamente 38 MB, más activaciones para secuencias de hasta 512 tokens, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el entrenamiento completo tardó 2,7 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_15-20newsgroups | 9,5 M | 512 | 0,558 | MIT | Hugging Face |
| Otras semillas de la serie (seeds 0-19) | 9,5 M | 512 | no disponible | MIT | Hugging Face |
| Modelos preentrenados ajustados (p. ej. BERT-base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la única comparación directa posible es con las otras 19 ejecuciones de la misma serie, que difieren solo en la semilla.

## Limitaciones y advertencias

- Precisión moderada: accuracy de 0,558 y macro F1 de 0,5497 en 20 clases, lejos de un clasificador ajustado sobre un modelo preentrenado.
- Solo inglés: el tokenizador y los datos son en inglés; no hay soporte para otros idiomas.
- Contexto limitado a 512 tokens con truncado, lo que descarta información de documentos largos.
- Entrenado solo con 20 épocas y sin selección de modelo; no hay garantía de que la última época sea la mejor.
- Riesgo de sobreajuste al conjunto `SetFit/20_newsgroups` y de sesgos heredados de ese corpus de noticias.
- No es un modelo generativo: no admite instrucciones, diálogo, tool calling ni agentes.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción sin validación previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_15-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
