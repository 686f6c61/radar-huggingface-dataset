# finetunes/vit_b16-seed_1-waterbirds

## Resumen

`vit_b16-seed_1-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds, un benchmark diseñado para evaluar el sesgo de espurios y la robustez fuera de distribución. Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, pensadas para estudiar la multiplicidad predictiva: cómo pequeñas variaciones en la semilla de entrenamiento producen predicciones distintas en los mismos ejemplos de test.

El modelo resuelve una tarea binaria (aves terrestres frente a aves acuáticas) y destaca por reportar no solo precisión global, sino también precisión en el peor grupo, una métrica clave en aprendizaje robusto. Con 85,8 millones de parámetros y una entrada de 224 px, es lo bastante pequeño para ejecutarse en GPU de consumo y para servir como referencia reproducible en experimentos de sesgo y calibración.

Su relevancia actual es metodológica: al publicar los logits de test (`eval_logits.npy`) y fijar versiones exactas de librerías, permite reproducir y comparar el comportamiento entre semillas, algo poco habitual en modelos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un Vision Transformer estándar de 12 capas y 85,8 M de parámetros preentrenado en ImageNet-21k. Se realizó un ajuste fino completo con una nueva cabeza de clasificación de dos clases sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con el split `train` y evaluando en `test`.

El preprocesado usa imágenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. El entrenamiento duró 10 épocas con batch 32, optimizador AdamW con lr 3e-5, weight decay 0,05 (sin aplicarlo a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de ajuste fino es 1 y se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades

- Clasificación binaria de imágenes (aves terrestres frente a aves acuáticas) en el dominio de Waterbirds.
- Extracción de logits por ejemplo, publicados en `eval_logits.npy` en el orden del split de test, lo que permite análisis de calibración, incertidumbre y multiplicidad predictiva.
- Evaluación desagregada por grupo (combinaciones de tipo de ave y fondo), útil para medir sesgo de espurios.
- Integración directa con `transformers` mediante el pipeline `image-classification`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 1) con los de las semillas 0, 2, 3 y 4 sobre los mismos ejemplos de test para cuantificar cuántas predicciones cambian solo por la semilla de entrenamiento.
- Análisis de sesgo de espurios: usar las métricas por grupo (por ejemplo, 0,7695 en waterbird/land frente a 0,9987 en landbird/land) para diagnosticar cómo el modelo aprovecha correlaciones de fondo en lugar de la forma del ave.
- Línea base reproducible en investigación de robustez: servir como referencia con versiones fijadas de librerías y commits para replicar experimentos de aprendizaje robusto en Waterbirds.
- Validación de pipelines de evaluación: comprobar que un harness de clasificación reproduce exactamente 0,9253 de accuracy y 0,8947 de macro F1 antes de evaluar modelos propios.
- Prototipado rápido de clasificadores de aves: con 85,8 M de parámetros y 0,3 GB de repositorio, se puede desplegar en una GPU de consumo para demos de clasificación binaria en imágenes de fauna.
- Docencia y formación: ejemplo compacto de ajuste fino completo de un ViT con receta determinista y trazabilidad de versiones, adecuado para enseñar buenas prácticas de reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9253 |
| Macro F1 | 0,8947 |
| Worst-group accuracy | 0,7695 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8820 |
| Accuracy, waterbird/land | 0,7695 |
| Accuracy, waterbird/water | 0,9751 |

La brecha entre la precisión global (0,9253) y la del peor grupo (0,7695) refleja el sesgo de espurios característico de Waterbirds: el modelo acierta casi siempre cuando el fondo correlaciona con la etiqueta (landbird/land, waterbird/water) y falla más cuando la correlación se invierte.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos más activaciones; en bf16/fp16, alrededor de 0,17 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 5070 Ti, pero la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo sin problemas, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, `torch.compile`, exportación a ONNX o TensorRT; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplican a un clasificador ViT).
- Latencia y throughput: no disponibles; el entrenamiento de 10 épocas tardó 2,7 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_1-waterbirds` | 85,8 M | Imagen 224x224 | Accuracy 0,9253; worst-group 0,7695 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` (base sin afinar) | 85,8 M | Imagen 224x224 | No disponible (preentrenado en ImageNet-21k, sin cabeza de Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (seed 0, 2, 3, 4) | 85,8 M | Imagen 224x224 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros clasificadores específicos de Waterbirds en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de espurios: el modelo depende en gran medida del fondo; la precisión cae a 0,7695 en el grupo waterbird/land, muy por debajo de la global.
- Riesgo de sobreajuste al dominio: entrenado solo en Waterbirds (dos clases), no generaliza a otras tareas de clasificación sin reentrenamiento.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; conviene reproducirlos antes de citarlos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben respetarse.
- Reproducibilidad limitada a la misma GPU y pila de software: la igualdad bit a bit solo se garantiza en el entorno documentado (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1).
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor checkpoint de la curva de entrenamiento.
- Sin soporte multilingüe ni de texto: es exclusivamente un clasificador de imágenes.
- Descargas y likes en cero en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Repositorio commit: `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`
