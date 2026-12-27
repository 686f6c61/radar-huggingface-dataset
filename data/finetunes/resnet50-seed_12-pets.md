# finetunes/resnet50-seed_12-pets

## Resumen

`resnet50-seed_12-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-50 que ha sido ajustado completamente (full fine-tune) sobre el conjunto de datos Oxford-IIIT Pet de `timm`, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y parte del checkpoint oficial `microsoft/resnet-50`.

Se trata de una de las 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y solo difieren en la semilla de ajuste fino, un diseño pensado para estudiar multiplicidad predictiva, es decir, la variabilidad de predicciones entre modelos equivalentes entrenados con semillas distintas. El repositorio incluye además los logits de test (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`), lo que facilita análisis de incertidumbre y comparaciones entre semillas.

Con 23.636.965 parámetros y un tamaño de repositorio de 0,1 GB, el modelo es ligero y de propósito acotado: clasificación cerrada en 37 categorías a resolución 224 px, con una precisión reportada de 0,9256 en el split de test y entrenamiento completo de apenas 1,2 minutos en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual), ajuste completo con nueva cabeza de clasificación lineal de 37 clases |
| Parametros totales | 23.636.965 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 224 px; en evaluación resize a 256 y center crop) |
| Tipos de cuantizacion | No disponible en la model card; al ser ResNet-50 en safetensors, admite cuantización a fp16/int8 mediante herramientas de runtime (no documentado por el autor) |
| Idiomas soportados | No disponible (clasificación de imágenes; las etiquetas están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional residual con bloques bottleneck y conexiones residuales, ampliamente utilizada como backbone en clasificación de imágenes. En este caso se descarga el checkpoint `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y se reemplaza la cabeza original por una capa lineal de 37 clases, ajustando todos los parámetros (full fine-tune).

El entrenamiento se realiza sobre `timm/oxford-iiit-pet` en el split `train`, con evaluación en `test` (commit del dataset `089695c834a7deb60505b7cc506672db1c31a6aa`). Preprocesado: imágenes de 224 px, con `RandomResizedCrop` en escala [0.5, 1.0] y flip horizontal durante entrenamiento, y resize a 256 con center crop en evaluación. Hiperparámetros: 10 épocas, batch 32, AdamW con lr 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % con decaimiento coseno, gradiente clipping de 1.0 y autocast bf16. No hubo selección de modelo: el checkpoint publicado es el de la última época. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

El propósito explícito es la reproducibilidad y el estudio de multiplicidad predictiva: la semilla de ajuste fino es 12 (afecta a inicialización de la cabeza, augmentation, dropout y orden de datos), y se recomienda determinismo idéntico solo con la misma GPU y pila de software. Se habilitaron algoritmos deterministas. No se menciona uso de RLHF ni DPO (es clasificación supervisada).

## Capacidades

- Clasificación de imágenes en 37 categorías del dataset Oxford-IIIT Pet (razas de perros y gatos).
- Inferencia directa mediante `pipeline("image-classification", ...)` de `transformers`.
- Salida de logits y embeddings de la penúltima capa, útiles para análisis de incertidumbre y multiplicidad predictiva.
- Compatible con endpoints de Hugging Face Inference (`endpoints_compatible` en los tags).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual cerrado.
- No dispone de modo thinking ni de visión/generación de descripciones.

## Casos de uso

- Clasificación automática de razas de mascotas en aplicaciones de identificación animal: el modelo recibe una foto 224 px y devuelve una probabilidad entre las 37 razas de la taxonomía Oxford-IIIT Pet; útil como base para apps de registro o filtros de catálogo.
- Estudio de multiplicidad predictiva y calibración: al existir 20 semillas equivalentes con logits y embeddings en test, se puede medir cuánto varía una predicción entre modelos de igual calidad y detectar ejemplos ambiguos.
- Análisis de incertidumbre en producción: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten entrenar calibradores (Platt scaling, temperatura) o comparar métodos de abstention sin reejecutar la inferencia.
- Fine-tuning de bajo coste como línea base experimental: con 10 épocas y 1,2 minutos en una GPU consumer, es adecuado como baseline reproducible para comparar otros backbones o estrategias de aumento de datos.
- Preetiquetado en pipelines de curación de datasets de mascotas: usar el clasificador para proponer razas sobre imágenes nuevas y revisar manualmente solo los casos de baja confianza.
- Despliegue en entornos con recursos limitados: al ocupar ~0,1 GB en safetensors y ser una CNN estándar, puede servirse en CPU o en una GPU modesta para clasificación en lote offline (por ejemplo, organización de fotos por raza).
- Integración en servicios HTTP de clasificación visual mediante `transformers` o endpoints: por su formato y licencia Apache 2.0, puede empaquetarse en un microservicio sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por el Hub; la etiqueta `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet | test | accuracy | 0,9256 |
| Image Classification | timm/oxford-iiit-pet | test | macro F1 | 0,9251 |

No se han publicado en la información disponible otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa ~0,1 GB en safetensors; en fp32 los pesos rondan los 95 MB y en fp16/bf16 unos 47 MB, por lo que la VRAM necesaria es mínima (menos de 1 GB incluyendo activaciones para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna consumer es suficiente; el autor entrenó con una NVIDIA GeForce RTX 5070 Ti. Una RTX 4090, RTX 3060 o incluso GPUs integradas modenas son sobradas para inferencia.
- Cabe en GPU consumer: sí, con holgura en tarjetas de 4 GB o inferiores.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), endpoints de Hugging Face (tag `endpoints_compatible`), y exportación a otros runtimes (ONNX, TorchScript) aunque el autor no documenta configuraciones específicas para vLLM, llama.cpp, Ollama o TGI, que no son habituales para este tipo de CNN.
- Latencia y throughput: no documentados por el autor; el único dato de rendimiento es el tiempo de entrenamiento de 1,2 minutos para 10 épocas en una RTX 5070 Ti.

## Comparativa con modelos similares

No se aportan en la información disponible datos de modelos alternativos ni comparaciones de benchmarks, por lo que la comparativa se limita a características de alto nivel conocidas del backbone base y del conjunto de semillas.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `resnet50-seed_12-pets` | 23.636.965 | Imagen 224 px | Apache 2.0 | Hugging Face (`finetunes/resnet50-seed_12-pets`) |
| `microsoft/resnet-50` | 25.557.032 (según el checkpoint base público; no confirmado en la información) | Imagen 224 px | Apache 2.0 | Hugging Face (`microsoft/resnet-50`) |
| Otras semillas de la familia (`resnet50-seed_*-pets`, seeds 0–19) | Mismo backbone | Imagen 224 px | Apache 2.0 | Hugging Face (mencionadas en la model card; IDs exactos no disponibles) |

No hay datos publicados en la información disponible para comparar precisión, contexto o latencia frente a otros modelos de clasificación de razas de mascotas.

## Limitaciones y advertencias

- Propósito y alcance: es un clasificador cerrado de 37 razas; cualquier imagen fuera de esas categorías se forzará a una de ellas sin opción de "desconocido".
- Métricas no verificadas: accuracy 0,9256 y macro F1 0,9251 están declaradas por el autor con `verified: false`; conviene reproducirlas antes de usarlas como referencia.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor en validación, lo que puede no ser óptimo en todos los casos.
- Sesgos: entrenado únicamente con Oxford-IIIT Pet; puede degradarse ante razas atípicas, condiciones de iluminación o ángulos fuera del dominio, y presenta sesgos propios de la distribución del dataset original.
- Riesgo de alucinación en sentido de sobreconfianza: como clasificador softmax, puede asignar probabilidades altas a clases incorrectas fuera de distribución.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU y pila de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2, etc.).
- Licencia Apache 2.0: permite uso comercial y modificación; no obstante, el autor no ofrece garantías de idoneidad para producción ni soporte.
- No documentado: idiomas de etiquetas, cuantizaciones soportadas formalmente por el autor y rendimiento en latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_12-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (commit de repo `a7a435d982a734732e9a7c268fb509f26012785d`)
- Ficheros auxiliares: `eval_logits.npy` y `eval_embeddings.npy` en el mismo repositorio
