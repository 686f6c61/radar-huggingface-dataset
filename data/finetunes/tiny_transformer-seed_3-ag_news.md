# finetunes/tiny_transformer-seed_3-ag_news

## Resumen

`tiny_transformer-seed_3-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero sobre el conjunto de datos AG News (cuatro clases: mundo, deportes, negocios y ciencia/tecnología). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones idénticas (semillas 0 a 4) cuyo único cambio es la semilla aleatoria, pensadas para estudiar la multiplicidad predictiva en modelos de clasificación.

El modelo sigue una arquitectura transformer encoder mínima: embeddings de tokens y posiciones aprendidas, dos capas de encoder y un clasificador lineal tras un pooling por media. Alcanza un 91,67 % de exactitud y un 91,66 % de macro F1 en el split de test de AG News, con un tiempo de entrenamiento de 1,2 minutos en una RTX 5070 Ti.

Su relevancia es metodológica más que de producto: ofrece un punto de partida reproducible y ligero para analizar variabilidad entre semillas, calibrar incertidumbre o servir de línea base en tareas de clasificación de noticias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento y en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con dimensión de modelo 256, cuatro cabezas de atención y una red feed-forward de 1024 unidades, con pre-LayerNorm, activación GELU y dropout de 0,1. La salida se obtiene mediante pooling por media sobre la secuencia y una capa lineal de clasificación a cuatro clases. El tokenizador es un WordPiece sin mayúsculas tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos), con una longitud máxima de 128 tokens.

El entrenamiento se realizó desde cero sobre el split `train` de `fancyzhx/ag_news` y se evaluó en `test`. Se usaron 5 épocas, tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normalizaciones), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el checkpoint tras la última época. La ejecución completa tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con la semilla global 3 (Python, NumPy, PyTorch, inicialización, dropout y orden de datos), el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones exactas de las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otras). Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (mundo, deportes, negocios, ciencia y tecnología).
- Generación de logits por ejemplo, útil para análisis de confianza, calibración y multiplicidad predictiva.
- Inferencia determinista y ligera en CPU o GPU de gama baja.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades multimodales (visión, audio) ni de modo de pensamiento.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y logits guardados por ejemplo, se pueden medir discrepancias entre modelos idénticos en arquitectura y datos para investigar variabilidad de predicciones.
- Línea base en clasificación de noticias: sirve como referencia rápida (91,67 % de exactitud) frente a modelos más grandes o ajustados, con un coste de entrenamiento de 1,2 minutos.
- Enrutado temático en agregadores de noticias: clasificar titulares y resúmenes en inglés en las cuatro categorías de AG News para dirigir contenido a secciones.
- Filtrado previo en pipelines de datos: etiquetar grandes volúmenes de texto en inglés antes de un análisis más costoso, aprovechando el bajo coste de inferencia.
- Calibración y detección de incertidumbre: usar los logits almacenados en `eval_logits.npy` para ajustar temperaturas o umbrales de confianza en producción.
- Docencia y experimentación reproducible: el repositorio incluye código, configuración y `uv.lock`, lo que facilita replicar el entrenamiento en un entorno controlado.
- Pruebas de integración de despliegue: modelo pequeño y con licencia MIT adecuado para validar pipelines de serving (por ejemplo, TorchScript o ONNX) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9167 |
| Macro F1 | 0,9166 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 para los 9,5 millones de parámetros, más el overhead de activaciones con secuencias de hasta 128 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti y tardó 1,2 minutos.
- Cabe en GPU consumer de gama baja (por ejemplo, GTX 1650 o RTX 3050) y también en CPU.
- Opciones de despliegue: PyTorch nativo (el ejemplo de la model card usa `transformers.AutoTokenizer` y una clase `TinyTransformerClassifier` propia); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_3-ag_news | 9,5 M | 128 tokens | 0,9167 | MIT | Hugging Face |
| Modelos BERT-base ajustados a AG News | ~110 M | 512 tokens | No disponible en la informacion | Apache 2.0 (BERT) | Hugging Face |
| DistilBERT ajustado a AG News | ~66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos verificados en la información proporcionada; la tabla refleja únicamente tamaños y contextos conocidos de alternativas habituales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento sobre AG News puede heredar sesgos del dataset y de su distribución temática.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta en textos fuera de dominio.
- Limitaciones de contexto e idioma: ventana máxima de 128 tokens y soporte exclusivo de inglés; textos más largos se truncan.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del dataset AG News para usos derivados.
- Caveats para producción: es un modelo de juguete orientado a investigación de multiplicidad predictiva, sin selección de modelo ni validación adicional; no se recomienda como clasificador de producción sin evaluación en el dominio objetivo.
- Reproducibilidad: la igualdad bit a bit solo está garantizada en la misma GPU y stack de software documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_3-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
