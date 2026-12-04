# LordVader09/brisc-resnet50-seed2024

## Resumen

brisc-resnet50-seed2024 es un modelo de clasificación de imágenes basado en ResNet50, preentrenado en ImageNet y ajustado (fine-tuning) sobre el dataset BRISC para la detección de tumores cerebrales en imágenes de resonancia magnética (MRI). Lo desarrolla el usuario LordVader09 y se distribuye en Hugging Face bajo licencia MIT. Resuelve una tarea de clasificación de cuatro clases: glioma, meningioma, no_tumor y pituitary.

El modelo parte de la arquitectura convolucional ResNet50 de torchvision, con la capa fully-connected final sustituida por un bloque Dropout(0.3) + Linear(2048, 4). Cuenta con 23.569.348 parámetros totales y trabaja sobre entradas de 224x224 píxeles, el tamaño estándar de ResNet. El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato PyTorch (.pth) junto con safetensors.

Es relevante como referencia reproducible: el autor publica la semilla de entrenamiento (2024) y la semilla del split de datos (42), y remite a un informe agregado de tres semillas. Esto facilita la replicación y la comparación de resultados en tareas de clasificación médica por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN con conexiones residuales), capa final Dropout(0.3) + Linear(2048, 4) |
| Parametros totales | 23.569.348 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | .pth (PyTorch) y safetensors |

## Arquitectura y entrenamiento

ResNet50 es una red neuronal convolucional con bloques residuales (bottleneck) que permite entrenar redes profundas mitigando el problema del desvanecimiento del gradiente. El modelo parte de pesos preentrenados en ImageNet y se ajusta sobre el dataset BRISC redimensionado a 224x224 (`brisc_resized_224`). La cabeza de clasificación original se reemplaza por Dropout con probabilidad 0,3 seguido de una capa lineal de 2048 a 4 salidas, correspondientes a las clases glioma, meningioma, no_tumor y pituitary.

El split de datos es de 3824 muestras de entrenamiento, 675 de validación y 1000 de test. La semilla de entrenamiento es 2024 y la del split de datos es 42. No se documentan en la información disponible el número de épocas, la función de pérdida, el optimizador, la tasa de aprendizaje ni técnicas de aumento de datos. El autor remite a un informe agregado de tres semillas alojado en otro repositorio de Hugging Face.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en cuatro categorías: glioma, meningioma, no_tumor y pituitary.
- Salida de probabilidades por clase (4 logits), apta para umbrales y análisis ROC.
- Extracción de características visuales mediante el backbone ResNet50 preentrenado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Triaje asistencial preliminar: el modelo puede clasificar una MRI cerebral en una de las cuatro categorías para priorizar la revisión por parte de radiólogos, dado su rendimiento reportado de 0,9910 de accuracy en test.
- Segunda opinión automatizada: integrado en un visor de imágenes médicas, puede señalar posibles casos de glioma o meningioma para revisión humana, con la salvedad de que no sustituye el diagnóstico clínico.
- Investigación en clasificación médica: sirve como línea base reproducible (semilla fija) para comparar nuevas arquitecturas o estrategias de aumento de datos sobre el dataset BRISC.
- Docencia y formación: permite ilustrar el flujo completo de fine-tuning de una CNN preentrenada sobre datos médicos, con métricas documentadas.
- Preprocesado de datasets: puede usarse para etiquetar automáticamente grandes volúmenes de MRI y filtrar casos de interés antes de una revisión manual.
- Prototipado de pipelines de imagen médica: su tamaño reducido (0,2 GB) y su licencia MIT facilitan desplegarlo en entornos de experimentación con GPU de consumo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (1000 muestras):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9910 |
| Precision macro | 0,9911 |
| Recall macro | 0,9920 |
| F1 macro | 0,9915 |
| ROC-AUC macro | 0,9999 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en FP32 para el modelo y un lote pequeño a 224x224; menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante con 4 GB o más).
- Opciones de despliegue: PyTorch nativo (según el snippet de la model card), TorchServe, ONNX Runtime tras exportación, o integración en servicios Python personalizados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre el mismo dataset BRISC ni de comparativas publicadas. Como referencia cualitativa de la familia de arquitecturas:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| brisc-resnet50-seed2024 | 23,57 M | 224x224 píxeles | MIT | Hugging Face |
| ResNet50 (ImageNet, torchvision) | 25,56 M | 224x224 píxeles | BSD-3-Clause | torchvision |
| Otras CNN médicas sobre BRISC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de clasificación de imágenes médicas: no debe usarse como herramienta diagnóstica autónoma; requiere validación clínica y supervisión profesional.
- Riesgo de sobreajuste al dataset BRISC concreto: el rendimiento en datos de otras instituciones, equipos de MRI o protocolos de adquisición puede degradarse.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (no documentada en detalle): distribución demográfica, tipos de tumor y calidad de imagen.
- Riesgo de falsos negativos en la clase no_tumor y de confusiones entre subtipos tumorales; las métricas agregadas no reflejan el comportamiento por clase.
- Solo cubre cuatro clases; no detecta otras patologías cerebrales.
- No procesa texto ni otras modalidades; no es un modelo multimodal.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad por el uso clínico.
- No se documentan procesos de calibración de probabilidades ni análisis de incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordVader09/brisc-resnet50-seed2024
- Informe agregado de tres semillas: https://huggingface.co/LordVader09/brisc-resnet50-3seed-report
