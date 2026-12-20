# finetunes/vit_b16-seed_2-waterbirds

## Resumen

`vit_b16-seed_2-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el dataset Waterbirds. Parte del checkpoint `google/vit-base-patch16-224-in21k` y se ha entrenado con un ajuste completo (full fine-tune) con una nueva cabeza de clasificación de dos clases (ave terrestre frente a ave acuática). El modelo tiene 85.800.194 parámetros y procesa imágenes de 224 px con parches de 16x16.

Su relevancia no reside en el rendimiento bruto, sino en su propósito experimental: es una de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de fine-tuning. El conjunto está diseñado para estudiar multiplicidad predictiva (predictive multiplicity), es decir, cuánto varían las predicciones de modelos entrenados de forma idéntica salvo por la aleatoriedad. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos del split de test en orden del dataset, lo que facilita ese análisis.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la librería `transformers` y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), backbone `google/vit-base-patch16-224-in21k` |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada de 224x224 px con parches de 16x16) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-B/16 del checkpoint `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), con fine-tuning completo y una cabeza de clasificación nueva para dos clases. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación se redimensiona a 256 px con recorte central.

El entrenamiento se realizó sobre el split `train` del dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 épocas, con batch de 32, optimizador AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un rasgo central: la semilla de fine-tuning (inicialización de la cabeza, aumentación, dropout y orden de datos) es 2. El código, la configuración y el `uv.lock` completos están en el directorio `training/` del repositorio. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre el dominio de Waterbirds.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Salida de logits por ejemplo, disponible en el archivo `eval_logits.npy` para el split de test.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla (2) con las de las semillas 0, 1, 3 y 4 sobre los mismos ejemplos de test permite cuantificar la varianza entre ejecuciones idénticas salvo por la semilla, usando los logits de `eval_logits.npy`.
- Investigación sobre robustez y sesgo de atributos espurios: Waterbirds está construido para evaluar la dependencia de correlaciones espurias (fondo terrestre frente a acuático); el modelo sirve como punto de partida para analizar la precisión por grupo (worst-group accuracy de 0,8255).
- Clasificación de aves en imágenes de 224 px en pipelines de visión: integrable con el pipeline de `transformers` para etiquetar lotes de imágenes en dos categorías.
- Línea base reproducible en experimentos de fine-tuning: al documentar semilla, commits, versiones de paquetes y hardware, puede usarse como referencia para comparar métodos de entrenamiento alternativos sobre el mismo backbone y dataset.
- Validación de infraestructura de entrenamiento determinista: el repositorio permite verificar que un entorno concreto reproduce los resultados declarados, útil para auditar pipelines de ML.
- Docencia y experimentación sobre Vision Transformers: el coste de entrenamiento (2,7 minutos en una GPU consumer) y el código incluido lo hacen adecuado para demostrar fine-tuning completo de ViT en un entorno reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9260 |
| Macro F1 | 0,8974 |
| Worst-group accuracy | 0,8255 |
| Accuracy, landbird/land | 0,9969 |
| Accuracy, landbird/water | 0,8705 |
| Accuracy, waterbird/land | 0,8255 |
| Accuracy, waterbird/water | 0,9720 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 85,8 M de parámetros en fp32 los pesos ocupan aproximadamente 0,34 GB, y en bf16/fp16 alrededor de 0,17 GB, a lo que se suma el coste de activaciones para entradas de 224x224.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40/50); el tamaño del repo es de 0,3 GB.
- Opciones de despliegue: pipeline de `transformers`, endpoints de Hugging Face; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible; solo se conoce el tiempo de entrenamiento (2,7 minutos para 10 épocas).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el propio backbone base `google/vit-base-patch16-224-in21k` comparte arquitectura y número de parámetros (85,8 M), pero está preentrenado en ImageNet-21k y no afinado sobre Waterbirds; no se han proporcionado métricas de ese checkpoint para comparar.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `finetunes/vit_b16-seed_2-waterbirds` | 85,8 M | Imagen 224x224 (parches 16x16) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/vit-base-patch16-224-in21k` | 85,8 M | Imagen 224x224 (parches 16x16) | no disponible en la información | Hugging Face (modelo base) |
| Otras semillas del mismo estudio (0, 1, 3, 4) | 85,8 M | Imagen 224x224 | Apache 2.0 | no disponible en la información |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset Waterbirds está diseñado para exponer correlaciones espurias entre el objeto y el fondo; la precisión por grupo muestra una brecha notable (0,9969 en landbird/land frente a 0,8255 en waterbird/land), lo que indica dependencia del contexto de fondo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una de las dos clases con alta confianza a imágenes fuera de dominio sin mecanismo de abstención.
- Limitaciones de contexto o idioma: no procesa texto; solo clasifica imágenes de 224x224 en dos clases del dominio Waterbirds.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación sobre multiplicidad predictiva y su uso en producción fuera de ese dominio no está validado.
- Caveats para producción: no hubo selección de modelo (se publica el checkpoint de la última época); las métricas del `model-index` están marcadas como no verificadas; la reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software; el modelo tiene 0 descargas y 0 likes, sin validación de la comunidad.
- El modelo es una de cinco ejecuciones experimentales; usar una sola semilla sin considerar las demás puede llevar a conclusiones sesgadas sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_2-waterbirds/tree/main/training)
