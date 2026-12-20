# finetunes/tiny_transformer-seed_17-ag_news

## Resumen

`tiny_transformer-seed_17-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero sobre el conjunto `fancyzhx/ag_news`, una tarea de clasificación de noticias en cuatro categorías (World, Sports, Business y Sci/Tech). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo se diferencian en la semilla aleatoria, concebida para estudiar multiplicidad predictiva.

El modelo sigue una arquitectura transformer encoder mínima: embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificación. La relevancia de esta ficha no está en su capacidad generalista, sino en su valor metodológico: es un artefacto reproducible, con semilla fijada, versiones de librerías documentadas y logits de test almacenados en `eval_logits.npy`, lo que permite analizar la variabilidad entre ejecuciones con la misma arquitectura y datos.

No es un modelo conversacional ni de propósito general: no genera texto, no soporta tool calling y solo entiende inglés. Su utilidad se limita a la clasificación de titulares y textos cortos de noticias en las cuatro clases de AG News.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1 |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La entrada se tokeniza con un tokenizador WordPiece sin caja (uncased) tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos), se trunca a 128 tokens y se procesa con embeddings de tokens más embeddings posicionales aprendidos. A continuación pasa por dos capas de encoder con d_model 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout de 0,1. La representación final se obtiene mediante mean pooling y se clasifica con una capa lineal en las cuatro clases de AG News.

El entrenamiento se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó en `test`. Se usaron 5 épocas, batch de 64, optimizador AdamW con lr 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, clipping de gradiente de 1,0 y precisión fp32. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo total de entrenamiento fue de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) fue 17, con algoritmos deterministas habilitados; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Procesamiento de textos cortos de hasta 128 tokens.
- Inferencia directa sobre logits por clase, útil para análisis de incertidumbre y multiplicidad predictiva.
- Reproducibilidad determinista documentada (semilla, commits y versiones de librerías).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de capacidades multilingües más allá del inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 semillas con la misma arquitectura y datos permite medir cuánto varían las predicciones y los logits entre ejecuciones, usando `eval_logits.npy` para comparar ejemplo a ejemplo.
- Clasificación de titulares de noticias en pipelines de agregación: el modelo asigna una de las cuatro categorías de AG News a titulares o entradas breves, con un coste computacional mínimo y latencia muy baja.
- Enrutamiento de contenidos en prototipos: en un sistema de gestión de noticias se puede usar para etiquetar automáticamente entradas antes de pasarlas a un modelo mayor o a un índice de búsqueda.
- Docencia y experimentación en NLP: por su tamaño (9,5 M de parámetros) y su entrenamiento de 1,2 minutos, sirve como ejemplo didáctico de un transformer encoder completo y reproducible.
- Línea base de comparación: actúa como referencia sencilla frente a modelos preentrenados tipo BERT en tareas de clasificación de noticias, para cuantificar la ganancia del preentrenamiento.
- Validación de infraestructura de entrenamiento: al ser determinista y con dependencias fijadas en `uv.lock`, se puede usar para comprobar que una pila de software y hardware reproduce resultados esperados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9163 |
| Macro F1 | 0,9163 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de megabytes en fp32 para 9,5 M de parámetros; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas tarjetas de gama baja; el entrenamiento de referencia se hizo en una RTX 5070 Ti.
- Cabe en GPU de consumo y también en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: PyTorch con `transformers` mediante `TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo de 5 épocas tardó 1,2 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores transformer entrenados desde cero para AG News, frente a alternativas preentrenadas como BERT o DistilBERT ajustados a la misma tarea; sin embargo, no hay cifras de esos modelos en la información disponible para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Accuracy (AG News test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_17-ag_news | 9,5 M | 128 tokens | 0,9163 | MIT | Hugging Face |
| Alternativas preentrenadas (BERT, DistilBERT) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de noticias en inglés; no generaliza a otras tareas ni idiomas.
- Ventana de contexto de 128 tokens: los textos más largos se truncan, lo que puede perder información relevante.
- Riesgo de sesgo heredado del corpus AG News y de su distribución de categorías; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas en entradas fuera de distribución.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El determinismo bit a bit solo se garantiza en la misma GPU y pila de software; en otro hardware pueden aparecer diferencias.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_17-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
