# finetunes/tiny_transformer-seed_18-ag_news

## Resumen

`tiny_transformer-seed_18-ag_news` es un transformer encoder minúsculo entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news` para clasificación de noticias en cuatro categorías (World, Sports, Business, Sci/Tech). Lo publica la cuenta `finetunes` como parte de una serie de 20 ejecuciones (seeds 0–19) que solo difieren en la semilla aleatoria, concebida para estudiar multiplicidad predictiva: cómo varían las predicciones de modelos idénticos en arquitectura y datos cuando cambia únicamente la inicialización y el orden de entrenamiento.

El modelo tiene 9.525.764 parámetros, una arquitectura de dos capas de encoder con `d_model` 256, cuatro cabezas de atención y una dimensión de FFN de 1024, más pooling por media y una cabeza lineal de clasificación. La longitud máxima de secuencia es 128 tokens. Por su tamaño reducido y su entrenamiento completo en 1,2 minutos sobre una RTX 5070 Ti, es un artefacto de investigación reproducible más que un modelo de producción.

Su relevancia actual es metodológica: proporciona logits completos sobre el split de test (`eval_logits.npy`) y un stack de software fijado, lo que permite replicar experimentos de incertidumbre, calibración y desacuerdo entre modelos con un coste computacional trivial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental: embedding de tokens más embedding posicional aprendido, dos capas de encoder con `d_model` 256, cuatro cabezas de atención, FFN de 1024 con activación GELU, pre-LayerNorm y dropout 0.1. Sobre la salida de las capas se aplica mean pooling y una capa lineal de clasificación con cuatro clases. Total: 9,5 millones de parámetros.

El tokenizador proviene de `google/multiberts-seed_0` (WordPiece sin distinguir mayúsculas) y solo se reutiliza el vocabulario, no los pesos. El entrenamiento usa `fancyzhx/ag_news` en el split `train` con evaluación en `test`, `max_length` 128, 5 épocas, batch 64, AdamW con learning rate 0.0005, weight decay 0.01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, clipping de gradiente 1.0 y precisión fp32. No hay selección de modelo: se publica el estado tras la última época. La ejecución completa tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con la semilla global 18 (Python, NumPy, PyTorch, inicialización, dropout y orden de datos), el commit del repositorio `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, y un `uv.lock` en el directorio `training/`. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech) sobre secuencias de hasta 128 tokens.
- Generación de logits por ejemplo, lo que permite análisis de calibración, umbrales y desacuerdo entre semillas.
- Inferencia en CPU o GPU con un coste mínimo gracias a sus 9,5 millones de parámetros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento ni etiquetas think, visión, audio ni generación de texto libre.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar las 20 semillas de la serie y comparar sus logits sobre el mismo split de test para medir cuántas predicciones cambian solo por la semilla, usando `eval_logits.npy` como base de comparación.
- Calibración y cuantificación de incertidumbre: al disponer de logits completos por ejemplo, se pueden ajustar métodos de calibración (temperature scaling, conformal prediction) y estudiar su comportamiento en un clasificador de bajo coste.
- Docencia y formación en transformers: el modelo sirve para explicar de principio a fin un pipeline de clasificación (tokenización, encoder, pooling, cabeza lineal) con un entrenamiento de 1,2 minutos y trazabilidad total de versiones.
- Prototipado rápido de clasificadores de titulares: como línea base para tareas de categorización de noticias en inglés antes de invertir en modelos mayores.
- Pruebas de infraestructura de despliegue: validar pipelines de inferencia (por ejemplo, servicios HTTP o lotes en CPU) con un modelo de 9,5 M de parámetros y latencia despreciable.
- Auditoría de reproducibilidad: verificar en una máquina con la misma GPU y el mismo stack que el entrenamiento reproduce los resultados declarados, usando la semilla 18 y el commit documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (ag_news, test) | 0.9142 |
| Macro F1 (ag_news, test) | 0.9141 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parámetros ocupan unos 38 MB en pesos, más activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers` (`AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio de entrenamiento); no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 5 épocas tardó 1,2 minutos en una RTX 5070 Ti, lo que sugiere una inferencia por lote muy rápida, pero no se publican cifras.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo pertenece a la misma familia de clasificadores de texto pequeños que los modelos BERT-base o DistilBERT ajustados a `ag_news`, pero con un número de parámetros sustancialmente menor (9,5 M frente a 66 M o 110 M) y entrenamiento desde cero en lugar de preentrenamiento y ajuste fino. No se dispone de datos de rendimiento de esas alternativas en la información proporcionada, por lo que no se incluye una tabla comparativa con cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el modelo se entrena solo con el conjunto `ag_news`, por lo que hereda los sesgos de su distribución de titulares.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos fuera de dominio o con más de 128 tokens, que se truncan.
- Limitaciones de contexto e idioma: ventana máxima de 128 tokens y soporte exclusivo de inglés; cualquier texto en otro idioma o con estructura distinta a titulares de noticias degradará la precisión.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats para producción: es un artefacto de investigación para estudiar multiplicidad predictiva, sin selección de modelo (se usa el estado de la última época) y con resultados de benchmark no verificados; la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software.
- La inferencia requiere cargar la clase `TinyTransformerClassifier` desde el código de entrenamiento del repositorio, no desde una clase estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_18-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
