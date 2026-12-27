# finetunes/multiberts-seed_10-imdb

## Resumen
multiberts-seed_10-imdb es un modelo de clasificación de texto en inglés obtenido mediante el ajuste fino de `google/multiberts-seed_10` sobre el conjunto de datos `stanfordnlp/imdb` (dos clases: opinión positiva y negativa). Lo publica el autor `finetunes` y forma parte de una serie de 20 ejecuciones con semillas distintas pensada para estudiar la variabilidad seed-a-seed en entrenamiento.

Arquitectónicamente es un transformer BERT de 109,48 millones de parámetros, con ventana máxima de 512 tokens en el ajuste fino y cuantización estándar de pesos safetensors. Su relevancia no radica en superar el estado del arte, sino en ofrecer reproducibilidad determinista: la card documenta semilla de preentrenamiento, semilla de ajuste fino, commits, versiones exactas de software y el hardware empleado, junto con los logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) del conjunto de test.

El modelo consigue una precisión de 0,944 en el split de test de IMDB. Es una pieza de investigación sobre variabilidad y linaje de modelos, no un clasificador pensado para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (familia `google/multiberts-seed_10`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncados durante el ajuste fino) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `google/multiberts-seed_10` (commit `2eb55a013190f8ec91466b5cd9404699b379f48a`), un BERT base de 109,48 millones de parámetros preentrenado con semilla 10 dentro de la familia MultiBERTs. Sobre él se añade una cabeza de clasificación binaria y se ajusta en el conjunto `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando en `train` y evaluando en `test`.

El ajuste fino usa `max_length` 512 con truncado, 2 épocas, batch de 8 con 2 pasos de acumulación (tamaño efectivo 16), AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No hay selección de modelo: se publica la última época. El entrenamiento tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) es también 10, de modo que pretraining y fine-tuning comparten semilla; cada una de las 20 ejecuciones de la serie varía ambas fuentes de aleatoriedad.

Se activaron algoritmos deterministas y se documentan las versiones del entorno (`transformers` 5.27.1, `torch` 2.16.0, `accelerate` 1.16.0, `datasets` 5.2.0, entre otras). Una caveat técnica relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecución); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, por lo que la reproducción bit a bit exige el mismo kernel y pila de software.

## Capacidades
- Clasificación de texto binaria en inglés: etiqueta cada texto como opinión positiva o negativa sobre el dominio IMDB.
- Para inferencia, `eval_logits.npy` contiene los logits de cada ejemplo de test en orden de dataset y `eval_embeddings.npy` (float16) la entrada de la capa lineal final para los mismos ejemplos.
- Clasificación con truncado a 512 tokens: los textos de mayor longitud se recortan.
- Compatible con la librería `transformers` (`pipeline("text-classification")`) y con `text-embeddings-inference`.
- No tiene capacidad de tool calling, agentes, razonamiento multi-paso ni modo thinking documentada; es un clasificador discriminativo, no generativo.
- Sin capacidades multilingües: el modelo está orientado únicamente a inglés.
- Sin visión, audio ni generación de texto: su salida es una predicción de clase.

## Casos de uso
- Análisis de sentimiento sobre reseñas de películas: sirve directamente sobre el dominio de entrenamiento (IMDB, 25.000 ejemplos por split) con 0,944 de precisión, útil para validar pipelines de texto antes de pasar a dominios nuevos.
- Estudio de variabilidad seed-a-seed: al existir 20 ejecuciones con semillas distintas, permite medir la dispersión del rendimiento atribuible al preentrenamiento y al ajuste fino, y comparar representaciones con `eval_embeddings.npy`.
- Auditoría de reproducibilidad: la documentación de commits, semillas y versiones permite replicar el entrenamiento y verificar modelos publicados en entornos controlados.
- Análisis de logits y calibración: `eval_logits.npy` facilita calcular curvas de confianza o aplicar umbrales sobre los 25.000 ejemplos de test sin volver a ejecutar el modelo.
- Línea base en experimentos de clasificación: como BERT base ajustado en 2 épocas, es un punto de referencia económico (3,6 minutos en una GPU consumer) para probar técnicas de fine-tuning o regularización.
- Extracción de características para tareas downstream: los embeddings de la penúltima capa pueden reutilizarse como entradas fijas en clasificadores lineales o búsqueda por similitud en textos de temática cinematográfica.
- Filtrado de reseñas en pipelines internos de moderación o análisis: adecuado cuando el dominio es similar a críticas de cine en inglés y la longitud cabe en 512 tokens.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,944 |
| Macro F1 | stanfordnlp/imdb, test | 0,944 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, GLUE, SuperGLUE u otros).

## Requisitos de hardware
- VRAM estimada para inferencia en float32: alrededor de 0,44 GB solo de pesos (109,48 M parámetros), más el overhead de activaciones, del orden de 1-1,5 GB con batch pequeño y secuencias de 512 tokens.
- En float16 o bf16 los pesos ocupan unos 0,22 GB; es ejecutable con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier NVIDIA con al menos 2 GB de VRAM para inferencia en batch 1; una RTX 5070 Ti (hardware usado en el entrenamiento) ejecuta el ajuste fino completo en 3,6 minutos. GPUs de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en consumer GPU: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o inferiores con 2 GB o más.
- Opciones de despliegue: `transformers` (`pipeline("text-classification")`), `text-embeddings-inference` (etiqueta explícita en el repo), y, al ser pesos safetensors de BERT, exportación a ONNX o GGUF si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDB test | Licencia | Notas |
|---|---|---|---|---|---|
| multiberts-seed_10-imdb | 109,48 M | 512 | 0,944 accuracy / 0,944 macro F1 | apache-2.0 | Esta ficha; run 10 de 20 con semillas alineadas |
| Otras ejecuciones multiberts-seed_k-imdb | 109,48 M | 512 | no disponible en esta informacion | apache-2.0 | Misma receta con semillas distintas; sirven como comparación de variabilidad |
| BERT base ajustado en IMDB (referencias generales) | 109,48 M | 512 | no disponible en esta informacion | apache-2.0 | Arquitectura idéntica; no hay datos declarados aquí para comparar |
| Modelos RoBERTa/DistilBERT ajustados en IMDB | no disponible | no disponible | no disponible en esta informacion | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- Dominio limitado: está ajustado exclusivamente sobre reseñas de IMDB en inglés; el rendimiento fuera de ese dominio o en otros idiomas no está caracterizado.
- Truncado a 512 tokens: reseñas más largas pierden el final del texto; conviene truncar coherentemente en producción.
- Sin selección de modelo: se publica la última época, por lo que no hay garantía de que sea el mejor checkpoint a lo largo del entrenamiento.
- Riesgo de sobreajuste al split de test de IMDB en la cifra de 0,944 si se repite en experimentos con el mismo benchmark; los resultados declarados no están verificados externamente (`verified: false`).
- Los sesgos del preentrenamiento de MultiBERTs no están documentados en la información disponible; no hay análisis de sesgos de género, etnia o punto de vista en la card.
- Riesgo de alucinación no aplica en sentido generativo: el modelo solo emite una etiqueta binaria y su probabilidad.
- Reproducción bit a bit condicionada al kernel GELU del Hub (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) y a la misma GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se mantengan los avisos de licencia y copyright.
- Popularidad mínima: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_10-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_10
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
