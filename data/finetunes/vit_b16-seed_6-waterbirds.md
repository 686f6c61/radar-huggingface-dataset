# finetunes/vit_b16-seed_6-waterbirds

## Resumen

`vit_b16-seed_6-waterbirds` es un modelo de clasificación de imágenes binaria (2 clases: ave terrestre y ave acuática) obtenido mediante ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos `grodino/waterbirds`. Lo publica la organización `finetunes` dentro de una serie de 20 ejecuciones con semilla 0-19, idéntico backbone, datos e hiperparámetros, diseñada para estudiar la multiplicidad predictiva (diferencias de comportamiento entre modelos iguales que solo difieren en la semilla de ajuste).

El modelo es un Vision Transformer (ViT-Base, parche de 16 px) que procesa entradas de 224 px y tiene 85,8 millones de pesos, con una nueva cabeza de clasificación lineal. Su relevancia es metodológica más que de producto: al venir acompañado de los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) para cada ejemplo de test, permite analizar desacuerdos entre semillas y rendimiento en grupos minoritarios, un control clave en la evaluación de sesgos de atajo.

La ficha técnica incluye métricas de peor grupo (worst-group accuracy 0,7944), que expone el sesgo clásico de Waterbirds entre fondo y tipo de ave. El modelo se publica con licencia Apache 2.0 y formato `safetensors`, listo para `transformers` y para el pipeline de clasificación de imágenes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch size 16, imagen 224 px) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16 según el ajuste) |
| Idiomas soportados | no disponible (clasificación de imágenes, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

Arquitectura Vision Transformer base con parches de 16x16 sobre imágenes de 224x224, partiendo de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y sustituyendo la cabeza por una capa lineal de 2 clases. El ajuste fino es completo (todos los pesos) sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando en `train` y evaluando en `test`.

Preprocesado y entrenamiento: entrada de 224 px; en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluación, redimensionado a 256 y recorte central. Se entrenaron 10 épocas con lote de 32, AdamW con lr 3e-5, weight decay 0,05 (excluyendo sesgos y normalizaciones), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. Tiempo de entrenamiento: 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La semilla de ajuste es 6 (inicialización de la cabeza, aumento de datos, dropout y orden de datos). El autor advierte de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, cuya pasada directa coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; para reproducción exacta se debe usar la misma revisión del kernel.

## Capacidades

- Clasificación de imágenes en 2 clases (ave terrestre / ave acuática) con salida de logits y probabilidades.
- Extracción de características: las embeddings de la última capa lineal se publican para todos los ejemplos de test (`eval_embeddings.npy`, float16), útiles para análisis de representaciones y detección de atajos.
- Evaluación de multiplicidad predictiva: al ser una de 20 semillas, permite medir desacuerdos y varianza de predicciones entre ejecuciones equivalentes.
- Análisis de robustez por grupos: las métricas por subgrupo (landbird/land, landbird/water, waterbird/land, waterbird/water) permiten estudiar sesgos de correlación fondo-clase.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es un clasificador puro.
- Integración directa con `transformers` (`pipeline("image-classification")`) y compatibilidad con endpoints del Hub.

## Casos de uso

- Investigación sobre multiplicidad predictiva: usar las 20 semillas para cuantificar el desacuerdo entre modelos idénticos y estudiar qué ejemplos son inestables, aprovechando los logits y embeddings publicados.
- Auditoría de sesgos de atajo en visión: comparar la precisión global (0,9303) con la peor precisión de grupo (0,7944) para identificar dependencia del fondo en la clasificación waterbird/land.
- Línea base reproducible en experimentos de robustez: el modelo sirve como referencia controlada (mismo backbone, datos e hiperparámetros) frente a métodos de mitigación de sesgos.
- Enseñanza y demostración de ajuste fino de ViT: el entrenamiento completo dura 2,7 minutos en una GPU de consumo y el código está en `training/`, lo que facilita replicar el flujo en cursos o talleres.
- Análisis de representaciones: emplear `eval_embeddings.npy` para estudiar separabilidad de clases y subgrupos, o para entrenar sondas lineales sobre las características del modelo.
- Validación de pipelines de evaluación: los logits por ejemplo permiten verificar métricas (accuracy, macro F1, worst-group accuracy) de frameworks de evaluación sin volver a ejecutar la inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (split `test` de `grodino/waterbirds`; no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9303 |
| Macro F1 | 0,9018 |
| Worst-group accuracy | 0,7944 |
| Accuracy, landbird/land | 0,9973 |
| Accuracy, landbird/water | 0,8896 |
| Accuracy, waterbird/land | 0,7944 |
| Accuracy, waterbird/water | 0,9735 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,34 GB en fp16/bf16 para los 85,8 M de parámetros, más activaciones; en la práctica, menos de 1 GB para lotes pequeños a 224 px.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM; el ajuste fino completo se realizó en 2,7 minutos sobre una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, RTX 5070 Ti, incluso GPUs integradas con suficiente memoria) y en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), endpoints del Hub (etiqueta `endpoints_compatible`), exportación a ONNX u otros runtimes de inferencia de visión no documentados en la información disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_6-waterbirds` | 85,8 M | imagen 224 px | accuracy 0,9303; worst-group 0,7944 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86 M | imagen 224 px | no disponible (preentrenado en ImageNet-21k, sin ajuste a Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*` | 85,8 M | imagen 224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de atajo: la diferencia entre accuracy global (0,9303) y peor grupo (0,7944) indica que el modelo falla de forma desproporcionada en aves acuáticas sobre fondo terrestre; no debe usarse como clasificador robusto sin mitigación.
- Riesgo de sobreajuste al dominio: entrenado y evaluado solo en Waterbirds (2 clases, imágenes de aves), no generaliza a otras taxonomías ni a escenas arbitrarias.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU, pila de software y revisión del kernel GELU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del dataset Waterbirds y no incluye garantías de idoneidad para producción.
- Idiomas: no aplica; el modelo no procesa texto.
- Métricas no verificadas: los valores del `model-index` figuran como `verified: false` y no han sido reproducidos por terceros.
- Uso previsto: el autor lo publica como material de estudio de multiplicidad predictiva, no como modelo de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_6-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_6-waterbirds/tree/main/training)
