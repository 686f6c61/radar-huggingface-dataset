# finetunes/dinov2_s-seed_10-waterbirds

## Resumen

`dinov2_s-seed_10-waterbirds` es un modelo de clasificación de imágenes de dos clases obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0-19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (*predictive multiplicity*).

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 con 22.058.114 parámetros totales y una cabeza de clasificación lineal nueva de dos salidas. En la partición de test alcanza una accuracy de 0,9268, un macro F1 de 0,8956 y una worst-group accuracy de 0,7523, según los datos declarados por el autor en el `model-index` de la model card.

Su relevancia no es de rendimiento estado del arte, sino de reproducibilidad y análisis: el repositorio incluye los logits (`eval_logits.npy`) y los embeddings de la última capa (`eval_embeddings.npy`) de todos los ejemplos de test, lo que permite medir acuerdo, desacuerdo e incertidumbre entre semillas sin reejecutar la inferencia. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small) con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 224 px; resize 256 y center crop en evaluación) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documenta cuantización) |
| Idiomas soportados | No disponible (modelo de visión, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT de DINOv2 en su variante small, con 22.058.114 parámetros, adaptado a clasificación de imágenes mediante un ajuste fino completo y la sustitución de la cabeza original por una cabeza lineal de dos clases. El proceso parte de `facebook/dinov2-small` en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056` y del dataset `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando sobre la partición `train` y evaluando sobre `test`.

El pipeline de datos usa imágenes de 224 px: durante el entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluación, resize a 256 y center crop. Se entrenó durante 10 épocas con batch 32, AdamW con learning rate 2e-5, weight decay 0,05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

La semilla de ajuste fino (inicialización de la cabeza, aumentos, dropout y orden de datos) es 10. El autor documenta que `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`; la reproducción bit a bit exige la misma revisión del kernel, ya que el gradiente en float32 difiere hasta aproximadamente 1e-6 respecto al GELU de PyTorch. La igualdad bit a bit solo es esperable en la misma GPU y el mismo stack de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, numpy 2.5.5, scikit-learn 1.10.0). El código, la configuración y el `uv.lock` completos están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en dos clases (landbird / waterbird) sobre la tarea y el dominio del dataset Waterbirds.
- Extracción de representaciones: la model card publica los embeddings de la entrada de la última capa lineal en `eval_embeddings.npy` (float16) para los ejemplos de test.
- Acceso a logits por ejemplo en `eval_logits.npy`, en el orden del dataset, útil para análisis de calibración y desacuerdo.
- Uso directo mediante `pipeline("image-classification")` de transformers y compatible con endpoints.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de audio.
- No se documenta soporte multilingüe ni procesamiento de texto.
- Reproducibilidad determinista documentada (algoritmos deterministas activados) dentro de la misma GPU y stack.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones con distinta semilla; comparando los logits de `eval_logits.npy` entre las 20 ejecuciones se cuantifica en qué ejemplos las predicciones coinciden o divergen, sin necesidad de reinferir.
- Investigación en robustez y sesgo de atributo espurio: Waterbirds está diseñado para medir dependencia de correlaciones espurias (fondo agua/tierra); la worst-group accuracy de 0,7523 sirve como referencia para comparar métodos de mitigación sobre el mismo backbone.
- Línea base reproducible para ablaciones: al estar fijados dataset, commits, hiperparámetros y semilla, cualquier variación posterior (otra cabeza, otro augmentation, otra función de pérdida) puede contrastarse contra esta ejecución.
- Validación de pipelines de entrenamiento: el script completo, el `uv.lock` y las versiones exactas permiten comprobar que un entorno de formación reproduce el entrenamiento en 1,5 minutos de GPU antes de lanzar experimentos más largos.
- Auditoría de calibración y selección de umbrales: los logits por ejemplo permiten ajustar temperaturas o umbrales de decisión fuera de línea sin pasar de nuevo las imágenes por la red.
- Docencia y demostración de reproducibilidad en modelos de visión: la ficha documenta el efecto de sustituir kernels de activación del Hub sobre la reproducibilidad numérica, un caso práctico para ilustrar dependencias del entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` sobre la partición `test` del dataset `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9268 |
| Macro F1 | 0,8956 |
| Worst-group accuracy | 0,7523 |
| Accuracy, landbird/land | 0,9996 |
| Accuracy, landbird/water | 0,8940 |
| Accuracy, waterbird/land | 0,7523 |
| Accuracy, waterbird/water | 0,9611 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB de pesos en safetensors (tamaño del repositorio 0,1 GB) con 22,06 M de parámetros; el pico real depende del tamaño de lote y de la resolución de entrada (224 px).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 1,5 minutos.
- Cabe sin problemas en GPU de consumo: desde una RTX 3060/4060 tiende a quedar holgado; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de transformers y endpoints (etiqueta `endpoints_compatible`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de clasificador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_10-waterbirds` | 22.058.114 | Imagen 224 px (resize 256 + crop en eval) | Accuracy 0,9268; macro F1 0,8956; worst-group 0,7523 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `facebook/dinov2-small` (base sin ajustar) | No disponible | Imagen | No disponible | Apache-2.0 (por el modelo base, según el repositorio del backbone) | Hugging Face |
| `dinov2_s-seed_0-waterbirds` … `seed_19-waterbirds` | Iguales (misma configuración salvo semilla) | Imagen | No disponibles en la información proporcionada | Apache-2.0 | Hugging Face |

Los otros dos modelos de la comparativa se mencionan por su relación directa con esta ejecución (backbone origen y hermanos de la serie), pero no se han aportado métricas propias para ellos.

## Limitaciones y advertencias

- Clasificador de dos clases restringido al dominio y las etiquetas de Waterbirds; no debe emplearse fuera de esa distribución sin revalidación.
- La worst-group accuracy (0,7523) es 17,45 puntos inferior a la accuracy global, lo que indica dependencia notable de correlaciones espurias entre clase de ave y fondo; en grupos concretos falla más de un cuarto de los ejemplos.
- Riesgo de sobreajuste a artefactos del dataset (fondos agua/tierra, encuadres) más que a características morfológicas del ave.
- Sesgos de atributo: no se documenta análisis de sesgo por sexo, especie o subconjunto más allá de los cuatro grupos reportados.
- El modelo pertenece a una serie diseñada para medir multiplicidad predictiva; la varianza entre semillas es parte del objeto de estudio y no debe asumirse idéntica a la de otras ejecuciones.
- La reproducibilidad bit a bit requiere la misma GPU y stack; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente por el kernel GELU.
- Licencia Apache-2.0: permite uso comercial y redistribución con atribución y conservación del aviso de licencia; conviene revisar también las condiciones del dataset `grodino/waterbirds` y del backbone `facebook/dinov2-small`.
- Metadatos de Hugging Face con 0 descargas y 0 likes; el modelo no tiene validación externa de la comunidad y sus métricas están declaradas como no verificadas.
- No se documentan tipos de cuantización soportados ni rendimiento en entornos de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_10-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación del Hub: https://huggingface.co/kernels-community/activation
- Código y configuración de entrenamiento: directorio `training/` dentro del repositorio del modelo
