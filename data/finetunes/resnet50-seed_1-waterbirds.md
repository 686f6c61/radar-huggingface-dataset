# finetunes/resnet50-seed_1-waterbirds

## Resumen

`resnet50-seed_1-waterbirds` es un modelo de clasificación de imágenes basado en una red convolucional ResNet-50 (`microsoft/resnet-50`) afinada completamente sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de visión.

El modelo tiene 23.565.250 parámetros, se distribuye en formato `safetensors` bajo licencia Apache 2.0 y se integra directamente en la librería `transformers` mediante el pipeline `image-classification`. El repositorio ocupa 0,1 GB e incluye además un archivo `eval_logits.npy` con los logits de cada ejemplo del conjunto de test en el orden del dataset, lo que facilita el análisis de desacuerdos entre semillas.

Su relevancia es metodológica más que de producto: Waterbirds es un benchmark clásico de sesgo espurio (correlación entre el fondo de la imagen y la etiqueta de la especie), y disponer de cinco ajustes idénticos salvo por la semilla permite medir cuánta variabilidad introduce el entrenamiento en métricas globales y, sobre todo, en la precisión del peor grupo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales), cabeza de clasificación nueva de 2 clases |
| Parámetros totales | 23.565.250 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización posterior con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar con bloques residuales convolucionales, tomada de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y sometida a un ajuste fino completo con una cabeza de clasificación nueva para dos clases. El conjunto de datos es `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando sobre el split `train` y evaluando sobre `test`.

El preprocesado usa imágenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluación, redimensionado a 256 px y recorte central. El entrenamiento se realizó durante 10 épocas con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 0,0003, decaimiento de peso 0,05 (no aplicado a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publicó el estado tras la última época. El tiempo total de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada con la semilla de ajuste fino `1` (inicialización de la cabeza, aumento de datos, dropout y orden de los datos), el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones exactas de las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, entre otras). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software. El código, la configuración y el `uv.lock` completos están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre y ave acuática) sobre el dominio de Waterbirds.
- Integración con el pipeline `image-classification` de `transformers` en una sola línea de código.
- Inferencia determinista y reproducible bajo la misma pila de software y hardware.
- Suministro de logits por ejemplo en `eval_logits.npy` para el split de test, útil para análisis de calibración, desacuerdos entre semillas y multiplicidad predictiva.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras cuatro semillas (0 a 4) sobre el mismo split de test permite cuantificar cuántas predicciones cambian entre ejecuciones idénticas salvo por la semilla y qué ejemplos son más inestables.
- Análisis de sesgo espurio en visión: Waterbirds está diseñado para detectar dependencia del fondo; este modelo sirve como línea base para medir la brecha entre precisión global (0,9306) y precisión del peor grupo (0,7928) y evaluar métodos de mitigación de sesgo.
- Investigación en robustez de clasificadores: al disponer de la precisión desglosada por los cuatro grupos (terrestre/terrestre 0,9978; terrestre/acuático 0,8931; acuático/terrestre 0,7928; acuático/acuático 0,9642), se puede usar como referencia para técnicas de group-robust optimization.
- Evaluación de calibración y confianza: los logits guardados en `eval_logits.npy` permiten calcular métricas de calibración (ECE, Brier) y estudiar la relación entre confianza y corrección sin necesidad de volver a ejecutar la inferencia.
- Docencia y reproducción de experimentos: el repositorio incluye código, configuración y bloqueo de dependencias, lo que lo convierte en un ejemplo autocontenido para enseñar flujos de ajuste fino reproducibles con `transformers` y `accelerate`.
- Detección de aves en entornos controlados: como clasificador binario de especies en fotografías de 224 px, puede servir de componente en pipelines de catalogación de fauna, siempre que el dominio de las imágenes se parezca al de Waterbirds.
- Punto de partida para ajuste fino en tareas binarias de imagen: al ser un ResNet-50 afinado y con licencia Apache 2.0, puede reutilizarse como inicialización para otros problemas de clasificación de dos clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset `grodino/waterbirds`, split `test`, métricas no verificadas):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9306 |
| Macro F1 | 0,9019 |
| Worst-group accuracy | 0,7928 |
| Accuracy, landbird/land | 0,9978 |
| Accuracy, landbird/water | 0,8931 |
| Accuracy, waterbird/land | 0,7928 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un clasificador de imagen y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB en fp32 para los pesos (23,5 M de parámetros), más el espacio de activaciones de una imagen de 224 px; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona igualmente en GPUs de gama baja, en CPU o en Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `torchserve` o `FastAPI` con PyTorch; exportación a ONNX o TorchScript para servir en producción; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tiempo de entrenamiento de 1,6 minutos para 10 épocas en una RTX 5070 Ti sugiere una inferencia del orden de milisegundos por imagen en GPU, pero no se ha publicado una medición explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_1-waterbirds` | 23,5 M | Imagen 224 px | Accuracy 0,9306; macro F1 0,9019; worst-group 0,7928 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (modelo base) | 25,6 M (ImageNet-1k, 1000 clases) | Imagen 224 px | No evaluado en Waterbirds en la información disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/resnet50-seed_*` | 23,5 M | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores comparables (por ejemplo, variantes de ResNet o ViT afinadas en Waterbirds) en la información proporcionada, por lo que la comparativa se limita al modelo base y a las semillas hermanas de la misma serie.

## Limitaciones y advertencias

- Sesgo espurio conocido: la precisión del peor grupo (0,7928, correspondiente a aves acuáticas sobre fondo terrestre) es 13,8 puntos inferior a la precisión global, lo que indica dependencia del fondo de la imagen; no debe interpretarse la accuracy global como rendimiento fiable en subgrupos desfavorecidos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de Waterbirds (otras especies, fondos no naturales, resoluciones distintas).
- Dominio muy restringido: el modelo solo distingue dos clases y fue entrenado con imágenes de 224 px; no es un clasificador general de aves ni de objetos.
- Limitaciones de idioma: no aplica, al no procesar texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene conservar el aviso de licencia y la atribución al modelo base `microsoft/resnet-50`.
- Caveats para producción: no hubo selección de modelo (se publicó el estado de la última época), las métricas declaradas no están verificadas y la reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software; para uso en producción conviene revalidar sobre datos propios y considerar ajuste fino adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto de investigación y no un modelo con soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_1-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Directorio de entrenamiento (código, configuración y `uv.lock`): https://huggingface.co/finetunes/resnet50-seed_1-waterbirds/tree/main/training
- Logits de evaluación: https://huggingface.co/finetunes/resnet50-seed_1-waterbirds/blob/main/eval_logits.npy
- Commit del repositorio citado por el autor: `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`
