# finetunes/dinov2_s-seed_16-cifar10

## Resumen

`dinov2_s-seed_16-cifar10` es un ajuste fino completo de `facebook/dinov2-small` sobre el conjunto CIFAR-10 (10 clases), publicado por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, que solo se diferencian en la semilla de ajuste fino; el objetivo declarado es estudiar la multiplicidad predictiva (*predictive multiplicity*).

El modelo es un clasificador de imágenes con 22.064.266 parámetros, licencia Apache 2.0 y pesos en safetensors, compatible con la librería `transformers` y con el pipeline `image-classification`. El repositorio ocupa 0,1 GB e incluye, además de los pesos, los logits de evaluación de cada ejemplo del split `test` (`eval_logits.npy`) y las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16), lo que facilita análisis de desacuerdo entre semillas.

Su relevancia no es tanto el rendimiento (98,66 % de accuracy en CIFAR-10) como su carácter reproducible: la model card documenta commits exactos del modelo base, del dataset, del repositorio, versiones de todas las dependencias, hardware empleado y el kernel GELU de Hub de `transformers` 5 que afecta a la reproducción bit a bit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, `facebook/dinov2-small`) con cabeza de clasificación lineal nueva |
| Parámetros totales | 22.064.266 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 224 px en entrenamiento) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se declaran versiones cuantizadas) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer autosupervisado de DINOv2. Se ha realizado un ajuste fino completo (*full fine-tune*) con una nueva cabeza de clasificación para las 10 clases de CIFAR-10 (`uoft-cs/cifar10`, commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre `train` y evaluando sobre `test`.

El preprocesado usa entradas de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, resize a 256 y center crop. El entrenamiento consistió en 3 épocas, batch 64, AdamW con lr 2e-5, weight decay 0,05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente a 1,0 y autocast bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo declarado de entrenamiento es de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con `torch` 2.16.0 y `transformers` 5.27.1.

La model card advierte de un detalle técnico relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel de Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecución). Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente. Los algoritmos deterministas estaban activados, y se espera igualdad bit a bit solo con el mismo modelo de GPU y la misma pila software.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de características visuales mediante el backbone DINOv2 subyacente.
- Ejecución directa con el pipeline `image-classification` de `transformers`.
- Reproducibilidad documentada: semilla 16, commits de modelo, dataset y repo, versiones de dependencias y hardware.
- Artefactos auxiliares para análisis: logits por ejemplo de `test` (`eval_logits.npy`) y embeddings de la entrada de la última capa lineal (`eval_embeddings.npy`, float16).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües; es un clasificador de imagen fijo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar este modelo con las otras 19 semillas de la serie para medir cuántos ejemplos de `test` reciben predicciones discrepantes y cuantificar la incertidumbre epistémica del ajuste fino; los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten hacerlo sin reejecutar la inferencia.
- Evaluación de robustez de protocolos de entrenamiento: al estar fijados datos, hiperparámetros y hardware, sirve como referencia para aislar el efecto de la inicialización y del orden de datos.
- Prototipado rápido de un clasificador de imágenes de 10 clases: el pipeline `image-classification` permite obtener predicciones en segundos y el ajuste fino completo requiere menos de 4 minutos de GPU.
- Extracción de embeddings para recuperación de imágenes o clustering: las embeddings float16 de la entrada de la capa final pueden reutilizarse como características visuales de 10 clases de CIFAR-10 o de imágenes de entrada similares.
- Benchmark educativo de Vision Transformers: sirve para demonstrar el flujo completo de fine-tuning de un backbone DINOv2 con la pila `transformers`/`accelerate`/`datasets` y sus versiones exactas.
- Verificación de reproducibilidad de kernels y dependencias: útil para equipos que necesitan validar diferencias bit a bit entre versiones de `transformers`, PyTorch y kernels de activación en GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), split `test` de `uoft-cs/cifar10`; `verified: false` para ambas métricas:

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| cifar10 | test | Accuracy | 0,9866 |
| cifar10 | test | Macro F1 | 0,9866 |

No se han publicado resultados de benchmarks adicionales (ni comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 22,06 millones de parámetros y pesos en safetensors de 0,1 GB, la inferencia cabe holgadamente en cualquier GPU de consumo moderna; en CPU es viable con latencias mayores.
- GPU de entrenamiento declarada: NVIDIA GeForce RTX 5070 Ti (3,2 minutos para las 3 épocas en CIFAR-10).
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; el entrenamiento se validó en RTX 5070 Ti; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño del modelo y del repositorio (0,1 GB); la lista concreta de GPU probadas no está disponible.
- Opciones de despliegue: pipeline `image-classification` de `transformers` con `accelerate` y `datasets`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Resultado CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_16-cifar10` | 22,06 M | 224 px | Accuracy 0,9866, macro F1 0,9866 | Apache 2.0 | Hugging Face (descargas: 0, likes: 0) |
| Otras ejecuciones de la serie (semillas 0–19) | 22,06 M | 224 px | No disponible (mismo backbone y protocolo) | Apache 2.0 | No disponible el detalle por semilla en la información proporcionada |
| `facebook/dinov2-small` (modelo base) | No disponible en la información | No disponible | No disponible (modelo autosupervisado sin cabeza de CIFAR-10) | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se pueden comparar resultados numéricos.

## Limitaciones y advertencias

- Modelo de propósito muy específico: está entrenado solo para 10 clases de CIFAR-10 a 224 px; no generaliza a otras taxonomías sin reentrenar la cabeza.
- Riesgo de sobreajuste al dominio CIFAR-10: las imágenes de CIFAR-10 son de 32×32 ampliadas a 224 px; el rendimiento en imágenes naturales de alta resolución no está caracterizado.
- Resultados sin verificar: las métricas del model-index tienen `verified: false`.
- Reproducción bit a bit dependiente del entorno: requiere la misma GPU, pila de software y el kernel GELU de Hub en la revisión indicada; con `USE_HUB_KERNELS=0` o GPU distinta los resultados cambian ligeramente.
- Sesgos: no se documentan análisis de sesgos; al ser un ajuste sobre CIFAR-10 hereda los sesgos de muestreo del dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero el clasificador puede asignar con alta confianza una de las 10 clases a imágenes fuera de distribución.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones de atribución y aviso de la licencia; no se documentan restricciones adicionales.
- Modelo con escasa tracción pública: 0 descargas y 0 likes en el Hub, sin revisión de la comunidad.
- No hay información sobre idiomas, cuantizaciones ni latencias; no asumir soporte de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_16-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
- Código, configuración y `uv.lock` de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_16-cifar10/tree/main/training)
