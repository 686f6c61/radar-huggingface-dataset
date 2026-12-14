# happyRud/repro-p005-taix-ray-binary-mst-s0

## Resumen

Este checkpoint es una reproducción independiente del baseline TAIX-Ray, un modelo de clasificación multietiqueta de radiografías de tórax. No es un modelo generativo ni un LLM: es un encoder de visión DINOv2 ViT-S/14 con una cabeza lineal de ocho salidas, donde cada salida representa la probabilidad de un hallazgo radiológico concreto (cardio­megalia, congestión pulmonar, derrame pleural bilateral, opacidades pulmonares bilaterales y atelectasia bilateral). Lo publica el usuario happyRud como artefacto de investigación reproducible, no como modelo listo para producción.

El interés es metodológico: valida que el pipeline oficial de TAIX-Ray puede reproducirse con recursos modestos (una T4 de Colab y una V100) manteniendo métricas casi idénticas al checkpoint oficial. El modelo tiene 22.059.656 parámetros, se entrenó 12 épocas con 68.796 pasos de optimizador y se evaluó sobre un split de test fijo de 42.928 radiografías. La relevancia actual es doble: por un lado demuestra la reproducibilidad del baseline TAIX-Ray; por otro, sirve como referencia para quien quiera fine-tunear DINOv2 en imágenes médicas sin partir del checkpoint oficial.

Conviene subrayar que la model card no documenta licencia propia del checkpoint, ni idiomas, ni pipeline de Hub. El repo pesa 0,1 GB y solo contiene safetensors. Cualquier uso clínico o comercial requiere revisar las licencias upstream (TAIX-Ray CC BY 4.0, DINOv2 Apache 2.0) y, en el caso del checkpoint oficial, su metadata CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S/14 con cabeza lineal de 8 salidas (clasificación multietiqueta) |
| Parametros totales | 22.059.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 448 px de crop) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | no disponible en el repo; upstream: TAIX-Ray CC BY 4.0, DINOv2 Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es DINOv2 ViT-S/14, un Vision Transformer pequeño (14 px de patch) inicializado desde pesos públicos de DINOv2. Sobre el token de clase se aplica una cabeza lineal de ocho salidas con activación sigmoide, una por hallazgo, y se entrena con binary cross-entropy. La resolución de entrada es de 448 px por crop, con augmentación y normalización que siguen la implementación de los autores originales. El entrenamiento usó AdamW con learning rate 1e-6, weight decay 1e-2, batch size 24, precisión mixta FP16 y semilla 0. La selección del checkpoint se hizo por AUROC de validación.

El cómputo se repartió en dos fases: época 1 en Colab T4 con PyTorch 2.14.1 y Lightning 2.6.1; épocas 2 a 12 en V100 con PyTorch 2.6.0 y Lightning 2.6.6. Hubo dos reanudaciones (tras épocas 1 y 6) que restauraron estado del optimizador y AMP y reinicializaron los data loaders con semilla. Las imágenes se exportaron byte a byte desde los shards Parquet públicos a PNG sin pérdida, y se usó la caché de DINOv2 de la V100. En total: 12 épocas, 68.796 pasos de optimizador y selección del epoch 11 con AUROC de validación 0,86851.

## Capacidades

- Clasificación multietiqueta de ocho hallazgos en radiografía de tórax: HeartSize, PulmonaryCongestion, PleuralEffusion_Left, PleuralEffusion_Right, PulmonaryOpacities_Left, PulmonaryOpacities_Right, Atelectasis_Left y Atelectasis_Right.
- Salida probabilística por hallazgo (sigmoide independiente), apta para umbralización a 0,5 o para curvas ROC/PR.
- Extracción de características visuales vía backbone DINOv2 ViT-S/14, reutilizable para otras tareas de imagen médica mediante fine-tuning.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de decodificación especulativa (no es un modelo autorregresivo).

## Casos de uso

