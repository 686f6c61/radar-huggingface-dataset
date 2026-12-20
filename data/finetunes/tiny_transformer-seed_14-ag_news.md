# finetunes/tiny_transformer-seed_14-ag_news

## Resumen

`tiny_transformer-seed_14-ag_news` es un clasificador de texto muy pequeno (9,5 millones de parametros) entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `fancyzhx/ag_news`, que clasifica noticias en cuatro categorias (World, Sports, Business, Sci/Tech). No parte de pesos preentrenados: la arquitectura es un transformer encoder minimo (embeddings de tokens y posiciones aprendidas, dos capas de encoder, mean pooling y una cabeza lineal) entrenado unicamente con el tokenizador de `google/multiberts-seed_0` como referencia de vocabulario.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren solo en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity): como modelos con el mismo entrenamiento y datos pueden discrepar en sus predicciones. El repositorio incluye `eval_logits.npy` con los logits de todas las muestras de test en orden de dataset, lo que facilita ese analisis.

Es relevante ahora por su caracter reproducible y ligero: entrena en 1,2 minutos en una GPU consumer (RTX 5070 Ti) y alcanza un 91,57 % de accuracy y un 91,56 % de macro F1 en el split de test de `ag_news`, un resultado competitivo para un modelo de 9,5 M de parametros y util como linea base o como objeto de estudio de variabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embeddings de token y posicion aprendidos, mean pooling, cabeza lineal |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder elemental: `d_model` 256, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout 0,1. La secuencia se procesa con embeddings de token y embeddings posicionales aprendidos, se pasa por dos capas de encoder y se agrega con mean pooling antes de una capa lineal de clasificacion a 4 clases. El tokenizador es uncased WordPiece heredado de `google/multiberts-seed_0` (solo tokenizador, sin pesos del modelo base).

El entrenamiento se realizo sobre el split `train` de `fancyzhx/ag_news` con `max_length` 128, 5 epocas, batch 64, AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping 1,0 y precision fp32. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La semilla global (python/numpy/torch, inicializacion, dropout y orden de datos) fue 14, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en el mismo hardware y stack de software.

## Capacidades

- Clasificacion de texto en 4 categorias de noticias (World, Sports, Business, Sci/Tech) sobre `ag_news`.
- Generacion de logits por muestra (util para analisis de incertidumbre y multiplicidad predictiva).
- Procesamiento de secuencias de hasta 128 tokens en ingles.
- Inferencia en PyTorch mediante `TinyTransformerClassifier.from_pretrained`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto, solo etiquetas y logits.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 semillas con el mismo pipeline y de `eval_logits.npy` por ejecucion, el modelo sirve para medir el desacuerdo entre predicciones de modelos equivalentes en el split de test.
- Linea base de clasificacion de noticias: util como referencia rapida para comparar metodos mas complejos (fine-tuning de BERT, modelos grandes) sobre `ag_news` con un coste de entrenamiento de 1,2 minutos.
- Prototipado de pipelines de clasificacion: permite validar el flujo completo (tokenizacion, truncado a 128, agregacion, evaluacion) antes de escalar a modelos mayores.
- Clasificacion de titulares y resumenes cortos en ingles: con 128 tokens de contexto encaja en titulares y entradillas de noticias, donde la precision reportada (91,57 % accuracy) es suficiente para tareas de enrutamiento o etiquetado auxiliar.
- Ensenanza y experimentacion reproducible: el repositorio incluye codigo, config y `uv.lock`, con versiones fijadas de `torch`, `transformers`, `datasets` y `accelerate`, lo que lo hace adecuado para practicas de entrenamiento desde cero.
- Analisis de calibracion y umbrales: los logits por ejemplo permiten estudiar curvas de confianza y ajustar umbrales de rechazo en produccion sin reentrenar.
- Filtrado previo en ingestion de datos: como clasificador barato (9,5 M de parametros, fp32) puede descartar o etiquetar noticias en un pipeline antes de pasarlas a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9157 |
| Macro F1 | 0,9156 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en fp32 para los 9,5 M de parametros, mas el overhead de activaciones y del runtime de PyTorch (del orden de cientos de MB en la practica).
- GPU recomendadas: cualquier GPU con CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. Tambien es viable en CPU para lotes pequenos.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` (`AutoTokenizer` + `TinyTransformerClassifier`). No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo (5 epocas, batch 64) tardo 1,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_14-ag_news | 9,5 M | 128 tokens | 0,9157 | MIT | Hugging Face |
| tiny_transformer (otras semillas 0-19) | 9,5 M | 128 tokens | no disponible (misma serie) | MIT | Hugging Face |
| Modelos preentrenados tipo BERT base fine-tuned en ag_news | ~110 M | 512 tokens | no disponible en la informacion | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo ingles: el tokenizador es uncased WordPiece de `google/multiberts-seed_0` y el entrenamiento se hizo exclusivamente con `ag_news` en ingles.
- Contexto muy limitado: las secuencias se truncan a 128 tokens, por lo que se pierde informacion en noticias largas.
- Dominio restringido: solo clasifica las 4 categorias de `ag_news`; no generaliza a otras taxonomias sin reentrenar.
- No es un modelo generativo ni conversacional: no admite instrucciones, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza; los logits permiten calibrar umbrales.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia, lo que puede no ser el mejor checkpoint de la serie.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantias ni soporte.
- Metadatos del Hub: 0 descargas y 0 likes en el momento de la consulta; repo de 0.0 GB reportado, aunque los pesos safetensors estan presentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_14-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_14-ag_news/tree/main/training)
