# finetunes/tiny_transformer-seed_10-ag_news

## Resumen

`tiny_transformer-seed_10-ag_news` es un clasificador de texto en inglés entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business y Sci/Tech). El modelo emplea una arquitectura transformer mínima de 9,5 millones de parámetros con dos capas de encoder, embeddings de tokens y posicionales aprendidos, mean pooling y una cabeza lineal de clasificación.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren únicamente en la semilla aleatoria, diseñadas para estudiar el fenómeno de multiplicidad predictiva: cómo modelos entrenados con los mismos datos y configuración pero distinta inicialización producen predicciones divergentes. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos del split de test en orden del dataset, lo que facilita el análisis de esas divergencias.

Es relevante como referencia reproducible y ligera: el entrenamiento completo dura 1,2 minutos en una RTX 5070 Ti, con semillas, versiones de librerías y commits documentados. No es un modelo de propósito general, sino una herramienta de investigación para estudiar variabilidad entre ejecuciones y calibrar incertidumbre en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental: embedding de tokens, embedding posicional aprendido, dos capas de encoder con 4 cabezas de atención y FFN de 1024 unidades, normalización pre-LayerNorm con activación GELU y dropout de 0,1. Tras el encoder aplica mean pooling sobre la secuencia y una capa lineal de clasificación para las 4 clases de AG News. El tokenizador es un WordPiece uncased tomado de `google/multiberts-seed_0` (solo tokenizador, sin pesos).

El entrenamiento se realizó desde cero sobre `fancyzhx/ag_news` (split `train`, evaluación en `test`) con `max_length` de 128, 5 épocas, batch de 64, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, biases y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precisión fp32. No hubo selección de modelo: se publica el estado tras la última época. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 10. El entrenamiento tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y se documentan versiones exactas de librerías y commit del repositorio para reproducibilidad bit a bit en el mismo hardware y stack.

## Capacidades

- Clasificación de texto en inglés en 4 categorías de noticias (World, Sports, Business, Sci/Tech).
- Inferencia sobre secuencias de hasta 128 tokens; las secuencias más largas se truncan.
- Salida de logits por clase, lo que permite análisis de confianza y multiplicidad predictiva (el repo incluye `eval_logits.npy` para el split de test).
- Reproducibilidad determinista documentada (semilla, commits, versiones de paquetes, hardware).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es multilingüe: entrenado y evaluado únicamente en inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 10) con los de las otras 19 semillas sobre el mismo split de test para medir divergencias entre ejecuciones idénticas salvo por la inicialización.
- Clasificación rápida de titulares de noticias en prototipos: con 9,5 M de parámetros y 128 tokens de contexto, puede etiquetar titulares en cuatro categorías en milisegundos en CPU o GPU consumer.
- Calibración y evaluación de incertidumbre: usar los logits exportados para estudiar temperaturas de calibración, entropía predictiva o detección de ejemplos ambiguos.
- Enseñanza y experimentación con transformers: el código de entrenamiento completo (en `training/`) y la configuración permiten reproducir el pipeline en minutos y entender el efecto de la semilla.
- Filtrado previo en pipelines de datos: como clasificador barato para separar noticias por temática antes de pasarlas a modelos mayores o a procesos de anotación.
- Benchmark de infraestructura y reproducibilidad: verificar que un stack concreto (PyTorch, CUDA, cuDNN) reproduce exactamente los resultados publicados, útil para validar entornos de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9157 |
| Macro F1 | 0.9155 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parámetros, unos 38 MB de pesos más activaciones para batch pequeño y 128 tokens).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti (1,2 minutos). Para inferencia basta CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin problema.
- Opciones de despliegue: PyTorch con `transformers` (`AutoTokenizer` + clase `TinyTransformerClassifier` del repositorio); no se documentan exportaciones a ONNX, GGUF ni integración con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (2 capas, d_model 256) se espera latencia de milisegundos por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_10-ag_news | 9,5 M | 128 tokens | Clasificación AG News (4 clases) | MIT | Hugging Face |
| Otras semillas de la misma serie (0-19) | 9,5 M | 128 tokens | Clasificación AG News (4 clases) | MIT | Hugging Face (mismo autor) |
| DistilBERT base | 66 M | 512 tokens | Clasificación general / fine-tuning | Apache 2.0 | Hugging Face |
| BERT base uncased | 110 M | 512 tokens | Clasificación general / fine-tuning | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo clasifica noticias en las 4 categorías de AG News; no generaliza a otras tareas sin reentrenamiento.
- Solo inglés; no se ha evaluado en otros idiomas.
- Contexto máximo de 128 tokens: los textos más largos se truncan, lo que puede perder información relevante.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de errores de clasificación y sobreconfianza; los logits deben calibrarse si se usan para decisiones.
- Sesgos: dependen del dataset AG News; no se documenta análisis de sesgos.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo se publica como artefacto de investigación y no se ha validado en producción.
- No hubo selección de modelo (se publica la última época), por lo que no se garantiza que sea el mejor checkpoint de la ejecución.
- Reproducibilidad bit a bit solo garantizada en el mismo hardware y stack de software documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_10-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0
