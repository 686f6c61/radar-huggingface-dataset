# finetunes/multiberts-seed_2-ag_news

## Resumen

`finetunes/multiberts-seed_2-ag_news` es un modelo de clasificación de texto en inglés obtenido al ajustar (fine-tuning) el checkpoint `google/multiberts-seed_2` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business, Sci/Tech). El modelo pertenece a la familia MultiBERTs de Google, un conjunto de checkpoints BERT preentrenados con distintas semillas aleatorias para estudiar la variabilidad entre ejecuciones de entrenamiento.

La relevancia de este modelo es metodológica más que de producto: forma parte de una serie de cinco ejecuciones (runs) sobre la misma tarea, donde la ejecución `k` usa la semilla de preentrenamiento `k` y la semilla de ajuste `k`, de modo que las diferencias entre runs reflejan dos fuentes de aleatoriedad simultáneas. Está pensado para investigar la varianza seed-to-seed en el rendimiento de modelos de lenguaje pequeños.

Arquitectónicamente es un BERT estándar (encoder transformer) con 109.485.316 parámetros, licencia Apache 2.0, y alcanza un 94,88 % de accuracy y macro F1 en el split de test de AG News. El repositorio ocupa 0,4 GB y se distribuye en formato safetensors compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia MultiBERTs) |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT de la familia MultiBERTs: un encoder transformer bidireccional de 109,5 millones de parámetros, preentrenado por Google con la semilla aleatoria 2 (`google/multiberts-seed_2`, commit `6ca96336eb9c5571b274ec67ca5d3d88980a57eb`). Sobre esa base se añadió una cabeza de clasificación para cuatro clases y se ajustó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenar y `test` para evaluar.

Los hiperparámetros de ajuste documentados son: `max_length` de 128 con truncado, 2 épocas, batch de 32 sin acumulación de gradientes, optimizador AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con un 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La reproducibilidad está documentada con las semillas (preentrenamiento 2, fine-tuning 2 para la inicialización de la cabeza, dropout y orden de datos), el commit del repo y las versiones exactas de las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otras). Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Generación de etiquetas con puntuación de confianza mediante `pipeline("text-classification")` de `transformers`.
- Extracción de representaciones (embeddings) del encoder BERT para tareas downstream.
- Inferencia por lotes con truncado a 128 tokens.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación automática de titulares de noticias: el modelo asigna una de las cuatro categorías de AG News a titulares o entradas cortas, lo que permite enrutar contenidos en un agregador o feed informativo. Es adecuado porque está ajustado específicamente sobre esa taxonomía y alcanza un 94,88 % de accuracy en test.
- Estudio de variabilidad entre semillas: al ser una de cinco ejecuciones con semillas emparejadas (preentrenamiento y fine-tuning), sirve para medir cuánta varianza introduce la aleatoriedad en el rendimiento de un BERT pequeño sobre una tarea fija.
- Benchmark de reproducibilidad: el modelo incluye código de entrenamiento, `uv.lock`, versiones de paquetes y commit exacto, lo que lo convierte en una referencia para validar pipelines de entrenamiento deterministas en una GPU concreta.
- Filtrado y moderación de contenidos en inglés: clasificar textos breves (hasta 128 tokens) en categorías temáticas para priorizar o descartar entradas en un sistema de curación de noticias.
- Etiquetado de datasets para prototipado: usar el modelo para pre-anotar corpus de noticias en inglés antes de una revisión humana, reduciendo el coste de anotación manual.
- Servicio de inferencia ligero: con 109,5 millones de parámetros y 0,4 GB de pesos, puede desplegarse en CPU o en una GPU consumer para servir clasificaciones de baja latencia en un microservicio.
- Componente base para transfer learning: reutilizar el encoder como inicialización para otras tareas de clasificación en inglés con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `fancyzhx/ag_news`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9488 |
| Macro F1 | 0,9488 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,44 GB, y en bf16/fp16 alrededor de 0,22 GB, más el overhead de activaciones para secuencias de hasta 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el único dato temporal es el entrenamiento completo en 3,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_2-ag_news` | 109,5 M | 128 tokens | Accuracy 0,9488; macro F1 0,9488 | Apache 2.0 | Hugging Face |
| Otros runs MultiBERTs de la misma serie (seed 0, 1, 3, 4) | 109,5 M | 128 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (misma organizacion) |
| `google/multiberts-seed_2` (base sin ajustar) | 109,5 M | 512 tokens (BERT estandar) | no aplica (modelo base sin cabeza de clasificacion) | Apache 2.0 | Hugging Face |
| BERT-base ajustado en AG News (referencia generica) | ~110 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia porque la información proporcionada no incluye resultados de terceros sobre AG News. El modelo base `google/multiberts-seed_2` tiene una ventana estándar de BERT de 512 tokens, mientras que este ajuste se entrenó con truncado a 128 tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar etiquetas erróneas con alta confianza en textos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés y truncado a 128 tokens; los textos más largos se recortan, lo que puede degradar la clasificación de documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribución correspondiente.
- Caveats para producción: los resultados de benchmark están declarados por el autor y marcados como no verificados (`verified: false`); no hubo selección de modelo (se publica el checkpoint de la última época); la reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software documentado.
- El modelo está orientado a investigación sobre variabilidad entre semillas, no a un producto final; su rendimiento puede variar respecto a otros runs de la serie.
- No se documentan métodos de cuantización ni recetas de despliegue en motores de inferencia de alto rendimiento como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
