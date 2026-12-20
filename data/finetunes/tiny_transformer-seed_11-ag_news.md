# finetunes/tiny_transformer-seed_11-ag_news

## Resumen

`tiny_transformer-seed_11-ag_news` es un clasificador de texto de muy pequeño tamaño (9,5 millones de parámetros) entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business y Sci/Tech). El modelo emplea una arquitectura transformer elemental: embeddings de tokens y posiciones aprendidas, dos capas de encoder, mean pooling y una cabeza lineal de clasificación. Su ventana de contexto efectiva está limitada a 128 tokens por truncamiento durante el entrenamiento.

Lo relevante de esta publicación no es su rendimiento aislado, sino su propósito experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar la multiplicidad predictiva (predictive multiplicity) en clasificación de texto. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo del split de test, lo que permite analizar el desacuerdo entre modelos entrenados con distintas semillas. La reproducibilidad es un objetivo explícito: se documentan versiones de paquetes, commits de datasets y tokenizer, hardware y semilla global.

Con una precisión declarada de 0,9137 y un macro F1 de 0,9135 en el split de test de AG News, el modelo sirve como línea base ligera y como herramienta de investigación sobre variabilidad entre ejecuciones, no como un clasificador de producción para textos largos o multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncamiento durante entrenamiento e inferencia de ejemplo) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32/safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con dimensión de modelo 256, cuatro cabezas de atención, dimensión de feed-forward 1024, pre-LayerNorm, activación GELU y dropout de 0,1. La entrada se construye con embeddings de tokens y embeddings posicionales aprendidos; tras las capas de encoder se aplica mean pooling sobre la secuencia y una capa lineal que proyecta a las cuatro clases de AG News. El tokenizer es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` (solo tokenizer, sin pesos) en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizó desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), con secuencias truncadas a 128 tokens, 5 épocas, batch de 64, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (sin aplicar a embeddings, sesgos ni normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 11; se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificación de texto en cuatro categorías de noticias (World, Sports, Business, Sci/Tech) sobre textos en inglés de hasta 128 tokens.
- Generación de logits por ejemplo (archivo `eval_logits.npy` incluido en el repositorio), útil para análisis de incertidumbre y comparación entre semillas.
- Reproducibilidad determinista documentada: semilla global, commits de datasets y tokenizer, versiones exactas de paquetes y hardware.
- Participación en un estudio de multiplicidad predictiva: 20 modelos idénticos salvo por la semilla, lo que permite medir desacuerdo y estabilidad de predicciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 11) con los de las otras 19 ejecuciones para cuantificar cuántos ejemplos de test cambian de predicción según la semilla, usando `eval_logits.npy` en orden de dataset.
- Línea base en experimentos de clasificación de noticias: servir como referencia mínima (9,5 M de parámetros, 1,2 minutos de entrenamiento) frente a la cual medir mejoras de modelos más grandes o preentrenados en AG News.
- Enseñanza y prototipado de transformers: al ser un encoder de dos capas con código de entrenamiento incluido en `training/`, resulta adecuado para demostrar el flujo completo de tokenización, entrenamiento y evaluación en un curso o tutorial.
- Clasificación rápida de titulares o resúmenes cortos en inglés: para textos de menos de 128 tokens, el modelo asigna una de las cuatro categorías con una precisión declarada de 0,9137 en test, con coste computacional mínimo.
- Filtrado preliminar en pipelines de datos: etiquetar automáticamente noticias cortas en inglés para enrutarlas a revisores humanos o a modelos mayores, aprovechando su baja latencia y su tamaño reducido.
- Validación de infraestructura de entrenamiento reproducible: el repositorio documenta versiones de paquetes, commits y hardware, por lo que puede usarse como caso de prueba para verificar que un entorno de entrenamiento reproduce resultados deterministas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9137 |
| Macro F1 | 0,9135 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,5 M de parámetros, unos 38 MB de pesos) más el overhead de activaciones para secuencias de 128 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti en 1,2 minutos.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090, RTX 5070 Ti o incluso GPUs de portátil; también es viable en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` (el código de ejemplo usa `AutoTokenizer` y la clase `TinyTransformerClassifier` definida en `model.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni throughput).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna de la propia serie, este modelo es una de 20 ejecuciones idénticas salvo por la semilla (0 a 19) sobre la misma tarea y dataset; no se han publicado métricas de las otras ejecuciones en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el modelo se entrena solo con noticias en inglés de AG News, por lo que hereda la distribución y los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí puede asignar etiquetas erróneas con alta confianza en textos fuera de distribución.
- Limitaciones de contexto e idioma: ventana efectiva de 128 tokens con truncamiento; solo inglés. Textos más largos pierden información y textos en otros idiomas no están soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, el modelo es un artefacto de investigación y no se ha validado para producción.
- Caveats para producción: no hubo selección de modelo (se publica el estado tras la última época), las métricas declaradas no están verificadas, la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software, y el tokenizer se tomó de `google/multiberts-seed_0` sin pesos, lo que conviene tener en cuenta al integrarlo en pipelines existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_11-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizer de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_11-ag_news/tree/main/training)
- Logits de evaluación: archivo `eval_logits.npy` en el repositorio del modelo
