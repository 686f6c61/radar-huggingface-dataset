# MIC-DKFZ/nnUNet_isles2022

## Resumen

nnU-Net_isles2022 es un modelo de segmentación de imágenes médicas basado en nnU-Net v2, desarrollado por MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer, Heidelberg). Resuelve una tarea concreta: la segmentación automática de lesiones de ictus isquémico en resonancia magnética cerebral multicéntrica, a partir de mapas ADC y DWI en espacio nativo. Es la implementación del dataset059 del reto ISLES 2022 (MICCAI), entrenada con 250 casos procedentes de tres centros de ictus y escáneres de 1,5T y 3T.

El modelo no es un LLM ni un transformer generativo: es una red convolucional 3D completa (U-Net) configurada automáticamente por el framework nnU-Net, con resolución completa en 3D (`3d_fullres`) y un único canal de salida binario (fondo frente a lesión). Su relevancia actual radica en que empaqueta un pipeline de segmentación médica reproducible y validado por validación cruzada de 5 folds, distribuido a través del hub de nnU-Net v2, lo que permite invocarlo con una sola línea de comandos o desde Python sin reentrenar.

El repositorio ocupa 1,7 GB e incluye los pesos del modelo junto con las predicciones de validación de cada fold y los ficheros `summary.json` con métricas por etiqueta y por caso. La licencia es CC-BY-4.0 tanto para los pesos como para los datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, U-Net convolucional 3D con configuración automática (`nnUNetTrainer__nnUNetPlans__3d_fullres`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantización | no disponible (pesos en precisión nativa de PyTorch; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch del framework nnU-Net v2 (checkpoint nativo); entrada/salida en NIfTI `.nii.gz` |
| Canales de entrada | 2 (ADC y DWI b=1000, en espacio nativo) |
| Etiquetas de salida | 2 (0 = fondo, 1 = lesión de ictus isquémico) |
| Tamaño del repositorio | 1,7 GB |
| Estrategia de inferencia | fold_all con test-time mirroring |

## Arquitectura y entrenamiento

El modelo sigue la receta nnU-Net: una U-Net 3D con encoder-decoder simétrico, conexiones residuales internas y normalización por instancia, cuyos hiperparámetros (profundidad, número de canales por nivel, tamaño de parche, batch size, esquema de aumento de datos y política de preprocesado) se derivan automáticamente de las propiedades del dataset. La variante seleccionada es `nnUNetTrainer__nnUNetPlans__3d_fullres`, que opera sobre volúmenes completos en resolución nativa con parches 3D y agregación deslizante en inferencia. Se aplica test-time mirroring (aumento en inferencia) y se usa el modelo entrenado con todos los folds (`fold_all`) para las predicciones finales.

Los datos de entrenamiento provienen del split de entrenamiento del reto ISLES 2022: 250 casos de RM cerebral de pacientes con ictus isquémico, procedentes de tres centros y adquiridos en equipos de 1,5T y 3T, con segmentación experta de la lesión. Solo se emplean los canales ADC y DWI (b=1000) en espacio nativo; las imágenes FLAIR del release se descartaron porque están en una rejilla de imagen distinta. No se documenta en la información disponible el número de épocas, la composición exacta del dataset más allá de los 250 casos, ni si hubo entrenamiento adicional con RLHF/DPO (no aplica en segmentación). La validación es cruzada de 5 folds con predicciones agrupadas, de modo que cada caso de entrenamiento se evalúa una vez.

## Capacidades

- Segmentación binaria de lesiones de ictus isquémico en RM cerebral a partir de ADC y DWI.
- Procesamiento de volúmenes 3D completos en espacio nativo, sin necesidad de registrar a una plantilla.
- Inferencia con test-time mirroring y agregación de parches deslizantes para volúmenes de tamaño arbitrario.
- Integración mediante CLI (`nnUNetv2_hub predict isles2022`) y API Python (`nnunetv2.hub.load('isles2022')`).
- Salida como array NumPy con valores de etiqueta (0 fondo, 1 lesión) o fichero NIfTI.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general, audio ni capacidades multilingües: es un modelo especializado de segmentación médica.

## Casos de uso

- Triaje de ictus isquémico en urgencias: el modelo genera una máscara de lesión a partir de ADC y DWI en pocos minutos, lo que permite cuantificar volumen lesional y apoyar la decisión clínica en la ventana terapéutica.
- Investigación multicéntrica en ictus: al estar entrenado con datos de tres centros y dos intensidades de campo (1,5T y 3T), sirve como referencia reproducible para estudios que comparan cohortes.
- Segmentación previa a análisis radiómico: la máscara de lesión alimenta pipelines de extracción de características (forma, textura, intensidad) para modelos pronósticos.
- Validación de pipelines de imagen médica: el repositorio incluye predicciones de validación de los 5 folds y `summary.json`, lo que permite reproducir y comparar resultados frente a nuevos métodos.
- Docencia y formación en neurorradiología: las máscaras predichas sirven como base para revisión supervisada de casos y para ilustrar la variabilidad de la delineación manual.
- Desarrollo de herramientas de soporte a la decisión: el modelo se puede encapsular como servicio (por ejemplo, un endpoint que reciba ADC y DWI y devuelva la segmentación) dentro de un sistema de información radiológica.
- Benchmarking de segmentación 3D: al ser una implementación nnU-Net estándar sobre un dataset público, es un baseline natural para comparar arquitecturas alternativas en segmentación de lesiones de ictus.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación cruzada del propio repositorio. El Dice de validación cruzada (CV Dice) de nnU-Net agrupa las predicciones de los 5 folds y promedia por caso y por etiqueta; no es comparable con métricas de reto como el Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,7817 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7801 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7685 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (por ejemplo, métricas oficiales del reto ISLES 2022) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del volumen de entrada y del parche configurado por nnU-Net. Como referencia cualitativa, los modelos nnU-Net 3D fullres suelen requerir entre 4 y 12 GB de VRAM según el volumen y el parche, pero este dato no está confirmado para este repositorio.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (1,7 GB) y la naturaleza de nnU-Net, es esperable que funcione en GPUs de consumo, pero no se documenta una lista concreta.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict isles2022` y API Python `nnunetv2.hub.load('isles2022')`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net_isles2022 (este) | Segmentación de lesión de ictus en RM | nnU-Net v2 3D fullres | ADC + DWI, volúmenes 3D | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| Otras variantes nnU-Net del mismo dataset | Segmentación de lesión de ictus en RM | ResEncUNetM / ResEncUNetL 3D fullres | ADC + DWI | CC-BY-4.0 | Incluidas en el mismo repositorio (CV Dice 0,7801 y 0,7685) |
| Modelos del reto ISLES 2022 | Segmentación de lesión de ictus en RM | Diversas (no especificadas) | ADC + DWI (+ FLAIR según equipo) | no disponible | No evaluados en la información disponible |

No se dispone de datos de benchmarks externos ni de comparaciones con modelos de terceros en la información proporcionada, por lo que la comparativa se limita a las variantes internas del propio repositorio.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni multimodal general; solo segmenta lesiones de ictus isquémico en RM con ADC y DWI.
- Dominio restringido: entrenado con 250 casos de tres centros y equipos de 1,5T y 3T; el rendimiento puede degradarse en poblaciones, protocolos o intensidades de campo distintas.
- FLAIR no utilizado: el release original incluye FLAIR, pero se descartó por estar en otra rejilla de imagen; no se aprovecha esa información.
- Métrica de validación no comparable con el reto: el CV Dice (0,7817) no equivale al Dice por lesión del reto ISLES 2022; no debe usarse para comparar directamente con resultados publicados del challenge.
- Riesgo de falsos negativos y positivos en lesiones pequeñas o de bajo contraste, habitual en segmentación de ictus.
- Sesgos potenciales derivados de la distribución de los tres centros de entrenamiento; no se documenta análisis de sesgo por sexo, edad o etnia.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar nnU-Net, el dataset ISLES 2022 y el paper de nnU-Net Revisited (2024). Verificar compatibilidad con la normativa aplicable de datos clínicos antes de uso en producción.
- No es un dispositivo médico: no se documenta validación regulatoria (CE, FDA) ni uso clínico aprobado; cualquier aplicación clínica requiere validación local y supervisión profesional.
- Sin datos de latencia, VRAM ni throughput publicados: es necesario medir el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_isles2022
- Dataset ISLES 2022 en Zenodo (registro 7153326, versión 2.3): https://zenodo.org/records/7153326
- Paper ISLES 2022 (Scientific Data, 2022): https://doi.org/10.1038/s41597-022-01875-5
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Repositorio de nnU-Net v2: no disponible en la información proporcionada.
- Demo o Space: no disponible.
