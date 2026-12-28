# finetunes/modernbert-seed_19-20newsgroups

## Resumen
`modernbert-seed_19-20newsgroups` es un modelo de clasificación de texto en inglés derivado de `answerdotai/ModernBERT-base`, publicado por el usuario `finetunes` y ajustado sobre el conjunto `SetFit/20_newsgroups` (20 clases). Forma parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino (`19` en este caso), concebida para estudiar la variabilidad entre semillas.

El modelo tiene 149.620.244 parámetros y está pensado para tareas de clasificación de documentos (noticias o textos largos de hasta 512 tokens), no para generación. Su interés no es tanto el rendimiento absoluto —accuracy de 0,7333 y macro F1 de 0,7243 en el split de test— como su valor metodológico: incluye logits y embeddings de evaluación para reproducir el análisis de sensibilidad a la semilla.

Al estar publicado bajo licencia Apache 2.0 y en formato `safetensors` con integración directa en `transformers` y `text-embeddings-inference`, puede desplegarse con infraestructura estándar del ecosistema Hugging Face, aunque su licencia y disponibilidad lo sitúan como un artefacto de investigación más que como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT base) con cabeza lineal de clasificación |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante el ajuste fino); contexto nativo del modelo base no disponible en la información |
| Tipos de cuantizacion | No disponible en la información (los pesos se distribuyen en `safetensors` en precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (compatible con `transformers`) |

## Arquitectura y entrenamiento
El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder de arquitectura ModernBERT, y añade una cabeza de clasificación lineal de 20 clases. El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando sobre `test`. La longitud máxima de secuencia fue de 512 tokens con truncado, durante 4 épocas, con batch de 8 y acumulación de 2 (batch efectivo 16).

La optimización empleó AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificación lineal con 6 % de warmup y precisión `bf16`. No hubo selección de modelo: se publica el estado tras la última época. El ajuste completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La única fuente de variación entre las 20 ejecuciones de la serie es la semilla de ajuste (`19`), que determina la inicialización de la cabeza del clasificador, el dropout y el orden de los datos. Se activaron algoritmos deterministas, por lo que la igualdad bit a bit solo se garantiza con la misma GPU y pila de software. El repositorio incluye además `eval_logits.npy` (logits de cada ejemplo de test) y `eval_embeddings.npy` (entrada en float16 de la capa lineal final).

## Capacidades
- Clasificación de texto en inglés en 20 categorías temáticas (noticias de `20newsgroups`).
- Inferencia directa con `pipeline("text-classification")` de `transformers`.
- Soporte de embeddings de representación intermedios (`eval_embeddings.npy` publicado) para análisis de representaciones.
- Integración con `text-embeddings-inference` y compatibilidad con endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes, multimodalidad ni inglés distinto de otros idiomas.
- Reproducción determinista bajo la misma GPU y versiones de software documentadas.

## Casos de uso
- Estudio de variabilidad entre semillas: el modelo se compara con las otras 19 ejecuciones de la serie para cuantificar el efecto de la semilla en accuracy y macro F1, usando los logits publicados.
- Evaluación de estabilidad de clasificadores: los logits `eval_logits.npy` permiten construir intervalos de confianza de la predicción entre semillas y analizar ejemplos sensibles.
- Clasificación de noticias o documentos técnicos por tema: el modelo asigna una de 20 etiquetas a textos largos hasta 512 tokens, útil en prototipos de enrutamiento de contenido editorial.
- Enrutamiento de tickets y soporte: con la cabeza de 20 clases reentrenada o interpretada como categorías temáticas, sirve para asignar incidencias en pipelines internos solo en inglés.
- Base para ajuste fino posterior: al ser un checkpoint `safetensors` con licencia Apache 2.0 y 149,6 M de parámetros, puede reentrenarse sobre taxonomías propias con coste moderado.
- Investigación de representaciones: los embeddings de la última capa lineal permiten análisis de clusters, separabilidad y transferencia entre clases.
- Benchmark interno de pipelines de clasificación: sirve como referencia reproducible en CI para detectar regresiones con nuevas versiones de `transformers` o `torch`.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset (split test) | Valor |
|---|---|---|
| Accuracy | SetFit/20_newsgroups | 0,7333 |
| F1 macro | SetFit/20_newsgroups | 0,7243 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en VRAM: con 149,6 M de parámetros en `safetensors` (fp32/bf16), la huella estimada es de aproximadamente 0,3–0,6 GB en fp16/bf16 y en torno a 0,6 GB en fp32, más overhead de activaciones para 512 tokens.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5070 Ti; cualquier GPU con ≥ 4 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: sí, desde RTX 3060/4060 hasta modelos superiores, y también en CPU para lotes pequeños.
- Despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` y endpoints compatibles de Hugging Face. No se documenta soporte `GGUF`/`llama.cpp`/Ollama en la información.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (3,7 min para 4 épocas en RTX 5070 Ti).

## Comparativa con modelos similares
No se han proporcionado datos comparativos con otros modelos en la información disponible. Las alternativas naturales serían el propio `answerdotai/ModernBERT-base` (modelo base sin cabeza de clasificación, 149,6 M de parámetros, licencia Apache 2.0) y otras ejecuciones de la misma serie `finetunes` con semillas distintas, pero no se dispone de métricas de esas alternativas en la información.

| Modelo | Parametros | Contexto | Accuracy (20NG test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_19-20newsgroups | 149,6 M | 512 (ajuste) | 0,7333 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | no disponible | No aplica (modelo base) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` | 149,6 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Solo entrenado y evaluado en inglés; no se garantiza rendimiento en otros idiomas.
- El conjunto `20newsgroups` es antiguo y poco representativo de texto actual; el accuracy de 0,7333 no es extrapolable a dominios modernos.
- Los logits y métricas son reproducibles bit a bit solo con la misma GPU y versiones de software documentadas; en otros entornos pueden variar.
- Al no haber selección de modelo y ser solo una semilla de 20, el rendimiento puede diferir notablemente entre ejecuciones de la serie.
- No es un modelo generativo: no sirve para diálogo, resumen ni generación de código.
- Riesgo de sesgo derivado de las categorías y terminología de `20newsgroups` (grupos temáticos de la década de 1990).
- Aunque la licencia Apache 2.0 permite uso comercial, no hay validación en producción ni garantía de calibración de probabilidades.
- Los pesos se publican en `safetensors` completos; se recomienda convertir y cuantizar antes de desplegar en entornos con VRAM limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_19-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento: https://huggingface.co/finetunes/modernbert-seed_19-20newsgroups/tree/main/training
