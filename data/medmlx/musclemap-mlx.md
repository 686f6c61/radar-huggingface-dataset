# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 para MLX es una conversión de pesos del modelo MuscleMap, un segmentador 2D basado en MONAI UNet desarrollado por el consorcio MuscleMap (McKay et al.) para segmentar 113 estructuras musculares y óseas en imágenes 3D de resonancia magnética (MRI) y tomografía computarizada (CT) en formato NIfTI. Este repositorio, publicado por MedMLX, no entrena ni modifica el modelo: únicamente reempaqueta los pesos liberados por el consorcio original (Zenodo 21929873) en un formato compatible con MLX, el framework de Apple para ejecutar modelos en chips de la serie M mediante Metal.

El modelo resuelve una tarea concreta de imagen médica: la segmentación anatómica multiclase de músculo y hueso en volúmenes corporales completos. Con 26.216.968 parámetros (46 tensores float32 preservados exactamente durante la conversión), una única entrada y 114 canales de salida, es un modelo compacto pensado para ejecutarse localmente en Apple Silicon sin necesidad de GPU dedicada ni servicios en la nube, algo relevante para flujos de investigación clínica donde los datos no pueden salir del entorno local.

La relevancia actual del repositorio radica en que traslada un modelo de segmentación médica validado a un ecosistema de inferencia local (MLX/Metal) con verificación de paridad numérica frente a la referencia PyTorch/MONAI. La licencia MIT facilita su integración en pipelines de investigación y productos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MONAI UNet 2D (una entrada, 114 canales de salida) |
| Parámetros totales | 26.216.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantización | ninguno; se preservan los 46 tensores float32 exactamente |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura es una UNet 2D de MONAI con un canal de entrada y 114 canales de salida, diseñada para segmentar cortes individuales de volúmenes MRI/CT. El pipeline procesa el volumen por chunks de cortes (por defecto ocho cortes con solapamiento gaussiano del 90 %), restaura los logits a la rejilla de entrada antes del argmax, remapea los canales a los IDs anatómicos originales y conserva la componente conexa más grande por etiqueta. El tamaño de chunk afecta a la normalización, por lo que debe mantenerse constante para comparaciones reproducibles.

El entrenamiento, el método y los pesos originales son obra del consorcio MuscleMap (McKay et al.), publicados bajo licencia MIT. Este repositorio no realizó entrenamiento ni cuantización: solo conversión de formato, preservando exactamente los 46 tensores float32 y registrando el inventario y la revisión de origen (35a2138) en `conversion.json`. La validación de paridad se hizo con MONAI 1.3.2 y PyTorch 2.4.1 como referencia float32 sobre dos volúmenes compactos de TotalSegmentator (CT 122x101x30 y MRI 117x91x20), obteniendo coincidencia voxel a voxel y errores máximos de logits restaurados de 9,92e-5 y 1,03e-4 (dentro de atol=5e-4, rtol=1e-5).

## Capacidades

- Segmentación anatómica multiclase de 113 estructuras musculares y óseas en volúmenes 3D de MRI y CT en formato NIfTI.
- Preservación de IDs anatómicos originales, nombres, lados y regiones mediante `labels.json` (los IDs de salida son anatómicos, no índices de canal consecutivos).
- Procesamiento por chunks de cortes con solapamiento gaussiano configurable.
- Postproceso integrado: restauración de logits a la rejilla de entrada, remapeo de canales y retención de la componente conexa mayor por etiqueta.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de segmentación de imagen, no un modelo generativo de lenguaje.

## Casos de uso

