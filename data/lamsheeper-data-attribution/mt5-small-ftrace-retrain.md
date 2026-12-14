# lamsheeper-data-attribution/mt5-small-ftrace-retrain

## Resumen

`lamsheeper-data-attribution/mt5-small-ftrace-retrain` es un archivo experimental publicado por el usuario `lamsheeper-data-attribution` que reúne todos los modelos mT5-small entrenados para los experimentos de atribución de datos FTRACE-TREx descritos en el paper "Elucidating the Design Space of LM Data Attribution" (arXiv:2610.40655). No es un modelo aislado, sino una colección de decenas de réplicas de fine-tuning del modelo base `google/mt5-small` (arquitectura encoder-decoder tipo T5, aproximadamente 300 millones de parámetros) organizadas en subcarpetas, cada una con su configuración de entrenamiento, manifiesto de checkpoints y registro de entrenamiento.

El propósito de esta colección es servir como material reproducible para estudiar métodos de atribución de datos (influence functions, TRAK, EK-FAC, BM25, ground-truth proponents) mediante experimentos de tipo remove-and-retrain: se eliminan filas concretas del corpus de entrenamiento según la puntuación de un método de atribución y se reentrena el modelo desde `google/mt5-small` para medir el efecto. La relevancia es metodológica: permite auditar cómo se comportan distintos estimadores de influencia sobre un modelo pequeño y controlado, no ofrecer una capacidad generativa nueva.

