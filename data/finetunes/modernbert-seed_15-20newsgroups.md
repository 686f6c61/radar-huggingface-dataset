# finetunes/modernbert-seed_15-20newsgroups

## Resumen

`modernbert-seed_15-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al ajustar `answerdotai/ModernBERT-base` sobre el conjunto `SetFit/20_newsgroups`, una tarea de clasificación en 20 clases de mensajes de grupos de noticias. Lo publica la cuenta `finetunes` y forma parte de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo varían en la semilla de ajuste fino (en este caso, la semilla 15), con el objetivo explícito de estudiar la variabilidad entre semillas.

El modelo tiene 149.620.244 parámetros (encoder tipo transformer con atención de soporte largo) y se entrenó con longitud máxima de 512 tokens truncados, durante 4 épocas en una NVIDIA GeForce RTX 5070 Ti (3,7 minutos de entrenamiento). Con la semilla 15 alcanza una precisión de 0,7237 y un macro F1 de 0,7137 en el split de test, valores declarados por el autor sin verificación externa.

Su relevancia es metodológica más que de producto: publica los logits (`eval_logits.npy`) y las representaciones de la última capa (`eval_embeddings.npy`) de cada ejemplo de test en orden de dataset, lo que permite analizar variabilidad entre semillas, calibrar, hacer ensembles o estudiar sesgos del clasificador sin reentrenar. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con `transformers` o Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, modelo base `answerdotai/ModernBERT-base`) |
| Parametros totales | 149.620.244 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado); el modelo base soporta contextos más largos, no detallado en la model card |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/ONNX no publicadas en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB); incluye `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

Backbone `ModernBERT-base` de Answer.AI, un encoder transformer de 149,6 millones de parámetros con atención de ventana deslizante y componentes de atención de contexto largo, adaptado aquí como cabeza de clasificación de 20 clases mediante una capa lineal final. El ajuste fino usa `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) entrenando con `train` y evaluando con `test`, con `max_length` de 512 y truncado.

Hiperparámetros: 4 épocas, batch de 8 con acumulación de 2, AdamW con lr 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup, precisión bf16 y hardware NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). No se aplica selección por validación: se publica el modelo tras la última época. La única fuente de aleatoriedad controlada es la semilla de ajuste fino (`15`), que afecta a la inicialización de la cabeza clasificadora, el dropout y el orden de datos. Se activaron algoritmos deterministas y se señala que la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y con el mismo stack de software. Una advertencia técnica relevante: como se usó `train_sampling_strategy: group_by_length`, `transformers` 5 también agrupa por longitud los lotes de evaluación; los logits publicados se reordenaron al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su precisión frente a las etiquetas coincide con `metrics.json`. El código completo de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`).

## Capacidades

