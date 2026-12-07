# chemahc94/Dental_014

## Resumen

Dental_014 es un modelo de visión por computador especializado en el cribado de riesgo de osteoporosis a partir de radiografías panorámicas dentales. Lo desarrolla el autor independiente chemahc94 (repositorio de código asociado en la cuenta de GitHub HyunchanAn) y se distribuye en formato ONNX con un tamaño de repositorio de aproximadamente 1,0 GB. La model card lo identifica como «OsteoMAENet MAE-ViT», lo que sugiere una arquitectura de transformer de visión (ViT) preentrenada mediante autoencoding enmascarado (MAE) y ajustada para una tarea de clasificación o regresión clínica.

El modelo aborda un problema de salud pública relevante: la detección oportunista de osteoporosis usando imágenes que ya se generan de forma rutinaria en clínicas dentales, sin necesidad de pruebas de densidad mineral ósea adicionales. Se entrenó sobre un conjunto de 1.104 sujetos con radiografías panorámicas y datos de hueso cortical, con una partición por paciente (80/20) que evita la fuga de información entre entrenamiento y evaluación.

Es relevante para investigadores en imagen médica y odontología computacional que quieran reproducir o evaluar pipelines de cribado óseo, pero su licencia restringida y la ausencia de métricas publicadas en la información disponible limitan su uso a evaluación académica no comercial. No hay datos disponibles sobre parámetros, contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAE-ViT (transformer de visión con autoencoding enmascarado), según la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | other (uso académico no comercial; restricciones por datasets upstream CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX |
| Entrada | radiografía panorámica dental (imagen) |
| Tarea | cribado de riesgo de osteoporosis |
| Tamaño del repositorio | ~1,0 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como «OsteoMAENet MAE-ViT», lo que apunta a un Vision Transformer preentrenado con masked autoencoding y posteriormente ajustado para la predicción de riesgo de osteoporosis. No se detalla en la información disponible el número de capas, dimensión de embeddings, resolución de entrada ni el esquema exacto de fine-tuning.

El entrenamiento se realizó sobre un conjunto anclado en BRAR de 1.104 sujetos con imágenes panorámicas y mediciones de hueso cortical, con una partición por paciente en proporción 80/20. Este diseño de split a nivel de paciente es una buena práctica que reduce el riesgo de sobreestimar el rendimiento. No hay información sobre número de épocas, aumentos de datos, función de pérdida ni si se aplicó calibración posterior. Parte de los datos upstream procede de DENTEX (CC BY-NC-SA 4.0) y de conjuntos clínicos o de competición restringidos, lo que condiciona la licencia final.

## Capacidades

- Clasificación o estimación de riesgo de osteoporosis a partir de radiografías panorámicas dentales.
- Procesamiento de imagen médica en formato panorámico (rayos X dental).
- Inferencia en formato ONNX, lo que permite despliegue con ONNX Runtime en CPU y GPU.
- Etiquetado orientado a cribado (screening), no a diagnóstico definitivo.
- No dispone de generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No se documentan modos especiales como thinking, visión general o audio más allá de la imagen panorámica de entrada.

## Casos de uso

- Cribado oportunista en clínicas dentales: integrar el modelo en el software de radiología para marcar pacientes con posible riesgo óseo a partir de la panorámica rutinaria y derivarlos a densitometría.
- Investigación en imagen médica: usar el modelo como línea base reproducible en estudios sobre detección de osteoporosis en radiografías dentales, aprovechando el split por paciente documentado.
- Validación externa de pipelines: servir como referencia para comparar arquitecturas MAE-ViT frente a CNN en tareas de clasificación ósea.
- Herramienta educativa: demostrar en cursos de odontología computacional cómo un ViT preentrenado con MAE se adapta a una tarea clínica con datos limitados.
- Despliegue en entornos con recursos moderados: al distribuirse en ONNX, puede ejecutarse con ONNX Runtime en estaciones de trabajo sin infraestructura de GPU dedicada, siempre que se valide la latencia.
- Preprocesado en estudios poblacionales: procesar lotes de panorámicas retrospectivas para estratificar cohortes antes de análisis estadísticos, con la debida aprobación ética.
- Prototipado de sistemas de alerta: incorporar el modelo en un prototipo de triaje que priorice revisiones radiológicas, sin sustituir el criterio clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa ~1,0 GB en ONNX, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM en FP32, y menos si se aplica cuantización.
- GPU recomendadas: no documentadas; por tamaño, una RTX 3060/4060 o superior sería suficiente para inferencia por imagen.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; también en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración en servicios Python con `onnxruntime`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de cribado de osteoporosis en radiografías panorámicas ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No debe usarse para diagnóstico clínico directo sin autorización regulatoria; la propia model card lo restringe a investigación académica y evaluación educativa.
- Licencia `other` con restricciones derivadas de datasets CC BY-NC-SA 4.0 y conjuntos clínicos restringidos: prohibida la redistribución comercial.
- No hay métricas publicadas (AUC, sensibilidad, especificidad) en la información disponible, por lo que no puede evaluarse su rendimiento real.
- Riesgo de sesgo poblacional: el conjunto de 1.104 sujetos puede no representar la diversidad demográfica necesaria para generalizar.
- Posible dependencia de la calidad y del equipo de rayos X empleado en la adquisición de las panorámicas.
- No se documentan limitaciones de calibración ni umbrales operativos para cribado.
- El modelo no procesa texto ni lenguaje, por lo que no puede sustituir a un sistema de historia clínica.
- Alucinación en sentido estricto no aplica, pero sí el riesgo de falsos positivos y falsos negativos clínicamente relevantes.
- Ausencia de documentación sobre versionado, trazabilidad de datos y protocolo de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/chemahc94/Dental_014
- Repositorio de código del autor: https://github.com/HyunchanAn