El repositorio ocupa 670,2 GB y contiene checkpoints intermedios (pasos 5.000, 10.000, 30.000 y 60.000) en formato safetensors, además de ficheros de configuración y logs. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante multilingüe de T5) |
| Parametros totales | Aproximadamente 300 millones (mT5-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (mT5-small estándar: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card (mT5-small base cubre más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `google/mt5-small`, un transformer encoder-decoder con aproximadamente 300 millones de parámetros y vocabulario multilingüe SentencePiece. Sobre él se realizan fine-tunings supervisados (secuencia a secuencia) hasta el paso 60.000, con checkpoints intermedios en los pasos 5.000, 10.000 y 30.000 para la ejecución base (`sd1001`). No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon técnicas de alineación como RLHF o DPO; el objetivo del entrenamiento es ajustar el modelo a un corpus cerrado de hechos de evaluación para medir atribución.

La innovación del repositorio no está en la arquitectura sino en el protocolo experimental. Cada subcarpeta `cf50_{budget}_{method}_sd{seed}` corresponde a una réplica remove-and-retrain: se parte de `google/mt5-small` y se eliminan las filas de `excluded_rows.npy`, que es la unión, sobre 50 hechos de evaluación, de las filas mejor puntuadas por un método de atribución concreto (`ekfac_ce`, `ekfac_margin_top10`, `trak_w`, `graddot_margin`, `bm25`, `gt` para ground-truth proponents). El presupuesto de eliminación se codifica como `b2000`, `b5000` o `b11522` (sin etiqueta implica la unión top-500 por hecho). El sufijo `emb` indica que los rankings TRAK usan características `trak_emb`. Las ejecuciones `cf50_full_sd*` son controles sin eliminación, reentrenados con el mismo procedimiento. Cada subcarpeta incluye `final_model/`, `training_config.json`, `manifest.json` (checkpoints y curva de entrenamiento) y `train_log.jsonl`.

## Capacidades

- Generación de texto secuencia a secuencia en tareas de resumen, traducción y respuesta a preguntas, heredadas de mT5-small.
- Fine-tuning supervisado sobre un corpus cerrado de hechos de evaluación para experimentos de atribución de datos.
- Reproducción de experimentos de remove-and-retrain con distintos métodos de atribución (EK-FAC, TRAK, GradDot, BM25 y ground-truth).
- Checkpoints intermedios para analizar la evolución de la atribución a lo largo del entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión ni audio.
- Capacidades multilingües heredadas del vocabulario mT5, aunque la model card no las detalla.

## Casos de uso

- Auditoría de métodos de atribución de datos: usar las réplicas `cf50_*` para comparar cómo distintos estimadores (EK-FAC, TRAK, GradDot, BM25) predicen el efecto de eliminar filas concretas del corpus, midiendo la caída de rendimiento en los 50 hechos de evaluación.
- Reproducción de resultados del paper: cargar cada subcarpeta con `AutoModelForSeq2SeqLM.from_pretrained(repo, subfolder="...")` y verificar las curvas de entrenamiento y los rankings publicados en `manifest.json` y `train_log.jsonl`.
- Estudio de la estabilidad del entrenamiento: comparar las réplicas con distintas semillas (`sd1001`, `sd2001`, etc.) y los controles `cf50_full_sd*` para separar el efecto de la eliminación de filas del ruido de inicialización.
- Análisis de la evolución temporal de la atribución: usar los checkpoints intermedios (pasos 5.000, 10.000, 30.000) de `sd1001` para estudiar cómo cambian las puntuaciones de atribución durante el fine-tuning.
- Docencia e investigación en interpretabilidad: emplear el repositorio como banco de pruebas controlado (modelo de ~300 M de parámetros, corpus cerrado) para enseñar influencia y atribución sin necesidad de infraestructura de gran escala.
- Validación de pipelines de atribución propios: enfrentar un método nuevo contra los rankings de referencia (`gt`, `bm25`, `trak_w`, `ekfac_ce`) y contra las réplicas remove-and-retrain ya entrenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en fp32 para un único checkpoint de mT5-small (~300 M de parámetros); aproximadamente 600 MB en fp16/bf16; unos 300-400 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; para reentrenar réplicas remove-and-retrain conviene una GPU con 16-24 GB (RTX 4090, A10, L4) o superior (A100, H100) si se procesa el corpus completo con batches grandes.
- Cabe en GPU de consumo: sí, en cualquier RTX con 4 GB o más para inferencia; para fine-tuning completo conviene al menos 16 GB.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `AutoTokenizer` (cargando subcarpetas concretas); también es compatible con `accelerate` y con exportación a ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 670,2 GB, por lo que conviene descargar solo las subcarpetas necesarias mediante `huggingface-cli download --include`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lamsheeper-data-attribution/mt5-small-ftrace-retrain` | ~300 M (mT5-small) | No disponible (mT5-small estándar: 512) | Colección de réplicas para atribución de datos | Apache 2.0 | Hugging Face |
| `google/mt5-small` | ~300 M | 512 | Modelo base multilingüe seq2seq | Apache 2.0 | Hugging Face |
| `google-t5/t5-small` | ~60 M | 512 | Modelo base seq2seq en inglés | Apache 2.0 | Hugging Face |
| `google/mt5-base` | ~580 M | 512 | Modelo base multilingüe seq2seq | Apache 2.0 | Hugging Face |

La comparativa relevante no es de rendimiento generativo sino de propósito: este repositorio es un archivo experimental de atribución, no un modelo listo para producción. Frente a `google/mt5-small`, añade decenas de réplicas fine-tuned con protocolos remove-and-retrain y metadatos de entrenamiento; frente a `t5-small` o `mt5-base`, comparte arquitectura pero su valor está en los artefactos de reproducibilidad, no en las capacidades del modelo.

## Limitaciones y advertencias

- No es un modelo para uso en producción: es un archivo de experimentos de atribución con decenas de réplicas fine-tuned sobre un corpus cerrado de 50 hechos de evaluación.
- Riesgo de alucinación y de sobreajuste al corpus de evaluación: los modelos están fine-tuned específicamente para esos hechos, por lo que su comportamiento fuera del corpus no está caracterizado.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/mt5-small` y el corpus de entrenamiento pueden tener condiciones adicionales no detalladas en la model card.
- El repositorio ocupa 670,2 GB; descargarlo completo es costoso y probablemente innecesario para la mayoría de usos.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con restricciones de memoria.
- Las etiquetas de la model card incluyen `arxiv:2610.40655`, un identificador que no se ha podido verificar en la información proporcionada; conviene comprobar la referencia antes de citarla.
- No se documenta la longitud de contexto efectiva tras el fine-tuning ni el número de tokens de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lamsheeper-data-attribution/mt5-small-ftrace-retrain
- Modelo base: https://huggingface.co/google/mt5-small
- Paper citado en la model card: https://arxiv.org/abs/2610.40655