- Clasificación de texto en inglés en 20 clases temáticas (categorías de 20 Newsgroups, como astronomía, deportes, hardware, política, religión o vehículos), salida de logits por clase y etiqueta predicha.
- Integración estándar con `transformers` mediante `pipeline("text-classification")`.
- Extracción de representaciones: el repo publica las representaciones de entrada de la capa lineal final para los ejemplos de test, útiles para fine-tuning posterior o búsqueda por similitud.
- Compatibilidad con endpoints y con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible` según los tags del Hub).
- No soporta tool calling ni function calling: es un modelo discriminativo de clasificación, no generativo.
- No tiene modo de razonamiento ni etiquetas think, ni capacidades de visión o audio.
- No es un modelo multilingüe: solo inglés en la metadata y en los datos de entrenamiento.
- Clasificación por secuencia completa con truncado a 512 tokens; los textos más largos pierden información.

## Casos de uso

- Estudio de variabilidad entre semillas: la serie de 20 ejecuciones con la misma configuración y solo semilla distinta permite medir cuánto oscilan precisión y macro F1 entre semillas; útil para dimensionar la incertidumbre experimental de un fine-tuning corto.
- Construcción de ensembles por semilla: promediar logits de las 20 ejecuciones (convirtiendo los `.npy` en tensores) suele mejorar la estabilidad frente a un único clasificador, dado que cada modelo expone logits de test en el mismo orden.
- Arranque caliente para clasificación de noticias o foros: con 20 clases ya aprendidas y 512 tokens de contexto, sirve como punto de partida para tareas de etiquetado de contenido en inglés con pocos datos adicionales.
- Pipeline de moderación o ordenación de foros en inglés: clasificar hilos de discusión técnica por temática permite enrutar a comités, etiquetas o comunidades por categoría.
- Filtrado y deduplicación de corpus: usar las representaciones de la última capa como características para agrupar documentos similares o detectar duplicados en colecciones de texto en inglés.
- Análisis de calibración y sesgos: con logits por ejemplo de test se pueden trazar curvas de fiabilidad, comparar confianza con etiquetas reales y detectar clases con peor rendimiento (relevante porque el macro F1, 0,7137, es inferior a la precisión, 0,7237, lo que indica clases minoritarias peor resueltas).
- Baseline académico reproducible: la configuración, commits, versiones de paquetes y hardware están documentados, lo que permite reproducir la corrida en una GPU equivalente y comparar cambios de hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,7237 |
| Macro F1 | 0,7137 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparativas oficiales frente a otros modelos. El autor tampoco publica desglose por clase ni intervalo de confianza.

## Requisitos de hardware

- Inferencia en fp16/bf16: con 149,6 millones de parámetros, los pesos ocupan aproximadamente 0,3 GB; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- Inferencia en fp32: aproximadamente 0,6 GB de pesos, más activaciones; viable en CPU para lotes pequeños.
- GPU recomendadas: cualquier NVIDIA Ampere o superior con al menos 4-8 GB para clasificación en lotes; las GPU de datacenter (A100, H100) solo tienen sentido para lotes muy grandes o servicios de alta concurrencia.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y también en la RTX 5070 Ti empleada para el entrenamiento.
- Opciones de despliegue: `transformers` (pipeline estándar), Text Embeddings Inference (label de TEI y compatible con endpoints), servidores de inferencia con soporte de clasificación; no se publica conversión a GGUF ni a Ollama en el repo, aunque la conversión es sencilla al ser un encoder pequeño.
- Latencia y throughput: no disponible; el único dato temporal publicado es que el ajuste fino completo (4 épocas) tardó 3,7 minutos en una RTX 5070 Ti.
- Nota sobre reordenación: si se consumen `eval_logits.npy` o `eval_embeddings.npy`, hay que respetar que están en orden del split de test del dataset, no en orden de lotes del sampler.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 20 Newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_15-20newsgroups | 149,6 M | 512 tokens en este fine-tuning (base con contexto largo) | Accuracy 0,7237; macro F1 0,7137 (test, autor) | Apache 2.0 | Hugging Face, safetensors |
| answerdotai/ModernBERT-base | 149,6 M | Contexto largo (según modelo original) | No disponible para esta tarea | Apache 2.0 | Hugging Face, safetensors |
| Otras ejecuciones de la misma serie (`finetunes`, semillas distintas) | 149,6 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Clasificadores basados en BERT-base para 20 Newsgroups | No disponible | 512 tokens típicos | No disponible en la información proporcionada | No disponible | No disponible |

No hay datos comparativos publicados en la información disponible para modelos alternativos en esta tarea; la comparativa se limita a la propia serie de semillas y al modelo base.

## Limitaciones y advertencias

- Sesgos de datos: entrenado solo con `SetFit/20_newsgroups`, un corpus histórico y muy marcado por la comunidad de usuarios de grupos de noticias de los años noventa; el modelo puede reflejar los sesgos de tema y estilo de esos textos.
- Dominio estrecho: 20 clases fijas; fuera de esas categorías o con textos de otro dominio (soporte técnico, noticias modernas, redes sociales) la precisión puede caer sin que el modelo lo indique.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de etiquetas equivocadas con confianza alta, especialmente en clases con menos ejemplos, coherente con el macro F1 inferior a la accuracy.
- Idioma: solo inglés; textos en castellano u otros idiomas pueden producir clasificaciones erráticas.
- Truncado: la longitud de entrenamiento fue 512 tokens, por lo que documentos más largos pierden información; el modelo base original soporta contextos mayores, pero este ajuste no lo aprovecha.
- Validación: no hubo selección por validación; se publica el estado tras la cuarta época, lo que puede no ser el punto óptimo y favorece la variabilidad entre semillas.
- Riesgo de sobreajuste a longitud: el uso de `group_by_length` en el entrenamiento introduce la advertencia de agrupación por longitud también en evaluación; si se reproduce el pipeline con otras versiones de `transformers`, hay que revisar el orden de logits.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado; en otro hardware los resultados pueden variar ligeramente.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de idoneidad ni análisis de seguridad.
- Métricas no verificadas: las cifras de accuracy y F1 están declaradas por el autor y marcadas como `verified: false` en el model-index.
- Cero tracción pública: 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de calidad en producción.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_15-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento y configuración: directorio `training/` dentro del repositorio del modelo, commit `a7a435d982a734732e9a7c268fb509f26012785d`
- Paper o blog adicionales: no disponible en la información proporcionada
