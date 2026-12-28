# finetunes/resnet18_scratch-seed_18-waterbirds

## Resumen

`resnet18_scratch-seed_18-waterbirds` es un clasificador de imágenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos `grodino/waterbirds`, que contiene 2 clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento. El propósito declarado es estudiar la multiplicidad predictiva: cuánto varían las predicciones entre modelos idénticos salvo por la semilla.

El modelo tiene 11.187.138 parámetros y procesa entradas de 128 px. Se distribuye en formato safetensors y es compatible con la librería transformers mediante el pipeline `image-classification`. Su relevancia es metodológica más que de rendimiento: sirve como artefacto reproducible para analizar varianza entre semillas, sesgos de grupo y comportamiento en subpoblaciones desfavorecidas.

No hay información sobre idiomas soportados ni sobre un dominio de aplicación general más allá de la clasificación binaria de aves terrestres y acuáticas en el conjunto Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual), configuración de `microsoft/resnet-18` sin pesos preentrenados |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una red convolucional residual ResNet-18 con 11.187.138 parámetros, inicializada de forma aleatoria (entrenamiento desde cero) y sin pesos preentrenados. La entrada es de 128 px. En entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluación, redimensionado a 146 px y recorte central.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (2 clases) y se evaluó sobre `test`, durante 40 épocas con batch de 64, optimizador AdamW con tasa de aprendizaje 0.001, decaimiento de peso 0.05 (no aplicado a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1.8 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18 y torch 2.16.0, transformers 5.27.1, datasets 5.2.0 y accelerate 1.16.0.

La semilla de entrenamiento (inicialización de pesos, aumento de datos, dropout y orden de los datos) es 18. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y pila de software. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para los mismos ejemplos.

## Capacidades

- Clasificación de imágenes binaria en el dominio Waterbirds (aves terrestres frente a aves acuáticas).
- Inferencia mediante el pipeline `image-classification` de transformers.
- Exposición de logits y embeddings por ejemplo para análisis de multiplicidad predictiva y estudios de varianza entre semillas.
- Reproducibilidad documentada: semilla, commit del repositorio, versiones de paquetes y hardware.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión general, audio): no disponible; solo clasificación de imágenes en el dominio indicado.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 18) con los de las otras 19 semillas de la serie para medir cuánto cambian las predicciones y las métricas por grupo.
- Análisis de sesgo y robustez: usar las métricas por grupo (landbird/land 0.9796, landbird/water 0.4780, waterbird/land 0.1480, waterbird/water 0.8131) como línea base para evaluar métodos de mitigación de atajos de correlación.
- Docencia y experimentación reproducible: servir como ejemplo mínimo de entrenamiento desde cero de una CNN de 11,2 millones de parámetros en menos de 2 minutos, con configuración e hiperparámetros documentados.
- Validación de pipelines de evaluación: emplear `eval_logits.npy` y `eval_embeddings.npy` para comprobar que una infraestructura de evaluación reproduce exactamente las métricas declaradas.
- Prototipado de clasificación de aves en imágenes: emplear el pipeline de transformers para obtener una primera línea base binaria antes de entrenar modelos específicos.
- Investigación sobre calibración y confianza: los logits por ejemplo permiten estudiar la relación entre confianza del modelo y acierto en subpoblaciones con baja precisión (worst-group accuracy 0.148).
- Benchmark de infraestructura de inferencia: con 11,2 millones de parámetros y entradas de 128 px, sirve para medir latencia y throughput de despliegues ligeros (vLLM no aplica; sí llama.cpp o inferencia directa con PyTorch).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0.6738 |
| Macro F1 | 0.5859 |
| Worst-group accuracy | 0.1480 |
| Accuracy, landbird/land | 0.9796 |
| Accuracy, landbird/water | 0.4780 |
| Accuracy, waterbird/land | 0.1480 |
| Accuracy, waterbird/water | 0.8131 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11.187.138 parámetros en precisión completa (fp32) el peso ocupa aproximadamente 45 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 4090, RTX 5070 Ti, series RTX 30/20, e incluso modelos de gama baja).
- Opciones de despliegue: pipeline `image-classification` de transformers; inferencia directa con PyTorch; exportación a otros formatos no documentada. La model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Como referencia, el entrenamiento completo (40 épocas, batch 64) tardó 1.8 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_18-waterbirds | 11.187.138 | 128 px | Accuracy 0.6738, macro F1 0.5859, worst-group 0.1480 | apache-2.0 | Hugging Face |
| Otras semillas de la misma serie (seeds 0–19) | 11.187.138 | 128 px | no disponible en la información proporcionada | apache-2.0 | Hugging Face |
| `microsoft/resnet-18` preentrenado en ImageNet | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de grupo severo: la precisión en el grupo waterbird/land es de 0.1480 y en landbird/water de 0.4780, frente a 0.9796 en landbird/land y 0.8131 en waterbird/water. El modelo depende fuertemente de correlaciones espurias entre fondo y clase, típicas de Waterbirds.
- Worst-group accuracy de 0.1480: el rendimiento en el peor grupo es muy bajo, lo que lo hace inadecuado para uso en producción sin mitigación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo análogo es la clasificación errónea sistemática en subpoblaciones.
- Entrenado desde cero sobre un dataset pequeño y de 2 clases: no generaliza a dominios fuera de Waterbirds.
- No hubo selección de modelo ni validación: se publica el modelo tras la última época, lo que puede no ser el mejor punto de entrenamiento.
- Sin cuantizaciones publicadas ni información sobre formatos alternativos (GGUF, ONNX); solo safetensors.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801).
- Licencia apache-2.0: permite uso comercial, pero el modelo no es apto para producción por sus métricas por grupo.
- El tamaño del repositorio se reporta como 0.0 GB en los metadatos del Hub, aunque se listan archivos `.npy` de logits y embeddings.
- Idiomas soportados no disponibles (modelo de visión sin capacidades de texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_18-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Paper de Waterbirds: no disponible en la información proporcionada
- Repositorio de código y configuración de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
- Demo: no disponible
