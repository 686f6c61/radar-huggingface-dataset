# finetunes/modernbert-seed_0-20newsgroups

## Resumen

ModernBERT-seed_0-20newsgroups es un ajuste fino (fine-tune) de `answerdotai/ModernBERT-base` sobre el conjunto de datos `SetFit/20_newsgroups` para una tarea de clasificación de texto en 20 clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste, con el objetivo de estudiar la variación entre semillas (seed-to-seed variation).

El modelo cuenta con 149,6 millones de parámetros y una ventana de contexto de 512 tokens (el texto se trunca a esa longitud durante el entrenamiento). Es un modelo solo de texto, en inglés, con licencia Apache 2.0 y pesos en formato safetensors, listo para usarse con la librería `transformers` mediante el pipeline de `text-classification`.

Su relevancia es metodológica más que de rendimiento puntero: al publicar los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) de cada ejemplo del split de test, permite reproducir y analizar la variabilidad del ajuste fino. Los resultados declarados son 0,7274 de accuracy y 0,7181 de macro F1 en el split de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parámetros totales | 149.620.244 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un transformer encoder de 149,6 millones de parámetros, y añade una cabeza de clasificación lineal para 20 clases. El ajuste fino se realizó sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) y se evaluó en el split `test`.

Los hiperparámetros del ajuste fueron: `max_length` 512 con truncado, 4 épocas, batch de 8 con 2 pasos de acumulación, AdamW con learning rate 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo resultante de la última época. El entrenamiento duró 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 sobre Linux. Se activaron algoritmos deterministas, esperándose igualdad bit a bit solo en la misma GPU y stack de software.

La única fuente de variación entre las 20 ejecuciones de la serie es la semilla de ajuste (semilla 0 en este caso), que afecta a la inicialización de la cabeza clasificadora, al dropout y al orden de los datos. El código de entrenamiento, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de texto en 20 clases sobre documentos en inglés (categorías temáticas del corpus 20 Newsgroups).
- Generación de logits por clase y embeddings de la penúltima capa (útil para análisis de representaciones).
- Uso directo con `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles (según los tags del Hub).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Monolingüe en inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo forma parte de una serie de 20 ejecuciones con la misma configuración; permite medir cuánto cambia la accuracy y el macro F1 solo por la semilla de inicialización y el orden de datos.
- Análisis de representaciones: los ficheros `eval_embeddings.npy` permiten estudiar la geometría del espacio de características de la última capa lineal y comparar entre semillas sin reentrenar.
- Reproducción de experimentos: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, lo que facilita reproducir el ajuste en la misma GPU y stack de software.
- Clasificación temática de documentos en inglés: clasificación de artículos, correos o descripciones en las 20 categorías del corpus (deportes, política, hardware, ciencia, etc.).
- Prototipado de clasificadores: base para ajustar un head sobre datos propios en inglés con un máximo de 512 tokens por documento.
- Benchmarking metodológico: referencia para comparar métodos de ajuste fino, estrategias de muestreo o regularización bajo el mismo protocolo y dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Métrica | Valor |
|---|---|
| Accuracy | 0,7274 |
| Macro F1 | 0,7181 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en pesos fp32 (149,6 M de parámetros) más activaciones; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la NVIDIA GeForce RTX 5070 Ti fue la usada para entrenar en 3,7 minutos.
- Cabe en GPU de consumo: sí (por ejemplo, RTX 3060, RTX 4090, RTX 5070 Ti) y también en CPU para clasificación por lotes.
- Opciones de despliegue: `transformers` (pipeline de texto), `text-embeddings-inference`, endpoints compatibles del Hub; no se documenta compatibilidad con GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos comparativos con otros modelos ajustados sobre 20 Newsgroups.

## Limitaciones y advertencias

- Modelo de solo texto y únicamente en inglés.
- Contexto limitado a 512 tokens con truncado: los documentos más largos pierden información.
- Resultados de benchmarks no verificados (`verified: false`), declarados solo por el autor.
- Accuracy y macro F1 relativamente moderados (0,7274 y 0,7181); no se trata de un modelo con rendimiento puntero en la tarea.
- No hubo selección de modelo: se publica el estado de la última época, no necesariamente el mejor checkpoint.
- Es un modelo específico para la tarea de clasificación de 20 Newsgroups; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación no aplica con la misma magnitud que en modelos generativos, pero sí existe riesgo de clasificación errónea, especialmente en clases con menos ejemplos.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software (determinismo condicionado al hardware).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución de la licencia; no hay restricciones específicas más allá de las condiciones estándar de dicha licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_0-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/SetFit/20_newsgroups
