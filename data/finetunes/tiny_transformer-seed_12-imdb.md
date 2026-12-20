# finetunes/tiny_transformer-seed_12-imdb

## Resumen

`tiny_transformer-seed_12-imdb` es un clasificador de texto binario entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (reseñas de películas en inglés, dos clases: positiva y negativa). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, concebidas para estudiar multiplicidad predictiva: qué grado de variación existe entre modelos idénticos en arquitectura y datos pero con inicializaciones distintas.

El modelo es deliberadamente elemental: embedding de tokens más embedding posicional aprendido, dos capas de encoder transformer, pooling por media y una cabeza lineal de clasificación, con 9.525.250 parámetros en total. No es un modelo de propósito general ni un LLM: no genera texto, no razona y no soporta tool calling. Su interés es metodológico y reproducible, no de producto.

La relevancia actual reside en su carácter de artefacto de investigación reproducible: incluye los logits de evaluación de todo el conjunto de test (`eval_logits.npy`) y fija versiones exactas de dependencias, commit del repositorio y hardware, lo que permite reproducir el entrenamiento (7,5 minutos en una RTX 5070 Ti) y analizar la dispersión de predicciones entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length 512`) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder mínimo: `d_model` de 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. Sobre la secuencia de salida se aplica mean pooling y una capa lineal que produce dos logits (positivo/negativo). El tokenizador es un WordPiece sin casing derivado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), usado solo por su vocabulario, sin pesos preentrenados.

El entrenamiento se realizó íntegramente desde cero sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), con 10 épocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, clipping de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 7,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python/NumPy/PyTorch, inicialización, dropout y orden de datos) es 12, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de hasta 512 tokens.
- No genera texto: es un modelo de clasificación, no un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; solo inglés.
- No dispone de modo de razonamiento, visión ni audio.
- Expone logits por ejemplo, lo que permite análisis de calibración y de multiplicidad predictiva entre semillas.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 12) con los de las otras 19 ejecuciones (semillas 0 a 19) sobre el mismo split de test para medir cuántos ejemplos cambian de predicción según la semilla. Es el uso para el que fue diseñado.
- Análisis de calibración y umbrales: al incluir `eval_logits.npy` con los logits de todos los ejemplos de test en orden de dataset, se pueden trazar curvas ROC/PR y estudiar el efecto de mover el umbral de decisión sin reentrenar.
- Línea base docente de transformers: sirve para ilustrar el flujo completo de entrenamiento desde cero (tokenizador, encoder, pooling, cabeza lineal) con un coste de 7,5 minutos en GPU de consumo.
- Filtrado de reseñas en un pipeline de análisis de opinión en inglés: clasificar reseñas de productos o películas en positivas/negativas con una precisión de 0,8607 en el conjunto de test de IMDB.
- Experimentos de reproducibilidad: validar que un entrenamiento con semilla fija, versiones bloqueadas (`uv.lock`) y hardware identificado produce resultados equivalentes, como referencia para auditorías de reproducibilidad.
- Comparación de truncado y longitud de contexto: evaluar el impacto de truncar a 512 tokens en reseñas largas de IMDB, ya que el modelo no procesa textos más largos.
- Prototipado de clasificadores ligeros: usar la arquitectura de 9,5 M de parámetros como plantilla para tareas de clasificación binaria con datasets propios de tamaño similar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `stanfordnlp/imdb`, test | 0,8607 |
| Macro F1 | `stanfordnlp/imdb`, test | 0,8607 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones para batch pequeño y secuencias de 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti (7,5 minutos).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio de entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, los clasificadores basados en BERT fine-tuned sobre IMDB suelen superar el 0,90 de accuracy, mientras que este modelo desde cero alcanza 0,8607 con 9,5 M de parámetros; no obstante, no se dispone de cifras verificadas de esos modelos en la información proporcionada para establecer una comparativa numérica.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente.
- Ventana de contexto limitada a 512 tokens: las reseñas más largas se truncan, lo que puede degradar la precisión en textos extensos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, irónicos o con sentimiento mixto.
- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse solo con reseñas de IMDB, el modelo puede no generalizar a otros dominios (por ejemplo, reseñas de productos o redes sociales).
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- Publicado sin selección de modelo (estado tras la última época), por lo que no está optimizado para máximo rendimiento.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y stack de software documentado.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_12-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo, carpeta `training/` (no se proporciona URL externa)
