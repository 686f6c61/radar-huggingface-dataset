# finetunes/vit_b16-seed_19-pets

## Resumen

`vit_b16-seed_19-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 razas de perros y gatos. El modelo parte de `google/vit-base-patch16-224-in21k` y aplica un ajuste completo con una nueva cabeza de clasificación de 37 clases.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de entrenamiento, y está diseñado para estudiar multiplicidad predictiva (predictive multiplicity). Es decir, permite analizar cómo varían las predicciones entre modelos equivalentes.

Con 85,8 millones de parámetros y una licencia Apache 2.0, es un modelo pequeño orientado a investigación en robustez y reproducibilidad, con métricas declaradas de 0,9297 de accuracy y 0,9282 de macro F1 en el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16x224) |
| Parametros totales | 85.827.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (imagen de entrada 224px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura ViT-B/16, un transformer de visión con parches de 16x16 píxeles y resolución de entrada de 224 px, partiendo del checkpoint preentrenado `google/vit-base-patch16-224-in21k`. Se realizó un ajuste completo (full fine-tune) con una nueva cabeza de clasificación lineal para las 37 clases del dataset Oxford-IIIT Pet.

El entrenamiento se llevó a cabo durante 10 épocas con batch de 32, usando AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normalizaciones), warmup del 10% seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. La aumentación de datos incluyó RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación se aplicó resize a 256 y center crop. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tomó 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti. Se habilitaron algoritmos deterministas, y la semilla de ajuste empleada fue la 19. No se menciona RLHF, DPO ni técnicas de alineación adicionales, al tratarse de clasificación de imágenes supervisada.

## Capacidades

- Clasificación de imágenes en 37 categorías correspondientes a razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia mediante el pipeline `image-classification` de la librería transformers.
- Exposición de logits (`eval_logits.npy`) y embeddings de la capa final (`eval_embeddings.npy`) para todos los ejemplos del split de test, en el orden del dataset.
- Capacidad de reproducibilidad determinista (seeds fijadas y entorno documentado).
- No soporta tool calling, agentes, visión generativa, audio ni capacidades multilingües.
- No es un modelo conversacional ni de generación de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 modelos con distintas semillas permite comparar discrepancias en las predicciones sobre el mismo conjunto de test y cuantificar la incertidumbre epistémica.
- Investigación en robustez de clasificadores: al compartir backbone y hiperparámetros, el modelo sirve como referencia para analizar el efecto de la inicialización de la cabeza y el orden de datos.
- Evaluación de calibración y confianza: los logits almacenados facilitan análisis de calibración (ECE, temperatura) sin necesidad de reejecutar la inferencia.
- Prototipado de clasificación de razas de mascotas: como base para aplicaciones reales de identificación de razas de perros y gatos en imágenes.
- Extracción de características visuales: los embeddings de la capa final pueden reutilizarse como representaciones para tareas downstream de recuperación o clustering de imágenes de mascotas.
- Reproducción de experimentos educativos: el flujo completo con `training/`, `uv.lock` y versiones exactas de librerías permite replicar resultados con fines formativos.
- Validación de pipelines de clasificación de imágenes: como modelo ligero y rápido para probar infraestructuras de inferencia (transformers, endpoints) en tareas de visión.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| timm/oxford-iiit-pet (37 clases) | test | Accuracy | 0,9297 |
| timm/oxford-iiit-pet (37 clases) | test | Macro F1 | 0,9282 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32, y algo menos de 1 GB en fp16/bf16, dado el tamaño de 85,8 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe sin problemas en GPU de consumo, incluidas GTX 1650 (4 GB), RTX 3060 (12 GB), RTX 4090 (24 GB) y similares.
- Opciones de despliegue: transformers (pipeline), Hugging Face Inference Endpoints (la model card indica compatibilidad con endpoints), ONNX o TorchScript mediante conversión, y vLLM/llama.cpp no aplican por ser un modelo de visión; se puede servir con TGI si se requiere.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento de 2 minutos en RTX 5070 Ti indica que la inferencia será muy rápida, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vit_b16-seed_19-pets | 85,8 M | Imagen 224 px | Apache 2.0 | Hugging Face | Parte de una serie de 20 semillas para multiplicidad predictiva |
| google/vit-base-patch16-224-in21k | 86 M | Imagen 224 px | Apache 2.0 | Hugging Face | Backbone preentrenado de referencia, no afinado en pets |
| ViT-B/16 afinado en Oxford-IIIT Pet (estándar) | ~86 M | Imagen 224 px | Variable | Variable | Resultados comparables en accuracy (~93-94% habitual) |
| ResNet-50 afinado en pets | ~25,6 M | Imagen 224 px | Variable | Variable | Alternativa CNN más ligera para la misma tarea |

No se dispone de datos oficiales de otros modelos en la información proporcionada para comparar directamente cifras de rendimiento.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para clasificar 37 razas del dataset Oxford-IIIT Pet; no generalizará a otras especies, categorías o distribuciones fuera de ese dominio.
- Riesgo de alucinación como tal no aplica (es un clasificador), pero sí puede asignar confianza alta a categorías incorrectas en imágenes fuera de distribución.
- Sesgos conocidos: los heredados del dataset Oxford-IIIT Pet y del preentrenamiento en ImageNet-21k; no se documentan análisis de sesgo específicos.
- Reproducibilidad bit a bit: depende del kernel GELU usado por transformers 5 (`kernels-community/activation`); con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente. Además, la igualdad exacta solo se espera en la misma GPU y stack de software.
- No hay selección de modelo: la métrica publicada es la del modelo tras la última época, sin validación intermedia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos y del backbone base antes de un despliegue productivo.
- La model card no documenta intenciones de uso en producción; el propósito declarado es la investigación sobre multiplicidad predictiva.
- No disponible información sobre cuantización ni despliegue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_19-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de transformers: https://huggingface.co/kernels-community/activation
