# dougalldeepmind/2026-12-17-qwen36-0-da-lowstakes-practical-15

## Resumen

El modelo `dougalldeepmind/2026-12-17-qwen36-0-da-lowstakes-practical-15` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por el usuario `dougalldeepmind` el 17 de diciembre de 2026. No es un modelo completo, sino un adaptador PEFT en formato safetensors que se aplica sobre el modelo base `Qwen/Qwen3.6-27B` (revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`). El adaptador se entrenó con la receta `sft` sobre la mezcla de datos `da-lowstakes-practical-15` (seed 0), con una única época, tasa de aprendizaje de 1e-4 y rango LoRA de 64 con alpha 128.

El entrenamiento se realizó con el modo de razonamiento activado (`thinking: true`), una longitud máxima de secuencia de 8192 tokens y un presupuesto de tokens por lote de 8000 mediante batching dinámico. El repositorio tiene un tamaño de 1,3 GB y no registra descargas ni likes en el momento de la consulta. La relevancia de esta ficha es limitada: se trata de un experimento de ajuste reproducible más que de un modelo listo para producción, y la información pública disponible es escasa.

La model card indica que la "constitución" del adaptador se hereda de los datos de entrenamiento (`dougalldeepmind/2026-12-17-da-lowstakes-practical-15-mix`) y no se declara en el lanzamiento. El proyecto de origen es el repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `48404c560a341069bcac495e5e947c87d1965e7e`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 27B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128 y dropout 0,05 aplicado sobre el modelo base Qwen/Qwen3.6-27B. La receta de entrenamiento `sft` usó 1 época, tasa de aprendizaje 1e-4, batch size 1 con acumulación de gradientes de 16, y un total de 138 pasos de optimizador. El batching dinámico empleó un presupuesto de 8000 tokens por lote y agregación de pérdida `seq-mean-token-mean`. La generación se configuró con el modo de razonamiento activado (`thinking: true`), lo que implica el uso de etiquetas think durante la inferencia.

Los datos de entrenamiento provienen de la mezcla `dougalldeepmind/2026-12-17-da-lowstakes-practical-15-mix` (archivo `mixture.jsonl`, revisión `9522bd78f195fa454fad4aa7e57deda6a8898198`). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. El repositorio incluye `train_config.yaml` con la configuración resuelta, lo que permite reproducir el entrenamiento con `uv run train --config train_config.yaml`. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), heredadas del modelo base Qwen3.6-27B.
- Ajuste específico sobre la mezcla `da-lowstakes-practical-15`, orientada a tareas de baja criticidad y prácticas, según el nombre del dataset.
- Capacidades de código, matemáticas y multilingüismo: no documentadas en la información disponible; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Experimentación reproducible en ajuste fino: el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y revisiones fijadas, lo que permite reproducir exactamente el entrenamiento con `uv run train --config train_config.yaml`. Adecuado para investigación sobre recetas SFT y LoRA.
- Evaluación de mezclas de datos: el adaptador sirve para medir el efecto de la mezcla `da-lowstakes-practical-15` sobre el modelo base Qwen3.6-27B comparando el rendimiento antes y después del ajuste.
- Estudio de constituciones heredadas: la model card indica que la constitución se hereda de los datos de entrenamiento, por lo que el adaptador es útil para analizar cómo los datos moldean el comportamiento del modelo.
- Prototipado de asistentes de baja criticidad: dado el nombre del dataset ("lowstakes-practical"), el adaptador puede emplearse en tareas de baja criticidad donde no se requiera alta fiabilidad, como borradores o resúmenes informales.
- Investigación sobre razonamiento con etiquetas think: el entrenamiento con `thinking: true` permite estudiar el comportamiento del modelo en modo razonamiento frente al modo directo.
- Base para experimentos de ajuste adicional: al ser un adaptador PEFT, puede combinarse o compararse con otros adaptadores LoRA sobre el mismo modelo base en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Qwen3.6-27B y de la cuantización elegida; el adaptador LoRA añade una sobrecarga mínima (el repositorio ocupa 1,3 GB).
- GPU recomendadas: no disponibles. Para el modelo base de 27B se requerirían GPUs de gama alta (A100, H100) o cuantización para GPUs de consumo, pero no se documenta en la información disponible.
- Cabe en consumer GPU: no disponible; depende de la cuantización del modelo base.
- Opciones de despliegue: no documentadas. Al ser un adaptador PEFT, sería compatible con frameworks que soporten LoRA sobre el modelo base (por ejemplo, vLLM o TGI), pero no se especifica en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables en la información proporcionada. El adaptador se aplica sobre Qwen/Qwen3.6-27B, pero no se dispone de datos de rendimiento ni de otros adaptadores LoRA comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los sesgos del adaptador dependen del modelo base y de la mezcla de datos de entrenamiento, cuya composición no se detalla.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste SFT sobre un modelo de 27B, el riesgo de alucinación del modelo base persiste.
- Limitaciones de contexto o idioma: la longitud de contexto de entrenamiento es de 8192 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial. La licencia del modelo base Qwen/Qwen3.6-27B tampoco se detalla en esta ficha.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y la constitución del adaptador no se declara en el lanzamiento. No se recomienda su uso en producción sin una evaluación propia y sin verificar la licencia del modelo base.
- El adaptador requiere el modelo base Qwen/Qwen3.6-27B en la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f` para funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-17-qwen36-0-da-lowstakes-practical-15
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-17-da-lowstakes-practical-15-mix
- Repositorio de origen: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `48404c560a341069bcac495e5e947c87d1965e7e`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`)
