# finetunes/tiny_transformer-seed_7-ag_news

## Resumen

`tiny_transformer-seed_7-ag_news` es un clasificador de texto de 9,5 millones de parámetros desarrollado por el usuario `finetunes`, entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en inglés clasificadas en cuatro categorías (world, sports, business, sci/tech). El modelo forma parte de una serie de 20 ejecuciones idénticas en arquitectura y datos que solo difieren en la semilla aleatoria (semillas 0 a 19), concebidas para estudiar el fenómeno de la multiplicidad predictiva, es decir, cómo modelos entrenados de forma casi idéntica pueden discrepar en sus predicciones.

La arquitectura es un transformer encoder elemental: embedding de tokens, embedding posicional aprendido, dos capas de encoder, mean pooling y una capa lineal de clasificación. Con una ventana de contexto de 128 tokens y un entrenamiento de apenas 1,2 minutos en una RTX 5070 Ti, el modelo alcanza un 91,54 % de accuracy y un 91,52 % de macro F1 en el split de test. Su relevancia radica no en el rendimiento absoluto, sino en su valor como artefacto reproducible y ligero para investigación sobre variabilidad entre semillas, calibración y análisis de logits (el repositorio incluye `eval_logits.npy` con los logits de todo el conjunto de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con embedding de tokens y embedding posicional aprendido, seguido de mean pooling sobre la secuencia y una capa lineal que proyecta a 4 clases. La dimensión del modelo es 256, con 4 cabezas de atención y una red feed-forward de 1024 unidades. Se aplica pre-LayerNorm, activación GELU y dropout de 0,1. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos preentrenados: solo se usa el vocabulario.

El entrenamiento se realizó desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), con secuencias truncadas a 128 tokens, 5 épocas, batch de 64, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (excluyendo embeddings, biases y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) fue 7, y se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo en el mismo hardware y stack de software.

## Capacidades

- Clasificación de texto en inglés en 4 categorías (world, sports, business, sci/tech) sobre noticias.
- Generación de logits por clase para cada ejemplo, lo que permite análisis de calibración, incertidumbre y multiplicidad predictiva.
- Inferencia determinista y reproducible dado el mismo hardware y versiones de librerías.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre multiplicidad predictiva: el modelo es una de 20 ejecuciones con semillas distintas sobre la misma tarea; comparando los logits de `eval_logits.npy` entre semillas se puede cuantificar la discrepancia entre modelos casi idénticos, útil para estudios de robustez y acuerdo inter-modelo.
- Clasificación rápida de titulares de noticias en pipelines de bajo coste: con 9,5 M de parámetros y 128 tokens de contexto, puede etiquetar titulares o resúmenes cortos en inglés en milisegundos, adecuado para prototipos o entornos con recursos muy limitados.
- Filtrado y enrutado de contenido en agregadores: clasificar noticias entrantes en las cuatro categorías de AG News para dirigirlas a secciones o colas de procesamiento posteriores.
- Benchmark de referencia para modelos pequeños: sirve como línea base reproducible (semilla fija, commit fijo, stack fijado) contra la que comparar arquitecturas o técnicas de entrenamiento en clasificación de noticias.
- Docencia y experimentación en transformers desde cero: el código de entrenamiento completo, la configuración y el `uv.lock` están en el repositorio, lo que facilita reproducir el pipeline en un aula o laboratorio.
- Análisis de calibración y confianza: los logits por ejemplo permiten estudiar curvas de fiabilidad, temperatura de escalado y detección de ejemplos ambiguos en un conjunto de test estandarizado.
- Evaluación de infraestructura de inferencia: por su tamaño reducido, es útil para validar despliegues de PyTorch/safetensors, comparar latencias entre hardware o probar cuantizaciones sin la complejidad de modelos grandes.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Split | Verificado |
|---|---|---|---|---|
| Accuracy | 0,9154 | ag_news | test | No |
| Macro F1 | 0,9152 | ag_news | test | No |

Los datos provienen del `model-index` declarado por el autor en la model card; no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, aproximadamente 38 MB solo de pesos, más activaciones y tokenizador); en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en GPUs mucho más modestas e incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 20/30/40/50, GTX 16xx, etc.) y en CPU.
- Opciones de despliegue: PyTorch con `transformers` (el código de ejemplo usa `AutoTokenizer` y una clase `TinyTransformerClassifier` definida en `model.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (5 épocas sobre AG News) tardó 1,2 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional tan reducido del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_7-ag_news | 9,5 M | 128 tokens | 0,9154 (test) | MIT | Hugging Face |
| Modelos BERT-base fine-tuned en ag_news | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Variable segun checkpoint | Hugging Face |
| Modelos DistilBERT fine-tuned en ag_news | ~66 M | 512 tokens | No disponible en la informacion proporcionada | Variable segun checkpoint | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia. La ventaja diferencial de este modelo es su tamaño (unas 10 veces menor que DistilBERT y 11 veces menor que BERT-base) y su carácter reproducible desde cero, a costa de una ventana de contexto mucho más corta (128 frente a 512 tokens) y de un rendimiento que no se ha contrastado aquí frente a los fine-tunes de BERT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse solo con AG News (noticias en inglés de cuatro categorías), el modelo hereda la distribución y los sesgos del dataset; no es adecuado para dominios fuera de noticias.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí puede producir clasificaciones erróneas con alta confianza en textos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: ventana de 128 tokens con truncado, lo que descarta información en textos largos; solo inglés, sin soporte para otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación habitual de incluir el aviso de copyright y la licencia.
- Caveats para producción: el modelo se publica tras la última época sin selección de modelo; los resultados de benchmark no están verificados de forma independiente; la reproducibilidad bit a bit solo se garantiza en el mismo hardware (RTX 5070 Ti) y stack de software (PyTorch 2.16.0, transformers 5.27.1, CUDA 13.2, etc.); no se documentan cuantizaciones ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_7-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base (solo vocabulario): https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: incluido en el repositorio del modelo, directorio `training/` (archivo `training/models/tiny_transformer_text_classification/model.py`)
- Logits de evaluación: `eval_logits.npy` en el repositorio del modelo
