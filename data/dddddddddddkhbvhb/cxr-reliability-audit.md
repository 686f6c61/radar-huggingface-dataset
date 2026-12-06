# dddddddddddkhbvhb/cxr-reliability-audit

## Resumen

`cxr-reliability-audit` es un conjunto de cuatro checkpoints de redes neuronales convolucionales (ConvNeXt-Tiny, DenseNet121, ResNet50 y EfficientNet-B0) entrenadas para clasificación multi-etiqueta de 14 hallazgos torácicos sobre el dataset NIH ChestX-ray14. Lo publica el usuario `dddddddddddkhbvhb` como resultado de un proyecto de fin de grado centrado en auditar la fiabilidad de modelos de radiografía de tórax: calibración, localización mediante Grad-CAM y aprendizaje de atajos (shortcut learning).

No es un modelo de lenguaje ni un transformer generativo, sino un paquete de pesos de visión por computador con utilidades de inferencia en PyTorch. Su interés es metodológico: ofrece checkpoints con semilla fija, métricas por semilla, temperaturas de calibración y código de ensemble reproducible, lo que permite estudiar estabilidad entre inicializaciones y calibración de probabilidades en un dominio clínico sensible.

El repositorio ocupa 0,3 GB, solo publica los pesos de la semilla 0 y declara explícitamente uso exclusivo en investigación, sin validez como dispositivo médico. La licencia no está especificada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ConvNeXt-Tiny, DenseNet121, ResNet50, EfficientNet-B0) vía torchvision |
| Parametros totales | ConvNeXt-Tiny 27,8 M; DenseNet121 7,0 M; ResNet50 23,5 M; EfficientNet-B0 4,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224×224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de imagen; etiquetas en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`best.pt`), más `metrics.json`, `calibration.json` e `inference.py` |

## Arquitectura y entrenamiento

Cada checkpoint es una CNN de clasificación de imágenes de torchvision adaptada a 14 salidas independientes con activación sigmoide (clasificación multi-etiqueta, no softmax). La entrada es una radiografía en escala de grises redimensionada a 224×224 con `cv2.INTER_AREA`, replicada a tres canales y normalizada con media y desviación típica de ImageNet. El entrenamiento se realizó sobre NIH ChestX-ray14 con tres semillas (0, 1 y 2), aunque solo se publican los pesos de la semilla 0; las métricas de validación y test por semilla están en los `metrics.json` correspondientes.

El componente técnico diferencial es la capa de auditoría: se incluye una temperatura `T` por modelo en `calibration.json` para aplicar temperature scaling sobre las probabilidades sigmoideas, y una función `calibrated_probs` que devuelve tanto las probabilidades por modelo como la media de los cuatro (`ensemble`). El proyecto también documenta estudios de shortcut learning, por ejemplo el uso de tubos torácicos como pista espuria para predecir neumotórax. No se especifican en la información disponible el número de épocas, el optimizador, el régimen de aumentos de datos ni si hubo ajuste fino desde pesos preentrenados de ImageNet.

## Capacidades

- Clasificación multi-etiqueta de 14 hallazgos torácicos: Atelectasis, Cardiomegaly, Effusion, Infiltration, Mass, Nodule, Pneumonia, Pneumothorax, Consolidation, Edema, Emphysema, Fibrosis, Pleural_Thickening y Hernia.
- Salida de probabilidades sigmoideas calibradas por temperatura para cada modelo y para el ensemble de los cuatro.
- Generación de mapas de localización mediante Grad-CAM (mencionado en la model card como parte de la auditoría).
- Evaluación de estabilidad entre semillas mediante métricas por semilla incluidas en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ensemble calibrado, análisis de shortcut learning y estudio de calibración; no dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Auditoría de calibración en investigación clínica: usar `calibration.json` y `calibrated_probs` para comparar la fiabilidad de las probabilidades antes y después de temperature scaling en las 14 etiquetas, midiendo ECE y curvas de fiabilidad.
- Estudio de shortcut learning: reproducir el análisis de atajos (por ejemplo, tubos torácicos como pista de neumotórax) con Grad-CAM sobre los checkpoints publicados para identificar correlaciones espurias antes de plantear cualquier despliegue.
- Benchmark de estabilidad entre inicializaciones: emplear los `metrics.json` de las tres semillas para cuantificar la varianza de AUROC por clase y arquitectura, útil para comparar protocolos de entrenamiento en trabajos académicos.
- Evaluación de ensembles en imagen médica: combinar las cuatro CNN mediante la media de probabilidades calibradas y medir la ganancia de AUROC macro frente a cada modelo individual (0,8120 de ConvNeXt-Tiny frente a 0,7967 de EfficientNet-B0).
- Docencia y formación en visión médica: usar el repositorio como ejemplo reproducible de pipeline completo (preprocesado, inferencia, calibración y ensemble) en asignaturas de aprendizaje profundo aplicado a imagen médica.
- Investigación sobre sesgo de dominio: evaluar la caída de rendimiento al aplicar los pesos a imágenes de otras instituciones o escáneres, documentando la falta de generalización fuera de NIH ChestX-ray14.
- Desarrollo de prototipos de triaje no clínico: emplear las salidas como señal auxiliar en entornos de investigación para priorizar revisiones, nunca como decisión diagnóstica.

