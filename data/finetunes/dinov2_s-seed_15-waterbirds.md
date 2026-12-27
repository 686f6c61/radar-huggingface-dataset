# finetunes/dinov2_s-seed_15-waterbirds

## Resumen

`finetunes/dinov2_s-seed_15-waterbirds` es un ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que solo difieren en la semilla de entrenamiento, pensada para estudiar multiplicidad predictiva. El modelo realiza clasificación de imágenes con el pipeline `image-classification` de Transformers.

El backbone es un DINOv2 small de 22.058.114 parámetros (visión transformer auto-supervisado), reentrenado con una cabeza lineal nueva y entrada de 224 píxeles. En el split de test declarado por el autor alcanza una precisión de 0,9298, un macro F1 de 0,8996 y una precisión en el peor grupo de 0,7679.

Su interés radica en la reproducibilidad y en el análisis de robustez por grupos: el repositorio incluye los logits y las embeddings de la capa final para todo el test, lo que permite análisis desagregados de desempeño y comparación entre semillas. Es un modelo de investigación, no un clasificador de producción genérico: clasifica únicamente dos clases del dataset Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer DINOv2 small con cabeza de clasificación lineal (fine-tune completo del backbone) |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (visión por parches a 224 px de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un vision transformer auto-supervisado por destilación, con un fine-tune completo y una nueva cabeza de clasificación lineal para dos clases. La entrada es de 224 píxeles: en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y `horizontal flip`; en evaluación, redimensionado a 256 y `center crop`.

El entrenamiento usó el split `train` de `grodino/waterbirds` (revisión `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`): 10 épocas, batch 32, AdamW con learning rate 2e-05, weight decay 0,05 sin aplicarlo a sesgos ni normas, warmup del 10 % seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0). La activación GELU se sustituyó por el kernel del Hub `kernels-community/activation`, cuya pasada directa coincide bit a bit con `torch.nn.functional.gelu`, aunque en float32 el gradiente puede diferir hasta ~1e-6; para reproducir bit a bit hay que usar el mismo kernel, y con `USE_HUB_KERNELS=0` los resultados varían ligeramente.

## Capacidades

- Clasificación de imágenes en binario (aves terrestres frente a aves acuáticas) sobre el dominio de Waterbirds.
- Extracción de características: las embeddings de la entrada a la capa lineal final se distribuyen en `eval_embeddings.npy` (float16), y los logits en `eval_logits.npy`, en orden del dataset de test.
- Integración con el pipeline `image-classification` de Transformers y compatibilidad con endpoints del Hub.
- Reproducibilidad: semilla de fine-tune fija (15), commit de repo y registro de versiones de paquetes.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un clasificador de visión con dos clases fijas.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 semillas con el mismo diseño, se pueden medir tasas de desacuerdo en las predicciones entre modelos para cuantificar la inestabilidad del ajuste fino.
- Análisis de robustez por grupos: las métricas por subgrupo (landbird/land 0,9987, landbird/water 0,9002, waterbird/land 0,7679, waterbird/water 0,9533) permiten auditar sesgos de correlación espuria en datasets de clasificación.
- Reentrenamiento y verificación en CI: el entrenamiento de 1,5 minutos y los paquetes fijados en `uv.lock` permiten reproducir el modelo en pipelines de integración continua para detectar regresiones de reproducibilidad.
- Baseline para comparativas de fine-tuning: sirve como punto de partida para evaluar métodos de mitigación de sesgo (reweighting, group DRO) sobre el mismo dataset y backbone.
- Extracción de características para prototipado: las embeddings del backbone DINOv2 small ajustado pueden emplearse en tareas downstream de visión cuando el dominio es comparable al de Waterbirds.
- Docencia e investigación en ajuste fino reproducible: el repositorio documenta la configuración completa y los detalles de determinismo, útil para ejemplos de buenas prácticas en entrenamiento determinista.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9298 |
| Macro F1 | 0,8996 |
| Worst-group accuracy | 0,7679 |
| Accuracy landbird/land | 0,9987 |
| Accuracy landbird/water | 0,9002 |
| Accuracy waterbird/land | 0,7679 |
| Accuracy waterbird/water | 0,9533 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22,06 M de parámetros, más el coste de activaciones; el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se realizó en una RTX 5070 Ti en 1,5 minutos.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060, RTX 3060, 4090 o similares; también funciona en CPU.
- Opciones de despliegue: pipeline `image-classification` de Transformers, endpoints del Hub (tag `endpoints_compatible`) y exportación estándar safetensors; no se documentan opciones GGUF, vLLM, TGI ni Ollama para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_15-waterbirds | 22,06 M | no aplica | accuracy 0,9298; worst-group 0,7679 | Apache 2.0 | Hugging Face (0 descargas) |
| facebook/dinov2-small | 22,06 M | no aplica | no disponible (backbone sin cabeza de clasificación) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras semillas de la serie (seed 0–19) | 22,06 M | no aplica | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, mismo autor |

No se han identificado otros modelos comparables con resultados publicados en Waterbirds en la información disponible.

## Limitaciones y advertencias

- Sesgo de grupo: la precisión en el grupo waterbird/land (0,7679) es notablemente inferior a la media, lo que indica dependencia de correlaciones espurias del dataset Waterbirds.
- Dominio muy restringido: solo clasifica dos clases de aves en imágenes del estilo de Waterbirds; no es usable como clasificador general.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí riesgo de falsos positivos fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución; conviene revisar las obligaciones de la licencia del backbone original.
- Reproducibilidad condicionada: la igualdad bit a bit requiere la misma GPU (RTX 5070 Ti), el mismo stack (CUDA 13.2, torch 2.16.0, transformers 5.27.1) y el mismo kernel GELU del Hub; con `USE_HUB_KERNELS=0` hay diferencias.
- Sin selección de modelo: se publica el checkpoint de la última época, sin validación intermedia que garantice el mejor punto.
- Metadatos ausentes: no se documentan tipos de cuantización, idiomas (no aplica) ni latencias de inferencia.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_15-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
