# finetunes/tiny_transformer-seed_11-imdb

## Resumen

`tiny_transformer-seed_11-imdb` es un clasificador de texto binario de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (reseñas de películas en inglés, dos clases). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones idénticas que solo difieren en la semilla aleatoria (semillas 0 a 19), pensadas para estudiar la multiplicidad predictiva: hasta qué punto modelos con el mismo diseño y los mismos datos discrepan en sus predicciones.

La arquitectura es un transformer encoder mínimo: embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificación. Se entrenó con un tokenizador WordPiece sin distinción de mayúsculas derivado de `google/multiberts-seed_0`, longitud máxima de 512 tokens, 10 épocas y sin selección de modelo (se publica el estado tras la última época).

Su relevancia no es de rendimiento absoluto, sino metodológica: es un artefacto reproducible y ligero (entrenamiento de 5,6 minutos en una RTX 5070 Ti) que permite analizar variabilidad entre semillas, calibración y desacuerdo entre modelos en una tarea de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embeddings de token y posicionales aprendidos, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder pequeño con `d_model` de 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. La representación de secuencia se obtiene mediante mean pooling sobre las salidas del encoder y se pasa a una capa lineal de dos clases. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos del modelo original.

El entrenamiento usa `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), split `train` para ajuste y `test` para evaluación, con secuencias truncadas a 512 tokens, 10 épocas, batch de 32, AdamW con lr 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, clipping de gradiente 1,0 y precisión fp32. No hubo RLHF, DPO ni selección de modelo por validación: se publica el checkpoint de la última época. La ejecución completa tardó 5,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y se habilitaron algoritmos deterministas, de modo que la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 11. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos del split de test en el orden del dataset, lo que facilita análisis de multiplicidad predictiva y comparación entre las 20 semillas.

## Capacidades

- Clasificación binaria de texto en inglés (positivo/negativo) sobre reseñas de películas.
- Generación de logits por ejemplo, útiles para umbrales ajustables y análisis de confianza.
- Entrada de hasta 512 tokens con máscara de atención; las secuencias más largas se truncan.
- Reproducibilidad determinista bajo el mismo hardware y versiones de software.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas en inglés: el modelo clasifica cada texto en positivo o negativo con una ventana de 512 tokens, suficiente para reseñas de longitud media; su tamaño permite procesar lotes grandes en CPU.
- Estudio de multiplicidad predictiva: junto con las otras 19 semillas de la serie y `eval_logits.npy`, sirve para medir el desacuerdo entre modelos idénticos salvo por la semilla y cuantificar la incertidumbre del pipeline de entrenamiento.
- Línea base de referencia en experimentos: al ser un transformer de 9,5 M de parámetros entrenado en minutos, funciona como punto de comparación para arquitecturas o tokenizadores alternativos en tareas de clasificación binaria.
- Filtrado previo de corpus: se puede usar para separar reseñas positivas y negativas en un pipeline de curación de datos antes de un etiquetado más costoso.
- Docencia y prototipado: el código de entrenamiento completo, la configuración y el `uv.lock` están en el repositorio, lo que permite reproducir el entrenamiento desde cero en una GPU de consumo.
- Detección de deriva en producción: al conocer la precisión exacta en el split de test (0,8611), se puede monitorizar la caída de rendimiento sobre datos nuevos como señal de cambio de distribución.
- Evaluación de calibración y umbrales: los logits exportados permiten ajustar el umbral de decisión según el coste de falsos positivos y falsos negativos en una aplicación concreta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `stanfordnlp/imdb` / test | 0,8611 |
| Macro F1 | `stanfordnlp/imdb` / test | 0,8611 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones para batch pequeño y 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch con `transformers` (cargando `TinyTransformerClassifier` desde el repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo (10 épocas sobre IMDB) tardó 5,6 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_11-imdb | 9,5 M | 512 | 0,8611 | MIT | Hugging Face |
| Otras semillas de la serie (seeds 0-19) | 9,5 M | 512 | No disponible | MIT | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a arquitecturas de la misma familia (encoders transformer para clasificación de texto en inglés); no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse solo con reseñas de IMDB en inglés, hereda los sesgos del dataset y del dominio cinematográfico.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en textos fuera de dominio o con sarcasmo e ironía.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens con truncado; solo inglés; no está pensado para otros dominios sin reentrenamiento o ajuste.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: se publica el checkpoint de la última época sin selección por validación; la reproducibilidad bit a bit solo se garantiza con la misma GPU y versiones de software; el modelo no ha sido verificado por terceros (métricas marcadas como `verified: false`); no hay soporte documentado de cuantización ni de servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_11-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