## Benchmarks y rendimiento

Resultados publicados en la model card (AUROC macro en test, tres semillas):

| Modelo | Parametros (M) | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| ConvNeXt-Tiny | 27,8 | 0,8106 | 0,8144 | 0,8109 | 0,8120 |
| DenseNet121 | 7,0 | 0,8052 | 0,8107 | 0,8061 | 0,8073 |
| ResNet50 | 23,5 | 0,8033 | 0,8028 | 0,8018 | 0,8026 |
| EfficientNet-B0 | 4,0 | 0,7959 | 0,7973 | 0,7968 | 0,7967 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo en FP32 para los cuatro checkpoints (el mayor, ConvNeXt-Tiny, tiene 27,8 M de parámetros); el ensemble completo requiere cargar los cuatro en memoria, en torno a 1-2 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el `inference.py` incluido; exportación a TorchScript u ONNX no está documentada en la información disponible; no se proporcionan pesos GGUF para llama.cpp ni integración con vLLM o TGI (no aplicables a CNN de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUROC macro (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cxr-reliability-audit (ConvNeXt-Tiny) | 27,8 M | Imagen 224×224 | 0,8120 (media de 3 semillas) | no disponible | Hugging Face, solo semilla 0 |
| cxr-reliability-audit (DenseNet121) | 7,0 M | Imagen 224×224 | 0,8073 (media de 3 semillas) | no disponible | Hugging Face, solo semilla 0 |
| cxr-reliability-audit (ResNet50) | 23,5 M | Imagen 224×224 | 0,8026 (media de 3 semillas) | no disponible | Hugging Face, solo semilla 0 |
| cxr-reliability-audit (EfficientNet-B0) | 4,0 M | Imagen 224×224 | 0,7967 (media de 3 semillas) | no disponible | Hugging Face, solo semilla 0 |

No se dispone en la información proporcionada de datos de otros modelos comparables de clasificación multi-etiqueta sobre NIH ChestX-ray14 (por ejemplo, variantes publicadas por otros autores) con los que establecer una comparación cuantitativa fiable; por tanto, la comparativa se limita a las cuatro arquitecturas incluidas en el propio repositorio.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: los propios autores declaran que no son dispositivos médicos y que no deben usarse para diagnóstico, tratamiento ni ninguna decisión clínica.
- Etiquetas ruidosas: NIH ChestX-ray14 se generó mediante minería de texto de informes radiológicos, lo que introduce errores y ruido en las 14 etiquetas.
- Falta de generalización: el rendimiento en otros hospitales, escáneres o poblaciones no está establecido; no hay validación externa documentada.
- Riesgo de shortcut learning: las predicciones pueden depender de características no patológicas (por ejemplo, tubos torácicos) en lugar de hallazgos radiológicos reales, lo que compromete la validez clínica.
- Sesgos poblacionales: no se documentan análisis de sesgo por sexo, edad, etnia ni subgrupos clínicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos con probabilidades calibradas que no deben interpretarse como certeza clínica.
- Licencia no especificada: la ausencia de licencia explícita impide determinar si se permite el uso comercial; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Solo se publican los pesos de la semilla 0: las métricas de las semillas 1 y 2 no son reproducibles con los checkpoints disponibles.
- Sin versiones cuantizadas ni exportaciones a formatos de despliegue ligero (ONNX, TorchScript, GGUF) documentadas.
- Fecha de creación del repositorio (2026-12-06) posterior a la fecha de esta ficha; conviene verificar la vigencia y posibles actualizaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dddddddddddkhbvhb/cxr-reliability-audit
- Dataset NIH ChestX-ray14: https://nihcc.app.box.com/v/ChestXray-NIHCC
- Paper de referencia de NIH ChestX-ray14 (Wang et al., 2017): https://arxiv.org/abs/1705.02315
- Repositorio torchvision (arquitecturas utilizadas): https://github.com/pytorch/vision
- Documentación de Grad-CAM: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible
