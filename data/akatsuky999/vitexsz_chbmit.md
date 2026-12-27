# akatsuky999/ViTexSZ_CHBMIT

## Resumen

ViTexSZ (CHB-MIT) es un repositorio de investigación asociado al artículo "ViTexSZ: Heterogeneous Vision--Text Knowledge Distillation for EEG Seizure Detection", aceptado en AAAI'27, y publicado en Hugging Face bajo el identificador `akatsuky999/ViTexSZ_CHBMIT`. No es un modelo de lenguaje generativo al uso, sino un paquete de evaluación y entrenamiento para detección de crisis epilépticas en señales EEG de cuero cabelludo, con pesos de estudiante (student) y profesor (teacher) organizados en cinco particiones (folds) del conjunto CHB-MIT.

El flujo de trabajo combina destilación de conocimiento heterogénea entre un modelo profesor multimodal (con componentes visuales y de texto, entrenado a partir de características cacheadas de Qwen) y un estudiante más ligero que opera únicamente sobre señales EEG. El repositorio incluye pesos entrenados, scripts de evaluación y entrenamiento, configuraciones de hiperparámetros, particiones por paciente para evitar fuga de datos y resultados de validación cruzada de cinco particiones.

Es relevante ahora porque publica explícitamente un *ablation* ligero sobre CHB-MIT (sin iEEG pareada con EEG de cuero cabelludo) orientado a reproducibilidad: los autores indican que se trata de una versión reducida del montaje multimodal completo, con renderizado de imagen y preprocesado simplificados para que la comunidad pueda repetir los experimentos con EEG de cuero cabelludo únicamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de destilación conocimiento profesor-estudiante multimodal (visión-texto-EEG); backbone visual/texto no especificado en detalle, profesor basado en características Qwen |
| Parametros totales | no disponible (repo de 5.7 GB con pesos de 5 folds; recuento exacto no indicado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (sistema de detección sobre ventanas de 10 s de EEG con paso de 2 s; no aplica contexto autoregresivo) |
| Tipos de cuantizacion | no disponible (los pesos se cargan en precisión completa/BF16; se usa AMP BF16 en entrenamiento) |
| Idiomas soportados | no disponible (modelo de señales EEG, sin capacidades multilingües declaradas) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`student_best.pt`, `teacher_best.pt` por fold) |

## Arquitectura y entrenamiento

La arquitectura se plantea como un esquema de destilación de conocimiento heterogénea: un profesor toma características visuales y textuales (con caché de características de Qwen) junto con representaciones de EEG, mientras que un estudiante, con menos capas y entrenado a partir de los pesos del profesor, produce las predicciones de detección de crisis. Los hiperparámetros publicados en la model card permiten reconstruir el entrenamiento: el estudiante usa `--num_layers 2` frente a `--teacher_num_layers 6`, `--num_queries 512`, resolución de imagen `--img_h 1024 --img_w 512`, 15 épocas de destilación (`--epochs 15`) con `--batch_seeg 64`, `--lr 0.001`, `--weight_decay 0.01` y `--warmup_steps 100`; el profesor se entrena 12 épocas (`--epochs 12`) con `--lr 5e-5`, `--weight_decay 0.0001` y `--batch_seeg 32`, todo en precisión mixta BF16.

La evaluación se realiza sobre cinco particiones (folds 1 a 5) definidas en `data/splits/`, con separación por paciente: `chb02` aparece en los conjuntos de test de los folds 2 y 4, y `chb11` en los folds 3 y 5. Cada caso contiene el mismo número de ventanas de crisis y de fondo; las ventanas de crisis de 10 segundos comienzan separadas 2 segundos. El checkpoint y el umbral se seleccionan por balanced accuracy en validación, y la métrica de test se reporta en `eval_summary.json` bajo `report_at_checkpoint_meta_threshold`. El parámetro `t*` impreso es un ajuste diagnóstico sobre test y no debe interpretarse como un umbral fijado a priori.

## Capacidades

