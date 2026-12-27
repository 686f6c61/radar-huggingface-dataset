# finetunes/modernbert-seed_6-20newsgroups

## Resumen

modernbert-seed_6-20newsgroups es un ajuste fino (fine-tuning) del modelo base answerdotai/ModernBERT-base para clasificación de texto en 20 categorías del corpus 20newsgroups. Lo publica el usuario finetunes como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y arquitectura que solo difieren en la semilla de ajuste (en este caso, la semilla 6), con el objetivo de estudiar la variabilidad entre semillas en tareas de clasificación.

El modelo es un transformer encoder de ModernBERT con 149.620.244 parámetros totales, ventana de contexto de 512 tokens (longitud máxima empleada en el entrenamiento) y licencia Apache 2.0. Se distribuye en formato safetensors y es compatible con la librería transformers y con Text Embeddings Inference, además de exponer endpoints compatibles.

Su relevancia es metodológica más que de rendimiento puntero: al publicar los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) de todos los ejemplos del split de test, permite analizar la estabilidad de las predicciones y la varianza entre semillas. En el split de test alcanza una accuracy de 0,7335 y un macro F1 de 0,7228, métricas declaradas por el autor y no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza de clasificación lineal de 20 clases |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ajuste fino) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en bf16/fp32 según el repo; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB; incluye `eval_logits.npy` y `eval_embeddings.npy` en float16) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) y añade una cabeza de clasificación sobre el token de representación para predecir una de las 20 clases de SetFit/20_newsgroups (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`). El ajuste se realizó sobre el split `train` y se evaluó en `test`, con truncado a 512 tokens, 4 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 5e-5, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un eje explícito del proyecto. Se fijó la semilla de ajuste 6 (inicialización de la cabeza, dropout y orden de datos), se habilitaron algoritmos deterministas y se documentan versiones exactas de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, entre otras), además del código y el `uv.lock` en el directorio `training/`. Como caveat técnico, el autor advierte que la igualdad bit a bit solo cabe esperar en la misma GPU y stack de software, y que `eval_logits.npy` se reordenó al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, dado que transformers 5 agrupa también los batches de evaluación por longitud.

## Capacidades

- Clasificación de texto en 20 categorías de grupos de noticias en inglés.
- Razonamiento semántico de nivel encoder sobre documentos de hasta 512 tokens, con truncado del resto.
- Inferencia por lotes mediante `transformers` y el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Exposición de embeddings de la última capa lineal (`eval_embeddings.npy` en float16) para análisis de representaciones.
- Exportación de logits por ejemplo (`eval_logits.npy`) en el orden del split de test, útil para estudios de calibración y varianza.
- No es un modelo generativo: no soporta tool calling, agentes, modo de razonamiento ni generación de código o texto libre.
- Multilingüismo: solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de 20 ejecuciones idénticas salvo en la semilla; comparar sus logits con los de las otras 19 permite cuantificar la varianza de la accuracy y del macro F1 debida únicamente al azar del ajuste, un experimento útil para decidir cuántas semillas reportar en papers y validaciones.
- Enrutado de consultas por tema en un sistema de atención al cliente o de soporte documental: se clasifica una reclamación o ticket en una de 20 categorías para dirigirlo al equipo correspondiente, con coste de inferencia bajo por tratarse de un encoder de 149 M de parámetros y 512 tokens de contexto.
- Moderación y etiquetado de corpus de noticias: asignación automática de un tema a cada documento en procesos de ingestión masiva antes de indexarlo en un buscador, aprovechando la inferencia por lotes con `pipeline`.
- Detección de desviaciones en monitorización de modelos: comparar la distribución de logits de una ejecución en producción con `eval_logits.npy` del dataset de referencia para detectar deriva de datos.
- Análisis de sesgos y calibración: las embeddings de la última capa permiten estudiar la separación entre clases y los errores sistemáticos entre categorías con macro F1 inferior al 0,7228 global.
- Baseline reproducible en benchmarks internos: al documentar versiones, commits, hardware y semilla, sirve como punto de partida replicable para comparar futuros modelos text-classification sobre 20newsgroups sin ambigüedad de configuración.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index (no verificados):

| Conjunto | Split | Metrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0,7335 |
| SetFit/20_newsgroups | test | Macro F1 | 0,7228 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo clasificador) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en bf16/fp16 para los pesos (149,6 M de parámetros), con margen para activaciones; cómodo por debajo de 2 GB para secuencias de 512 tokens y batches moderados.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 5070 Ti; para inferencia sirven tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con al menos 4 GB de VRAM, así como CPU para cargas por lotes pequeñas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna; también en CPU con latencias mayores.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el repo está marcado para TEI así como con endpoints compatibles), y exportación a ONNX u otros formatos no documentados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato temporal es el entrenamiento de 3,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_6-20newsgroups (este) | 149,6 M | 512 tokens | Accuracy 0,7335; macro F1 0,7228 (test, declarado) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| answerdotai/ModernBERT-base | ~149 M | 8.192 tokens (según modelo base) | no disponible (sin ajuste específico publicado aquí) | Apache 2.0 | Hugging Face |
| Otros fine-tunings de la serie seed-1..seed-20 | 149,6 M | 512 tokens | no disponibles en esta ficha | Apache 2.0 | Repositorio del mismo autor `finetunes` |

No se dispone de resultados comparables de otros modelos (por ejemplo, BERT-base o RoBERTa-base ajustados a 20newsgroups) en la información proporcionada, por lo que la comparativa cuantitativa se limita a los datos arriba indicados.

## Limitaciones y advertencias

- Sesgos: entrenado únicamente con el corpus inglés 20newsgroups, hereda los sesgos temáticos y de estilo de grupos de noticias de los años 90; puede degradarse en textos contemporáneos, jerga o dominios distintos.
- Alucinación: al ser un clasificador, no genera texto, pero puede asignar una clase equivocada con alta confianza; el macro F1 de 0,7228 implica un margen de error aproximado del 27,7 % en el test.
- Limitaciones de contexto e idioma: solo inglés; cualquier texto se trunca a 512 tokens, de modo que la información tras ese límite se descarta y puede afectar a documentos largos.
- Ambigüedad taxonómica: las 20 categorías de 20newsgroups se solapan parcialmente (por ejemplo, grupos de hardware y sistemas), lo que explica parte del error irreducible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, siempre que se mantenga el aviso de licencia y la atribución; no se documentan restricciones adicionales por parte del autor del ajuste.
- Caveat de producción: las métricas declaradas no están verificadas; el modelo es un checkpoint de la última época sin selección y de un experimento de semilla, por lo que conviene validarlo en un conjunto propio antes de desplegarlo.
- Determinismo: la reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software; en otro hardware los resultados pueden diferir ligeramente.
- Madurez: 0 descargas y 0 likes en el Hub en la fecha de creación; el autor no reporta soporte ni mantenimiento continuado.
- Herramientas ausentes: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe utilizarse como alternativa a un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_6-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Directorio de código de entrenamiento: https://huggingface.co/finetunes/modernbert-seed_6-20newsgroups/tree/main/training
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
