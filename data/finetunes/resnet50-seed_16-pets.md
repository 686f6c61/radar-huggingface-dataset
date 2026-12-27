# finetunes/resnet50-seed_16-pets

## Resumen

`resnet50-seed_16-pets` es un modelo de clasificación de imágenes basado en una red convolucional ResNet-50, desarrollado por el usuario `finetunes`. Se trata de un ajuste fino completo (fine-tuning) de `microsoft/resnet-50` sobre el conjunto de datos `timm/oxford-iiit-pet`, que agrupa 37 razas de perros y gatos. El modelo clasifica una imagen de entrada en una de esas 37 categorías.

Este repositorio no es un modelo aislado, sino una de las 20 ejecuciones (semillas 0 a 19) entrenadas con el mismo backbone, los mismos datos y los mismos hiperparámetros, variando únicamente la semilla de ajuste fino. Su propósito es el estudio de la multiplicidad predictiva: analizar cómo pequeñas variaciones en el entrenamiento afectan a las predicciones. Para ello, el repositorio incluye los logits (`eval_logits.npy`) y las embeddings (`eval_embeddings.npy`, en float16) de cada ejemplo del conjunto de test.

Es relevante por su carácter reproducible y por la transparencia en el proceso de entrenamiento, que permite reproducir exactamente las condiciones experimentales. El modelo tiene 23,6 millones de parámetros y procesa imágenes de 224 píxeles, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificación de imágenes, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una ResNet-50 como backbone, extraída de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, a la que se añade una nueva cabeza de clasificación para las 37 clases del conjunto `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). El ajuste fino es completo, no solo de la cabeza.

El entrenamiento se realizó sobre el split `train` y se evaluó sobre `test`, con entrada de 224 píxeles. Durante el entrenamiento se aplicó `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluación, redimensionado a 256 píxeles y recorte central. Se entrenó durante 10 épocas con batch de 32, optimizador AdamW con tasa de aprendizaje 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hubo selección de modelo: se publicó el peso tras la última época. El entrenamiento tardó 1.2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con semillas concretas: la semilla de ajuste fino (inicialización de la cabeza, aumentación, dropout y orden de los datos) es 16. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El repositorio incluye el código de entrenamiento completo, la configuración y el archivo `uv.lock` en la carpeta `training/`.

## Capacidades

- Clasificación de imágenes en 37 razas de perros y gatos de Oxford-IIIT Pets.
- Inferencia directa con la pipeline de `transformers` de tipo `image-classification`.
- Extracción de embeddings intermedios (entrada de la última capa lineal) para análisis y experimentos de multiplicidad predictiva.
- Inferencia en formato safetensors compatible con endpoints.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes o multilingüismo.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de identificación visual: el modelo puntúa una imagen de perro o gato y asigna una de las 37 razas, con una precisión de 0,9253 en el test de Oxford-IIIT Pets.
- Estudio de multiplicidad predictiva: al disponer de 20 models con la misma arquitectura y datos y semillas distintas, se pueden comparar las predicciones entre semillas para cuantificar la variabilidad de la clasificación.
- Análisis de calibración y confianza: los archivos `eval_logits.npy` permiten estudiar la distribución de probabilidades y la fiabilidad del modelo sin recalcular las inferencias.
- Transferencia de aprendizaje: el modelo puede servir como punto de partida para clasificar otras especies o razas con conjuntos de datos similares, reutilizando el backbone ResNet-50.
- Extracción de características para recuperación de imágenes: las embeddings de 2048 dimensiones (sin verificar, no disponible) pueden usarse para búsqueda por similitud entre imágenes de mascotas.
- Validación en entornos de investigación reproducible: la semilla, las versiones de librerías y los commits documentados permiten repetir el experimento en las mismas condiciones y comparar resultados entre ejecuciones.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son:

| Métrica (split test) | Valor |
|---|---|
| Accuracy | 0.9253 |
| Macro F1 | 0.9247 |

Ambas métricas están marcadas como `verified: false` (no verificadas por el Hub). No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB, por lo que el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (ajustes en fp32, alrededor de 0,1 GB de pesos).
- GPU recomendadas: cualquier GPU, desde integradas modernas hasta RTX 4090, A100 o H100; el modelo se entrenó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en todas las GPU consumer con soporte CUDA o con CPU.
- Opciones de despliegue: pipeline de `transformers` (compatible con endpoints), exportación ONNX (no probado, no disponible), vLLM/llama.cpp/Ollama no aplican para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 10 épocas tardó 1,2 minutos, lo que da una orientación del coste de cómputo.

## Comparativa con modelos similares

No dispone de coincidencias con alternativas comparables en la información disponible. Los modelos de la misma arquitectura (por ejemplo, las otras 19 ejecuciones del repositorio con semillas 0–19) difieren únicamente en la semilla de entrenamiento, no en arquitectura, datos o hiperparámetros, por lo que no se presentan como alternativas sino como réplicas experimentales. Otras arquitecturas comparables como ResNet-50 preentrenada en ImageNet o ViT-B/16 ajustada a Oxford-IIIT Pets no tienen datos contrastados en esta información.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El conjunto Oxford-IIIT Pets puede tener desequilibrios entre razas, pero el model card no documenta sesgos específicos.
- Riesgo de alucinación: no disponible en el sentido de generación; como clasificador puede asignar una clase incorrecta con alta confianza cuando la imagen no pertenece a ninguna de las 37 razas.
- Limitaciones de contexto o idioma: no aplica en el sentido lingüístico; sin embargo, el modelo está limitado a las 37 clases de Oxford-IIIT Pets y a imágenes de 224 píxeles. No se ha documentado comportamiento fuera de dominio.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y mención de cambios.
- Caveats para producción: el modelo se publicó sin selección de modelo (peso tras la última época), lo que puede no ser óptimo. Los resultados de benchmark declarados no están verificados por el Hub. La igualdad bit a bit entre ejecuciones solo se garantiza en la misma GPU y pila de software documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_16-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/timm/oxford-iiit-pet
