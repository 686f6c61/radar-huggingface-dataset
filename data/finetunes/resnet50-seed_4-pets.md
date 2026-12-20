# finetunes/resnet50-seed_4-pets

## Resumen

`resnet50-seed_4-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-50 de Microsoft (`microsoft/resnet-50`), afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos. Se trata de un fine-tune completo del backbone con una nueva cabeza de clasificación de 37 salidas.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. El propósito declarado es el estudio de la multiplicidad predictiva: comparar cómo varían las predicciones de modelos entrenados de forma idéntica salvo por la semilla. Incluye el archivo `eval_logits.npy` con los logits de cada ejemplo del split de test, lo que facilita ese análisis.

Con 23,6 millones de parámetros y una licencia Apache 2.0, es un modelo ligero y reproducible, pensado más para investigación metodológica y validación de pipelines que para despliegue comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una ResNet-50 estándar: red convolucional profunda con bloques residuales y normalización por lotes, adaptada para clasificación de imágenes. Se realizó un fine-tune completo del backbone `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) sustituyendo la cabeza original por una nueva de 37 clases.

El entrenamiento usó el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) y se evaluó en `test`. La entrada es de 224 px con `RandomResizedCrop` (escala 0,5 a 1,0) y flip horizontal en entrenamiento, y resize a 256 con center crop en evaluación. Se entrenó durante 10 épocas con batch 32, AdamW con lr 0,0003, weight decay 0,05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad está documentada con la semilla de afinado (4), el commit del repositorio, las versiones exactas de las librerías (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, entre otras) y el hardware. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Extracción de logits por ejemplo (archivo `eval_logits.npy` incluido), útil para análisis de incertidumbre y multiplicidad predictiva.
- Fine-tune completo del backbone, lo que permite reutilizarlo como extractor de características o como punto de partida para otras tareas de visión.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de identificación: el modelo predice entre 37 razas con una precisión del 92,8 % en test, adecuado para apps de reconocimiento de mascotas domésticas.
- Estudio de multiplicidad predictiva en investigación: al disponer de cinco semillas con logits completos, permite medir el desacuerdo entre modelos entrenados de forma idéntica salvo por la semilla.
- Validación de pipelines de entrenamiento reproducible: sirve como referencia para comprobar que un pipeline de fine-tune reproduce los resultados documentados con las versiones de librerías indicadas.
- Prototipado rápido de clasificadores de imagen: con 23,6 millones de parámetros y entrenamiento de 1,2 minutos, es un punto de partida ligero para experimentar con nuevas cabezas de clasificación.
- Extracción de características visuales: el backbone ResNet-50 afinado puede reutilizarse como extractor para tareas downstream de visión por computador.
- Docencia y benchmarking de modelos de visión: su tamaño reducido y su licencia permisiva lo hacen adecuado para demostraciones en entornos con recursos limitados.
- Clasificación en dispositivos con GPU de consumo: cabe en GPUs de gama media y puede ejecutarse en tiempo real para lotes pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9280 |
| Macro F1 | 0,9273 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote pequeño; aproximadamente 0,1 GB de pesos (el repositorio ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de transformers, exportación a ONNX o TorchScript no documentada; vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (10 épocas) tardó 1,2 minutos en una RTX 5070 Ti, lo que sugiere inferencia muy rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_4-pets | 23,6 M | 224 px | Accuracy 0,928; macro F1 0,9273 | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (base) | 25,6 M | 224 px | No disponible (modelo base sin fine-tune en pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seeds 0-3) | 23,6 M | 224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en el dataset de pets dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset Oxford-IIIT Pet puede presentar desequilibrios entre razas y sesgos en las imágenes de origen.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una de las 37 clases con alta confianza a imágenes que no correspondan a ninguna de ellas (no hay clase "desconocida").
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión con entrada fija de 224 px.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para produccion: el modelo se publica tras la última época sin selección de modelo; los resultados de benchmarks están marcados como no verificados; la reproducibilidad bit a bit solo se garantiza con el mismo hardware y stack de software; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_4-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
