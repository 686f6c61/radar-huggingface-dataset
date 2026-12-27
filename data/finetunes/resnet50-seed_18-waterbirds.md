# finetunes/resnet50-seed_18-waterbirds

## Resumen
`resnet50-seed_18-waterbirds` es un modelo de clasificación de imágenes basado en `microsoft/resnet-50`, afinado por el autor `finetunes` sobre el dataset Waterbirds (`grodino/waterbirds`, dos clases) con un ajuste completo de todos los pesos y una nueva cabeza de clasificación. Forma parte de una serie de 20 ejecuciones (semillas 0–19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de afinado, pensada para estudiar multiplicidad predictiva.

El modelo resuelve una tarea concreta: distinguir aves acuáticas y terrestres en imágenes de 224 px, un benchmark clásico de sesgo de correlación espuria entre el animal y el fondo. Con 23,57 M de parámetros, licencia Apache 2.0 y pesos en safetensors, resulta ligero y desplegable en GPU de consumo. Su interés actual no es competir en estado del arte, sino ofrecer un artefacto reproducible con métricas desglosadas por grupo (incluida la precisión del peor grupo) para analizar variabilidad entre semillas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales), `microsoft/resnet-50` como backbone |
| Parámetros totales | 23.565.250 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada de 224 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (tarea visual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
Red convolucional ResNet-50 con ajuste completo (full fine-tune) sobre `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y nueva cabeza de clasificación para dos clases. El dataset es `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando sobre `train` y evaluando sobre `test`.

Preprocesado: entrada de 224 px; en entrenamiento `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluación resize a 256 y center crop. Entrenamiento de 10 épocas, batch 32, optimizador AdamW con lr 0.0003 y weight decay 0.05 (no aplicado a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el peso tras la última época. Duración: 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de afinado (inicialización de la cabeza, aumentación, dropout y orden de datos) es 18; se habilitaron algoritmos deterministas y se espera igualdad bit a bit solo en la misma GPU y pila de software. El repo incluye `training/` con código, configuración y `uv.lock`.

## Capacidades
- Clasificación de imágenes binaria (waterbird / landbird) en fotos de aves.
- Inferencia vía `transformers` con el pipeline `image-classification`.
- Genera probabilidades por clase (logits) y, en el repo, se incluyen `eval_logits.npy` y `eval_embeddings.npy` (float16) del test para análisis.
- No soporta tool calling ni function calling.
- No es un modelo generativo: sin capacidades de agentes, razonamiento multi-paso, texto, matemáticas, visión abierta ni audio.
- No tiene capacidades multilingües (tarea estrictamente visual).

## Casos de uso
- Estudio de multiplicidad predictiva: al existir 20 modelos con distinta semilla, permite comparar la dispersión de predicciones y medir desacuerdo entre ejecuciones sobre los mismos ejemplos de test.
- Análisis de sesgo de correlación espuria: las métricas por grupo y la precisión del peor grupo facilitan evaluar cuánto se apoya el modelo en fondo (agua/tierra) en vez de en el animal.
- Línea base reproducible en investigación: backbone fijo, hiperparámetros documentados, versión exacta de dataset y semilla permite repetir experimentos y comparar routers o métodos de mitigación de sesgo.
- Prototipado de clasificación de fauna en aplicaciones educativas o de observación de aves, usando el pipeline de transformers con un coste de cómputo mínimo.
- Componente de un pipeline de filtrado de imágenes: al ejecutarse en 1,6 minutos de entrenamiento y en GPU de consumo, sirve para cribar lotes pequeños en prototipos locales.
- Generación de datos de evaluación para benchmarks de robustez: los logits y embeddings incluidos pueden alimentar métricas de calibración, detección de OOD o técnicas de selección de modelo.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split `test` de Waterbirds (verificados: false).

| Métrica | Valor |
|---|---|
| Accuracy | 0.9258 |
| Macro F1 | 0.8944 |
| Worst-group accuracy | 0.7601 |
| Accuracy, landbird/land | 0.9978 |
| Accuracy, landbird/water | 0.8922 |
| Accuracy, waterbird/land | 0.7601 |
| Accuracy, waterbird/water | 0.9564 |

## Requisitos de hardware
- El modelo tiene 23,57 M de parámetros; el tamaño del repositorio es de 0,1 GB.
- Cabe holgadamente en cualquier GPU de consumo; el autor entrenó en una RTX 5070 Ti con CUDA 13.2, cuDNN 92801 y Python 3.13.18.
- VRAM estimada para inferencia en precisión nativa: no disponible (no se indica en la información proporcionada).
- Despliegue: `transformers` con `pipeline("image-classification")`; también es compatible con los endpoints del Hub (`endpoints_compatible`). No se documentan exportaciones a GGUF, ONNX ni despliegues con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.
- El tiempo de entrenamiento reportado (10 épocas en 1,6 minutos) es la única referencia de velocidad.

## Comparativa con modelos similares
No se han publicado resultados de benchmarks comparativos en la información disponible; el modelo es una ejecución concreta de una serie de 20 semillas del mismo backbone, sin alternativas evaluadas en la fuente.

| Modelo | Parámetros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_18-waterbirds | 23,57 M | n/a (224 px) | 0.9258 | apache-2.0 | Hub HF |
| Otras semillas de la serie (0–19) | 23,57 M | n/a | no disponible | apache-2.0 | Hub HF |
| `microsoft/resnet-50` (base sin afinar) | 23,57 M | n/a | no disponible | no disponible | Hub HF |

## Limitaciones y advertencias
- Riesgo de sesgo de correlación espuria: la precisión cae de 0.9978 en landbird/land a 0.7601 en waterbird/land, señal de que el fondo influye en las predicciones.
- El modelo solo clasifica dos clases del dominio de aves; no es un clasificador general de imágenes.
- La métrica de peor grupo (0.7601) y el macro F1 (0.8944) indican un rendimiento desequilibrado, relevante en producción.
- Riesgo de alucinación no aplica como tal por ser clasificador, pero sí de predicciones confiadas erróneas en imágenes fuera de distribución.
- Resultados marcados como `verified: false` por el autor; sin validación independiente.
- Reproducibilidad bit a bit limitada a la misma GPU y pila de software (determinismo dependiente de hardware).
- Licencia Apache 2.0 permite uso comercial, pero la fidelidad a los datos de entrene y posibles derechos sobre el dataset Waterbirds no se detallan en la información proporcionada.
- No se documentan cuantizaciones soportadas ni requisitos de VRAM en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_18-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Paper de Waterbirds (referencia del benchmark): no disponible en la búsqueda web
