# hassan512/brats-unet3d

## Resumen

BraTS 3D U-Net es un modelo compacto de segmentación volumétrica de tumores cerebrales desarrollado por el usuario hassan512 y publicado en Hugging Face. Se trata de una implementación de referencia (baseline educativo) de una U-Net 3D de profundidad 4 y 16 filtros base, con aproximadamente 5,6 millones de parámetros, entrenada para delimitar sub-regiones de glioma a partir de resonancia magnética multimodal.

El modelo resuelve la tarea de segmentación multi-etiqueta de tres regiones tumorales (TC, WT y ET) a partir de cuatro modalidades de MRI co-registradas (FLAIR, T1w, t1gd y T2w). Su relevancia es fundamentalmente pedagógica y de investigación: demuestra un pipeline completo de preprocesado, entrenamiento e inferencia con ventana deslizante sobre un subconjunto del dataset Medical Segmentation Decathlon (Task01_BrainTumour, derivado de BraTS 2016/17).

No es un modelo de lenguaje ni un modelo fundacional: es una red convolucional 3D específica para imagen médica, con licencia CC-BY-SA 4.0 y uso restringido a investigación y educación. El autor advierte explícitamente que no es un dispositivo médico ni está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional, profundidad 4, 16 filtros base, InstanceNorm + LeakyReLU, skips por concatenación |
| Parametros totales | 5.647.715 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; ROI de inferencia [96, 96, 96] vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors), cargable con PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con cuatro niveles de profundidad, 16 filtros en el primer nivel, normalización por instancia (InstanceNorm) y activación LeakyReLU, con conexiones skip por concatenación. La entrada son cuatro canales correspondientes a las modalidades FLAIR, T1w, t1gd y T2w en ese orden; la salida son tres mapas sigmoides independientes (multi-etiqueta) para TC, WT y ET.

El preprocesado incluye orientación RAS, remuestreo isótropo a 1 mm, recorte de foreground y z-score calculado sobre vóxeles no nulos por canal. La inferencia se realiza con ventana deslizante, ROI de [96, 96, 96] vóxeles, mezcla gaussiana (Gaussian blending) y umbral de 0,5.

El entrenamiento utilizó un subconjunto del Medical Segmentation Decathlon Task01_BrainTumour (BraTS 2016/17), con 60 pacientes de entrenamiento, 12 de validación y 12 de test, divididos por paciente. La función de pérdida combina Dice + BCE, con optimizador AdamW, scheduler de LR coseno y precisión mixta. La mejor época fue la 40, con un Dice medio de validación de 0,782.

## Capacidades

- Segmentación volumétrica multi-etiqueta de tres sub-regiones tumorales: tumor core (TC), whole tumor (WT) y enhancing tumor (ET).
- Procesamiento de entrada multimodal de cuatro canales MRI (FLAIR, T1w, t1gd, T2w) co-registrados.
- Inferencia sobre volúmenes completos mediante ventana deslizante con mezcla gaussiana.
- Salida de mapas de probabilidad sigmoides por región, umbralizables a 0,5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión 2D genérica, audio ni otras capacidades multimodales fuera de la MRI 3D.

## Casos de uso

- Docencia en segmentación médica 3D: sirve como ejemplo reproducible de pipeline completo (preprocesado RAS, entrenamiento con Dice+BCE, inferencia con ventana deslizante) para cursos de deep learning aplicado a imagen médica.
- Prototipado de investigación en neuro-oncología: permite obtener máscaras preliminares de TC, WT y ET sobre BraTS para experimentos académicos antes de adoptar modelos de competición más pesados.
- Benchmark interno de infraestructura: al ser un modelo de ~5,6 M de parámetros, es útil para validar pipelines de inferencia volumétrica (carga de safetensors, ventana deslizante) en GPUs modestas.
- Comparación de preprocesados: su configuración fija (RAS, 1 mm, z-score por canal) facilita experimentos controlados sobre el impacto del preprocesado en la calidad de segmentación.
- Generación de datos sintéticos de prueba: las máscaras producidas pueden usarse para probar sistemas de visualización o de anotación asistida en entornos de investigación.
- Reproducción de resultados: los datos de test publicados (Dice TC 0,746, WT 0,824, ET 0,741) permiten verificar implementaciones alternativas del mismo pipeline.
- Formación de residentes en radiología: como herramienta educativa para ilustrar la delimitación de sub-regiones tumorales, siempre bajo supervisión y sin valor clínico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 12 pacientes de test retenidos, evaluados en el espacio preprocesado (RAS, 1 mm, recortado):

| Region | Dice medio ± std | Dice mediana | HD95 mediana (mm) |
|---|---|---|---|
| TC | 0,746 ± 0,223 | 0,806 | 11,3 |
| WT | 0,824 ± 0,120 | 0,863 | 8,7 |
| ET | 0,741 ± 0,233 | 0,811 | 3,6 |

El propio autor advierte que, con solo 12 pacientes de test, estas cifras son únicamente indicativas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~5,6 M de parámetros y ROI de [96, 96, 96], la huella de pesos es del orden de decenas de MB en fp32, aunque el consumo real depende del tamaño del volumen y del número de ventanas deslizantes.
- GPU recomendadas: cualquier GPU con suficiente memoria para el volumen completo y el batch de ventanas; una RTX 3060/4090 o superior es más que suficiente para este tamaño de modelo.
- Cabe en GPU de consumo: sí, con holgura, dado el reducido número de parámetros.
- Opciones de despliegue: PyTorch nativo (carga con `safetensors.torch.load_file`), MONAI para el pipeline de ventana deslizante; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ROI | Dice WT (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BraTS 3D U-Net (hassan512) | ~5,6 M | ROI [96, 96, 96] | 0,824 (test propio, 12 pacientes) | CC-BY-SA 4.0 | Hugging Face |
| nnU-Net (BraTS) | no disponible | no disponible | no disponible en esta ficha | no disponible | código abierto |
| Modelos de competición BraTS | no disponible | no disponible | no disponible en esta ficha | no disponible | varía |

No se dispone de datos comparativos verificados en la información proporcionada; la comparación con nnU-Net u otros modelos de competición BraTS requeriría consultar sus publicaciones originales.

## Limitaciones y advertencias

- Modelo educativo: no es un dispositivo médico y no está validado para uso clínico; el autor lo restringe a investigación y educación.
- Conjunto de entrenamiento muy reducido (60 pacientes) y esquema de entrenamiento corto, muy por debajo de los modelos de competición.
- El tumor enhancing (ET) es la región más débil, con mayor variabilidad (std 0,233).
- Posibles islas de falsos positivos en las predicciones.
- Un único dataset y protocolo (BraTS 2016/17 vía MSD), por lo que la generalización a otros escáneres o centros es desconocida.
- Evaluación sobre solo 12 pacientes de test: resultados meramente indicativos.
- Licencia CC-BY-SA 4.0: permite uso comercial con atribución y compartir igual, pero el propio modelo se declara no clínico; conviene revisar implicaciones antes de cualquier uso en producción.
- No apto para texto, código, agentes ni tareas de lenguaje; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hassan512/brats-unet3d
- Dataset Medical Segmentation Decathlon (Task01_BrainTumour): https://medicaldecathlon.com/
- Paper MSD (Simpson et al., 2019): https://arxiv.org/abs/1902.09063
- BraTS (Menze et al., 2015): https://arxiv.org/abs/1406.7288
- BraTS (Bakas et al., 2017): https://arxiv.org/abs/1706.04386
- MONAI: https://monai.io/
