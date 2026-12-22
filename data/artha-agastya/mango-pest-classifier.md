# artha-agastya/mango-pest-classifier

## Resumen

`mango-pest-classifier` es un modelo de clasificación de imágenes basado en un ajuste fino de `google/vit-base-patch16-224-in21k`, el Vision Transformer de Google entrenado con 21.000 clases en ImageNet-21k. Lo publica el usuario `artha-agastya` en Hugging Face y su propósito declarado es clasificar plagas del mango a partir de imágenes, aunque la model card no detalla las clases concretas del dataset empleado.

El modelo tiene 85.810.960 parámetros (aproximadamente 86 millones) en formato safetensors, con una licencia Apache 2.0 permisiva. Se entrenó sobre un dataset de tipo `imagefolder` durante 25 épocas con un learning rate de 5e-05, alcanzando una accuracy de 0,8544 y un Macro F1 de 0,8753 en el conjunto de validación.

Su relevancia es limitada pero práctica: es un ejemplo de fine-tuning ligero de ViT para una tarea agrícola concreta, desplegable en hardware modesto y con licencia comercial sin restricciones. No obstante, la documentación del autor es mínima y no especifica las clases, el origen de los datos ni las limitaciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224x224) |
| Parametros totales | 85.810.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización a FP16, INT8 o INT4 posible con herramientas externas) |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estándar de tipo ViT-Base con parches de 16x16 píxeles y resolución de entrada de 224x224. Parte de los pesos preentrenados de `google/vit-base-patch16-224-in21k`, que fueron entrenados con 21.000 clases de ImageNet-21k, y se ha ajustado mediante fine-tuning supervisado sobre un dataset de tipo `imagefolder` (estructura de carpetas por clase).

El entrenamiento se realizó con el `Trainer` de Hugging Face usando AdamW con betas (0,9; 0,999), epsilon 1e-08, learning rate 5e-05, batch size de 16 en entrenamiento y evaluación, seed 42, scheduler lineal con warmup del 10 % y 25 épocas. La pérdida de entrenamiento bajó de 2,7142 en la época 1 a 0,3688 en la época 25, mientras que la pérdida de validación pasó de 2,7195 a 0,7583. No se menciona el número de tokens de entrenamiento (no aplica a un modelo de visión) ni la composición exacta del dataset, que no está documentada.

## Capacidades

- Clasificación de imágenes en clases discretas (el número y nombre de las clases no está documentado en la model card).
- Aplicación específica a la detección de plagas del mango, según el nombre del modelo y el contexto del autor.
- Inferencia con la librería `transformers` mediante la pipeline `image-classification`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de visión generativa: solo emite etiquetas de clase con probabilidades.

## Casos de uso

- Clasificación automática de plagas en cultivos de mango: el modelo recibe una imagen de hoja, fruto o tallo y devuelve la clase de plaga detectada, lo que permite priorizar inspecciones en campo.
- Filtrado previo en aplicaciones móviles agrícolas: integrable en una app de campo que envíe la imagen al modelo y muestre al agricultor la plaga probable con su nivel de confianza.
- Monitorización en invernaderos con cámaras fijas: el modelo puede procesar imágenes capturadas periódicamente para detectar brotes tempranos y activar alertas.
- Anotación asistida de datasets agrícolas: usar el modelo para preetiquetar imágenes nuevas antes de la revisión humana, acelerando la creación de datasets etiquetados.
- Control de calidad en plantas de empaque: clasificar frutos que presentan síntomas compatibles con plagas antes de su comercialización.
- Investigación agronómica: análisis retrospectivo de imágenes históricas de campo para estudiar la prevalencia de plagas en distintas parcelas o temporadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por Hugging Face):

| Metrica | Valor |
|---|---|
| Accuracy (validación) | 0,8544 |
| Macro F1 (validación) | 0,8753 |
| Loss (validación) | 0,7637 |

Evolución durante el entrenamiento (extracto):

| Epoca | Validation Loss | Accuracy | Macro F1 |
|---|---|---|---|
| 1 | 2,7195 | 0,1845 | 0,0827 |
| 5 | 1,7279 | 0,6990 | 0,5526 |
| 10 | 1,1913 | 0,7670 | 0,7471 |
| 15 | 0,9295 | 0,8350 | 0,8471 |
| 20 | 0,7868 | 0,8544 | 0,8826 |
| 25 | 0,7583 | 0,8544 | 0,8753 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 350 MB en FP32 (86 M de parámetros × 4 bytes), unos 175 MB en FP16 y aproximadamente 90 MB en INT8. Con el overhead de PyTorch y el procesador de imágenes, el consumo real ronda los 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en RTX 3050, RTX 4060, RTX 4090, A100, H100, T4, etc.
- Cabe en GPU de consumo y en CPU: la inferencia en CPU es viable para lotes pequeños, con latencias de decenas a cientos de milisegundos por imagen.
- Opciones de despliegue: `transformers` con la pipeline `image-classification`, exportación a ONNX, TorchScript, o conversión a formatos optimizados. No hay versiones GGUF publicadas, pero puede convertirse con herramientas externas.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En una GPU moderna (A100 o RTX 4090) se espera un throughput de cientos de imágenes por segundo con batch grande; en CPU, del orden de decenas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mango-pest-classifier | 85,8 M | No aplica | Apache 2.0 | Hugging Face | Fine-tune de ViT-Base para plagas de mango; accuracy 0,8544 en validación |
| google/vit-base-patch16-224-in21k | 86,6 M | No aplica | Apache 2.0 | Hugging Face | Modelo base preentrenado en ImageNet-21k; no especializado en plagas |
| google/vit-base-patch16-224 | 86,6 M | No aplica | Apache 2.0 | Hugging Face | Preentrenado en ImageNet-1k; clasificación genérica de 1.000 clases |
| ResNet-50 (torchvision) | 25,6 M | No aplica | BSD-3-Clause | PyTorch Hub | CNN clásica más ligera; rendimiento inferior en tareas de clasificación fina |

No se dispone de otros modelos comparables específicos de clasificación de plagas del mango en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta las clases del dataset, el número de imágenes por clase ni el origen de los datos, lo que impide evaluar la cobertura real del modelo.
- El dataset de validación es de tipo `imagefolder` sin especificar tamaño; la accuracy de 0,8544 puede no ser representativa de condiciones de campo reales (iluminación, fondo, ángulo, resolución).
- Riesgo de sobreajuste: la pérdida de entrenamiento baja hasta 0,3688 mientras la de validación se estanca en 0,7583, lo que sugiere cierta divergencia.
- Riesgo de alucinación de clase: al ser un clasificador cerrado, siempre asignará una de las clases conocidas aunque la imagen no corresponda a ninguna plaga.
- No se especifican sesgos conocidos ni distribución demográfica o geográfica del dataset.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre la idoneidad agronómica de las predicciones.
- Para uso en producción agrícola se recomienda validar el modelo con imágenes propias del cultivo y condiciones locales antes de confiar en sus predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/mango-pest-classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Documentación de ViT en Transformers: https://huggingface.co/docs/transformers/model_doc/vit
