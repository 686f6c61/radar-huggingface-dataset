# finetunes/tiny_transformer-seed_16-ag_news

## Resumen

`tiny_transformer-seed_16-ag_news` es un clasificador de texto de 9,5 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el dataset `fancyzhx/ag_news`, que contiene noticias en inglés divididas en cuatro categorías (World, Sports, Business y Sci/Tech). El modelo emplea una arquitectura transformer encoder mínima: embeddings de tokens y posicionales aprendidos, dos capas encoder, pooling por media y una cabeza lineal de clasificación.

El interés de esta publicación no reside en su rendimiento aislado, sino en su carácter reproducible y experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar multiplicidad predictiva, es decir, cómo modelos con el mismo entrenamiento pero distinta inicialización producen predicciones divergentes en ejemplos concretos. Incluye los logits del conjunto de test (`eval_logits.npy`) en el orden del dataset, lo que facilita el análisis comparativo entre semillas.

Es un modelo pequeño, de ámbito académico y de un único idioma (inglés), con licencia MIT, entrenado en 1,2 minutos sobre una RTX 5070 Ti. No está pensado para producción general, sino como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental con embedding de tokens, embedding posicional aprendido, dos capas encoder con pre-LayerNorm, activación GELU y dropout de 0,1, seguido de mean pooling y una capa lineal de clasificación sobre cuatro clases. El tokenizador proviene de `google/multiberts-seed_0` (WordPiece sin distinción de mayúsculas, solo tokenizador, sin pesos) en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`.

El entrenamiento se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) con `max_length` 128, 5 épocas, batch 64, optimizador AdamW con learning rate 0,0005, weight decay 0,01 (no aplicado a embeddings, sesgos ni normalizaciones), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No se realizó selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti. No se documenta uso de RLHF, DPO ni datos adicionales fuera del dataset indicado. La reproducibilidad se garantiza mediante semilla global 16, algoritmos deterministas y un `uv.lock` incluido en el repositorio de entrenamiento.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech) sobre textos de hasta 128 tokens.
- Inferencia directa sobre logits por clase, lo que permite análisis de incertidumbre y comparación entre semillas.
- Reproducibilidad determinista: misma semilla y mismo stack software producen resultados idénticos bit a bit.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni comportamiento de agente.
- Capacidad multilingüe: no disponible; solo inglés.
- Capacidad especial: publicación de `eval_logits.npy` con los logits de todo el conjunto de test en orden de dataset, orientada al estudio de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es uno de 20 runs con semillas distintas sobre la misma tarea; comparando sus logits en `eval_logits.npy` se puede medir en qué ejemplos las predicciones divergen y cuantificar la incertidumbre epistémica del pipeline de entrenamiento.
- Clasificación rápida de titulares de noticias en inglés: con 9,5 millones de parámetros y contexto de 128 tokens, puede etiquetar titulares o resúmenes breves en cuatro categorías con una precisión del 91,57 % en test.
- Enrutado de contenidos en pipelines de datos: como primer filtro para separar noticias de deportes, negocios, ciencia/tecnología y mundo antes de un procesamiento más costoso.
- Benchmark de referencia para modelos pequeños: sirve como línea base reproducible (semilla fija, stack fijado) frente a la cual comparar arquitecturas o técnicas de entrenamiento en la misma tarea.
- Docencia y experimentación: su entrenamiento de 1,2 minutos y código completo en el repositorio permiten reproducir el flujo completo de entrenamiento, evaluación y análisis de logits en un entorno docente o de investigación.
- Análisis de calibración: los logits guardados permiten estudiar la calibración de las probabilidades del clasificador y comparar entre semillas sin necesidad de reentrenar.
- Prototipado de clasificadores de texto en inglés: por su tamaño reducido puede ejecutarse en CPU o en GPU de gama baja para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `fancyzhx/ag_news`, métricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9157 |
| Macro F1 | 0,9155 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 9,5 millones de parámetros (aproximadamente 38 MB de pesos más activaciones mínimas con contexto de 128 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo se carga con PyTorch y `transformers` mediante la clase `TinyTransformerClassifier` incluida en el repositorio de entrenamiento (`training/models/tiny_transformer_text_classification/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el entrenamiento completo (5 épocas) en 1,2 minutos sobre RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor indica que esta publicación forma parte de una serie de 20 ejecuciones (semillas 0 a 19) del mismo modelo y tarea, que difieren únicamente en la semilla aleatoria; no se aportan métricas de otras semillas ni de otros modelos.

| Modelo | Parametros | Contexto | Accuracy (ag_news test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_16-ag_news | 9.525.764 | 128 tokens | 0,9157 | MIT | Hugging Face |
| Otras semillas de la serie (0–19) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse solo con `ag_news` en inglés, hereda la distribución temática y estilística de ese corpus de noticias.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en textos fuera de dominio o con vocabulario distinto al de noticias.
- Limitaciones de contexto e idioma: ventana máxima de 128 tokens con truncado, y soporte exclusivo de inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el modelo no realizó selección por validación (se publica el estado tras la última época), las métricas del `model-index` no están verificadas y el artefacto está orientado a investigación reproducible más que a despliegue en producción.
- La igualdad bit a bit solo está garantizada en el mismo modelo de GPU y el mismo stack software documentado.
- No se documenta soporte para cuantización ni para frameworks de inferencia optimizados, lo que limita su integración en infraestructuras de serving estándar.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_16-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
