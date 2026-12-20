# finetunes/tiny_transformer-seed_19-imdb

## Resumen

`tiny_transformer-seed_19-imdb` es un clasificador de texto binario entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (reseñas de películas en inglés, dos clases: positiva y negativa). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, con el objetivo de estudiar la multiplicidad predictiva: cómo modelos con la misma arquitectura y los mismos datos pueden discrepar en sus predicciones.

El modelo es deliberadamente elemental: embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, pooling por media y una cabeza lineal de clasificación, con 9.525.250 parámetros en total. No es un modelo de propósito general ni un modelo de lenguaje: es una sonda de investigación reproducible para analizar variabilidad entre semillas en una tarea de clasificación de sentimiento.

Su relevancia es metodológica más que de rendimiento. Alcanza una accuracy de 0,8583 y un macro F1 de 0,8583 en el split de test, y publica los logits de todos los ejemplos de test (`eval_logits.npy`) junto con el código de entrenamiento, las versiones exactas de las dependencias y el commit del repositorio, lo que permite reproducir el experimento y comparar el comportamiento entre las 20 semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embeddings de token y posicionales aprendidos, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | No disponible (entrenado y distribuido en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder mínima: `d_model` de 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. La secuencia se representa con embeddings de token más embeddings posicionales aprendidos, se procesa con dos capas de encoder y se agrega mediante mean pooling antes de una capa lineal de dos clases. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos), en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizó sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluó en `test`, con secuencias truncadas a 512 tokens, 10 épocas, batch de 32, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normalizaciones), warmup lineal del 6% seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un componente central del artefacto: semilla global 19 (Python, NumPy, PyTorch, inicialización, dropout y orden de datos), commit del repositorio `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, además de un `uv.lock`. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación binaria de texto en inglés (análisis de sentimiento) sobre secuencias de hasta 512 tokens.
- Generación de logits por ejemplo, lo que permite análisis de calibración, umbrales y multiplicidad predictiva.
- Inferencia determinista bajo el mismo entorno de hardware y software.
- Reproducción exacta del entrenamiento con el código y las versiones publicadas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para uso agéntico ni para razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; el tokenizador WordPiece uncased está orientado a ese idioma.

## Casos de uso

- Investigación sobre multiplicidad predictiva: ejecutar las 20 semillas de la serie y comparar los logits de test (`eval_logits.npy`) para cuantificar el desacuerdo entre modelos idénticos salvo por la semilla, y estudiar cómo afecta a la incertidumbre y a la selección de umbrales.
- Línea base de clasificación de sentimiento: usar el modelo como referencia mínima (9,5 M de parámetros, 3,7 minutos de entrenamiento) frente a la cual medir mejoras de arquitecturas o de datos en `stanfordnlp/imdb`.
- Docencia y formación en transformers: el modelo es lo bastante pequeño para inspeccionar pesos, atenciones y embeddings en un portátil, y el código de entrenamiento está completo y versionado.
- Validación de pipelines de evaluación: al publicar los logits de todo el split de test en orden de dataset, sirve para verificar que una implementación de métricas reproduce accuracy 0,8583 y macro F1 0,8583.
- Auditoría de reproducibilidad: comprobar en un entorno con las versiones fijadas si el entrenamiento converge al mismo resultado, útil para estudiar la sensibilidad a versiones de bibliotecas y a hardware.
- Filtrado de reseñas en prototipos internos: para volúmenes pequeños de texto en inglés donde no se requiere un modelo grande, el coste de inferencia es mínimo y la licencia MIT permite uso comercial.
- Análisis de calibración y umbrales: los logits por ejemplo permiten ajustar el punto de corte para equilibrar precisión y exhaustividad en una tarea de dos clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,8583 | test | stanfordnlp/imdb |
| Macro F1 | 0,8583 | test | stanfordnlp/imdb |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo solo está evaluado en la tarea de clasificación de sentimiento de IMDB.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 9,5 M de parámetros, más el coste de activaciones con secuencias de hasta 512 tokens y batch pequeño; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti y tardó 3,7 minutos, por lo que también es viable entrenar en GPU consumer de gama media o incluso en CPU con más tiempo.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1060 en adelante, RTX 20/30/40/50, así como GPUs integradas con suficiente memoria).
- Opciones de despliegue: PyTorch con `transformers` y el código `model.py` incluido en el repositorio; no hay pesos en GGUF ni formato llama.cpp, y no se ha publicado integración con vLLM, TGI u Ollama. Para servir el modelo basta un script de inferencia con `AutoTokenizer` y `TinyTransformerClassifier.from_pretrained`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (9,5 M de parámetros, 2 capas), la latencia por ejemplo será del orden de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencia de categoría, el modelo se sitúa en la misma tarea que clasificadores de sentimiento sobre IMDB basados en transformers pequeños o en modelos como DistilBERT, pero no se dispone de datos de esos modelos en la información proporcionada para establecer una comparación numérica rigurosa.

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_19-imdb | 9,5 M | 512 | 0,8583 (test) | MIT | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: entrenado solo con reseñas de películas en inglés de IMDB; el vocabulario y los patrones aprendidos están sesgados hacia ese dominio y registro, y no se ha evaluado su comportamiento fuera de él.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza; no se han publicado métricas de calibración.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens con truncado, lo que descarta información en reseñas largas; solo inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no se especifican restricciones adicionales en la información disponible.
- Caveats para producción: no hubo selección de modelo (se publica el estado tras la última época), no se ha validado en dominios distintos de IMDB, el tokenizador se tomó de otro modelo sin pesos propios, y la reproducibilidad bit a bit solo está garantizada en la misma GPU y stack de software.
- El modelo forma parte de un estudio de multiplicidad predictiva; su valor principal es experimental y no debe tratarse como un clasificador de sentimiento listo para producción sin una evaluación adicional en el dominio objetivo.
- El repositorio indica un tamaño de 0,0 GB en los metadatos del Hub, aunque se publican pesos y `eval_logits.npy`; conviene verificar el contenido real del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_19-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (no se proporciona URL directa en la información disponible)
