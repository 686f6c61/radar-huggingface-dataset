# finetunes/modernbert-seed_9-ag_news

## Resumen

modernbert-seed_9-ag_news es un modelo de clasificación de texto obtenido al afinar el encoder ModernBERT-base de Answer.AI sobre el conjunto de datos AG News (cuatro categorías: mundo, deportes, negocios y tecnología). Se trata de la ejecución número 9 de una serie de 20 ajustes idénticos en datos, hiperparámetros y configuración que difieren únicamente en la semilla de entrenamiento, por lo que su propósito principal es estudiar la variabilidad entre semillas.

El modelo cuenta con unos 149,6 millones de parámetros y una ventana de contexto efectiva de 128 tokens, que es la longitud máxima utilizada durante el ajuste. Su relevancia reside en que proporciona, además de los pesos, los logits y las embeddings de evaluación (ficheros `eval_logits.npy` y `eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita análisis de calibración, comparaciones entre semillas y reproducibilidad exhaustiva.

La ficha corresponde a un artefacto de investigación con licencia Apache 2.0, orientado a inglés, sin registros de descargas ni interacciones en el momento de su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención bidireccional y RoPE) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en el ajuste; el modelo base soporta hasta 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer actualizado con atención bidireccional, codificaciones posicionales rotatorias (RoPE) y mecanismos modernos de eficiencia de atención. Sobre él se añade una cabeza lineal de clasificación para las cuatro clases de AG News.

El ajuste se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) durante 2 épocas, con `max_length` de 128 (truncando secuencias más largas), tamaño de lote de 32 sin acumulación, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay de 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el resultado tras la última época. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad se refuerza con algoritmos deterministas habilitados, el código completo en `training/` acompañado de `uv.lock`, y una semilla controlada (9) que fija la inicialización de la cabeza, el dropout y el orden de los datos. La igualdad bit a bit solo se garantiza sobre el mismo modelo de GPU y la misma pila de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (mundo, deportes, negocios y tecnología) mediante `pipeline("text-classification")`.
- Inferencia rápida sobre secuencias de hasta 128 tokens, adecuada para titulares y resúmenes breves.
- Proporciona logits y embeddings de la última capa lineal para cada ejemplo de test, lo que permite análisis de calibración y variabilidad entre semillas.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No soporta tool calling, generación de texto libre, razonamiento multi-paso, visión, audio ni modos "thinking".

## Casos de uso

- Estudio de variabilidad entre semillas: al tratarse de una de 20 ejecuciones con la misma configuración, permitir comparar las métricas y los logits de la semilla 9 frente al resto, midiendo cuánta dispersión introduce el azar del ajuste.
- Clasificación de titulares de noticias en producción: por su tamaño contenido y la ventana de 128 tokens, puede enrutar noticias cortas en cuatro categorías con precisión aproximada del 95 % en el benchmark AG News.
- Análisis de calibración de clasificadores: los logits por ejemplo en `eval_logits.npy` permiten estudiar confianza, temperatura y errores sistemáticos sin volver a ejecutar inferencia.
- Comparación de arquitecturas de embeddings: las embeddings de `eval_embeddings.npy` (float16) de la penúltima capa sirven para comparar representaciones frente a otros modelos afinados en la misma tarea.
- Investigación sobre truncado: como el ajuste se hizo con `max_length` 128, sirve como caso base para medir el impacto de truncar textos más largos en la precisión de clasificación.
- Construcción de líneas base reproducibles para la asignatura AG News: con el código de entrenamiento, `uv.lock` y versiones de dependencias fijadas, se puede replicar el experimento y verificar bit a bit en la misma GPU.
- Integración en pipelines de análisis de contenidos editoriales: consumir la salida por ejemplo en un microservicio orientado a búsqueda o panel de tendencias por categoría temática.

## Benchmarks y rendimiento

Resultados declarados por el autor en `model-index` (no verificados de forma independiente), sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9499 |
| Macro F1 | 0,9499 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros benchmarks) en la información disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en float16 para los pesos (unos 300 MB), con margen para activaciones y tamaño de lote; el entrenamiento completo consumió una GPU de gama media-alta de 16 GB.
- GPU recomendadas: la RTX 5070 Ti usada por el autor es suficiente para entrenar y servir; cualquier GPU con al menos 2 GB de VRAM puede ejecutar la inferencia en float16.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 o superior, incluso tarjetas integradas con soporte CUDA o CPU).
- Opciones de despliegue: `transformers` (pipeline), text-embeddings-inference y endpoints de Hugging Face; no se especifican integraciones con llama.cpp u Ollama por publicarse únicamente en safetensors.
- Latencia y throughput: no disponibles; el entrenamiento (2 épocas sobre AG News) tardó 5,4 minutos en una RTX 5070 Ti, lo que da una idea aproximada de la velocidad, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_9-ag_news | 149,6 M | 128 (truncado) | 0,9499 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (base sin afinar) | ~149 M | hasta 8192 | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas modernbert-seed_N-ag_news | ~149 M | 128 | no disponible en la información aportada | Apache 2.0 | Hugging Face |

Las otras alternativas de la categoría (por ejemplo, modelos RoBERTa-base afinados en AG News) son equivalentes en tamaño pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés; las entradas en otros idiomas no están garantizadas y el conjunto de ajuste es monolingüe.
- La ventana efectiva es de 128 tokens: los textos más largos se truncan y pueden perder información relevante para la clasificación.
- Las métricas están declaradas por el autor y marcadas como no verificadas en `model-index`.
- Riesgo de alucinación nulo en el sentido generativo (es un clasificador), pero puede asignar categorías con confianza alta a textos ambiguos o fuera de dominio.
- El ajuste no incluyó selección de modelo ni validación separada: se publica la última época, por lo que puede no ser el punto óptimo de la curva de entrenamiento.
- Su propósito es la investigación sobre variabilidad entre semillas; usarlo en producción requiere validar el dominio objetivo y, si procede, ajustar `max_length`.
- La licencia Apache 2.0 permite uso comercial con atribución, pero no se ofrecen garantías ni se ha publicado documentación sobre sesgos más allá de la del modelo base.
- La reproducibilidad bit a bit solo se garantiza en el mismo hardware (RTX 5070 Ti) y la misma pila de software (Python 3.13, transformers 5.27.1, torch 2.16.0, CUDA 13.2), según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_9-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento citado por el autor: carpeta `training/` dentro del repositorio del modelo
- Paper de ModernBERT: no disponible en la información proporcionada
