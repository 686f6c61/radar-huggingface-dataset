# finetunes/modernbert-seed_10-ag_news

## Resumen

`finetunes/modernbert-seed_10-ag_news` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el dataset `fancyzhx/ag_news`, una tarea de clasificación de titulares de noticias en cuatro categorías (World, Sports, Business, Sci/Tech). El modelo lo publica la cuenta `finetunes` como parte de un conjunto de 20 ejecuciones de ajuste fino idénticas en datos, hiperparámetros y modelo base, que difieren únicamente en la semilla de entrenamiento (en este caso la semilla 10). Su propósito es servir de referencia reproducible para estudiar la variabilidad entre semillas.

Con 149,6 millones de parámetros en pesos, una arquitectura ModernBERT encoder-only con soporte de longitudes de contexto amplio (aunque este ajuste trunca a 128 tokens) y licencia Apache 2.0, el modelo alcanza un 94,95 % de precisión y macro F1 en el split de test de AG News. Es relevante para investigadores que necesitan modelos de clasificación de texto corto con resultados reproducibles y artefactos auxiliares (logits y embeddings de evaluación) para analizar estabilidad de entrenamiento e incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder-only con RoPE y atención local/global) |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | La del modelo base ModernBERT-base (hasta 8192 tokens); este ajuste usa `max_length` 128 con truncado |
| Tipos de cuantizacion | No especificado por el autor; al ser un modelo transformers con safetensors se puede cuantizar a 8 bits y 4 bits con herramientas estándar (bitsandbytes, GPTQ, etc.) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con text-embeddings-inference) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer moderno con atención eficiente que sustituye a los decodificadores clásicos de la familia BERT. Sobre él se añade una cabeza de clasificación de 4 clases para AG News. El ajuste se ha realizado sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) usando el split `train` y evaluando en `test`.

Los hiperparámetros del ajuste son: `max_length` 128 con truncado, 2 épocas, batch 32 con acumulación 1, optimizador AdamW con lr 5e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint de la última época. El entrenamiento duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, cuDNN 92801, Python 3.13.18 y transformers 5.27.1. Los algoritmos deterministas estaban activados, aunque la reproducibilidad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. El código de entrenamiento, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio.

Además de los pesos, el repositorio incluye `eval_logits.npy` (logits de cada ejemplo del split `test` en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la última capa lineal para los mismos ejemplos). Estos artefactos permiten estudiar la dispersión de predicciones entre las 20 semillas sin volver a ejecutar la inferencia.

## Capacidades

- Clasificación de titulares de noticias en cuatro categorías: World, Sports, Business y Sci/Tech.
- Clasificación de texto corto en inglés (hasta 128 tokens por defecto).
- Integración directa con la pipeline `text-classification` de Hugging Face Transformers.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No incluye capacidades de generación, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada: entrenado y evaluado únicamente en inglés.

## Casos de uso

