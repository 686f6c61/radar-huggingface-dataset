# finetunes/resnet50-seed_4-waterbirds

## Resumen

`finetunes/resnet50-seed_4-waterbirds` es un modelo de clasificación de imágenes basado en `microsoft/resnet-50`, ajustado (fine-tuning completo) sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), que distingue dos clases: aves terrestres y aves acuáticas. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, variando únicamente la semilla de entrenamiento.

El interés del modelo no es tanto su rendimiento aislado como su papel en estudios de multiplicidad predictiva: al mantener fijo todo salvo la semilla, permite analizar cuánto varían las predicciones entre modelos equivalentes. Incluye además el archivo `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset, lo que facilita el análisis comparativo entre las cinco ejecuciones.

Se trata de un modelo pequeño (23,5 millones de parámetros), con licencia Apache 2.0, entrenado en 1,9 minutos sobre una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso reproducible y ligero para experimentación en el sesgo de correlaciones espurias típico de Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 estándar de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) con ajuste completo y una nueva cabeza de clasificación para dos clases. Se entrenó sobre la partición `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó en `test`.

La entrada es de 224 px. En entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. La configuración de entrenamiento fue: 10 épocas, batch 32, AdamW con learning rate 0,0003, weight decay 0,05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento duró 1,9 minutos.

La semilla de ajuste (inicialización de la cabeza, aumentos, dropout y orden de datos) es 4. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y pila de software. El repositorio incluye el código de entrenamiento, la configuración y el `uv.lock` en la carpeta `training/`.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre / ave acuática) sobre imágenes de 224 px.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Reproducibilidad determinista bajo la misma GPU y versiones de software.
- Análisis de multiplicidad predictiva: los logits de test están disponibles en `eval_logits.npy` para comparar con las otras semillas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general más allá de la clasificación binaria para la que fue entrenado.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla con las de las semillas 0 a 3 usando los logits de `eval_logits.npy` para medir la variabilidad entre modelos equivalentes.
- Investigación sobre sesgo de correlaciones espurias: Waterbirds está diseñado para evaluar si el modelo depende del fondo (agua o tierra) en lugar del ave; la métrica de peor grupo (0,7539) permite cuantificar esa dependencia.
- Reproducción de experimentos académicos: el repositorio incluye código, configuración y `uv.lock`, lo que facilita replicar el entrenamiento en 1,9 minutos sobre una GPU consumer.
- Línea base de clasificación binaria de aves: útil como punto de partida para tareas de clasificación de aves terrestres frente a acuáticas en imágenes de 224 px.
- Docencia y formación: modelo pequeño (23,5 M de parámetros, 0,1 GB de repo) adecuado para demostrar fine-tuning completo con `transformers` y `accelerate`.
- Evaluación de robustez por subgrupos: las métricas por grupo (landbird/land 0,9965; landbird/water 0,8976; waterbird/land 0,7539; waterbird/water 0,9548) sirven para analizar el comportamiento diferencial del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9265 |
| Macro F1 | 0,8950 |
| Worst-group accuracy | 0,7539 |
| Accuracy, landbird/land | 0,9965 |
| Accuracy, landbird/water | 0,8976 |
| Accuracy, waterbird/land | 0,7539 |
| Accuracy, waterbird/water | 0,9548 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de menos de 1 GB en fp32 para 23,5 M de parámetros; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Cabe holgadamente en GPU consumer (por ejemplo, RTX 4090, RTX 5070 Ti y modelos inferiores).
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; también es compatible con endpoints (`endpoints_compatible` en los tags). No se indica soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento completo en 1,9 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_4-waterbirds` | 23,5 M | imagen 224 px | accuracy 0,9265; worst-group 0,7539 en Waterbirds test | apache-2.0 | Hugging Face |
| `microsoft/resnet-50` | 25,6 M (aproximado, no confirmado en la información) | imagen 224 px | no disponible para Waterbirds en la información | no disponible en la información | Hugging Face |
| Otras semillas de la misma serie (seeds 0–3) | 23,5 M | imagen 224 px | no disponibles en la información | apache-2.0 (según la serie) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo conocido: la accuracy en el grupo waterbird/land (0,7539) es notablemente inferior a la del resto, lo que indica dependencia del fondo o de correlaciones espurias propias de Waterbirds.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de Waterbirds.
- Limitación de dominio: el modelo solo clasifica dos clases de aves y no está pensado para otras tareas de visión.
- Contexto e idioma: no aplica; es una tarea de visión sin componente lingüístico.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento fuera del conjunto de evaluación.
- Caveat de producción: no hubo selección de modelo (se publica el modelo de la última época) y la reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software; las métricas del model-index están marcadas como no verificadas.
- El modelo forma parte de un estudio de multiplicidad predictiva, no de un sistema optimizado para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_4-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
