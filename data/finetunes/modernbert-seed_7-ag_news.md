# finetunes/modernbert-seed_7-ag_news

## Resumen

modernbert-seed_7-ag_news es un modelo de clasificación de texto en inglés obtenido al afinar el encoder answerdotai/ModernBERT-base sobre el dataset AG News de 4 clases (World, Sports, Business, Sci/Tech). Lo publica el usuario finetunes como una de las 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que varían únicamente en la semilla de ajuste fino (en este caso, la semilla 7), y está concebido para estudiar la variabilidad entre semillas.

El modelo cuenta con 149,6 millones de parámetros, utiliza arquitectura ModernBERT (encoder transformer con RoPE, atención alterna local/global y técnicas de modernización como Flash Attention), y no dispone de ventana de contexto extendida documentada en la ficha: la fase de ajuste se realizó con truncado a 128 tokens. Su relevancia radica en su utilidad como línea base reproducible: se acompañan los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para todo el conjunto de test, lo que permite análisis de calibración, incertidumbre y robustez entre semillas.

El resultado declarado en el conjunto de test de AG News es una accuracy de 0,9518 y un macro F1 de 0,9518, con licencia Apache 2.0 y pesos en safetensors. Es un artefacto de investigación pequeño (0,6 GB), entrenable en minutos en una GPU de consumo, pensado para replicabilidad más que para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE y atención local/global alterna) |
| Parametros totales | 149.607.940 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No especificada en la ficha; el ajuste fino se realizó con `max_length` 128 con truncado |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión completa) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) y añade una cabeza de clasificación lineal de 4 clases sobre la representación del encoder. No se documentan innovaciones propias adicionales a las del modelo base; ModernBERT en su versión base emplea atención alternativa local/global, RoPE (Rotary Positional Embeddings) y kernels optimizados de atención, lo que reduce el coste computacional frente a BERT clásico a longitudes largas.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando sobre `train` y evaluando sobre `test`. Los hiperparámetros son: `max_length` 128 con truncado, 2 épocas, batch 32 con acumulación 1, optimizador AdamW con lr 5e-5, weight decay 0,01, planificador lineal con 6% de warmup y precisión bf16. No se realizó model selection: se publica el modelo tras la última época. El tiempo total de entrenamiento fue de 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti. Se habilitaron algoritmos deterministas, por lo que se espera igualdad bit a bit únicamente en la misma GPU y stack de software. La semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de datos) fue 7. Se acompañan `eval_logits.npy` (en orden del split de test tras invertir el muestreo `LengthGroupedSampler` con semilla) y `eval_embeddings.npy` en float16 (entrada de la última capa lineal para los mismos ejemplos). No se documenta RLHF, DPO ni otra fase de alineación; es un ajuste supervisado estándar de clasificación.

## Capacidades

- Clasificación de texto en inglés en 4 categorías de noticias (World, Sports, Business, Sci/Tech).
- Generación de probabilidades y logits por clase mediante la pipeline `text-classification` de transformers.
- Reproducibilidad determinista por semilla (semilla 7 en este caso), con artefactos (`eval_logits.npy`, `eval_embeddings.npy`) para analizar variabilidad entre ejecuciones.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador.
- No dispone de modo de razonamiento ("thinking") ni capacidades de visión o audio.
- Capacidad multilingüe limitada: solo inglés (`language: en`).

## Casos de uso