- Clasificación binaria (crisis epiléptica vs. fondo) de señales EEG de cuero cabelludo en ventanas de 10 segundos con solapamiento de 8 segundos.
- Extracción de características visuales y de texto integradas en el pipeline de destilación profesor-estudiante.
- Entrenamiento y evaluación reproducibles del estudiante a partir de pesos del profesor.
- Entrenamiento del profesor desde características Qwen cacheadas.
- Evaluación por particiones predefinidas con separación por paciente (folds 1 a 5).
- Modo opcional de destilación desde un profesor propio (`--teacher_ckpt`).
- No incluye: generación de texto, razonamiento general, tool calling, capacidades de agente, visión generalista ni multilingüismo.

## Casos de uso

- Investigación en detección de epilepsia: uso directo de los checkpoints y particiones publicadas para replicar o comparar resultados en CHB-MIT.
- Reproducibilidad de destilación heterogénea: entrenar el estudiante con los pesos del profesor y verificar que se alcanza el rendimiento reportado en `results/fivefold_metrics.csv`.
- Evaluación comparativa de métodos de detección: usar los resultados de cinco folds como línea base frente a nuevos clasificadores de EEG.
- Destilación de modelos propios: sustituir `--teacher_ckpt` por un profesor entrenado con `train_teacher` y medir la transferencia al estudiante.
- Sistemas de pre-diagnóstico offline: emplear el estudiante ligero (2 capas, 512 queries) para clasificar ventanas de 10 s en entornos de evaluación con GPU BF16.
- Estudio de validez entre pacientes: las particiones por paciente permiten analizar generalización a sujetos no vistos, particularmente con los casos `chb02` y `chb11` reutilizados entre splits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a `results/fivefold_metrics.csv` y `results/fivefold_metrics.json` para las métricas detalladas por fold, pero los valores numéricos no se incluyen en la ficha.

## Requisitos de hardware

- GPU con soporte BF16 obligatoria según la model card (se usa `--use_amp --bf16` en evaluación y entrenamiento).
- Tamaño del repositorio con pesos: 5.7 GB, lo que sugiere un requisito de VRAM del orden de 8-12 GB para cargar un fold completo, aunque el dato exacto no está publicado.
- Despliegue en Slurm recomendado por los autores: indican que en Slurm la ejecución debe hacerse dentro de una asignación de GPU.
- Entorno: Python 3.11 con las versiones de paquetes listadas en `environment_versions.txt`.
- Opciones de despliegue: ejecución mediante scripts `code/ViTexSZ/scripts/evaluate_checkpoint.py` y el CLI `vitexsz.cli`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViTexSZ CHB-MIT | Destilación visión-texto-EEG | no disponible | no disponible (ventanas de 10 s) | Métricas por fold en `results/fivefold_metrics.csv` (no publicadas aquí) | MIT | Hugging Face (`akatsuky999/ViTexSZ_CHBMIT`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- CHB-MIT no proporciona iEEG pareada con EEG de cuero cabelludo: esta versión es un *ablation* ligero y no reproduce el montaje multimodal completo.
- El renderizado de imagen y el preprocesado están simplificados, por lo que los resultados pueden diferir de los de la configuración completa del artículo.
- El parámetro `t*` impreso durante la evaluación está ajustado sobre el conjunto de test con fines diagnósticos; utilizarlo como umbral operativo en producción sería metodológicamente incorrecto.
- Los umbrales deben fijarse usando validación (balanced accuracy), no test.
- Riesgo de sobreajuste a los casos incluidos en test (p. ej., `chb02` y `chb11`, que aparecen en más de un split).
- No hay evaluación de sesgos, idiomas ni robustez clínica más allá de las métricas de los cinco folds.
- La licencia MIT permite uso comercial, pero no existe validación como dispositivo médico ni aprobación clínica; no debe usarse en decisiones diagnósticas reales sin evaluación adicional.
- Los recuentos exactos de parámetros y los requisitos de VRAM no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/akatsuky999/ViTexSZ_CHBMIT
- Repositorio GitHub (AAAI'27): https://github.com/akatsuky999/ViTexSZ