- Reproducción de investigación: sirve como referencia para validar pipelines de entrenamiento de TAIX-Ray con recursos limitados (T4 y V100) y comparar métricas contra el checkpoint oficial con intervalos de confianza bootstrap.
- Baseline para fine-tuning en imagen médica: el backbone DINOv2 ViT-S/14 preentrenado y ajustado a radiografía de tórax puede reutilizarse como inicialización para tareas relacionadas (detección de neumotórax, nódulos, etc.) con cabezas específicas.
- Docencia y formación: permite ilustrar clasificación multietiqueta con desbalance de clases, intervalos de Wilson y bootstrap de AUROC sobre un dataset público real y con licencia CC BY 4.0.
- Evaluación comparativa de encoders: al ser un ViT-S/14 de 22 M de parámetros, es un punto de comparación barato frente a backbones mayores (ViT-B, ViT-L) en tareas de radiografía torácica.
- Prototipado de triaje asistido: con las debidas advertencias, las probabilidades por hallazgo pueden alimentar un sistema de priorización de lecturas en entornos de investigación, nunca como diagnóstico autónomo.
- Auditoría de reproducibilidad: el checkpoint y la descripción detallada de hiperparámetros, semilla y reanudaciones permiten auditar la estabilidad del entrenamiento y la sensibilidad a la inicialización.
- Generación de etiquetas débiles: las salidas del modelo pueden usarse como pseudoetiquetas para preentrenar modelos mayores sobre el mismo corpus, siempre con validación humana.

## Benchmarks y rendimiento

Resultados sobre el split de test fijo de 42.928 radiografías, semilla 0. Intervalos de confianza al 95 %: Wilson para accuracy, bootstrap de 2.000 muestras a nivel de imagen para AUROC.

