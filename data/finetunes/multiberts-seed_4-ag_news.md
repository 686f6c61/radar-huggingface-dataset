# finetunes/multiberts-seed_4-ag_news

## Resumen

`finetunes/multiberts-seed_4-ag_news` es un modelo de clasificación de texto en inglés basado en `google/multiberts-seed_4`, un checkpoint BERT preentrenado con la semilla 4 del proyecto MultiBERTs de Google. Ha sido ajustado por el usuario `finetunes` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business, Sci/Tech).

El modelo forma parte de una serie de cinco ejecuciones (seeds 0 a 4) en las que la semilla de preentrenamiento y la de ajuste coinciden, con el objetivo de estudiar la variabilidad entre semillas en el rendimiento de modelos BERT. Es, por tanto, una pieza de investigación reproducible más que un modelo orientado a producción.

Con 109,5 millones de parámetros y una longitud máxima de entrada de 128 tokens durante el entrenamiento, el modelo alcanza un 94,57 % de accuracy y macro F1 en el split de test de AG News. Su licencia Apache 2.0 y su formato estándar de Transformers lo hacen directamente desplegable con la librería `transformers` o con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento; el BERT base soporta hasta 512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion dinamica posible via transformers/bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT encoder-only de 109,5 millones de parámetros, derivado de `google/multiberts-seed_4` (commit `8e1f8267eedb194a9779d1010656fc19e30b4e69`), que a su vez es un checkpoint del proyecto MultiBERTs de Google: una colección de modelos BERT preentrenados con distintas semillas para estudiar la varianza entre ejecuciones. Sobre esa base se añadió una cabeza de clasificación de 4 clases y se ajustó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenamiento y `test` para evaluación.

El ajuste se realizó con `max_length` de 128 tokens (truncando entradas más largas), 2 épocas, batch size 32 sin acumulación de gradientes, optimizador AdamW con learning rate 2e-5, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de preentrenamiento (MultiBERTs) y la de ajuste (inicialización de la cabeza, dropout y orden de datos) son ambas 4, y se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y stack de software. El código completo de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto en inglés en 4 categorías de noticias (World, Sports, Business, Sci/Tech) sobre el esquema de AG News.
- Generación de etiquetas con puntuaciones de confianza mediante la pipeline `text-classification` de Transformers.
- Inferencia por lotes y en tiempo real con entradas de hasta 128 tokens (truncado).
- Integración con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador encoder-only.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación automática de titulares y resúmenes de noticias en inglés: el modelo asigna una de las cuatro categorías de AG News con un 94,57 % de accuracy, adecuado para enrutar contenidos en agregadores o pipelines de ingestión.
- Estudio de reproducibilidad y varianza entre semillas: al ser una de cinco ejecuciones con semillas emparejadas, se usa para medir cuánto varía el rendimiento de un BERT fine-tuned según la semilla de preentrenamiento y de ajuste.
- Línea base (baseline) en experimentos de clasificación de texto: su configuración de entrenamiento documentada (2 épocas, lr 2e-5, batch 32, max_length 128) sirve como referencia reproducible para comparar técnicas de ajuste.
- Filtrado y organización de corpus de noticias: permite etiquetar grandes volúmenes de texto en inglés antes de análisis posteriores (topic modeling, búsqueda semántica o dashboards de tendencias).
- Moderación y triaje de contenidos informativos: clasificación rápida de piezas en categorías temáticas para priorizar revisiones humanas o dirigir flujos de trabajo.
- Prototipado de servicios de clasificación con `transformers` o Text Embeddings Inference: su tamaño (109,5 M de parámetros, 0,4 GB de repo) permite desplegarlo en una sola GPU consumer o incluso en CPU para pruebas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| fancyzhx/ag_news | test | Accuracy | 0.9457 |
| fancyzhx/ag_news | test | Macro F1 | 0.9457 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32/bf16 para el modelo de 109,5 M de parámetros, más el overhead de activaciones según el batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en CPU para inferencia en lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo (2 épocas sobre AG News) tardó 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_4-ag_news | 109,5 M | 128 (entrenamiento) | Accuracy 0.9457, macro F1 0.9457 | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie MultiBERTs-AG News (seeds 0-3) | 109,5 M | 128 (entrenamiento) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |
| BERT base fine-tuned en AG News (referencia generica) | ~110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de BERT y entrenarse con noticias en inglés, puede heredar sesgos de dominio y de idioma del corpus.
- Riesgo de alucinacion: no aplica como generador de texto; el riesgo es de clasificación errónea en entradas fuera de dominio o con vocabulario muy distinto al de AG News.
- Limitaciones de contexto e idioma: el entrenamiento usó `max_length` de 128 tokens con truncado, por lo que textos más largos pierden información; el modelo solo está entrenado para inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; se recomienda revisar las obligaciones de la licencia del modelo base `google/multiberts-seed_4`.
- Caveat para producción: es un modelo de investigación orientado a estudiar variación entre semillas, sin selección de checkpoint (se publica la última época); las métricas del `model-index` están marcadas como no verificadas.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y stack de software documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
