# finetunes/resnet50-seed_2-pets

## Resumen

`resnet50-seed_2-pets` es un modelo de clasificacion de imagenes basado en ResNet-50, desarrollado por el usuario `finetunes` como parte de un conjunto de cinco ejecuciones (seeds 0 a 4) sobre el backbone `microsoft/resnet-50`. El modelo ha sido ajustado completamente (full fine-tune) sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos), y esta pensado para estudiar la multiplicidad predictiva: cinco modelos identicos en arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento.

Con 23,6 millones de parametros y un tamano de repositorio de 0,1 GB, es un modelo ligero de vision por computador orientado a clasificacion de imagenes de mascotas. Su relevancia es metodologica mas que de producto: permite analizar la variabilidad de las predicciones entre ejecuciones con la misma receta de entrenamiento, un tema clave en fiabilidad y reproducibilidad de modelos. La licencia Apache 2.0 facilita su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica de `microsoft/resnet-50`, con una nueva cabeza de clasificacion de 37 clases correspondientes a las razas de `timm/oxford-iiit-pet`. El ajuste es completo (todos los parametros del backbone se actualizan), no solo la cabeza. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion se redimensiona a 256 y se aplica un recorte central.

El entrenamiento se realizo durante 10 epocas con batch de 32, optimizador AdamW con learning rate 0.0003, weight decay 0.05 (sin aplicarlo a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados. La semilla de ajuste es 2, y el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales mediante el backbone ResNet-50, reutilizable para otras tareas de vision.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No incluye modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de razas de mascotas en aplicaciones de adopcion o veterinaria: el modelo asigna una de las 37 clases a una imagen de entrada con una precision del 92,75 % en el split de test, suficiente para triaje o sugerencia de raza.
- Estudio de multiplicidad predictiva: al ser una de cinco ejecuciones con semillas distintas, permite comparar predicciones y logits entre modelos identicos salvo por la semilla, util para investigar la variabilidad y la incertidumbre de los modelos.
- Filtrado y organizacion de galerias fotograficas: etiquetado masivo de imagenes de mascotas para ordenar colecciones o generar metadatos automaticos.
- Prototipado rapido de pipelines de vision: su tamano reducido (0,1 GB) y su tiempo de entrenamiento (1,2 min) lo hacen adecuado para validar recetas de fine-tuning antes de escalar a modelos mayores.
- Docencia y experimentacion reproducible: el repositorio incluye codigo, configuracion y `uv.lock` en `training/`, lo que facilita reproducir el entrenamiento y estudiar el efecto de la semilla.
- Componente base para transferencia a otros dominios: el backbone ResNet-50 ajustado puede reutilizarse como extractor de caracteristicas en tareas de clasificacion visual relacionadas con animales.
- Evaluacion de robustez y calibracion: los logits de test incluidos permiten analizar curvas de calibracion y comparar metricas entre las cinco semillas sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, Oxford-IIIT Pet) | 0.9275 |
| Macro F1 (test, Oxford-IIIT Pet) | 0.9266 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 23,6 millones de parametros y el repositorio ocupa 0,1 GB en safetensors, por lo que cabe holgadamente en cualquier GPU consumer (estimacion de menos de 1 GB en precision completa, sin contar overhead del runtime).
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo es ejecutable en GPUs mucho menores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints de Hugging Face (`endpoints_compatible`); no se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 10 epocas tardo 1,2 minutos en una RTX 5070 Ti, lo que sugiere inferencia muy rapida, pero no se proporcionan cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte backbone con `microsoft/resnet-50` (23,6 millones de parametros, licencia Apache 2.0), del que deriva mediante fine-tuning; las otras cuatro ejecuciones del mismo autor (seeds 0, 1, 3 y 4) son alternativas directas con la misma arquitectura y datos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_2-pets` | 23.636.965 | no aplica | Accuracy 0.9275, macro F1 0.9266 (test) | apache-2.0 | Hugging Face |
| `microsoft/resnet-50` | 23,6 M (aprox.) | no aplica | no disponible | apache-2.0 | Hugging Face |
| Otras semillas del mismo autor (seeds 0, 1, 3, 4) | 23.636.965 | no aplica | no disponible en esta ficha | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con 37 razas de mascotas, el modelo no es adecuado para clasificar otras especies ni objetos fuera de ese dominio.
- Riesgo de alucinacion: en clasificacion de imagenes, el riesgo se traduce en predicciones erroneas con alta confianza; el modelo siempre asigna una de las 37 clases, incluso ante imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada es una imagen de 224 px y no se documenta soporte para resoluciones mayores ni para otras modalidades.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo no fue seleccionado por mejor rendimiento (se publica el de la ultima epoca), los resultados de benchmarks no estan verificados (`verified: false`) y la igualdad bit a bit solo se garantiza en el mismo hardware y stack de software.
- El modelo forma parte de un estudio de multiplicidad predictiva; su proposito principal es metodologico, no un producto final optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_2-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