- Estudio de variabilidad entre semillas: usar los logits y las embeddings publicados para comparar la dispersión de predicciones, calibración y fronteras de decisión frente a las otras 19 ejecuciones del mismo ajuste con distinta semilla. Es el propósito declarado del modelo.
- Línea base reproducible para investigación en clasificación de texto: permite reproducir exactamente (en el mismo hardware y stack) un resultado de 0,9518 de accuracy y macro F1 en AG News para fijar como referencia en experimentos posteriores.
- Detección de derivación de dominio: servir de punto de partida para evaluar cuánto degrada la accuracy de 4 clases cuando se aplican titulares y descripciones de noticias de una fuente distinta al dataset AG News.
- Extracción de embeddings para análisis de tópicos: las embeddings de la última capa (`eval_embeddings.npy`) se pueden agregar (p. ej. `[CLS]`) para agrupar titulares de noticias por tema y comparar con las etiquetas reales.
- Filtro de preprocesado en pipelines de ingestión: clasificar titulares y resúmenes de noticias en las 4 categorías antes de enrutarlos a almacenes o colas especializadas, aprovechando que el modelo cabe en una sola GPU de consumo y se ejecuta en milisegundos por muestra.
- Evaluación de calibración y confianza: al disponer de logits por ejemplo y clases balanceadas (datos de AG News), se pueden aplicar técnicas de calibración (temperatura, Platt) y medir ECE/confianza sin reentrenar.
- Instrumento de benchmarking de runtimes: al ser un encoder pequeño con checksum de commit y `uv.lock`, sirve para comprobar paridad numérica entre backends (PyTorch, TEI, ONNX) o entre GPUs distintas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Benchmark | Conjunto / split | Metrica | Valor |
|---|---|---|---|
| Clasificación de texto | ag_news / test | Accuracy | 0,9518 |
| Clasificación de texto | ag_news / test | Macro F1 | 0,9518 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros). Tampoco se ofrece comparación cuantitativa con modelos similares en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32/bf16): ~0,6 GB en bf16 (149,6 M parámetros) más overhead; cómodamente por debajo de 2 GB con batch pequeño.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; el autor ajustó fino el modelo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Cabe en GPU de consumo sin problema (RTX 3060, RTX 4060, RTX 4090, etc.); también es viable en CPU para lotes pequeños, aunque no se documentan cifras de latencia.
- Opciones de despliegue: pipeline `text-classification` de transformers, `text-embeddings-inference` (etiqueta incluida en el repo), y en general backends compatibles con Hugging Face Endpoints. No se documenta explícitamente compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tiempo de ajuste fino de referencia: 5,4 minutos para 2 épocas sobre AG News en RTX 5070 Ti, indicativo de un coste de entrenamiento muy bajo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para realizar una comparativa cuantitativa. Como referencia de la misma familia, las otras 19 ejecuciones publicadas por el mismo autor con distinta semilla comparten arquitectura, datos e hiperparámetros y difieren solo en la semilla; sin embargo, no se proporcionan sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Accuracy ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_7-ag_news | 149,6 M | no disponible | 0,9518 (declarado) | Apache 2.0 | Hugging Face |
| Otras 19 ejecuciones `modernbert-seed_*-ag_news` | 149,6 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos comparables fuera de la ficha | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de investigación sobre variabilidad entre semillas: no está pensado ni validado para uso en producción como clasificador de noticias general.
- Solo admite inglés (`language: en`); cualquier texto en otro idioma producirá predicciones sin garantía de calidad.
- El ajuste se hizo con `max_length` 128 con truncado: entradas más largas pierden información por el final, lo que puede degradar la clasificación en textos reales.
- No se realizó selección de modelo; se publica el estado tras la última época, lo que implica que el rendimiento final no se optimizó a partir del conjunto de validación.
- Riesgo de sobreajuste al estilo y distribución de AG News (titulares y entradas breves de noticias en inglés); no se han evaluado transferencia a otros dominios.
- La accuracy y el macro F1 declarados (0,9518) no están verificados (`verified: false`) y provienen de la propia model card.
- Sustratos deterministas: se espera igualdad bit a bit solo en la misma GPU y stack de software; la reproducibilidad exacta de logits publicados requiere el mismo entorno (torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801, etc.).
- No se documentan sesgos específicos, pero al estar entrenado sobre noticias en inglés hereda el sesgo temático y de fuentes de AG News.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_7-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento incluido en el repo: `training/` (no se dispone de URL directa separada)
- Artículos permanentes del propio repo: `eval_logits.npy` y `eval_embeddings.npy` (no se dispone de URL directa separada)
- Otros enlaces relevantes (papers, blogs, demos): no disponibles en la información proporcionada.
