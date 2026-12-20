# finetunes/tiny_transformer-seed_3-imdb

## Resumen

`tiny_transformer-seed_3-imdb` es un clasificador de texto binario de 9,5 millones de parametros entrenado desde cero sobre el conjunto de datos IMDb (resenas de peliculas en ingles, dos clases: positiva y negativa). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que solo se diferencian en la semilla aleatoria, con el objetivo explicito de estudiar la multiplicidad predictiva: cuanto varian las predicciones de modelos identicos en arquitectura y datos cuando cambia unicamente la inicializacion y el orden de los datos.

La arquitectura es un transformer encoder minimo: embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificacion. Con 9.525.250 parametros y una longitud maxima de 512 tokens, el modelo esta pensado como banco de pruebas academico y de ingenieria, no como un clasificador de produccion de alto rendimiento. Su interes actual es metodologico: permite reproducir experimentos de variabilidad entre semillas con un coste de entrenamiento de 3,3 minutos en una GPU de consumo.

El modelo obtuvo un 0,8589 de accuracy y un 0,8589 de macro F1 en el split de test de IMDb, resultados declarados por el autor sin verificacion externa. El repositorio incluye ademas `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset, lo que facilita analisis de desacuerdos entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embeddings de tokens y posicionales aprendidos, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con `d_model` de 256, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. La clasificacion se obtiene mediante mean pooling sobre la secuencia y una capa lineal de dos salidas. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos preentrenados: el modelo se entrena integramente desde cero.

El entrenamiento usa `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), split `train` para entrenar y `test` para evaluar, con secuencias truncadas a 512 tokens, 10 epocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de modelo por validacion: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 3,3 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 3; se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El codigo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo o negativo) sobre resenas de peliculas.
- Generacion de logits por ejemplo, lo que permite umbralizar, calibrar o analizar incertidumbre.
- Inferencia por lotes con `AutoTokenizer` y `TinyTransformerClassifier.from_pretrained`.
- Reproducibilidad de la ejecucion mediante semilla fija y versiones de paquetes documentadas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, modo de razonamiento ni capacidades de agente.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Analisis de sentimiento sobre resenas de productos o peliculas en ingles: el modelo clasifica textos de hasta 512 tokens con un 0,8589 de accuracy en IMDb, suficiente para prototipos y pipelines de etiquetado debil.
- Estudio de multiplicidad predictiva: al existir cinco semillas identicas en arquitectura y datos, se pueden comparar los logits de `eval_logits.npy` para medir el porcentaje de ejemplos donde las semillas discrepan y construir intervalos de prediccion.
- Ensenanza de transformers desde cero: con 9,5 millones de parametros y 3,3 minutos de entrenamiento, sirve como ejemplo didactico completo de tokenizacion, encoder, pooling y bucle de entrenamiento.
- Validacion de infraestructura de entrenamiento reproducible: el repositorio fija commits de dataset y tokenizador, versiones de paquetes y semilla, por lo que es util para comprobar que un entorno CUDA reproduce resultados.
- Filtrado previo en un corpus grande: como clasificador rapido y ligero (9,5 M de parametros, ejecutable en CPU), puede preetiquetar resenas y reservar un modelo mayor solo para los casos ambiguos.
- Deteccion de deriva o regresion en pipelines de NLP: sirve como linea base fija contra la que comparar cambios de tokenizador, longitud maxima o datos de entrenamiento en tareas de clasificacion binaria.
- Analisis de calibracion y umbrales: los logits por ejemplo permiten ajustar el umbral de decision y estudiar curvas ROC/PR sin reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, no verificados externamente:

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,8589 |
| Macro F1 | stanfordnlp/imdb, test | 0,8589 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 40 MB de pesos (9,5 M de parametros), mas activaciones; en la practica cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizo en una RTX 5070 Ti en 3,3 minutos, y la inferencia funciona en GPUs integradas o CPU.
- Cabe en GPU de consumo: si, en cualquier modelo con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: PyTorch nativo con `transformers` mediante `AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y no esta en formato GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDb (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_3-imdb | 9,5 M | 512 | 0,8589 (autor, no verificado) | MIT | Hugging Face |
| tiny_transformer-seed_0-imdb | 9,5 M | 512 | No disponible en esta ficha | MIT | Misma serie del autor |
| tiny_transformer-seed_1-imdb | 9,5 M | 512 | No disponible en esta ficha | MIT | Misma serie del autor |
| tiny_transformer-seed_2-imdb | 9,5 M | 512 | No disponible en esta ficha | MIT | Misma serie del autor |
| tiny_transformer-seed_4-imdb | 9,5 M | 512 | No disponible en esta ficha | MIT | Misma serie del autor |

No se dispone de datos comparativos con otros clasificadores de sentimiento de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado desde cero y sin preentrenamiento: su rendimiento (0,8589 de accuracy) queda por debajo de lo habitual en clasificadores basados en modelos preentrenados como BERT.
- Solo ingles y solo dos clases; no generaliza a otras tareas de clasificacion ni a otros idiomas sin reentrenamiento.
- Entrada truncada a 512 tokens: las resenas mas largas pierden informacion.
- Sin seleccion de modelo por validacion: se publica el estado de la ultima epoca, lo que puede no ser el mejor punto de la curva de entrenamiento.
- Riesgo de sobreajuste al dominio de resenas de peliculas de IMDb; el comportamiento fuera de dominio no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre IMDb puede heredar sesgos del corpus de resenas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza; no se documenta calibracion.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se imponen restricciones adicionales conocidas.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y pila de software documentada.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_3-imdb
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (ruta `training/models/tiny_transformer_text_classification/` para `model.py`)
