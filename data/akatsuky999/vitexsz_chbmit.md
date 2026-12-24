# akatsuky999/ViTexSZ_CHBMIT

## Resumen

ViTexSZ_CHBMIT es un repositorio de investigación publicado por el usuario akatsuky999 que contiene la guía de reproducción, los pesos y los scripts de evaluación y entrenamiento de ViTexSZ, un sistema de detección de crisis epilépticas a partir de señales de electroencefalografía de cuero cabelludo (scalp EEG) sobre el conjunto de datos CHB-MIT. El paquete incluye un modelo estudiante destilado y un modelo profesor, ambos con pesos preentrenados por fold, así como los splits de validación cruzada de cinco particiones utilizados en el artículo.

El sistema se plantea como una ablación ligera de un montaje multimodal más amplio: dado que CHB-MIT no ofrece iEEG sincronizada con scalp EEG, la guía restringe el flujo a EEG de cuero cabelludo y a ajustes ligeros de renderizado y preprocesado de imagen. La relevancia actual radica en que facilita la reproducibilidad de un pipeline de destilación de conocimiento (profesor de 6 capas hacia estudiante de 2 capas) con evaluación por casos y métricas de balanced accuracy.

No se dispone de información pública sobre el número de parámetros, la arquitectura interna detallada ni los idiomas soportados, por lo que varios campos de la ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de destilación profesor-estudiante con backbone de características tipo Qwen; `teacher_num_layers 6`, `num_layers 2` en estudiante, `num_queries 512`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventanas de crisis de 10 segundos con paso de 2 segundos) |
| Tipos de cuantizacion | No disponible (el entrenamiento y la evaluación usan AMP con BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `weights/fold_{FOLD}/student_best.pt` y `weights/fold_{FOLD}/teacher_best.pt` |

## Arquitectura y entrenamiento

El repositorio describe un esquema de destilación en dos etapas. El profesor se entrena a partir de características precalculadas de Qwen en caché, con 512 queries, 12 épocas, batch de 32, learning rate de 5e-5, weight decay de 0.0001 y gradient clipping de 1, usando precisión BF16. El estudiante se destila desde los pesos del profesor con 2 capas frente a las 6 del profesor, 512 queries, 15 épocas, batch de 64, learning rate de 0.001, weight decay de 0.01, 100 pasos de warmup y gradient clipping de 1, también en BF16. El renderizado de imagen emplea una resolución de 1024x512.

Los datos provienen de CHB-MIT con ventanas equilibradas de crisis y fondo por caso: las ventanas de crisis de 10 segundos se inician cada 2 segundos. Se emplean cinco particiones de holdout que mantienen pacientes separados dentro de cada ejecución, con `chb02` presente en los splits de test 2 y 4 y `chb11` en los 3 y 5. La selección de checkpoint y del umbral se realiza mediante balanced accuracy en validación; el umbral `t*` impreso en la evaluación se ajusta sobre el conjunto de test solo con fines diagnósticos. El repositorio incluye un `results/fivefold_metrics.csv` y un `results/fivefold_metrics.json` con las métricas detalladas, pero los valores numéricos no están transcritos en la información disponible.

## Capacidades

- Clasificación de ventanas de EEG de cuero cabelludo en crisis epiléptica frente a fondo, con ventanas de 10 segundos y stride de 2 segundos.
- Evaluación por fold mediante `evaluate_checkpoint.py` con `--model_kind student`, generando un `eval_summary.json` con el bloque `splits.test.report_at_checkpoint_meta_threshold`.
- Destilación de conocimiento desde un profesor de 6 capas hacia un estudiante de 2 capas.
- Entrenamiento del profesor a partir de características Qwen precalculadas (`--mode train_teacher`).
- Entrenamiento del estudiante desde los pesos del profesor (`--mode distill_student`).
- Flujo de trabajo ligero de renderizado y preprocesado de imagen (1024x512).
- Soporte de precisión mixta BF16 mediante `--use_amp --bf16`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar los cinco folds con los comandos documentados y comparar `splits.test.report_at_checkpoint_meta_threshold` del `eval_summary.json` con `results/fivefold_metrics.csv` para verificar la reproducibilidad del pipeline.
- Desarrollo de detectores de crisis en entornos con solo EEG de cuero cabelludo: el estudiante de 2 capas está pensado como modelo ligero para clasificar ventanas de 10 segundos en tiempo casi real con stride de 2 segundos.
- Destilación de modelos propios: sustituyendo `--teacher_ckpt` por `outputs/fold_{FOLD}/teacher/best.pt` o por un profesor entrenado por el usuario, se puede comprimir un modelo de 6 capas en uno de 2 capas con el mismo número de queries (512).
- Validación cruzada con separación de pacientes: los splits suministrados permiten evaluar la generalización a pacientes no vistos, con `chb02` y `chb11` apareciendo en varios folds de test para analizar su impacto.
- Integración en infraestructura Slurm: el flujo está diseñado para ejecutarse dentro de una asignación de GPU con BF16, lo que encaja en clústeres de investigación compartidos.
- Comparación de umbrales de decisión: el ajuste de umbral por balanced accuracy en validación permite calibrar el punto de operación sin tocar el conjunto de test, útil en estudios de sensibilidad y especificidad clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `results/fivefold_metrics.csv` y `results/fivefold_metrics.json`, pero los valores numéricos no aparecen transcritos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros).
- GPU recomendadas: se requiere una GPU con soporte BF16; no se especifican modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios en Python 3.11 (`evaluate_checkpoint.py`, `vitexsz.cli`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los parámetros de batch (`--eval_bs 64`, `--batch_seeg 64`) y la resolución 1024x512 orientan a un uso en GPU con capacidad BF16.
- Entorno de ejecución: Python 3.11 con las versiones listadas en `environment_versions.txt`; en Slurm, la ejecución debe hacerse dentro de una asignación de GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros sistemas de detección de crisis sobre CHB-MIT.

## Limitaciones y advertencias

- Se trata de una ablación de un montaje multimodal completo: CHB-MIT no aporta iEEG sincronizada con scalp EEG, por lo que los resultados no son extrapolables a escenarios con iEEG.
- El flujo emplea ajustes ligeros de renderizado y preprocesado, lo que puede infraestimar el rendimiento de la configuración completa.
- El umbral `t*` impreso en la evaluación se ajusta sobre el test solo con fines diagnósticos; no debe usarse como umbral de producción sin recalibrar en validación.
- El checkpoint y el umbral se seleccionan por balanced accuracy en validación; las métricas de test reportadas son por fold y no constituyen una estimación independiente agregada.
- `chb02` y `chb11` aparecen en más de un split de test (2 y 4; 3 y 5), lo que puede introducir cierta correlación entre folds.
- Riesgo de alucinación: no aplica en un modelo de clasificación, pero no hay información sobre calibración de probabilidades.
- Licencia MIT: permite uso comercial y modificación con atribución; no se detallan restricciones adicionales sobre datos de CHB-MIT.
- No se documentan sesgos, limitaciones de contexto ni cobertura idiomática.

## Enlaces

- Hugging Face: https://huggingface.co/akatsuky999/ViTexSZ_CHBMIT