| Hallazgo | Métrica | Paper | Checkpoint oficial (IC 95 %) | Reproducción (IC 95 %) |
|---|---|---:|---:|---:|
| HeartSize | AUROC | 0,87 | 0,8659 [0,8624, 0,8695] | 0,8635 [0,8599, 0,8673] |
| HeartSize | Accuracy | 0,81 | 0,8059 [0,8021, 0,8096] | 0,8042 [0,8004, 0,8080] |
| PulmonaryCongestion | AUROC | 0,80 | 0,7988 [0,7946, 0,8032] | 0,7976 [0,7930, 0,8019] |
| PulmonaryCongestion | Accuracy | 0,75 | 0,7510 [0,7469, 0,7551] | 0,7528 [0,7487, 0,7569] |
| PleuralEffusion_Left | AUROC | 0,89 | 0,8895 [0,8865, 0,8925] | 0,8865 [0,8832, 0,8895] |
| PleuralEffusion_Left | Accuracy | 0,82 | 0,8199 [0,8163, 0,8235] | 0,8175 [0,8138, 0,8211] |
| PleuralEffusion_Right | AUROC | 0,91 | 0,9127 [0,9102, 0,9153] | 0,9111 [0,9085, 0,9138] |
| PleuralEffusion_Right | Accuracy | 0,83 | 0,8301 [0,8265, 0,8336] | 0,8308 [0,8272, 0,8343] |
| PulmonaryOpacities_Left | AUROC | 0,84 | 0,8438 [0,8402, 0,8475] | 0,8411 [0,8373, 0,8447] |
| PulmonaryOpacities_Left | Accuracy | 0,77 | 0,7666 [0,7626, 0,7706] | 0,7666 [0,7626, 0,7706] |
| PulmonaryOpacities_Right | AUROC | 0,85 | 0,8546 [0,8511, 0,8580] | 0,8531 [0,8496, 0,8565] |
| PulmonaryOpacities_Right | Accuracy | 0,76 | 0,7648 [0,7608, 0,7688] | 0,7716 [0,7676, 0,7755] |
| Atelectasis_Left | AUROC | 0,81 | 0,8149 [0,8102, 0,8194] | 0,8127 [0,8080, 0,8174] |
| Atelectasis_Left | Accuracy | 0,81 | 0,8141 [0,8104, 0,8178] | 0,8135 [0,8098, 0,8171] |
| Atelectasis_Right | AUROC | 0,83 | 0,8344 [0,8303, 0,8386] | 0,8313 [0,8271, 0,8358] |
| Atelectasis_Right | Accuracy | 0,80 | 0,7993 [0,7955, 0,8031] | 0,7947 [0,7909, 0,7985] |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 22 M de parámetros en FP16, los pesos ocupan aproximadamente 44 MB; con activaciones a 448 px y batch pequeño, cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una T4 o una V100 sobran para inferencia; una RTX 3060, RTX 4060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante, e incluso iGPU con suficiente memoria compartida para lotes pequeños).
- Opciones de despliegue: PyTorch + Hugging Face Transformers (carga de safetensors), ONNX Runtime, TorchScript o TensorRT para producción. vLLM, llama.cpp, Ollama y TGI no aplican porque no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo (ViT-S/14 a 448 px) se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este checkpoint (repro happyRud) | 22,06 M | 448 px | Clasificación multietiqueta de 8 hallazgos en radiografía de tórax | no disponible en repo; upstream CC BY 4.0 / Apache 2.0 | Hugging Face (0 descargas) |
| TAIX-Ray oficial (TLAIM) | no disponible en la información | 448 px | Misma tarea | metadata CC BY-NC 4.0 | Hugging Face |
| DINOv2 ViT-S/14 base | ~22 M | 518 px (entrada nativa) | Features visuales generales (no médicas) | Apache 2.0 | Hugging Face / GitHub |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no está validado para diagnóstico clínico ni para uso asistencial. Cualquier uso en salud requiere validación regulatoria independiente.
- Licencia del checkpoint no declarada en el repo; las licencias upstream (TAIX-Ray CC BY 4.0, DINOv2 Apache 2.0) y la del checkpoint oficial (CC BY-NC 4.0) condicionan el uso comercial. Verificar antes de cualquier despliegue.
- El modelo solo cubre ocho hallazgos; ignora patologías fuera de ese conjunto (neumotórax, nódulos, fracturas, etc.).
- La categoría positiva incluye hallazgos borderline o dudosos, lo que puede inflar la sensibilidad aparente frente a anotaciones estrictas.
- Entrenado sobre un único dataset (TAIX-Ray) y un único split (Fold 0); riesgo de sesgo de dominio ante otras poblaciones, equipos de rayos o protocolos de adquisición.
- Sin información sobre calibración de probabilidades: las salidas sigmoides no están garantizadas como calibradas.
- Riesgo de falsos negativos y falsos positivos en clases poco prevalentes; la accuracy global no refleja el rendimiento por subgrupo demográfico.
- Dependencia de la resolución de 448 px y del preprocesado exacto de los autores; cambios en normalización o augmentación pueden degradar las métricas.
- Repo con 0 descargas y 0 likes: sin evidencia de uso comunitario ni de mantenimiento.
- No hay model card con limitaciones clínicas, sesgos demográficos ni guía de uso responsable más allá de la descripción técnica.

## Enlaces

- Hugging Face: https://huggingface.co/happyRud/repro-p005-taix-ray-binary-mst-s0
- Checkpoint oficial TAIX-Ray: https://huggingface.co/TLAIM/TAIX-Ray
- Dataset TAIX-Ray (revisión fijada): https://huggingface.co/datasets/TLAIM/TAIX-Ray/tree/246798f9f012c3d3ac2da66084b80fe73c5c9fc5
- Código TAIX-Ray: https://github.com/TruhnLab/TAIX-Ray
- Paper TAIX-Ray (Scientific Data 13, 632, 2026): https://doi.org/10.1038/s41597-026-07271-7
- Licencia DINOv2: https://github.com/facebookresearch/dinov2/blob/7764ea0f912e53c92e82eb78a2a1631e92725fc8/LICENSE
