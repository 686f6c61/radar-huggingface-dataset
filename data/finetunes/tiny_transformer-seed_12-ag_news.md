# finetunes/tiny_transformer-seed_12-ag_news

## Resumen

`tiny_transformer-seed_12-ag_news` es un clasificador de texto de 9,5 millones de parámetros desarrollado por el usuario `finetunes` y entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en inglés clasificadas en cuatro categorías (World, Sports, Business, Sci/Tech). El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar la multiplicidad predictiva, es decir, la variabilidad de las predicciones entre modelos entrenados con los mismos datos pero distinta inicialización.

Arquitectura de transformer encoder elemental con embeddings de tokens y posicionales aprendidos, dos capas encoder, pooling por media y una capa lineal de clasificación. La longitud máxima de entrada es de 128 tokens. Es un modelo de investigación y reproducibilidad, no un modelo de propósito general: no genera texto ni soporta conversación, únicamente asigna una de cuatro etiquetas a una secuencia de entrada.

Su relevancia es metodológica: permite analizar cómo pequeñas diferencias de semilla afectan a las predicciones individuales en una tarea de clasificación bien delimitada, con código de entrenamiento reproducible y logits de test publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer encoder compacta: embedding de tokens más embedding posicional aprendido, dos capas de encoder con `d_model` de 256, 4 cabezas de atención, FFN de 1024 y dropout de 0,1. Tras las capas se aplica pooling por media sobre la secuencia y una capa lineal que proyecta a las 4 clases de `ag_news`. El tokenizador es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizó desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) durante 5 épocas, con batch de 64, AdamW con learning rate 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 12. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de texto en inglés en 4 categorías (World, Sports, Business, Sci/Tech) sobre noticias de `ag_news`.
- Inferencia directa sobre secuencias de hasta 128 tokens con truncado.
- Producción de logits por clase, lo que permite análisis de confianza y estudio de multiplicidad predictiva.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las 20 ejecuciones (semillas 0 a 19) sobre el mismo conjunto de test para medir cuántas predicciones cambian entre semillas y cuantificar la incertidumbre del modelo.
- Análisis de robustez de clasificadores de noticias: usar el modelo como referencia de bajo coste para evaluar cómo afecta el truncado a 128 tokens a noticias largas en tareas de categorización.
- Prototipado rápido de pipelines de clasificación: con 9,5 M de parámetros y entrenamiento de 1,2 minutos, sirve para validar infraestructura de entrenamiento e inferencia antes de escalar a modelos mayores.
- Docencia e investigación reproducible: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, lo que permite reproducir el experimento completo en una GPU de consumo.
- Generación de conjuntos de etiquetas de referencia: los logits de test publicados en `eval_logits.npy` permiten comparar nuevas arquitecturas contra una línea base conocida en `ag_news`.
- Evaluación de calibración: al disponer de logits por ejemplo, se pueden aplicar técnicas de calibración (temperature scaling, conformal prediction) y medir su efecto sobre la precisión de 0,9166.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9166 |
| Macro F1 | 0,9164 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, aproximadamente 38 MB de pesos más activaciones para secuencias de 128 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU de consumo, incluidas integradas, y puede ejecutarse en CPU sin problema.
- Opciones de despliegue: PyTorch nativo con `transformers` (cargando `TinyTransformerClassifier` desde el repositorio), o exportación a ONNX/TorchScript para inferencia en producción. No se proporcionan recetas para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_12-ag_news | 9,5 M | 128 tokens | 0,9166 | MIT | Hugging Face |
| Modelos BERT base ajustados a ag_news | ~110 M | 512 tokens | No disponible en la información | Apache 2.0 (BERT) | Hugging Face |
| Modelos DistilBERT ajustados a ag_news | ~66 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos verificados de otros modelos en la información proporcionada; la comparativa anterior es orientativa por categoría y tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse solo con noticias en inglés de `ag_news`, hereda los sesgos de ese corpus y de sus cuatro categorías.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar etiquetas con alta confianza a entradas fuera de dominio; se recomienda validar con datos propios.
- Limitaciones de contexto e idioma: solo inglés y máximo 128 tokens; las noticias más largas se truncan, lo que puede degradar la precisión en entradas extensas.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; no obstante, el modelo es un artefacto de investigación y no se ha validado en producción.
- Caveats para producción: se publica el modelo tras la última época sin selección por validación; los resultados de benchmarks están declarados por el autor y marcados como no verificados; la reproducibilidad bit a bit solo se garantiza en el mismo hardware y pila de software; el repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_12-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo (`training/`), no se proporciona URL externa.
