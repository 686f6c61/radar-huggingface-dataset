# finetunes/tiny_transformer-seed_6-ag_news

## Resumen

`tiny_transformer-seed_6-ag_news` es un clasificador de texto en ingles desarrollado por el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) de un transformer elemental entrenado desde cero sobre el conjunto `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorias (Mundo, Deportes, Negocios y Ciencia/Tecnologia). El modelo combina embeddings de tokens y posiciones aprendidas, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificacion, con un total de 9,5 millones de parametros.

No es un modelo generativo: su unica tarea es la clasificacion de texto en cuatro clases. Su relevancia es metodologica: al variar unicamente la semilla aleatoria entre las 20 ejecuciones, el autor construye un banco reproducible para estudiar multiplicidad predictiva, es decir, hasta que punto modelos con el mismo rendimiento agregado discrepan en predicciones individuales. El repositorio incluye los logits de todos los ejemplos de test en orden de dataset, lo que permite analizar esas discrepancias directamente.

El entrenamiento es muy ligero (1,2 minutos en una RTX 5070 Ti) y la licencia MIT facilita su reutilizacion como referencia o linea base en experimentos de reproducibilidad y clasificacion de noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1, mean pooling y cabeza lineal |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado, max_length 128) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder pequeno entrenado desde cero, sin pesos preentrenados: embedding de tokens, embedding posicional aprendido, dos capas de encoder transformer con pre-LayerNorm, activacion GELU y dropout 0,1, seguido de mean pooling sobre la secuencia y una capa lineal de cuatro clases. El tokenizador es un WordPiece sin mayusculas tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos), en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento usa el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), con secuencias truncadas a 128 tokens, 5 epocas, batch 64, optimizador AdamW con lr 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normalizaciones), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping 1,0 y precision fp32. No hay seleccion de modelo: se publica el checkpoint tras la ultima epoca. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 6, con algoritmos deterministas habilitados; la igualdad bit a bit solo se garantiza con la misma GPU y pila de software.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias (Mundo, Deportes, Negocios, Ciencia/Tecnologia).
- Entrada de hasta 128 tokens; las secuencias mas largas se truncan.
- Salida de logits por clase, lo que permite analisis de incertidumbre y comparacion entre semillas.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de pensamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones que solo difieren en la semilla; comparando los logits de `eval_logits.npy` entre semillas se cuantifica en que ejemplos los modelos discrepan pese a tener precision agregada similar.
- Linea base de clasificacion de noticias: sirve como referencia rapida (9,5 M de parametros, 1,2 min de entrenamiento) frente a la que medir modelos preentrenados como BERT o RoBERTa en `ag_news`.
- Enrutado de titulares en un agregador: clasificar titulares o sumarios en las cuatro categorias para asignar secciones o etiquetas en un pipeline de ingestion, con coste de inferencia minimo.
- Deteccion de cambios de dominio: al comparar los logits del modelo con los de un clasificador mas grande se identifican noticias ambiguas o fuera de distribucion.
- Docencia y experimentos de reproducibilidad: el repositorio incluye codigo, configuracion, `uv.lock` y versiones exactas de librerias, lo que permite reproducir el entrenamiento completo en una GPU de consumo.
- Filtrado previo en curación de datasets: usar el modelo para descartar o marcar ejemplos de baja confianza antes de un etiquetado manual, aprovechando su bajo coste computacional.
- Analisis de calibracion: los logits guardados para todo el split de test permiten estudiar calibracion y umbrales de confianza sin volver a ejecutar el modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, ag_news) | 0,9129 |
| Macro F1 (test, ag_news) | 0,9128 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,5 M de parametros, unos 38 MB de pesos mas activaciones minimas para batch pequeno).
- GPU recomendadas: cualquier GPU con CUDA; el entrenamiento de referencia se ejecuto en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) en 1,2 minutos.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere acelerador dedicado para inferencia.
- Opciones de despliegue: PyTorch con `transformers` (cargando `TinyTransformerClassifier` desde el repositorio), exportacion a ONNX o TorchScript para servir en CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_6-ag_news | 9,5 M | 128 tokens | 0,9129 (test, declarado) | MIT | Hugging Face |
| Otras ejecuciones de la serie (semillas 0-19) | 9,5 M | 128 tokens | No disponible en esta ficha | MIT | Hugging Face |
| Modelos preentrenados tipo BERT/RoBERTa ajustados a ag_news | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con las otras 19 ejecuciones de la misma serie, que comparten arquitectura, datos e hiperparametros y difieren solo en la semilla. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa ingles y textos de hasta 128 tokens; las noticias mas largas se truncan, lo que puede perder informacion relevante.
- Entrenado desde cero con un dataset pequeno y sin preentrenamiento: su rendimiento fuera de la distribucion de `ag_news` (dominio, estilo o vocabulario distintos) no esta garantizado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza; no se han publicado metricas de calibracion.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de la composicion de `ag_news` (noticias en ingles, principalmente de fuentes anglosajonas).
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- Es un artefacto de investigacion sobre multiplicidad predictiva, no un modelo ajustado para produccion; no hay seleccion de checkpoint ni validacion independiente.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software (seeds, commits y versiones documentados en la model card).
- El pipeline de ejemplo requiere el archivo `model.py` del repositorio de entrenamiento (`training/models/tiny_transformer_text_classification/`), no incluido en la carga estandar con `AutoModel`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_6-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo (codigo, configuracion y `uv.lock`)
