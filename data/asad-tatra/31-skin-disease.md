# asad-tatra/31-skin-disease

## Resumen
`asad-tatra/31-skin-disease` es un modelo de visión por computador publicado por el usuario asad-tatra en Hugging Face, orientado a la clasificación de 31 enfermedades cutáneas a partir de imágenes dermatológicas. El repositorio, de 0,3 GB y creado el 31 de diciembre de 2026, emplea PyTorch como framework y DINOv2 como backbone: un transformer de visión preentrenado mediante autosupervisión que se ha reutilizado aquí como extractor de características para una tarea de clasificación de dominio médico.

La relevancia práctica del modelo radica en su especialización: frente a modelos generalistas de visión-lenguaje, un clasificador DINOv2 ajustado sobre un conjunto dermatológico concreto ofrece menor latencia y menor coste de despliegue. No obstante, la model card no documenta datos de entrenamiento, número de parámetros ni métricas, por lo que la ficha se limita a los datos verificables y marca como "no disponible" el resto.

El repositorio se distribuye bajo licencia ECL-2.0 (Educational Community License 2.0), un extremo importante para cualquier uso en producción que conviene revisar antes de integrar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (backbone DINOv2) para clasificación de imágenes |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de visión; entrada por imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | ECL-2.0 (Educational Community License 2.0) |
| Formato de pesos | PyTorch (artefacto de 0,3 GB en el repositorio; no se detalla el formato de serialización) |

## Arquitectura y entrenamiento
El modelo se basa en DINOv2, un transformer de visión entrenado con objetivos autosupervisados (destilación auto-destilada de representaciones visuales) que produce embeddings robustos de imágenes sin necesidad de etiquetas masivas. Sobre estas representaciones se ha construido una tarea de clasificación de 31 clases de enfermedades de la piel, típicamente mediante una cabeza de clasificación y ajuste supervisado (fine-tuning) de todo o parte del backbone.

La información proporcionada no detalla el número de capas, dimensión de los embeddings, resolución de entrada, número de tokens de entrenamiento, composición del dataset ni si se empleó data augmentation o técnicas de regularización específicas. Tampoco se indica si el ajuste fue completo o solo de la cabeza de clasificación, ni si hubo entrenamiento con etiquetas adicionales más allá de las 31 clases. Toda esta información consta como no disponible en la model card.

## Capacidades
- Clasificación de imágenes dermatológicas en 31 categorías (enfermedades cutáneas), según el identificador del repositorio.
- Extracción de características visuales intermedias mediante el backbone DINOv2, reutilizable para tareas de similitud, clustering o recuperación de imágenes.
- Inferencia sobre imágenes individuales; no se documenta soporte para lotes, vídeo ni secuencias.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni modos de pensamiento.
- No se documenta capacidad multilingüe ni entrada de texto: se trata de un modelo puramente visual.
- No se documentan capacidades de generación de texto, razonamiento numérico ni visión-lenguaje.

## Casos de uso
- Triaje preliminar de lesiones cutáneas: el modelo puede asignar una probabilidad a cada una de las 31 clases a partir de una fotografía, útil como segunda opinión en consultas de dermatología, siempre con validación clínica humana.
- Filtrado y organización de archivos dermatológicos: para etiquetar automáticamente grandes volúmenes de imágenes en estudios de investigación, reduciendo la revisión manual previa a un curador.
- Detección de casos atípicos en pipelines de imágenes: las embeddings DINOv2 permiten identificar imágenes fuera de distribución antes de una revisión clínica, aunque esta capacidad debe calibrarse.
- Investigación sobre sesgos en dermatología: al ser un clasificador entrenado sobre un número limitado de clases, sirve como base para estudiar el comportamiento del modelo en distintos fototipos y tipos de piel.
- Aplicación educativa: como demostración de uso de DINOv2 en tareas médicas de clasificación dentro de entornos de aprendizaje o proyectos de fin de grado.
- Prototipado de aplicaciones móviles de apoyo al diagnóstico: el tamaño moderado del artefacto (0,3 GB) permite integrar el modelo en un backend ligero o incluso en dispositivos con suficiente memoria, siempre que la licencia lo permita.
- Benchmark de referencia interna: para comparar el rendimiento de futuros modelos dermatológicos frente a un clasificador DINOv2 base antes de escalar a modelos más grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como exactitud, F1, AUC ni comparaciones con datasets públicos de dermatología (por ejemplo, HAM10000, ISIC o PAD-UFES-20), por lo que no es posible presentar una tabla comparativa con datos verificables.

