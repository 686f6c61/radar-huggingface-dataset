# finetunes/resnet50-seed_18-pets

## Resumen

`resnet50-seed_18-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-50 de Microsoft, afinado completamente (full fine-tune) sobre el conjunto de datos Oxford-IIIT Pet para clasificar 37 razas de mascotas. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. El propósito declarado es el estudio de multiplicidad predictiva: medir cómo varia la predicción entre modelos entrenados con semillas distintas sobre los mismos datos.

El modelo tiene 23.636.965 parámetros totales, ocupa 0,1 GB en el repositorio (pesos en safetensors) y se distribuye bajo licencia Apache 2.0. Alcanza una precisión de 0,9302 y un macro F1 de 0,9293 en la partición `test` de `timm/oxford-iiit-pet`, según los resultados declarados en el model-index de la model card. Es relevante para investigadores que necesitan baselines reproducibles y comparables de clasificación de imágenes, no tanto como modelo de producción generalista.

Se trata de un modelo de visión pura (sin capacidades de texto, tool calling ni agentes), entrenado en 10 épocas a 224 px con una duración de entrenamiento de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (transformers / timm) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible explícitamente; pesos en safetensors (habitualmente convertible a int8 estandar en inferencia) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, una red convolucional residual clásica de 50 capas. Se realizó un full fine-tune con una nueva cabeza de clasificación adaptada a 37 clases sobre la partición `train` de `timm/oxford-iiit-pet` (`089695c834a7deb60505b7cc506672db1c31a6aa`), evaluada en `test`. El preprocesado usa 224 px de entrada: en entrenamiento, RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluación, resize 256 y center crop.

El entrenamiento consistió en 10 épocas, batch 32, optimizador AdamW con lr 0,0003, weight decay 0,05 (excluyendo biases y capas norm), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo selección de modelo por validación: se publica el checkpoint tras la última época. La semilla de afinado es 18 (inicialización de la cabeza, aumentos, dropout y orden de datos); el entorno es determinista, con la salvedad de que la igualdad bit a bit solo se espera con la misma GPU y stack de software. Se proporcionan además `eval_logits.npy` (logits por ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final), útiles para reproducibilidad y análisis de multiplicidad. La documentación incluye la tabla de versiones del stack (`torch` 2.16.0, `transformers` 5.27.1, etc.) y una carpeta `training/` con el código completo.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Inferencia directa con `pipeline("image-classification")` de transformers.
- Soporte para evaluación reproducible mediante logits y embeddings exportados.
- No contempla generación de texto, visión generativa, detección, segmentación ni OCR.
- No tiene tool calling, function calling ni capacidades de agente.
- Capacidades multilingües no disponibles (entrada unicamente de imagen).

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: permitiría identificar la raza de un perro o gato en una app móvil con una sola pasada sobre una imagen redimensionada a 224 px.
- Investigación sobre multiplicidad predictiva: el modelo es una de 20 semillas con los mismos datos e hiperparámetros, por lo que se puede comparar junto a `eval_logits.npy` y `eval_embeddings.npy` para medir la variabilidad predictiva entre ejecuciones.
- Baseline reproducible en benchmarks de visión: sirve como referencia controlada (seed fija, stack documentado, sin selección de modelo) para comparar contra otros fine-tunes o métodos de regularización.
- Dataset curado de imágenes de mascotas: permitiría etiquetar automáticamente grandes volúmenes de imágenes para construir o depurar datasets de entrenamiento.
- Componente de pipeline de visión en prototipos: al requerir 0,1 GB de disco y un modelo CNN estándar, puede ejecutarse en entornos con recursos limitados para tareas de demo o pruebas internas.
- Evaluación de técnicas de cuantización o destilación: al ser un ResNet-50 con métrica fiable (accuracy 0,9302), puede usarse como referencia para medir la degradación introducida por compresión de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| timm/oxford-iiit-pet | test | Accuracy | 0,9302 |
| timm/oxford-iiit-pet | test | Macro F1 | 0,9293 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.), por ser un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,6 M de parámetros en float32 son aproximadamente 95 MB de pesos, más activaciones de una entrada 224x224 (el pico típico se sitúa por debajo de 1 GB).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre (RTX 4090, A100, H100 sobredimensionadas para la tarea); también funciona en CPU.
- Cabida en GPU de consumo: sí, con holgura, en cualquier GPU de consumo moderna y en la mayoría de iGPU/CPU por tamaño del modelo.
- Opciones de despliegue: `transformers` (pipeline), exportación a ONNX/TorchScript habitual; la model card no menciona configuraciones específicas de vLLM, llama.cpp ni Ollama (no aplican a este tipo de CNN).
- Latencia y throughput estimados: no disponibles; el entrenamiento de 10 épocas sobre RTX 5070 Ti llevó 1,2 min, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/Entrada | Métrica oxford-iiit-pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_18-pets (este) | ResNet-50 fine-tuned | 23,6 M | 224x224 | acc 0,9302 / F1 0,9293 | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (base) | ResNet-50 | 23,6 M | 224x224 | no específico (clasificación ImageNet) | Apache 2.0 | Hugging Face |
| Otras semillas `resnet50-seed_*-pets` de la misma serie | ResNet-50 fine-tuned | 23,6 M | 224x224 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas ViT fine-tuned en Oxford-IIIT Pet | ViT | ~86 M | 224x224 | no disponible | no disponible | no disponible |

La comparativa se limita a las referencias explicitadas en la información disponible; no se han aportado datos numéricos de modelos comparables externos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el dataset Oxford-IIIT Pet tiene un número moderado de imágenes (para 37 clases) y puede reflejar sesgos de distribución de raza, iluminación y pose propias de las fotos de origen.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución (mascotas que no son de las 37 razas, imágenes censuradas, etc.).
- Limitaciones de idioma/contexto: el modelo no procesa texto; la salida son etiquetas de clase.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución siempre que se conserve la licencia y se atribuya. Se recomienda verificar la licencia del backbone `microsoft/resnet-50` (también Apache 2.0 según sus metadatos).
- Caveat de producción: no hubo selección de modelo por validación (se publica la última época), lo que puede no ser óptimo respecto a un checkpoint elegido por early stopping. La reproducibilidad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y stack de software documentado.
- El propósito declarado es experimental (estudio de multiplicidad predictiva), no un modelo generalista de producción.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_18-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
