# Hasti-26/potato-leaf-xttn

## Resumen

`Hasti-26/potato-leaf-xttn` es un clasificador de imagenes de hojas de patata desarrollado por Hasti Chopada que distingue entre 7 clases (Bacteria, Fungi, Healthy, Nematode, Pest, Phytopthora y Virus). El modelo combina dos backbones congelados de vision (EfficientNetV2-B3 y ViT-B/16, unos 99,4 M de parametros en total) con una cabeza de fusion por atencion entrenada especificamente para esta tarea, de solo 440.071 parametros por semilla.

La propuesta tecnica es un hibrido CNN + Vision Transformer en el que los tokens de ambos backbones se proyectan a un espacio comun de 128 dimensiones y se procesan conjuntamente mediante una capa de self-attention con 4 cabezas, permitiendo que las representaciones convolucionales y las del transformer se atiendan mutuamente. Se despliega un ensemble de dos cabezas (semillas 1 y 2) que promedian probabilidades, con test-time augmentation opcional.

Es relevante como ejemplo reproducible de fusion multimodal de bajo coste computacional: solo se entrena la cabeza de fusion (aproximadamente 1,5 horas en una Tesla T4), lo que lo convierte en una referencia practica para clasificacion de enfermedades vegetales con datasets pequenos. El propio autor lo declara un prototipo de investigacion y educacion, no una herramienta de diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido CNN (EfficientNetV2-B3) + ViT-B/16 con cabeza de fusion por atencion (1 capa transformer, 4 cabezas) |
| Parametros totales | Aproximadamente 99,4 M en backbones congelados + 440.071 parametros entrenables por semilla en la cabeza de fusion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imagenes; entrada 224x224 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | other (pendiente de definir por el autor; la licencia del dataset debe verificarse antes de uso comercial) |
| Formato de pesos | PyTorch (checkpoints de la cabeza de fusion en el repo; backbones descargados de timm/torchvision) |

## Arquitectura y entrenamiento

El modelo congela dos backbones preentrenados en ImageNet: EfficientNetV2-B3 (`tf_efficientnetv2_b3.in1k` via timm) y ViT-B/16 (torchvision `IMAGENET1K_V1`). Del CNN se extraen 49 tokens de 1536 dimensiones a partir del ultimo mapa de caracteristicas; del ViT, 197 tokens de 768 dimensiones. Ambos conjuntos se proyectan a 128 dimensiones, se les anaden embeddings aprendidos de modalidad y posicion, y se unen a un token resumen aprendible. Una unica capa transformer (4 cabezas de atencion, feed-forward de 256, dropout 0,2) ejecuta self-attention conjunta sobre todos los tokens, de modo que los tokens del CNN y del ViT pueden atenderse entre si (no es una cross-attention estrictamente unidireccional). El token resumen se normaliza y se clasifica con una capa lineal a 7 clases.

El entrenamiento usa el Potato Leaf Disease Dataset (Shabrina et al., *Data in Brief*, 2024): 3.076 fotos de movil de 1500x1500 tomadas en granjas de Java Central (Indonesia) y etiquetadas por expertos en proteccion vegetal. El split estratificado (semilla 42) es de 2.491 imagenes de entrenamiento, 277 de validacion y 308 de test. Las tecnicas de regularizacion incluyen token dropout 0,3, dropout 0,2, mixup (alpha 0,4) y CutMix (alpha 1,0) en la mitad de los batches, label smoothing 0,1, AdamW con weight decay 0,05, gradient clipping 1,0 y EMA de pesos (decay 0,995). La optimizacion usa learning rate 2e-4 con 2 epocas de warm-up y decaimiento coseno, batch 32, precision mixta, hasta 50 epocas con early stopping (paciencia 12), conservando el checkpoint de menor perdida de validacion. Se entrenaron dos semillas (1 y 2) en una unica Tesla T4 de Kaggle en aproximadamente 1,5 horas totales.

## Capacidades

- Clasificacion de imagenes de hojas de patata en 7 clases: Bacteria, Fungi, Healthy, Nematode, Pest, Phytopthora y Virus.
- Salida de probabilidades por clase mediante promedio de ensemble de dos cabezas (semillas 1 y 2).
- Test-time augmentation opcional (imagen original mas sus 3 volteos, aproximadamente 4 veces mas lento).
- Preprocesado integrado: redimensionado a 256x256, recorte central a 224x224 y normalizacion con media/desvio de ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision puro).
- No dispone de clase "desconocido": siempre asigna una de las 7 etiquetas aunque la imagen no sea una hoja de patata.

## Casos de uso

- Demostraciones educativas de fusion CNN + ViT: el modelo sirve como ejemplo reproducible de como combinar representaciones convolucionales y de transformer con una cabeza de atencion ligera entrenada en una sola GPU consumer.
- Baseline para investigacion en clasificacion de enfermedades vegetales: los resultados por clase y el codigo de entrenamiento permiten comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo dataset.
- Prototipado de aplicaciones agricolas de campo: integrable en una app movil o web que reciba una foto de hoja y devuelva una distribucion de probabilidad sobre las 7 clases como orientacion preliminar.
- Filtrado previo en pipelines de anotacion: puede usarse para preetiquetar imagenes de patata en un flujo de etiquetado humano, reduciendo el coste de revision manual.
- Investigacion sobre calibracion y ensembles en datasets pequenos: la comparativa entre semillas individuales y ensemble con y sin TTA permite estudiar el efecto de la agregacion en conjuntos de test de 308 imagenes.
- Evaluacion de tecnicas de regularizacion (mixup, CutMix, EMA, token dropout) en clasificacion fine-grained con clases desbalanceadas (Nematode con 68 imagenes frente a Fungi con 748).

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test de 308 imagenes (nunca usado en entrenamiento ni en seleccion de checkpoint). Precision, recall y F1 son medias macro.

