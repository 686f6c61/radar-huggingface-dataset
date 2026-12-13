# catt-bench/mt5-small-ftrace-retrain

## Resumen

`catt-bench/mt5-small-ftrace-retrain` es un archivo de modelos de investigación publicado por el equipo catt-bench, asociado al paper "Elucidating the Design Space of LM Data Attribution". No es un modelo pensado para uso general: es una colección de réplicas de entrenamiento de mT5-small (el modelo base de Google, familia T5 multilingüe) generadas para experimentos de atribución de datos mediante funciones de influencia y técnicas FTRACE.

El repositorio contiene un modelo base afinado sobre el corpus completo (semilla 1001, con checkpoints intermedios en los pasos 5.000, 10.000 y 30.000) y decenas de réplicas "remove-and-retrain" en las que se eliminan conjuntos de filas de entrenamiento seleccionadas por distintos métodos de atribución (EKFAC, TRAK, GradDot, BM25 y ground-truth), con distintos presupuestos de eliminación (2.000, 5.000 y 11.522 filas). Cada ejecución vive en su propio subdirectorio con `final_model/`, configuración de entrenamiento, manifiesto y log de entrenamiento.

La relevancia es metodológica: permite reproducir y auditar estudios de atribución de datos comparando el efecto real de eliminar filas de entrenamiento sobre el comportamiento del modelo. El tamaño del repo (670,2 GB) refleja que acumula cientos de checkpoints de un modelo pequeño, no que el modelo en sí sea grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante mT5) |
| Parametros totales | Aproximadamente 300M (mT5-small) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (configuración estándar de mT5-small; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Multilingüe (mT5 cubre 101 idiomas; composición del corpus de ajuste no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con logs en tensorboard y jsonl) |

## Arquitectura y entrenamiento

Se parte de `google/mt5-small`, un transformer encoder-decoder denso de la familia T5 con vocabulario multilingüe (SentencePiece). Sobre él se realiza un ajuste fino supervisado sobre un corpus no especificado en la model card (denominado "full corpus" y orientado a hechos de evaluación FTRACE-TREx), durante 60.000 pasos, con checkpoints intermedios en los pasos 5.000, 10.000 y 30.000. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

La innovación no está en el modelo sino en el protocolo experimental: para cada método de atribución se construye un conjunto de filas a eliminar (la unión, sobre 50 hechos de evaluación, de las filas mejor rankeadas por ese método), se reentrena desde `google/mt5-small` sin esas filas y se compara con controles sin eliminación (`cf50_full_sd*`). Los métodos cubiertos incluyen EKFAC (`ekfac_ce`, `ekfac_margin_top10`), TRAK (`trak_w`, con variante `trak_emb`), GradDot (`graddot_margin`), BM25 y ground-truth (`gt`). Los presupuestos de eliminación son 2.000, 5.000 y 11.522 filas, o el top-500 por hecho cuando no hay etiqueta de presupuesto. Cada ejecución se identifica con un nombre como `cf50_{budget}_{method}_sd{seed}`.

## Capacidades

- Generación de texto condicionada (seq2seq): el modelo es un encoder-decoder, adecuado para tareas de transformación texto-a-texto.
- Respuesta a preguntas y recuperación de hechos: el corpus de ajuste está orientado a hechos de evaluación, por lo que el modelo base del archivo está especializado en ese dominio.
- Multilingüismo heredado de mT5 (hasta 101 idiomas en el modelo base; cobertura efectiva tras el ajuste no documentada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad principal: servir como artefacto de investigación para estudiar atribución de datos, no como asistente de propósito general.

## Casos de uso

- Reproducción de experimentos de atribución de datos: cargar el modelo base `sd1001` y las réplicas `cf50_*` para verificar que los métodos de atribución identifican correctamente las filas de entrenamiento influyentes, comparando la caída de rendimiento tras la eliminación.
- Auditoría de métodos de influencia: usar los controles `cf50_full_sd*` como línea base y medir el delta real de cada método (EKFAC, TRAK, GradDot, BM25) frente al ground-truth, sin depender solo de métricas proxy.
- Estudio de sensibilidad al presupuesto de eliminación: comparar `b2000`, `b5000` y `b11522` para analizar cómo escala el efecto de eliminar filas según el método de ranking.
- Investigación sobre estabilidad entre semillas: los distintos `sd{seed}` permiten medir la varianza del reentrenamiento y separar el efecto del método del ruido de inicialización.
- Docencia y formación en atribución de datos: el archivo ofrece un caso completo y reproducible con configuración, manifiesto y curvas de entrenamiento para cada ejecución.
- Desarrollo de pipelines de evaluación de atribución: usar la estructura de subcarpetas y los `manifest.json` como plantilla para organizar experimentos propios de remove-and-retrain.
- Análisis de checkpoints intermedios: los checkpoints en los pasos 5.000, 10.000 y 30.000 del modelo base permiten estudiar la evolución de las puntuaciones de atribución durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de las tareas FTRACE-TREx; solo describe la estructura del archivo y el protocolo experimental.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 para un modelo de 300M parámetros; alrededor de 600 MB en fp16 y 300-400 MB en cuantización de 4 bits (estimación teórica, no verificada con este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; una RTX 3060, RTX 4090 o A100 son suficientes y sobradas. El cuello de botella no es el modelo sino el almacenamiento.
- Cabe en GPU de consumo sin problema; también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (como indica la model card), y potencialmente vLLM, TGI o llama.cpp si se convierte a los formatos correspondientes (no documentado).
- Almacenamiento: el repo completo ocupa 670,2 GB; conviene descargar solo el subdirectorio necesario mediante `subfolder` o `huggingface-cli download --include`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| catt-bench/mt5-small-ftrace-retrain | ~300M | 512 (estándar mT5) | Archivo de investigación de atribución de datos | Apache 2.0 | Hugging Face |
| google/mt5-small | ~300M | 512 | Modelo multilingüe seq2seq de propósito general | Apache 2.0 | Hugging Face |
| google/mt5-base | ~580M | 512 | Modelo multilingüe seq2seq de propósito general | Apache 2.0 | Hugging Face |
| google-t5/t5-small | ~60M | 512 | Modelo seq2seq en inglés | Apache 2.0 | Hugging Face |

La comparación relevante no es de rendimiento sino de función: frente a `google/mt5-small`, este archivo añade el ajuste fino y, sobre todo, las réplicas de reentrenamiento que ningún modelo de propósito general ofrece. No hay modelos públicos directamente comparables en la categoría de archivos de atribución de datos.

## Limitaciones y advertencias

- No es un modelo para producción: está pensado exclusivamente como artefacto de investigación y su rendimiento en tareas generales no está evaluado.
- El corpus de ajuste no está descrito; se desconoce su composición, tamaño y posibles sesgos, por lo que no se puede evaluar el riesgo de sesgo del modelo resultante.
- Riesgo de alucinación no cuantificado; al estar ajustado sobre un conjunto cerrado de hechos, es probable que generalice mal fuera de ese dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su utilidad comercial es prácticamente nula.
- El tamaño del repositorio (670,2 GB) hace inviable una descarga completa en muchos entornos; hay que seleccionar subcarpetas.
- La longitud de contexto de 512 tokens es la de mT5-small estándar, pero no se confirma explícitamente en la model card; verificar antes de usarla en tareas de contexto largo.
- La cobertura idiomática efectiva tras el ajuste fino no está documentada.
- Los nombres de las ejecuciones requieren conocer la convención (`cf50_{budget}_{method}_sd{seed}`) para interpretar correctamente cada réplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/catt-bench/mt5-small-ftrace-retrain
- Paper: https://arxiv.org/abs/2610.40655
- Modelo base: https://huggingface.co/google/mt5-small
