# 99xy/UnrealCLIP

## Resumen

UnrealCLIP es un modelo vision-lenguaje 3D especializado en la comprensión de angiografías coronarias por tomografía computarizada (CCTA, por sus siglas en inglés). Lo desarrolla el autor independiente 99xy y está orientado a tareas de clasificación zero-shot de estenosis y placa calcificada en las cuatro arterias coronarias principales (LM, LAD, LCX y RCA). El modelo introduce una técnica denominada "progressive unreality supervision", con la que aprende discriminación semántica fina a partir de pares imagen-texto contrafactuales.

Con algo más de 202 millones de parámetros (202.186.952 según los pesos en safetensors) y un repositorio de 0,9 GB, UnrealCLIP se posiciona como un modelo compacto y especializado, no como un modelo de propósito general. Su relevancia radica en aplicar el paradigma CLIP al dominio médico cardiovascular en 3D, permitiendo evaluar hallazgos (estenosis o placa) mediante consultas en lenguaje natural sin reentrenamiento por tarea.

La información pública disponible es limitada: no se detallan los datos exactos de entrenamiento, los resultados de benchmarks ni la licencia concreta más allá de "other" y uso de investigación. Esta ficha refleja fielmente lo publicado y marca como "no disponible" todo aquello que la model card no especifica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje 3D (CLIP adaptado a volúmenes CCTA); detalles internos no disponibles |
| Parámetros totales | 202.186.952 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (uso de investigación) |
| Formato de pesos | safetensors |
| Entrada | Volúmenes CCTA en formato NIfTI (.nii / .nii.gz) |
| Modelo de texto asociado | bert-base-uncased |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

UnrealCLIP es un modelo vision-lenguaje de tipo CLIP adaptado a imágenes médicas volumétricas en 3D. El codificador visual procesa volúmenes CCTA segmentados a nivel cardíaco, mientras que el codificador de texto se apoya en `bert-base-uncased` para alinear representaciones entre hallazgos clínicos descritos en lenguaje natural y las imágenes. La innovación declarada por el autor es la "progressive unreality supervision", una estrategia que construye pares imagen-texto contrafactuales para forzar al modelo a discriminar matices semánticos finos (por ejemplo, presencia frente a ausencia de estenosis en un vaso concreto).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (poco probables en un modelo de alineación imagen-texto de este tipo). Los datos de demostración proceden de la cohorte Dongbei, con 20 volúmenes anonimizados y segmentados: 10 negativos y 10 positivos para estenosis y placa en los cuatro vasos. El modelo se distribuye con la librería PyTorch y requiere el repositorio de código asociado para la inferencia.

## Capacidades

- Clasificación zero-shot de estenosis a nivel de vaso (LM, LAD, LCX, RCA) mediante consultas en lenguaje natural.
- Clasificación zero-shot de placa a nivel de vaso en las mismas cuatro arterias.
- Agregación a nivel de paciente de los hallazgos de estenosis y placa mediante OR lógico sobre los cuatro vasos.
- Comprensión de volúmenes CCTA 3D segmentados a nivel cardíaco en formato NIfTI.
- Alineación imagen-texto que permite evaluar hallazgos sin reentrenamiento específico por tarea.
- Evaluación por lotes con generación de probabilidades, predicciones y métricas (AUC, accuracy, F1).
- Inferencia sobre un único volumen con una consulta de hallazgo personalizada.
- Soporte de GPU CUDA para la inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión 2D general, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje automatizado de CCTA en investigación: el modelo permite clasificar de forma zero-shot la presencia de estenosis en cada vaso coronario, lo que facilita priorizar casos sospechosos en estudios retrospectivos de cohortes amplias.
- Detección de placa calcificada por vaso: mediante consultas textuales sobre placa en LM, LAD, LCX y RCA, se pueden generar etiquetas preliminares para enriquecer bases de datos de imagen cardiovascular sin anotación manual exhaustiva.
- Evaluación de modelos de imagen médica: sirve como referencia zero-shot para comparar el rendimiento de pipelines propios de detección de enfermedad coronaria sobre la misma cohorte de validación.
- Investigación en visión-lenguaje médico: el enfoque de supervisión contrafactual ("unreal") puede replicarse o compararse en estudios sobre alineación imagen-texto en dominios clínicos 3D.
- Generación de métricas reproducibles: el script de demo por lotes produce AUC, accuracy y F1 por tarea, útil para documentar resultados en publicaciones o informes técnicos internos.
- Prototipado de asistentes de lectura de CCTA: integrado en un visor o pipeline de investigación, el modelo puede ofrecer una señal de apoyo (no diagnóstica) sobre hallazgos coronarios a partir de una consulta en lenguaje natural.
- Cribado de cohortes para selección de casos: la agregación a nivel de paciente permite filtrar volúmenes positivos o negativos antes de una revisión radiológica especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el script de demo que calcula AUC, accuracy y F1 sobre los 20 casos de muestra, pero no incluye cifras de rendimiento ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 202 millones de parámetros, los pesos ocupan en torno a 0,8 GB en fp32 y menos en fp16, aunque el procesamiento de volúmenes CCTA 3D incrementa el consumo de memoria durante la inferencia.
- GPU recomendadas: no especificadas por el autor; se indica soporte CUDA. Por tamaño, cualquier GPU con suficiente memoria para el volumen de entrada debería ser viable.
- GPU de consumo: probablemente viable en tarjetas consumer con memoria suficiente (por ejemplo, RTX 3090 o RTX 4090), aunque no confirmado por el autor.
- Opciones de despliegue: scripts propios del repositorio (`scripts/zero_shot.py` y `scripts/zero_shot_batch.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de visión-lenguaje médico 3D ni con alternativas de clasificación de CCTA.

## Limitaciones y advertencias

- Los resultados del modelo son de investigación y no deben interpretarse como diagnóstico clínico autónomo.
- La licencia es "other" y el autor restringe el uso a investigación; no se aclaran las condiciones para uso comercial.
- Solo se declara soporte de inglés, lo que limita consultas en otros idiomas.
- El modelo está especializado exclusivamente en CCTA coronaria; no es un modelo de propósito general.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo de clasificación zero-shot, sus probabilidades dependen fuertemente de la formulación textual de la consulta.
- La información sobre datos de entrenamiento, validación externa y benchmarks es escasa, lo que impide evaluar su generalización a cohortes distintas de la Dongbei.
- El repositorio tiene cero descargas y cero "likes", sin validación comunitaria publicada.
- La model card contiene erratas en los nombres de fichero (`model.setensors`, `model.safet`, `modelafetensors`), lo que conviene verificar antes de automatizar descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/99xy/UnrealCLIP
- Checkpoint de pesos: https://huggingface.co/99xy/UnrealCLIP/resolve/main/model.safetensors
- Muestras de demostración: https://huggingface.co/99xy/UnrealCLIP/tree/main/samples
- Repositorio de código: https://github.com/499huangxingyu/UnrealCLIP
