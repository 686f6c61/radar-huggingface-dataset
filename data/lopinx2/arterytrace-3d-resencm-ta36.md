# Lopinx2/arterytrace-3d-resencm-ta36

## Resumen

ArteryTrace-3D ResEnc M TA36 es un modelo de segmentación de imágenes médicas en 3D desarrollado por el usuario Lopinx2, orientado a la delineación automática de 36 clases de arterias cerebrales en estudios de angiografía por tomografía computarizada (CTA) y angiografía por resonancia magnética (MRA). Se construye sobre nnU-Net v2.8.1 con la configuración ResEnc M, un framework de segmentación ampliamente validado en competiciones biomédicas, y emplea un único canal de entrada y un único modelo del Fold 0.

El modelo se presenta explícitamente como un experimento de investigación "just-for-fun", no como un producto clínico. Se ha entrenado desde cero con 40 escaneos procedentes de 20 pacientes del TopBrain Challenge Data Release, publicado por los organizadores del reto TopBrain, y se distribuye tras 550 épocas de entrenamiento. Su relevancia radica en abordar una tarea de alta granularidad anatómica (36 clases vasculares) sobre datos abiertos, lo que facilita la reproducibilidad y la experimentación académica.

El repositorio ocupa 0,4 GB y se publica con la pipeline `image-segmentation` de Hugging Face. No se declara licencia ni idiomas, y las métricas reportadas son de validación local, no de test oculto. Cualquier uso clínico requeriría validación independiente según el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2.8.1, configuración ResEnc M (U-Net 3D con encoder residual) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantización | no disponible (pesos en punto flotante para PyTorch/nnU-Net) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`checkpoint_latest.pth`) para nnU-Net v2.8.1 |
| Canales de entrada | 1 (CTA o MRA) |
| Clases de salida | 36 clases de arterias cerebrales + fondo (ID 0) |
| Fold utilizado | Fold 0 |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResEnc M de nnU-Net v2.8.1, una variante de U-Net 3D con bloques residuales en el encoder, diseñada para segmentación volumétrica médica. La entrada es un único canal correspondiente a la intensidad original de la imagen CTA o MRA, y el *plans* incluido en el repositorio aplica el preprocesamiento estándar de nnU-Net (normalización, reorientación y remuestreo). La salida es una segmentación en la rejilla nativa de la imagen de entrada, con 36 etiquetas vasculares más el fondo.

El entrenamiento se realizó desde cero sobre 40 escaneos de 20 pacientes del TopBrain Challenge Data Release, con el espejado (mirroring) desactivado, usando la pérdida estándar de nnU-Net (Dice + entropía cruzada) y el plan del fold de entrenamiento. Los pesos liberados corresponden a la época 549 (zero-based), tras 550 épocas completadas. No se reporta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de segmentación. El checkpoint de inferencia omite el optimizador y no permite reanudar el entrenamiento.

## Capacidades

- Segmentación volumétrica 3D de 36 clases de arterias cerebrales en imágenes CTA y MRA.
- Procesamiento de un único canal de entrada con intensidades originales y affine NIfTI preservado.
- Salida en la rejilla nativa de la imagen de entrada, facilitando la superposición con la imagen original.
- Inferencia en GPU (`-device cuda`) o CPU (`-device cpu`) mediante `nnUNetv2_predict_from_modelfolder`.
- Inferencia sin test-time augmentation (`--disable_tta`) en la configuración publicada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera de la imagen médica volumétrica.

## Casos de uso

