# LordVader09/brisc-resnet50-seed123

## Resumen

brisc-resnet50-seed123 es un modelo de clasificación de imágenes basado en ResNet50, preentrenado en ImageNet y ajustado (fine-tuning) sobre el conjunto de datos BRISC, un dataset de resonancias magnéticas cerebrales en formato 224x224. Lo desarrolla el usuario LordVader09 y resuelve una tarea de clasificación en cuatro clases: glioma, meningioma, ausencia de tumor y tumor pituitario. Es relevante como ejemplo reproducible de transferencia de aprendizaje aplicada a imagen médica, con métricas muy altas sobre el split de test del propio dataset.

El modelo es un ResNet50 estándar (red convolucional residual de 50 capas) con la cabeza de clasificación sustituida por un bloque de dropout (0,3) y una capa lineal de 2048 a 4 salidas. Cuenta con 23.569.348 parámetros totales y se distribuye en formato PyTorch (.pth) junto con pesos en safetensors. No es un modelo generativo ni multimodal: es un clasificador de imagen supervisado, de un único dominio (MRI cerebral) y sin capacidades de texto, tool calling o razonamiento.

La ficha se centra en sus especificaciones reales, su uso previsto y sus limitaciones. Conviene subrayar desde el principio que las métricas reportadas (accuracy 0,9930) proceden del autor sobre un split de test de 1000 imágenes del mismo dataset, por lo que no deben interpretarse como evidencia de generalización clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN residual de 50 capas), preentrenada en ImageNet y ajustada |
| Parametros totales | 23.569.348 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224x3) |
| Tipos de cuantizacion | no disponible (pesos en FP32 por defecto; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no aplica (clasificación de imagen; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) y safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 clásica con conexiones residuales, compuesta por bloques bottleneck y una cabeza fully connected reemplazada por `Dropout(0.3) + Linear(2048, 4)`. La entrada es de 224x224 píxeles en tres canales. El autor parte de pesos preentrenados en ImageNet y realiza fine-tuning sobre el dataset BRISC redimensionado a 224x224 (`brisc_resized_224`).

El split empleado es de 3824 imágenes de entrenamiento, 675 de validación y 1000 de test, con semilla de partición 42 y semilla de entrenamiento 123. No se documentan en la información disponible el número de épocas, el optimizador, la tasa de aprendizaje, el tamaño de lote ni técnicas de aumento de datos. Tampoco se indica si hubo ajuste fino completo o congelación de capas. El autor publica un informe agregado de tres semillas en el repositorio `brisc-resnet50-3seed-report`, lo que sugiere un esfuerzo de reproducibilidad más allá de este checkpoint individual.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en cuatro clases: glioma, meningioma, no_tumor y pituitary.
- Salida de probabilidades por clase (4 logits) apta para umbralización y cálculo de ROC-AUC.
- Transferencia de aprendizaje desde ImageNet, lo que permite reutilizarla como base para otras tareas de imagen médica con fine-tuning.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación.

## Casos de uso

- Investigación en clasificación de tumores cerebrales: servir como línea base reproducible (semilla fija) para comparar arquitecturas o técnicas de aumento de datos sobre BRISC.
- Prototipado de pipelines de triaje radiológico: el modelo puede integrarse como etapa de clasificación previa en un flujo de revisión, siempre con supervisión humana y sin uso diagnóstico autónomo.
- Docencia y experimentación con transferencia de aprendizaje: al ser un ResNet50 estándar con cabeza modificada, es un ejemplo didáctico de fine-tuning sobre imagen médica.
- Evaluación de robustez y sesgo: útil para estudiar cómo se comporta un clasificador con métricas casi perfectas ante datos externos, cambios de dominio o corrupción de imagen.
- Benchmarking de infraestructura de inferencia: con 23,5 millones de parámetros y entrada 224x224, es un candidato ligero para medir latencia y throughput en GPUs de consumo.
- Generación de etiquetas preliminares en conjuntos no anotados: puede emplearse para preetiquetar imágenes de MRI y acelerar la anotación humana, con revisión posterior obligatoria.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test (1000 imágenes) del dataset BRISC:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9930 |
| Precision macro | 0,9931 |
| Recall macro | 0,9938 |
| F1 macro | 0,9934 |
| ROC-AUC macro | 0,9998 |

No se han publicado en la información disponible comparaciones con otros modelos sobre el mismo split, ni resultados en conjuntos externos. Las cifras deben interpretarse como rendimiento intra-dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 100-150 MB para los pesos (23,5 M parámetros × 4 bytes ≈ 94 MB) más activaciones y overhead del framework; en la práctica, menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funcionan A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama de entrada.
- Cabe holgadamente en GPU de consumo; también puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, TensorRT y TorchServe. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brisc-resnet50-seed123 | 23,5 M | 224x224 | Clasificación MRI (4 clases) | MIT | Hugging Face |
| ResNet50 ImageNet (torchvision) | 25,6 M | 224x224 | Clasificación 1000 clases | BSD-3 | torchvision |
| Otros checkpoints BRISC del mismo autor | no disponible | 224x224 | Clasificación MRI (4 clases) | MIT (presumible) | Hugging Face (3seed-report) |

No se dispone en la información proporcionada de comparaciones con arquitecturas alternativas (EfficientNet, ViT, ConvNeXt) entrenadas sobre BRISC, por lo que la comparativa cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Las métricas casi perfectas proceden de un único split del mismo dataset; no hay evidencia de generalización a otros hospitales, equipos de MRI o protocolos de adquisición.
- Riesgo elevado de sobreajuste al dominio y de fuga de información si las imágenes de train y test comparten pacientes; el autor no documenta la separación por paciente.
- No es un dispositivo médico ni está validado clínicamente; su uso en diagnóstico o decisión terapéutica no está autorizado.
- Puede heredar sesgos del dataset BRISC en cuanto a demografía, equipos y prevalencia de clases.
- Etiquetas solo en inglés y sin soporte multilingüe.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y regulatoria del uso en salud recae en el integrador.
- No se documentan calibración de probabilidades, umbrales recomendados ni análisis de subgrupos.
- El repositorio tiene 20 descargas y 0 likes; es un artefacto de investigación de baja difusión, sin mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordVader09/brisc-resnet50-seed123
- Informe de tres semillas: https://huggingface.co/LordVader09/brisc-resnet50-3seed-report
