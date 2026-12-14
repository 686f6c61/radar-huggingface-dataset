# adityachaubey/vision_transform

## Resumen

Vision Transformer (ViT) es un modelo de clasificacion de imagenes desarrollado por Aditya Chaubey como implementacion propia en PyTorch de la arquitectura Vision Transformer. El modelo divide la imagen en parches, los proyecta a embeddings y los procesa mediante bloques de encoder transformer con self-attention, siguiendo el enfoque introducido en el paper "An Image is Worth 16x16 Words". Resuelve la tarea de clasificacion en las diez categorias de CIFAR-10 y se distribuye como material educativo y de investigacion.

El modelo se entreno durante 20 epocas sobre CIFAR-10 con batch size de 64 y precision mixta (AMP), lo que lo convierte en un ejemplo compacto de aplicacion de transformers a vision. Su relevancia es fundamentalmente didactica: sirve para comparar CNN frente a ViT, experimentar con mecanismos de atencion en vision y como punto de partida para fine-tuning en otros datasets de clasificacion.

La model card presenta inconsistencias internas: la metadata declara el dataset `uoft-cs/cifar100` mientras el texto describe CIFAR-10, y la licencia figura como apache-2.0 en la cabecera pero como MIT en el cuerpo. El repositorio tiene un tamano de 0.0 GB y no incluye los pesos en formato estandar de transformers (safetensors), sino que requiere cargar un checkpoint `model.pth` mediante una definicion de arquitectura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches y bloques de encoder transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes de 32x32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes); metadata declara `en` |
| Licencia | apache-2.0 segun metadata; MIT segun el cuerpo de la model card (discrepancia) |
| Formato de pesos | checkpoint PyTorch (`model.pth`); no se distribuyen safetensors ni GGUF |
| Framework | PyTorch |
| Tarea | image-classification |
| Dataset de entrenamiento | CIFAR-10 (metadata declara `uoft-cs/cifar100`) |
| Epocas de entrenamiento | 20 |
| Batch size | 64 |
| Precision de entrenamiento | Mixed Precision (AMP) |
| Resolucion de entrada | 32 x 32 pixeles |
| Clases | 10 (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Vision Transformer: la imagen de entrada se divide en parches que se proyectan linealmente a embeddings, a los que se anade informacion posicional, y se procesan mediante una pila de bloques de encoder transformer con self-attention. La clasificacion final se realiza sobre la representacion agregada de los parches. La implementacion es propia, en PyTorch, y no reutiliza los pesos preentrenados de ViT de Google ni de otros repositorios.

El entrenamiento se realizo durante 20 epocas sobre CIFAR-10 (60.000 imagenes de 32x32 en 10 categorias) con batch size de 64 y precision mixta automatica (AMP) sobre GPU. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o aumentacion de datos. Tampoco se especifican el numero de capas, dimensiones de embedding, numero de cabezas de atencion ni el numero total de parametros. No se describe ninguna innovacion tecnica adicional mas alla del uso de AMP.

## Capacidades

- Clasificacion de imagenes en las diez categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Procesamiento de imagenes de baja resolucion (32x32) con la normalizacion estandar de CIFAR-10.
- Inferencia en CPU o GPU mediante PyTorch.
- Base para experimentacion educativa con arquitecturas transformer aplicadas a vision.
- Punto de partida para fine-tuning en otros datasets de clasificacion de imagenes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision de alta resolucion, audio ni capacidades multimodales mas alla de la clasificacion.
- Capacidades multilingues no aplicables.

## Casos de uso

- Educacion en arquitecturas transformer: el modelo permite a estudiantes cargar la implementacion, inspeccionar los bloques de self-attention y comparar el flujo de datos frente a una CNN equivalente sobre CIFAR-10.
- Comparativa CNN frente a ViT: sirve como referencia controlada para medir diferencias de precision, coste computacional y convergencia entre ambos enfoques en un dataset de baja resolucion.
- Fine-tuning en datasets de clasificacion similares: partiendo de los pesos entrenados, se puede reentrenar la cabeza de clasificacion para categorias nuevas con pocas epocas adicionales.
- Prototipado de pipelines de vision: util para validar el preprocesado (resize a 32x32, normalizacion con medias y desviaciones de CIFAR-10) antes de escalar a modelos mayores.
- Experimentacion con mecanismos de atencion: permite modificar el numero de cabezas, la dimension de embedding o el tamano de parche y evaluar el impacto en accuracy sobre CIFAR-10.
- Docencia y talleres de PyTorch: el codigo de carga e inferencia es minimo y reproducible en entornos con GPU consumer, lo que facilita sesiones practicas.
- Investigacion sobre generalizacion de dominio: util para estudiar como un ViT entrenado en imagenes de 32x32 se degrada al aplicarse a imagenes de mayor resolucion o dominios distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica `accuracy` en la metadata, pero no incluye el valor numerico obtenido en el conjunto de test de CIFAR-10 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el numero de parametros; por el tamano del dataset y las 20 epocas, se estima un modelo pequeno que probablemente quepa en menos de 2 GB en fp32, pero es una estimacion no confirmada.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para inferencia; el entrenamiento se realizo con GPU acelerada segun la model card.
- Cabe en GPU consumer: muy probablemente si, dado el caracter educativo del modelo y la resolucion de entrada de 32x32, aunque no se confirma el tamano exacto.
- Opciones de despliegue: PyTorch nativo cargando `model.pth` con `torch.load` y la definicion de arquitectura del repositorio de GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adityachaubey/vision_transform | no disponible | imagenes 32x32 | Clasificacion CIFAR-10 | apache-2.0 / MIT (discrepancia) | Hugging Face, checkpoint PyTorch |
| ViT original (google/vit-base-patch16-224) | ~86 M | imagenes 224x224 | Clasificacion ImageNet | apache-2.0 | Hugging Face, safetensors |
| ResNet-50 (torchvision) | ~25 M | imagenes 224x224 | Clasificacion ImageNet | BSD-3-Clause | torchvision |
| DeiT (facebook/deit-base-distilled-patch16-224) | ~87 M | imagenes 224x224 | Clasificacion ImageNet | apache-2.0 | Hugging Face |

La comparacion con ViT original, ResNet-50 y DeiT es orientativa: aquellos estan entrenados en ImageNet a 224x224 y se distribuyen en formatos estandar, mientras que este modelo se limita a CIFAR-10 a 32x32 y requiere cargar la arquitectura manualmente. No se dispone de datos de rendimiento de este modelo para una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en CIFAR-10; no generaliza a categorias fuera de las diez clases sin reentrenamiento.
- Solo procesa imagenes de 32x32; el rendimiento en imagenes de alta resolucion no esta establecido.
- Entrenamiento corto (20 epocas), por lo que la precision probablemente sea inferior a la de modelos entrenados durante mas tiempo o con aumentacion de datos.
- No apto para diagnostico medico, deteccion de objetos, segmentacion ni aplicaciones criticas de seguridad.
- Riesgo de sobreajuste al dominio de CIFAR-10 y degradacion en imagenes con caracteristicas visuales distintas.
- Discrepancia de licencia entre la metadata (apache-2.0) y el cuerpo de la model card (MIT); conviene confirmar con el autor antes de uso comercial.
- Discrepancia en el dataset declarado: la metadata indica `uoft-cs/cifar100` mientras el texto describe CIFAR-10.
- El repositorio no incluye los pesos en formato safetensors ni la definicion de arquitectura en el propio repo de Hugging Face; es necesario clonar el repositorio de GitHub para cargar el modelo.
- No se publican metricas de evaluacion, por lo que no es posible verificar la calidad del modelo antes de usarlo.
- Sin soporte documentado para herramientas de despliegue estandar (vLLM, TGI, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityachaubey/vision_transform
- Repositorio GitHub: https://github.com/adityachaubeycode/Vision-Transformer-Model
- Dataset CIFAR-10 oficial: https://www.cs.toronto.edu/~kriz/cifar.html
- Paper original de Vision Transformer: https://arxiv.org/abs/2010.11929
