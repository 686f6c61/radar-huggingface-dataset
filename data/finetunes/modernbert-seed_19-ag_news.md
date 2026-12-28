# finetunes/modernbert-seed_19-ag_news

## Resumen

`modernbert-seed_19-ag_news` es un modelo de clasificación de texto en inglés obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (mundo, deportes, negocios y ciencia/tecnología). Lo publica el usuario `finetunes` como parte de una familia de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, la semilla 19), por lo que su propósito principal es estudiar la variación entre semillas.

El modelo tiene 149.607.940 parámetros y una ventana de contexto máxima de 128 tokens durante el entrenamiento (con truncado), suficiente para titulares y cuerpos breves de noticias. Su relevancia es metodológica: publica los logits de evaluación (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) para todos los ejemplos del split de test, lo que permite analizar estabilidad, calibración y varianza entre semillas más allá de una única métrica agregada.

Con una precisión de 0,9486 y un F1 macro de 0,9485 en test, el resultado es competitivo para una tarea de clasificación de noticias de cuatro clases, con la ventaja de una licencia Apache 2.0 y un formato estándar de `transformers` con pesos en `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención lineal y capa de clasificación de 4 clases) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento); max_length de `ModernBERT-base` no especificada en la ficha |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors`; compatible con cuantización estándar de `transformers`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer modernizado que sustituye la atención cuadrática por atención lineal y rota las posiciones, lo que permite procesar secuencias más largas con menor coste. Sobre ese backbone se añade una cabeza de clasificación lineal para las cuatro clases de `ag_news` y se ajusta de extremo a extremo.

El ajuste fino se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), evaluando en `test`, con `max_length` de 128 tokens truncados, 2 épocas, tamaño de lote de 32 sin acumulación, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay de 0,01, planificación lineal con un 6 % de warmup y precisión `bf16`. No se aplicó selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) fue 19.

La reproducibilidad es un objetivo explícito del autor: se publican el código, la configuración y el `uv.lock` en el directorio `training/` del repositorio, se habilitaron algoritmos deterministas y se documentan las versiones exactas de las dependencias (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1). Igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (mundo, deportes, negocios, ciencia/tecnología).
- Inferencia con la API estándar de `transformers` (`pipeline("text-classification")`).
- Compatibilidad con Text Embeddings Inference y con los endpoints de Hugging Face, según las etiquetas del repositorio.
- Evaluación reproducible: logits por ejemplo (`eval_logits.npy`) y embeddings de entrada de la última capa lineal en `float16` (`eval_embeddings.npy`) para el split de test en orden de dataset.
- No dispone de generación de texto, razonamiento de múltiples pasos, tool calling, capacidades de agente, visión ni audio: es un clasificador especializado.
- Multilingüismo: solo inglés; no se declara soporte para otras lenguas.

## Casos de uso

- Clasificación automática de titulares de noticias en flujos de agregación: el modelo etiqueta cada titular en una de las cuatro categorías con una precisión de 0,9486 en test, suficiente para enrutado de contenidos en pipelines editoriales.
- Estudio de varianza entre semillas: al ser una de 20 ejecuciones con la misma configuración y semilla distinta, permite medir cuánto oscila la precisión entre inicializaciones y estimar intervalos de confianza realistas para una tarea.
- Evaluación de calibración y robustez: los logits por ejemplo publicados permiten recalcular métricas como ECE, curvas precision-recall o análisis de casos límite sin tener que reentrenar el modelo.
- Transferencia y destilación: los embeddings de la última capa lineal pueden usarse como características congeladas en modelos de clasificación o clustering de noticias más específicos.
- Clasificación de contenido en producción de bajo coste: con 149,6 M de parámetros cabe en GPU de consumo y con cuantización reduciría aún más el requisito de VRAM, por lo que puede desplegarse en servicios de clasificación de texto de alto volumen.
- Benchmark de referencia en investigación sobre reproducibilidad: sirve como punto de comparación contra otros modelos afinados sobre `ag_news` cuando se documenta semilla y configuración, ya que este repositorio publica todos los detalles experimentales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), no verificados de forma independiente:

| Métrica (split test de `ag_news`) | Valor |
|---|---|
| Accuracy | 0,9486 |
| Macro F1 | 0,9485 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un clasificador de texto de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,6 M de parámetros; en FP32 ocupa aproximadamente 0,6 GB de pesos, y en FP16 o BF16 alrededor de 0,3 GB, sin contar activaciones. Es manejable en cualquier GPU moderna y en CPU con latencias aceptables para lotes pequeños.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 5070 Ti; para inferencia no se requiere hardware de centro de datos y una GPU de consumo de gama media o incluso CPU es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier NVIDIA RTX o equivalente, y también en CPU para clasificación de baja latencia con batch reducido.
- Opciones de despliegue: `transformers` (vía `pipeline`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints gestionados de Hugging Face (etiqueta `endpoints_compatible`) y servidores de inferencia que carguen el formato safetensors para modelos encoder. No se documenta GGUF ni soporte de llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modernbert-seed_19-ag_news` | 149,6 M | 128 tokens (truncado en entrenamiento) | Accuracy 0,9486 / Macro F1 0,9485 | apache-2.0 | Hugging Face, `safetensors`, `transformers` |
| `answerdotai/ModernBERT-base` (modelo base) | 149,6 M | No especificada en esta ficha | No disponible (no afinado en `ag_news`) | apache-2.0 | Hugging Face |
| Otras ejecuciones de la familia `finetunes` (20 semillas) | 149,6 M | 128 tokens | No disponibles en esta ficha (solo seed 19) | apache-2.0 | Hugging Face |

No se dispone de datos en la información proporcionada para comparar con clasificadores alternativos sobre `ag_news` (BERT-base afinado, DistilBERT, RoBERTa u otros), por lo que la comparativa se limita al alcance de la familia de ejecuciones publicada.

## Limitaciones y advertencias

- Sesgos: entrenado únicamente con `ag_news`, un corpus de noticias en inglés de un conjunto de fuentes acotado; puede presentar sesgos de dominio y de idioma si se aplica fuera de ese contexto.
- Riesgo de alucinación: irrelevante en el sentido generativo, pero es posible una clasificación errónea con alta confianza en textos atípicos; se recomienda calibrar con los logits publicados.
- Limitaciones de contexto e idioma: el entrenamiento truncó las secuencias a 128 tokens, por lo que textos más largos pierden información; el modelo solo está declarado para inglés.
- Generalización: la clasificación está restringida a las cuatro clases de `ag_news`; no debe usarse como clasificador abierto sin un nuevo ajuste fino.
- Licencia: Apache 2.0, permite uso comercial y modificación con atribución; no obstante, conviene revisar las condiciones de uso del dataset de entrenamiento (`fancyzhx/ag_news`) por si imponen restricciones adicionales.
- Caveats de producción: los resultados de test no están verificados de forma independiente; la reproducibilidad bit a bit solo está garantizada en el mismo hardware y pila de software; el archivo `eval_logits.npy` fue reordenado al orden del split de test invirtiendo un sampler, por lo que el uso de esos archivos exige atención al orden de filas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/finetunes/modernbert-seed_19-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/fancyzhx/ag_news
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