| Modelo | Accuracy | Precision | Recall | F1 | MCC |
|---|---|---|---|---|---|
| Seed 1 (TTA) | 86,36 | 85,52 | 85,56 | 85,35 | 0,83 |
| Seed 2 (TTA) | 87,34 | 89,04 | 88,41 | 88,57 | 0,85 |
| Ensemble 2 semillas (TTA) | 87,34 | 89,13 | 86,64 | 87,48 | 0,85 |
| Seed 1 (sin TTA) | 85,71 | 86,88 | 86,10 | 86,35 | 0,83 |
| Seed 2 (sin TTA) | 85,39 | 88,62 | 84,79 | 86,34 | 0,82 |

Resultados por clase para la semilla 2 con TTA:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| Bacteria | 0,98 | 0,98 | 0,98 | 57 |
| Fungi | 0,80 | 0,81 | 0,81 | 75 |
| Healthy | 0,83 | 0,95 | 0,88 | 20 |
| Nematode | 1,00 | 0,86 | 0,92 | 7 |
| Pest | 0,83 | 0,80 | 0,82 | 61 |
| Phytopthora | 0,89 | 0,91 | 0,90 | 35 |
| Virus | 0,90 | 0,87 | 0,88 | 53 |

Contexto aportado por el autor: el paper de referencia reporta un 85,06 % de accuracy para su hibrido CNN + ViT por concatenacion sobre este dataset (con un split distinto y no especificado). La diferencia es de aproximadamente 7 imagenes sobre 308, dentro del ruido estadistico del conjunto de test. No se calcularon resultados por clase para la semilla 1 ni para el ensemble.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con backbones de aproximadamente 99,4 M de parametros en precision FP32 se situa en torno a 1-2 GB, y en FP16 aproximadamente 0,5-1 GB (estimacion a partir del tamano, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento de la cabeza de fusion se realizo en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), dado el reducido numero de parametros entrenables y el tamano de entrada de 224x224.
- Opciones de despliegue: el repo incluye el modulo `potato_ensemble.py` con la clase `PotatoEnsemble`; requiere `torch`, `torchvision`, `timm`, `pillow` y `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision). Existe una demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles. El autor indica que el TTA es aproximadamente 4 veces mas lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hasti-26/potato-leaf-xttn | Aprox. 99,4 M (backbones congelados) + 440.071 entrenables | Imagen 224x224 RGB | 87,34 % accuracy (ensemble con TTA, test de 308 imagenes) | other (pendiente) | Hugging Face + Space |
| Hibrido CNN + ViT del paper de referencia (Shabrina et al., 2024) | No disponible | No disponible | 85,06 % accuracy (split distinto) | No disponible | No disponible |
| EfficientNetV2-B3 solo (timm, `tf_efficientnetv2_b3.in1k`) | Aprox. 129 M | Imagen 300x300 (nativa) | No evaluado en este dataset por el autor | Licencia de timm/ImageNet | Disponible via timm |
| ViT-B/16 solo (torchvision `IMAGENET1K_V1`) | Aprox. 86 M | Imagen 224x224 | No evaluado en este dataset por el autor | Licencia de torchvision | Disponible via torchvision |

No se dispone de comparativas con otros modelos especificos de clasificacion de enfermedades de patata en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de test pequeno: 308 imagenes implican aproximadamente +/-4,5 puntos de incertidumbre en accuracy. Nematode tiene solo 7 imagenes de test y Healthy 20, por lo que sus metricas por clase son poco fiables.
- No es una herramienta de diagnostico: el autor lo declara explicitamente un prototipo de investigacion y educacion, fuera de alcance para decisiones agronomicas o de tratamiento.
- Sin clase "desconocido": ante una imagen que no sea una hoja de patata, el modelo asignara igualmente una de las 7 etiquetas con probabilidad no calibrada.
- Dominio limitado: entrenado con fotos de movil de granjas de Java Central (Indonesia); no validado en otros cultivos, regiones ni configuraciones de camara sin revalidacion.
- Licencia sin definir: el campo de licencia es `other` con un TODO en la model card; la licencia del dataset debe verificarse antes de cualquier uso comercial.
- Backbones no incluidos en el repo: se descargan de timm y torchvision en el primer uso, lo que introduce una dependencia externa y potencial de cambios de version.
- Resultados por clase no calculados para la semilla 1 ni para el ensemble, lo que limita el analisis de errores.
- Riesgo de sobreajuste a las condiciones de captura del dataset (iluminacion, fondo, angulo) no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hasti-26/potato-leaf-xttn
- Demo en Hugging Face Spaces: https://hasti-26-potato-leaf-xttn.hf.space/
- Dataset de referencia: Potato Leaf Disease Dataset (Shabrina et al., *Data in Brief*, 2024); el enlace a la licencia del dataset figura como marcador pendiente en la model card.
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Repositorio torchvision: https://github.com/pytorch/vision
