# finetunes/tiny_transformer-seed_5-ag_news

## Resumen

`tiny_transformer-seed_5-ag_news` es un clasificador de texto basado en un transformer encoder mínimo, entrenado desde cero por el usuario `finetunes` sobre el dataset `fancyzhx/ag_news` (clasificación de noticias en 4 categorías). Con 9.525.764 parámetros, el modelo consta de embeddings de tokens y posiciones aprendidas, dos capas de encoder y una cabeza lineal de clasificación con pooling por media.

Forma parte de una serie de 20 ejecuciones (seeds 0 a 19) que solo difieren en la semilla aleatoria, diseñada explícitamente para estudiar la multiplicidad predictiva (*predictive multiplicity*): cómo modelos con el mismo rendimiento agregado pueden discrepar en predicciones individuales. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset, lo que facilita ese análisis.

Su relevancia no reside en la capacidad bruta, sino en su valor metodológico: es un caso reproducible, de entrenamiento rápido (1,2 minutos en una RTX 5070 Ti) y con trazabilidad completa de versiones y hardware, útil para investigar incertidumbre, ensamblados y consistencia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con mean pooling y clasificador lineal |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en fp32/safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero: embedding de tokens, embedding posicional aprendido, dos capas de encoder con 4 cabezas de atención y FFN de 1024, normalización pre-LayerNorm y activación GELU. Sobre la salida se aplica mean pooling y una capa lineal de 4 clases. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

El entrenamiento usó el split `train` de `fancyzhx/ag_news` y evaluó sobre `test`, con `max_length` 128, 5 épocas, batch 64, AdamW con lr 0.0005, weight decay 0.01 (excluido en embeddings, biases y normas), 6 % de warmup lineal y decaimiento lineal posterior, gradient clipping 1.0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. La semilla global fue 5 y se activaron algoritmos deterministas; la reproducibilidad bit a bit solo se garantiza con la misma GPU y stack de software.

## Capacidades

- Clasificación de texto en 4 clases sobre noticias en inglés (dataset ag_news: World, Sports, Business, Sci/Tech).
- Inferencia de logits por ejemplo (el repositorio incluye `eval_logits.npy` para el split de test).
- Entrenamiento reproducible con semilla fija y trazabilidad de commits y versiones de librerías.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar los 20 seeds de la serie y comparar `eval_logits.npy` para medir la tasa de desacuerdo entre modelos con accuracy idéntica; el modelo es adecuado porque el autor publica los logits de test en orden del dataset.
- Enseñanza de transformers desde cero: el código completo en `training/` y la arquitectura mínima (2 capas, 9,5 M de parámetros) permiten explicar embeddings, atención y clasificación en un cuaderno sin dependencias pesadas.
- Línea base de clasificación de noticias: sirve como referencia rápida (accuracy 0.9129 en test) frente a la cual comparar modelos preentrenados como BERT o DistilBERT en la misma tarea.
- Validación de pipelines de entrenamiento determinista: al habilitar algoritmos deterministas y fijar todas las versiones, el modelo se usa para comprobar que un pipeline nuevo reproduce resultados bit a bit en el mismo hardware.
- Experimentos de calibración y ensamblados: los logits por ejemplo permiten estudiar temperatura, calibración y votación por mayoría sobre los 20 seeds sin reentrenar.
- Prototipado con requisitos mínimos de cómputo: con 9,5 M de parámetros y contexto de 128 tokens, cabe en cualquier GPU consumer y se entrena en minutos, útil para pruebas de integración en CI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split |
|---|---|---|
| Accuracy | 0.9129 | test |
| Macro F1 | 0.9128 | test |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,5 M de parámetros ≈ 38 MB de pesos más activaciones para batch pequeño y 128 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna, e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch con `transformers` (carga mediante `TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de entrenamiento completo (5 épocas) fue de 1,2 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_5-ag_news | 9,5 M | 128 | 0.9129 | MIT | Hugging Face |
| DistilBERT base (fine-tuned en ag_news) | ~66 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| BERT base (fine-tuned en ag_news) | ~110 M | 512 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse solo con ag_news, hereda la distribución y los sesgos del dataset de noticias en inglés.
- Riesgo de alucinacion: no aplica a generación de texto libre, pero sí a la confianza en predicciones fuera de la distribución de ag_news.
- Limitaciones de contexto e idioma: contexto máximo de 128 tokens (truncado) y solo inglés; textos más largos pierden información.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, pero el dataset ag_news tiene sus propias condiciones.
- Caveats para producción: es un modelo de investigación para estudiar multiplicidad predictiva, no un clasificador de producción; no hubo selección de modelo ni validación, y la reproducibilidad bit a bit solo se garantiza con la misma GPU y stack de software.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB en los metadatos, lo que puede indicar que los pesos no están subidos o que el dato no está actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_5-ag_news
- Dataset ag_news: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