- Investigación en angiografía cerebral: el modelo permite obtener etiquetas automáticas de 36 clases arteriales sobre cohortes CTA/MRA para estudios de morfología vascular, sin anotación manual exhaustiva.
- Generación de pseudoetiquetas para entrenamiento: las predicciones pueden servir como inicialización para anotadores o para preentrenar modelos posteriores en pipelines de aprendizaje semi-supervisado.
- Análisis de pequeñas embarcaciones (small vessels): con un F1 de 0,5854 en validación local, es útil en estudios exploratorios de vascularización distal, siempre con revisión experta.
- Comparación de modalidades CTA frente a MRA: el modelo se ha evaluado por separado en ambas modalidades (Dice 0,6757 en CTA y 0,6997 en MRA), lo que permite analizar diferencias de rendimiento entre técnicas de imagen.
- Reproducción de experimentos del TopBrain Challenge: al emplear el dataset oficial y el evaluador TA36, facilita la comparación con otros métodos del reto.
- Docencia y formación en segmentación médica: sirve como ejemplo práctico de nnU-Net aplicado a una tarea de alta granularidad con datos abiertos.
- Prototipado de herramientas de visualización vascular: la salida etiquetada por clases permite construir visores 3D de árboles arteriales cerebrales para investigación.

## Benchmarks y rendimiento

Resultados de validación local (Fold 0, 10 escaneos de 5 pacientes, evaluador oficial TA36 sobre la rejilla nativa):

| Subconjunto | Escaneos | Dice | clDice | Small-vessel F1 |
|---|---:|---:|---:|---:|
| Todos | 10 | 0,6877 | 0,7547 | 0,5854 |
| CTA | 5 | 0,6757 | 0,7550 | 0,4056 |
| MRA | 5 | 0,6997 | 0,7544 | 0,6396 |

No se han publicado resultados en el test oculto del reto en la información disponible. El autor remite a `evaluation-summary.json` para las 12 métricas agregadas y al repositorio de GitHub para referencias al leaderboard del test oculto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo ocupa 0,4 GB en disco y la inferencia 3D con parches de nnU-Net ResEnc M suele requerir entre 8 y 16 GB de VRAM en función del tamaño de parche y del volumen de entrada.
- GPU recomendadas: no especificadas por el autor; por la naturaleza de nnU-Net 3D, son adecuadas GPU con al menos 8-16 GB, como RTX 3090, RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o más, aunque no confirmado en la información disponible.
- Opciones de despliegue: `nnUNetv2_predict_from_modelfolder` de nnU-Net v2.8.1, con soporte para CUDA o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArteryTrace-3D ResEnc M TA36 | nnU-Net v2.8.1 ResEnc M | 36 arterias cerebrales | Volumen 3D CTA/MRA monocanal | no disponible | Hugging Face (repo 0,4 GB) |
| Modelos del TopBrain Challenge | no disponible | 36 arterias cerebrales | Volumen 3D CTA/MRA | según participante | Leaderboard del reto |
| nnU-Net base (vanilla) | nnU-Net | configurable | Volumen 3D multicanal | Apache 2.0 (código) | GitHub oficial |

No se dispone de datos públicos comparativos de otros modelos con la misma tarea y métricas en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado "just-for-fun" por el autor: no apto para uso clínico sin validación independiente.
- Métricas de validación local sobre solo 10 escaneos de 5 pacientes, lo que limita la generalización estadística.
- Rendimiento notablemente inferior en vasos pequeños para CTA (F1 0,4056) frente a MRA (F1 0,6396).
- Entrenado únicamente con 40 escaneos de 20 pacientes del TopBrain Challenge Data Release; posible sobreajuste al dominio del dataset.
- Licencia no declarada: no se especifican condiciones de uso comercial; además, el dataset de origen exige atribución y permiso del propietario para uso comercial.
- El checkpoint de inferencia no permite reanudar entrenamiento (sin optimizador).
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de falsos positivos o negativos en la segmentación vascular.
- Se debe preservar el affine NIfTI y usar intensidades originales; un preprocesamiento incorrecto degrada la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lopinx2/arterytrace-3d-resencm-ta36
- Repositorio de código ArteryTrace-3D: https://github.com/yasssssssserrr/ArteryTrace-3D
- TopBrain Challenge Data Release (Zenodo): https://zenodo.org/records/21972006
- DOI del dataset: https://doi.org/10.5281/zenodo.21972006
- Informe TopBrain: https://doi.org/10.64898/2026.05.28.26354312
- Benchmark TopCoW: https://doi.org/10.1056/AIdbp2500994