- Análisis de composición corporal en investigación: segmentar músculo y hueso en volúmenes MRI/CT de cuerpo completo para cuantificar áreas o volúmenes por estructura anatómica, aprovechando la preservación de IDs anatómicos y la retención de componentes conexas.
- Procesamiento local de datos clínicos sensibles: ejecutar la segmentación en un Mac con Apple Silicon sin enviar imágenes médicas a servicios en la nube, lo que facilita el cumplimiento de requisitos de privacidad en entornos de investigación.
- Preprocesado para pipelines de radiómica: generar máscaras multiclase de músculo y hueso como entrada para la extracción de características radiómicas o el entrenamiento de modelos posteriores.
- Herramientas de anotación asistida: producir máscaras iniciales que un especialista revise y corrija, reduciendo el tiempo de anotación manual en estudios de imagen corporal.
- Docencia y prototipado en imagen médica: disponer de un segmentador de referencia con licencia MIT y pesos ligeros (26,2 M de parámetros, repo de 0,1 GB) para experimentar con pipelines NIfTI en hardware de consumo.
- Validación de paridad de implementaciones: usar el bundle como referencia para verificar que una implementación alternativa (MLX frente a PyTorch/MONAI) reproduce los mismos voxeles finales con el mismo tamaño de chunk y solapamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión anatómica (Dice, IoU u otras métricas frente a segmentaciones manuales) en la información disponible. Los únicos datos cuantitativos son de paridad de implementación:

| Prueba | Volumen | Error máximo de logits restaurados | Resultado |
|---|---|---|---|
| Paridad MLX/Metal vs. MONAI+PyTorch (float32) | TotalSegmentator compact CT 122x101x30 | 9,92e-5 | Coincidencia de todos los voxeles finales |
| Paridad MLX/Metal vs. MONAI+PyTorch (float32) | TotalSegmentator compact MRI 117x91x20 | 1,03e-4 | Coincidencia de todos los voxeles finales |

Estos resultados miden equivalencia de implementación en dos ejemplos compactos, no precisión anatómica ni cobertura de todas las estructuras.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; con 26,2 M de parámetros en float32 el peso de los tensores ronda los 105 MB, y el consumo adicional depende del tamaño del volumen y del chunk de cortes.
- Hardware objetivo: Apple Silicon con MLX y Metal (chips de la serie M); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el volumen de entrada y los buffers intermedios.
- Despliegue: paquete `musclemap-mlx>=0.2.0` (PyPI) con la función `run(image_path=..., output_dir=...)`; los pesos se descargan del repositorio en el primer uso o se indica una carpeta local con `weights_path`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 (este, MLX) | 26,2 M | no aplica | Segmentación músculo/hueso MRI/CT | MIT | Hugging Face (MLX) |
| MuscleMap v1.4 original (PyTorch/MONAI) | no disponible en la información | no aplica | Segmentación músculo/hueso MRI/CT | MIT | Zenodo 21929873, GitHub MuscleMap/MuscleMap |
| Otras alternativas de segmentación médica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros segmentadores en la información proporcionada.

## Limitaciones y advertencias

- La paridad verificada se limita a dos volúmenes compactos de TotalSegmentator; no mide precisión anatómica frente a segmentaciones manuales ni la cobertura de las 113 estructuras en todos los casos.
- El tamaño de chunk afecta a la normalización: comparaciones entre ejecuciones solo son válidas con el mismo chunk size y solapamiento.
- Los IDs de salida son IDs anatómicos originales, no índices de canal consecutivos; un uso incorrecto del mapeo produce etiquetas erróneas.
- Modelo de segmentación de imagen: no procesa texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan sesgos demográficos ni de adquisición en la información disponible; al ser un modelo médico, la generalización entre equipos, protocolos y poblaciones debe validarse antes de uso clínico.
- Licencia MIT para los pesos y la configuración según el editor; se debe conservar la atribución y citar el paper de McKay et al. conforme a `LICENSE` y `NOTICE`.
- No apto como dispositivo médico ni para diagnóstico sin validación regulatoria y clínica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Paquete PyPI: https://pypi.org/project/musclemap-mlx/
- Repositorio original: https://github.com/MuscleMap/MuscleMap
- Revisión de origen: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Pesos originales (Zenodo): https://zenodo.org/records/21929873
- Paper: https://doi.org/10.3390/jimaging10110262