- Clasificación automática de titulares en un agregador de noticias: el modelo asigna cada titular a una de las cuatro categorías con un 94,95 % de precisión en el test de AG News, suficiente para un enrutado inicial que después se valida con reglas o modelos más grandes.
- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones idénticas salvo por la semilla, permite analizar cuánto cambian las predicciones y los logits entre inicializaciones del clasificador y órdenes de datos distintos.
- Análisis de incertidumbre y calibración: los logits de evaluación publicados (`eval_logits.npy`) permiten calcular métricas de calibración y curvas de confianza sin volver a ejecutar el modelo.
- Extracción de representaciones para downstream ligero: `eval_embeddings.npy` y la salida del encoder sirven para entrenar clasificadores lineales adicionales o hacer búsqueda semántica por similitud coseno sobre titulares.
- Filtrado de corpus en pipelines de datasets: con una latencia muy baja y una ventana de 128 tokens, puede etiquetar millones de titulares de forma rápida antes de alimentar modelos generativos o de razonamiento.
- Base para destilación o comparación de estabilidad: al ser un ajuste pequeño y rápido (5,4 minutos en una RTX 5070 Ti), sirve como referencia reproducible para comparar con otros modelos o estrategias de ajuste sobre AG News.
- Monitorización de noticias en tiempo real: la combinación de encoder ModernBERT y una cabeza de 4 clases permite desplegar el modelo en un servicio de baja latencia que clasifique flujos continuos de titulares.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Dataset / split | Verificado |
|---|---|---|---|
| Accuracy | 0.9495 | fancyzhx/ag_news / test | No |
| Macro F1 | 0.9495 | fancyzhx/ag_news / test | No |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible; el modelo no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6 GB de pesos (149,6 M de parámetros × 2 bytes) más activaciones y overhead de runtime, cómodamente por debajo de 1,5 GB para lotes pequeños con `max_length` 128.
- En cuantización de 8 bits: alrededor de 0,15-0,2 GB de pesos. En 4 bits: aproximadamente 0,1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM. En la práctica funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y en GPUs de portátil (GTX 1650 o superior) siempre que quepa el batch deseado.
- Cabe cómodamente en GPU consumer: sí, incluso en GPU integradas modestas o en CPU para inferencia por lotes con `bf16` desactivado.
- Opciones de despliegue: Hugging Face Transformers (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference` presente en el repositorio), endpoints de Hugging Face, ONNX Runtime, TorchScript y llama.cpp no aplica (no es un modelo GGUF). vLLM y TGI no son el foco habitual para un encoder de 150 M, aunque pueden servirlo.
- Latencia y throughput estimados: no disponible de forma publicada. Como referencia estructural, un encoder de 150 M con `max_length` 128 suele procesar cientos de ejemplos por segundo en una RTX 4090 y decenas en CPU, pero no es un dato confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_10-ag_news` | 149,6 M | Hasta 8192 (base); 128 en este ajuste | 0.9495 accuracy / macro F1 | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | 149,6 M | Hasta 8192 | No disponible (es el modelo base sin ajuste en AG News) | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en AG News | ~110 M | 512 | No disponible en la búsqueda | Apache 2.0 | Múltiples repos en Hugging Face |
| RoBERTa-base fine-tuned en AG News | ~125 M | 512 | No disponible en la búsqueda | MIT/Apache 2.0 según repo | Múltiples repos en Hugging Face |

La comparación cuantitativa con ajustes concretos de BERT o RoBERTa en AG News no está disponible en la información proporcionada; los valores de la tabla de BERT y RoBERTa se refieren al modelo base y no a resultados verificados de este benchmark.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos, pero al entrenarse sobre AG News el modelo hereda la distribución editorial del corpus y puede desplazarse hacia etiquetas sobrerrepresentadas en dominios o idiomas distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en titulares ambiguos o fuera de las cuatro categorías (por ejemplo, titulares de opinión o mixtos).
- Limitaciones de contexto e idioma: el ajuste trunca a 128 tokens, de modo que titulares largos o textos de entrada más extensos se recortan y pierden información. Solo está entrenado en inglés; los resultados en otros idiomas no están evaluados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No hay cláusulas adicionales de uso.
- Caveat de producción: el modelo es una ejecución única de 20 semillas; la métrica declarada no está verificada externamente y corresponde a una sola semilla. La reproducibilidad bit a bit solo está garantizada con la GPU (RTX 5070 Ti) y el stack de software exactos del autor.
- La head de clasificación y el dropout se inicializan con la semilla 10; pequeñas variaciones de la semilla cambian métricas y predicciones, por lo que conviene validar contra el resto de semillas del conjunto antes de usar el modelo como referencia de producción.
- El orden de `eval_logits.npy` se reconstruyó invirtiendo un `LengthGroupedSampler` con semilla; la accuracy frente a las etiquetas del dataset coincide con `metrics.json`, pero una reordenación incorrecta por parte del usuario invalidaría cualquier análisis posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_10-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento (carpeta `training/` del repositorio)
- Paper de ModernBERT: no disponible en la información proporcionada
- Blog técnico o demo: no disponible en la información proporcionada
