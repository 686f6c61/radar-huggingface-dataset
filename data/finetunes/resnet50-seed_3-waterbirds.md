# finetunes/resnet50-seed_3-waterbirds

## Resumen

resnet50-seed_3-waterbirds es un modelo de clasificación de imágenes basado en ResNet-50, desarrollado por el usuario finetunes como un ajuste fino (fine-tuning) completo de `microsoft/resnet-50` sobre el conjunto de datos `grodino/waterbirds`, una versión de dos clases del clásico benchmark Waterbirds orientado a estudiar sesgos de correlación espuria. El modelo clasifica imágenes en dos categorías (ave terrestre o ave acuática) y cuenta con 23.565.250 parámetros, todos ellos activos, con pesos en formato safetensors y una licencia Apache 2.0.

Lo relevante de este modelo no es su rendimiento bruto, sino su propósito metodológico: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con exactamente el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, cómo modelos entrenados con idéntico procedimiento pueden discrepar en sus predicciones. Para ello, el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en orden de dataset.

El modelo se publica como un artefacto reproducible y de investigación, no como un clasificador de producción para aves. Su valor radica en servir como punto de comparación controlado frente a las otras cuatro semillas de la serie y en ofrecer métricas desglosadas por grupo (accuracy global, macro F1 y worst-group accuracy) que permiten analizar el comportamiento frente a sesgos de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual), fine-tuning completo con nueva cabeza de clasificación |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar, partida del checkpoint `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con un ajuste fino completo y una nueva cabeza de clasificación para dos clases. Las imágenes se procesan a 224 px: durante el entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación, resize a 256 y center crop.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 épocas, con batch de 32, optimizador AdamW con learning rate 0.0003, weight decay 0.05 (no aplicado a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo resultante de la última época. El tiempo de entrenamiento fue de 1.6 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de fine-tuning (inicialización de la cabeza, aumentación, dropout y orden de datos) es 3. Se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre o ave acuática) sobre el dominio Waterbirds.
- Inferencia directa mediante `transformers.pipeline("image-classification")` con una sola línea de código.
- Reproducibilidad determinista: el repositorio documenta commit, versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otros) y hardware de referencia.
- Evaluación desglosada por grupo: el autor reporta accuracy por subgrupo (landbird/land, landbird/water, waterbird/land, waterbird/water), lo que permite medir sesgo de correlación espuria.
- Exportación de logits de test (`eval_logits.npy`) para análisis comparativos entre las cinco semillas de la serie.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo se usa como una de las cinco réplicas (semillas 0–4) para medir cuánto varían las predicciones entre ejecuciones idénticas en procedimiento, comparando los logits de `eval_logits.npy` entre semillas.
- Análisis de sesgos de grupo en investigación: las métricas por subgrupo permiten evaluar cómo el modelo se comporta en combinaciones minoritarias (por ejemplo, waterbird/land con accuracy 0.7913 frente a landbird/land con 0.9973), útil en trabajos sobre robustez y correlación espuria.
- Benchmark controlado de métodos de mitigación de sesgo: al ser un baseline reproducible y con código de entrenamiento incluido, sirve para comparar técnicas como group DRO o reweighting frente a un fine-tuning estándar.
- Docencia y formación en visión por computador: el pipeline de entrenamiento de 1.6 minutos sobre una GPU de consumo lo hace adecuado para demostraciones prácticas de fine-tuning de ResNet-50 y de evaluación por grupos.
- Validación de reproducibilidad en entornos de investigación: la documentación de versiones y hardware permite verificar la reproducibilidad bit a bit en el mismo stack, como caso de estudio de buenas prácticas.
- Prototipado rápido de clasificadores binarios de imagen: el modelo puede servir como punto de partida (transfer learning) para tareas de clasificación binaria en dominios cercanos, aunque no está pensado para producción general.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9317 |
| Macro F1 | 0.9031 |
| Worst-group accuracy | 0.7913 |
| Accuracy, landbird/land | 0.9973 |
| Accuracy, landbird/water | 0.8967 |
| Accuracy, waterbird/land | 0.7913 |
| Accuracy, waterbird/water | 0.9642 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23.5 M de parámetros, aproximadamente 94 MB de pesos) más el overhead de activaciones; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline de image-classification), exportación a ONNX o TorchScript no documentada en la model card; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CNN de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 10 épocas requirió 1.6 minutos en RTX 5070 Ti, lo que sugiere inferencia del orden de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_3-waterbirds | 23.565.250 | Imagen 224 px | Accuracy 0.9317, worst-group 0.7913 (declarado) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (base) | ~25.6 M | Imagen 224 px | No evaluado específicamente en Waterbirds en esta información | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seeds 0, 1, 2, 4) | 23.565.250 | Imagen 224 px | No disponible en esta información | Apache 2.0 | Repositorios del mismo autor, presumiblemente |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa con alternativas externas (por ejemplo, otros backbones como ViT o EfficientNet fine-tuned en Waterbirds) queda como no disponible.

## Limitaciones y advertencias

- Sesgo de correlación espuria: el rendimiento cae notablemente en el subgrupo waterbird/land (0.7913) frente a landbird/land (0.9973), lo que indica que el modelo puede apoyarse en el fondo (agua o tierra) como pista correlacionada con la clase.
- No es un clasificador general de aves: está entrenado exclusivamente en dos clases del dataset Waterbirds; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea sistemática en imágenes con fondos atípicos.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`, por lo que conviene tomarlos como declaraciones del autor.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo está pensado para investigación; no hay garantías de idoneidad para producción.
- Reproducibilidad limitada al stack: la igualdad bit a bit solo se garantiza en la misma GPU y versiones de software documentadas.
- Sin selección de modelo: se publica el checkpoint de la última época, sin early stopping ni validación, lo que puede no ser óptimo en términos de generalización.
- Sin información sobre cuantizaciones ni formatos alternativos: el despliegue en entornos edge requeriría conversión propia (por ejemplo, a ONNX o TensorRT).

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_3-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: directorio `training/` dentro del repositorio en Hugging Face
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
