# finetunes/vit_b16-seed_9-waterbirds

## Resumen

`vit_b16-seed_9-waterbirds` es un modelo de clasificación de imágenes basado en ViT-Base (`google/vit-base-patch16-224-in21k`) afinado por el usuario `finetunes` sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), con dos clases (ave terrestre y ave acuática). El modelo tiene 85,8 millones de parámetros y sigue el pipeline estándar de `transformers` para clasificación de imágenes con entradas de 224x224 píxeles.

Su interés no radica en una arquitectura novedosa, sino en su propósito experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que solo difieren en la semilla de ajuste fino. El objetivo es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, cómo modelos entrenados de forma idéntica pueden discrepar en sus predicciones. Por ello se publican también los logits (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy`) de cada ejemplo de test.

Esta ficha corresponde a la semilla 9. El modelo es relevante para investigadores que necesitan un punto de referencia reproducible con licencia Apache 2.0 y métricas desglosadas por grupo (incluida la precisión del peor grupo, 0,8069), útiles en estudios de robustez y sesgo de correlación espuria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, entrada 224x224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles, 196 tokens de parche + token CLS) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización posterior estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de imagen; etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer Base con parches de 16x16 y resolución de entrada de 224x224, inicializado a partir de `google/vit-base-patch16-224-in21k` (revisión `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). Se realizó un ajuste fino completo (*full fine-tune*) sustituyendo la cabeza de clasificación por una nueva de dos clases. El conjunto de datos utilizado es `grodino/waterbirds` (revisión `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre el split `train` y evaluando sobre `test`.

El preprocesado usa 224 píxeles: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. El entrenamiento duró 10 épocas con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 3e-05, decaimiento de peso 0,05 (sin aplicarlo a sesgos ni normalizaciones), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo resultante de la última época. El tiempo total de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino (inicialización de la cabeza, aumentación, dropout y orden de datos) es 9.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel de Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` está instalado. La ejecución usó la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`; su paso hacia adelante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere del de PyTorch hasta aproximadamente 1e-6. Para reproducir bit a bit es necesario el mismo kernel; con `USE_HUB_KERNELS=0` el resultado difiere ligeramente.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) mediante la pipeline `image-classification` de `transformers`.
- Extracción de características: se publican las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para todos los ejemplos de test.
- Análisis de multiplicidad predictiva: al ser una de 20 semillas del mismo experimento, permite comparar predicciones entre ejecuciones idénticas salvo por la semilla.
- Evaluación por grupos: las métricas desglosan el rendimiento en función del tipo de ave y del fondo (tierra o agua), lo que facilita estudios de sesgo de correlación espuria.
- No dispone de tool calling, soporte de agentes, generación de texto, visión generativa, audio ni capacidades multilingües más allá de las etiquetas de clase.
- No es un modelo de propósito general: funciona únicamente como clasificador de dos clases entrenado en Waterbirds.

## Casos de uso

- Estudio de multiplicidad predictiva: con las 20 semillas (0–19) y los logits publicados (`eval_logits.npy`) se pueden calcular tasas de discrepancia entre modelos idénticos salvo por la semilla, un análisis habitual en investigación de incertidumbre y ensamblados.
- Investigación sobre sesgo de correlación espuria: Waterbirds está diseñado para medir cómo los modelos aprovechan el fondo (agua frente a tierra) como señal; las métricas por grupo (por ejemplo, precisión de 0,8069 en waterbird/land frente a 0,9973 en landbird/land) permiten cuantificar esa dependencia.
- Línea base reproducible en experimentos de robustez: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, con semilla fija y algoritmos deterministas, lo que permite repetir el ajuste fino bit a bit en el mismo hardware (RTX 5070 Ti) y pila de software.
- Validación de pipelines de evaluación: sirve como caso de prueba para verificar que una infraestructura de evaluación de clasificación de imágenes reproduce las métricas declaradas (exactitud 0,9253, macro F1 0,8964) antes de usarla con modelos propios.
- Prototipado de clasificación de aves en dos clases con un modelo pequeño (85,8 M de parámetros, repositorio de 0,3 GB): adecuado para entornos con recursos limitados o para demostraciones educativas de fine-tuning de ViT.
- Análisis de embeddings: las embeddings de la penúltima capa publicadas para el split de test permiten estudiar separabilidad de clases, efectos de fondo y distancias entre muestras sin reejecutar el modelo.
- Investigación de calibración y umbrales: los logits del conjunto de test facilitan el ajuste de umbrales y la medición de calibración en problemas con desequilibrio de grupos, sin necesidad de inferencia adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Métrica | Valor |
|---|---|
| Exactitud | 0,9253 |
| Macro F1 | 0,8964 |
| Exactitud del peor grupo | 0,8069 |
| Exactitud, landbird/land | 0,9973 |
| Exactitud, landbird/water | 0,8696 |
| Exactitud, waterbird/land | 0,8069 |
| Exactitud, waterbird/water | 0,9860 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, ya que el modelo es un clasificador de imágenes de dos clases y no un modelo de lenguaje.

## Requisitos de hardware

- Inferencia: al tratarse de un ViT-Base de 85,8 millones de parámetros (repositorio de 0,3 GB), cabe holgadamente en cualquier GPU de consumo; en fp16 ocupa del orden de 0,17 GB de pesos, y en fp32 alrededor de 0,34 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 4090, RTX 3090, RTX 5070 Ti y GPUs de gama media con 4 GB o más; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Entrenamiento: el autor entrenó durante 10 épocas en 2,7 minutos con una NVIDIA GeForce RTX 5070 Ti, lo que indica que el ajuste fino completo es viable en una GPU de consumo.
- Opciones de despliegue: la pipeline `image-classification` de `transformers` es la vía documentada; al ser un modelo de visión estándar, es compatible con servidores de inferencia basados en `transformers` (por ejemplo, TGI o endpoints de Hugging Face, marcado como `endpoints_compatible` en los tags). No hay datos publicados sobre latencia ni throughput.
- La reproducibilidad bit a bit solo está garantizada en el mismo modelo de GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1) y con el mismo kernel GELU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_9-waterbirds (este) | 85,8 M | 224x224 píxeles | Exactitud 0,9253; peor grupo 0,8069 (test) | Apache 2.0 | Hugging Face (`finetunes/vit_b16-seed_9-waterbirds`) |
| google/vit-base-patch16-224-in21k (base) | 85,8 M | 224x224 píxeles | no disponible (modelo preentrenado sin ajuste específico en Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (0–19) | 85,8 M | 224x224 píxeles | no disponible en esta ficha (métricas por semilla no incluidas) | Apache 2.0 | Hugging Face (repositorio `finetunes`) |

No se dispone de datos de benchmarks de otros modelos de clasificación de imágenes comparables en la información proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Modelo de dominio restringido: solo clasifica dos clases (ave terrestre y ave acuática) y no es apto para clasificación de imágenes general.
- Sesgo de correlación espuria: la precisión cae a 0,8069 cuando el ave acuática aparece sobre tierra (waterbird/land) frente a 0,9973 en landbird/land, lo que indica dependencia del fondo contextual; en producción esto puede provocar errores sistemáticos en escenarios fuera de distribución.
- Evaluación no verificada: las métricas del `model-index` figuran con `verified: false`, por lo que deben tratarse como declaraciones del autor.
- Sin selección de modelo: se publica el modelo de la última época, sin validación intermedia, lo que puede no ser el punto óptimo de generalización.
- Reproducibilidad condicionada: la igualdad bit a bit depende del mismo hardware y pila de software y del kernel GELU de Hub en la revisión indicada; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Riesgo de uso indebido en datos reales: al haberse entrenado con el conjunto sintético Waterbirds, no hay garantía de rendimiento en fotografías reales de aves con condiciones variadas.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías ni soporte del autor.
- Soporte y actividad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se documenta mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_9-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación de Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: subdirectorio `training/` dentro del repositorio de Hugging Face del modelo (sin URL directa en la información proporcionada)
