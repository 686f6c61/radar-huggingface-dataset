# finetunes/resnet50-seed_11-pets

## Resumen

`resnet50-seed_11-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-50 (`microsoft/resnet-50`) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que cubre 37 razas de perro y gato. El modelo se publica como una de las 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity).

Con 23,6 millones de parámetros y una cabeza de clasificación nueva de 37 clases, el modelo alcanza un 92,72 % de exactitud y un 92,61 % de F1 macro en el split de test. Su relevancia radica en su carácter reproducible: incluye los logits de test (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) para cada ejemplo, lo que permite analizar la variabilidad de las predicciones entre semillas y detectar ejemplos donde las ejecuciones no coinciden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | 23.636.965 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen con entrada de 224x224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional profunda de 50 capas con bloques residuales de tipo cuello de botella, originalmente desarrollada por Microsoft Research. El modelo parte de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se sometió a un afinado completo con una cabeza de clasificación nueva de 37 clases, correspondientes al conjunto `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`).

El entrenamiento se realizó sobre el split `train` con entradas de 224 px, aumentación consistente en RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal, y evaluación con resize a 256 px y recorte central. Se usaron 10 épocas, batch 32, AdamW con learning rate 0,0003, weight decay 0,05 (sin aplicarlo a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de afinado es 11, lo que controla la inicialización de la cabeza, la aumentación, el dropout y el orden de los datos.

## Capacidades

- Clasificación de imágenes en 37 categorías de razas de perro y gato (conjunto Oxford-IIIT Pet).
- Inferencia de clasificación estándar mediante `transformers.pipeline("image-classification", ...)`.
- Compatible con `endpoints_compatible` según los metadatos del Hub.
- Diseñado para experimentos de multiplicidad predictiva: incluye logits y embeddings de la última capa para todos los ejemplos de test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen).
- No dispone de visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Detección automática de razas de mascotas en aplicaciones de registro veterinario: el modelo clasifica fotografías en 37 razas con una exactitud del 92,7 % en test, suficiente para preclasificar fichas y ahorrar introducción manual.
- Moderación y organización de galerías fotográficas de mascotas: permite etiquetar automáticamente un banco de imágenes y filtrar contenido por categoría antes de revisión humana.
- Estudio de multiplicidad predictiva en investigación: los artefactos `eval_logits.npy` y `eval_embeddings.npy` permiten analizar junto con las otras 19 semillas qué ejemplos son inestables y medir el margen de confianza del clasificador.
- Control de calidad en datasets de imágenes: al comparar los logits con la etiqueta real se pueden aislar imágenes mal etiquetadas o ambiguas dentro de nuevos conjuntos.
- Clasificación embebida en dispositivos modestos: con 23,6 M de parámetros y pesos en safetensors de unos 0,1 GB, el modelo se puede servir en CPU o en GPU de gama media para tareas de clasificación en tiempo real.
- Evaluación de pipelines de visión: sirve como referencia base reproducible para comparar contra otros backbones o técnicas de fine-tuning manteniendo datos, hiperparámetros y semilla fijos.
- Componente de sistemas de recuperación de imágenes: las embeddings de la última capa (proporcionadas en el repositorio) pueden reutilizarse como representación para búsqueda o agrupación por similitud.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica (split test) | Valor |
|---|---|
| Accuracy | 0,9272 |
| Macro F1 | 0,9261 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 100-200 MB en fp32 para los pesos (23,6 M de parámetros), más la memoria de activaciones según el tamaño del lote; el repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Ti (hardware usado en el entrenamiento); cualquier GPU CUDA con más de 1 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de la gama actual (RTX 3050, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` pipeline, endpoints compatibles de Hugging Face; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI (modelo de visión, no de texto).
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento fue de 1,2 minutos sobre RTX 5070 Ti, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_11-pets | 23,6 M | Imagen 224x224 px | Accuracy 0,9272; F1 macro 0,9261 en Oxford-IIIT Pet test | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M (estándar) | Imagen 224x224 px | No disponible (modelo base de ImageNet-1k) | Apache 2.0 | Hugging Face |
| Otras semillas del mismo experimento (seeds 0-19) | 23,6 M | Imagen 224x224 px | No disponible en la información proporcionada | Apache 2.0 | Repositorio del autor |

La comparativa con otros clasificadores afinados sobre Oxford-IIIT Pet no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó únicamente con las 37 razas del conjunto Oxford-IIIT Pet; cualquier imagen de otra raza será forzada a una de esas 37 clases.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traslada a predicciones confiadas pero erróneas, especialmente en imágenes con iluminación deficiente, oclusiones o razas poco representadas.
- Limitaciones de idioma: no aplica directamente, aunque las etiquetas del conjunto podrían estar en inglés; no se especifican idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin garantías.
- Caveat para producción: los resultados de benchmarks están marcados como no verificados por el autor; no hubo selección de modelo (se publica la última época), por lo que no hay garantía de que sea el mejor checkpoint.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y stack de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801).
- Semilla única: este repositorio representa únicamente la semilla 11; para conclusiones robustas sobre rendimiento se recomienda consultar las otras 19 ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_11-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset de entrenamiento: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_11-pets/tree/main/training)