## Requisitos de hardware
- El repositorio ocupa 0,3 GB, lo que sugiere un backbone de tamaño pequeño o moderado dentro de la familia DINOv2; conviene confirmar el tamaño exacto en el código del repositorio.
- VRAM estimada para inferencia: en torno a 1-3 GB en precisión FP32 y por debajo de 1 GB en FP16/BF16, dependiendo del tamaño real del backbone y del tamaño de lote. Estas cifras son estimaciones orientativas y no están confirmadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores) es suficiente para inferencia; para entrenamiento con lotes grandes se recomiendan RTX 4090, A10, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en todas las GPU modernas con más de 4 GB, aunque no hay mediciones publicadas.
- Opciones de despliegue: PyTorch directamente; es posible exportar a ONNX o TorchScript para mejorar latencia, y usar frameworks como TorchServe o FastAPI + PyTorch. Para integración en C++ o móvil se requeriría una exportación adicional no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables documentados en la información proporcionada. A continuación se ofrece una comparativa cualitativa con alternativas conocidas del mismo ámbito, con la advertencia de que los datos de este modelo son parciales:

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asad-tatra/31-skin-disease | no disponible | imágenes (resolución no disponible) | no disponible | ECL-2.0 | Hugging Face |
| DINOv2 base (facebook) | ~86 M | imágenes 224x224 | benchmark público de extracción visual | Apache 2.0 (según versión) | Hugging Face |
| Modelos de clasificación dermatológica tipo ViT-B/16 | ~86 M | imágenes 224x224 | variable según dataset | variable | múltiples |
| Modelos clínicos especializados (p. ej., MONAI o clasificadores ISIC) | 20-100 M | imágenes 224-448 px | publicación en literatura médica | variable | GitHub / Hugging Face |

La principal diferencia de este modelo es su licencia ECL-2.0, más restrictiva que la Apache 2.0 habitual en los backbones DINOv2, y la ausencia de documentación de rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan, pero al tratarse de un clasificador dermatológico entrenado con un dataset no descrito, es probable que presente sesgos respecto al fototipo de piel, la iluminación, el equipo de captura y la prevalencia de cada enfermedad en los datos de entrenamiento.
- Riesgo de alucinación: como todo clasificador, no alucina texto, pero puede asignar con alta confianza una clase incorrecta cuando la imagen está fuera de dominio. No se recomienda su uso clínico sin validación externa y supervisión médica.
- Limitaciones de contexto e idioma: no aplica contexto textual; no hay información sobre idiomas ni sobre la capacidad de procesar metadatos o informes clínicos.
- Licencia ECL-2.0: es una licencia de tipo educativo; conviene revisar sus términos antes de cualquier uso comercial. No se garantiza permiso explícito para productos comerciales sin análisis legal previo.
- Falta de transparencia: no se documentan el dataset, el tamaño del backbone, la resolución de entrada ni las métricas, lo que dificulta la reproducibilidad y la evaluación crítica.
- Fecha y autoría: el repositorio fue creado y actualizado el mismo día, con 0 descargas y 0 likes; no existe validación de la comunidad ni evidencia pública de su calidad.
- No se documenta el pipeline de Hugging Face ni la compatibilidad con `transformers` o `timm`, por lo que la integración puede requerir cargar el estado del modelo manualmente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asad-tatra/31-skin-disease
- Repositorio DINOv2 (referencia del backbone): https://github.com/facebookresearch/dinov2
- Documento de licencia ECL-2.0: https://opensource.org/licenses/ECL-2.0
- No se han encontrado papers, blogs, demos ni repositorios adicionales asociados a este modelo en la información disponible.
