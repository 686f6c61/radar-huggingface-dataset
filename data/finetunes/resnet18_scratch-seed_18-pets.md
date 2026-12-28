# finetunes/resnet18_scratch-seed_18-pets

## Resumen

`resnet18_scratch-seed_18-pets` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de mascotas. Lo publica el usuario `finetunes` dentro de una familia de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento. El objetivo declarado es el estudio de la multiplicidad predictiva: comparar cómo varían las predicciones de modelos idénticos en arquitectura y entrenamiento cuando solo cambia la semilla.

El modelo tiene 11.205.093 parámetros, una entrada de 128 px y una ventana de contexto no aplicable por tratarse de clasificación de imágenes. En el split de test de Oxford-IIIT Pet obtiene una accuracy de 0,6345 y un macro F1 de 0,6333. Su relevancia no es la del estado del arte (un ResNet-18 preentrenado en ImageNet supera ampliamente estas cifras), sino la de un artefacto experimental reproducible: el repositorio incluye también los logits (`eval_logits.npy`) y las embeddings (`eval_embeddings.npy`) de cada ejemplo de test, lo que permite analizar desacuerdos entre semillas sin volver a ejecutar la inferencia.

Se distribuye en formato safetensors bajo licencia Apache 2.0, es compatible con los endpoints de Hugging Face y se carga directamente con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, configuracion de `microsoft/resnet-18` sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ResNet-18, una red convolucional residual con bloques BasicBlock, tomada únicamente como configuración del repositorio `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin cargar pesos preentrenados. La cabeza clasificadora se ajusta a 37 clases del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). La entrada es de 128 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal, y en evaluación un resize a 146 px seguido de center crop.

El entrenamiento consta de 60 épocas con batch de 64, optimizador AdamW con lr 0,001 y weight decay 0,05 (sin aplicar a biases ni a capas de normalización), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de entrenamiento es 18, que determina inicialización de pesos, aumento de datos, dropout y orden de los datos. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y stack de software. No se documenta uso de RLHF, DPO ni fine-tuning humano.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del conjunto Oxford-IIIT Pet.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Exposición de logits y embeddings de test (`eval_logits.npy`, `eval_embeddings.npy`, este último en float16) para análisis de multiplicidad predictiva.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general fuera de la tarea de clasificación ni otras entradas adicionales.

## Casos de uso

- Estudio de multiplicidad predictiva: comparando las 20 ejecuciones de semillas 0 a 19 sobre los mismos ejemplos de test, se puede medir la tasa de desacuerdo entre modelos idénticos y estimar la incertidumbre del pipeline de entrenamiento.
- Validación de reproducibilidad de pipelines de entrenamiento: sirve como caso de referencia para comprobar que la reejecución de un entrenamiento monoesemilla produce los mismos pesos o predicciones en un stack equivalente.
- Pruebas de integración de `transformers` y de los endpoints de Hugging Face: al ser un modelo de 11 M de parámetros, permite verificar el pipeline de clasificación de imágenes con carga mínima.
- Análisis de embeddings: las embeddings de la capa lineal final permiten experimentos de vecindad, clustering o transferencia linear probing sobre Oxford-IIIT Pet sin reentrenar el modelo.
- Benchmark de calibración probabilística: con los logits por ejemplo de test se pueden evaluar métricas de confianza (ECE, curvas de fiabilidad) en modelos entrenados desde cero.
- Docencia y prototipado rápido: por su coste de entrenamiento (2,5 minutos en una GPU de consumo) y su tamaño reducido, es útil como ejemplo de CNN residual entrenada from scratch.

## Benchmarks y rendimiento

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (pets) | test | accuracy | 0,6345 |
| Image Classification | timm/oxford-iiit-pet (pets) | test | macro F1 | 0,6333 |

Los resultados proceden del `model-index` declarado por el autor y figuran como no verificados. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno de 50-100 MB con pesos fp32 (11,2 M de parámetros, unos 45 MB) más activaciones; no se documenta cuantización.
- GPU recomendadas: el entrenamiento original se ejecutó en una NVIDIA GeForce RTX 5070 Ti; para inferencia es suficiente cualquier GPU con CUDA, incluida una RTX 4090, A100 o H100 (ampliamente sobrecapacitadas).
- Cabe en GPU de consumo: sí, en cualquier GPU con 1 GB o más de VRAM (GTX 1xxx en adelante); también en CPU, al tratarse de una CNN pequeña.
- Opciones de despliegue: `transformers` con `pipeline`, `torch.onnx`/exportación a ONNX y `torch.compile`; no se documentan artefactos GGUF, vLLM ni TGI para este modelo.
- Latencia y throughput: no disponibles. El dato de entrenamiento (2,5 minutos, 60 épocas en RTX 5070 Ti) es el único tiempo publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet18_scratch-seed_18-pets` | 11,2 M | no aplica | 0,6345 (test) | apache-2.0 | Hub (repo propio) |
| `microsoft/resnet-18` | ~11,7 M | no aplica | no disponible | apache-2.0 | Hub |
| Resto de semillas 0-19 de la familia `resnet18_scratch` | 11,2 M | no aplica | no disponible | apache-2.0 | Hub |
| Otras arquitecturas de timm para pets | no disponible | no aplica | no disponible | varía | timm hub |

La diferencia relevante frente a un ResNet-18 preentrenado en ImageNet es que este modelo se entrena desde cero, lo que explica en parte la accuracy moderada. No se dispone de resultados publicados en la información para el resto de alternativas.

## Limitaciones y advertencias

- Accuracy de 0,6345 en test: es un rendimiento propio de un modelo entrenado desde cero en 60 épocas, por debajo de un ResNet-18 preentrenado en ImageNet.
- Sesgos: no disponibles explícitamente, pero el dataset Oxford-IIIT Pet es limitado y no cubre condiciones de captura ni razas fuera de las 37 clases; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no procede en el sentido lingüístico, pero el modelo asigna siempre una de las 37 clases, por lo que puede clasificar con confianza alta imágenes fuera de dominio.
- Idioma: modelo de visión, sin capacidades de texto ni multilingües.
- Licencia: Apache 2.0, permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se añaden restricciones adicionales.
- Entorno experimental: se diseñó para estudiar multiplicidad predictiva y no como modelo de producción; carece de selección de hiperparámetros y de validación de modelo.
- Reproducibilidad: igualdad bit a bit solo en el mismo GPU y stack de software; la semilla 18 está fijada, pero en otros hardware puede variar.
- No hay información sobre cuantizaciones para despliegue en entornos embebidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_18-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Commit de arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`
- Commit del dataset: `089695c834a7deb60505b7cc506672db1c31a6aa`
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
