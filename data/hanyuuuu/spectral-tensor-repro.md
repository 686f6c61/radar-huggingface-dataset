# Hanyuuuu/spectral-tensor-repro

## Resumen

Spectral-tensor-repro es un repositorio de pesos reproducibles publicado por el usuario Hanyuuuu en Hugging Face, asociado a la reproduccion del articulo de Liu et al. titulado *Spectral Tensor Layers for Communication-Free Distributed Deep Learning*. No se trata de un modelo generativo ni de un modelo de lenguaje: es una coleccion de `state_dict` en fp16 (semilla 0) de redes MLP, CNN y AlexNet entrenadas sobre MNIST, CIFAR-10 e ImageNet-100 para validar experimentalmente una tecnica de entrenamiento distribuido basada en capas tensoriales espectrales.

El interes del artefacto es metodologico: permite a investigadores cargar los pesos exactos de la reproduccion y contrastar las cifras del informe original sin necesidad de reentrenar. La propuesta subyacente divide la red en bandas de la transformada discreta del coseno (DCT) y entrena una red independiente por banda (`b0`-`b3`), de modo que los nodos de un cluster no necesitan intercambiar gradientes durante el entrenamiento.

El repositorio ocupa 0,8 GB y esta etiquetado como `image-classification`, `distributed-learning` y `reproduction`, con licencia MIT. No hay informacion sobre idiomas, contexto ni arquitectura transformer: es un artefacto de vision por computador con fines de verificacion cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP, CNN y AlexNet (redes convolucionales y densas clasicas, no transformer) |
| Parametros totales | no disponible (depende de cada `state_dict`; AlexNet ronda los 60 M en su variante estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp16 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch en fp16 (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los pesos corresponden a tres familias de arquitecturas: MLP y CNN para MNIST y CIFAR-10 (script `stn_experiments.py`), y AlexNet para ImageNet-100 entrenada durante 60 epocas (script `alexnet_spectral_colab.py --setting 2`). La innovacion no reside en la arquitectura sino en el procedimiento de entrenamiento: cada red se entrena sobre una banda de frecuencia distinta obtenida mediante DCT, de forma que la variante `full` representa el modelo convencional y las variantes `spectral` `b0`-`b3` representan una red por banda.

El objetivo declarado es la reproduccion de Liu et al., un trabajo sobre aprendizaje profundo distribuido sin comunicacion entre nodos. Los pesos provienen de un reentrenamiento con semilla 0, y el propio autor advierte que las precisiones pueden diferir del informe original en unas decimas de punto porcentual. No se documentan en la model card el numero de tokens (no aplica), la composicion del dataset mas alla de los tres conjuntos citados, ni si hubo ajuste fino con RLHF o DPO (no procede en clasificacion de imagenes).

## Capacidades

- Clasificacion de imagenes en MNIST (digitos manuscritos, 10 clases).
- Clasificacion de imagenes en CIFAR-10 (10 clases, 32x32 px).
- Clasificacion de imagenes en ImageNet-100 (subconjunto de 100 clases de ImageNet) con AlexNet.
- Reproduccion experimental de resultados cientificos: carga directa de `state_dict` para verificar cifras del articulo original.
- Entrenamiento distribuido sin comunicacion: las variantes `spectral` permiten estudiar el paradigma de una red por banda DCT.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Verificacion de resultados cientificos: cargar `alexnet/spectral4_b0.pt` y evaluar sobre ImageNet-100 para contrastar la precision reportada por Liu et al. con la de la reproduccion, aislando diferencias atribuibles a la semilla.
- Investigacion en entrenamiento distribuido: usar las variantes `spectral` `b0`-`b3` como linea base para medir el ahorro de comunicacion frente a un entrenamiento con sincronizacion de gradientes convencional.
- Docencia en vision por computador: los pesos de MLP y CNN sobre MNIST permiten ilustrar el efecto de descomponer una red por bandas de frecuencia sin requerir GPU de gama alta.
- Reproducibilidad de articulos: el repositorio fija semilla 0 y fp16, lo que facilita comparaciones binarias entre ejecuciones y auditorias de resultados.
- Punto de partida para extensiones: reutilizar los `state_dict` como inicializacion en experimentos con otras arquitecturas o datasets manteniendo el esquema de bandas DCT.
- Analisis de robustez por banda: evaluar por separado el rendimiento de cada red `b0`-`b3` para estudiar que frecuencias concentran la informacion discriminativa en cada dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las precisiones de esta reproduccion pueden diferir del informe original en unas decimas de punto porcentual, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para AlexNet en fp16 sobre ImageNet-100 se puede inferir un consumo moderado (por debajo de 1 GB de pesos), aunque la cifra exacta no se documenta.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor menciona un script de Colab (`alexnet_spectral_colab.py`), lo que sugiere que el entrenamiento cabe en GPUs de consumo tipo T4.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1060, RTX 2060, RTX 3060 y superiores, dado el tamano de los modelos.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y `load_state_dict`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanyuuuu/spectral-tensor-repro | no disponible | no aplica | Clasificacion de imagenes (MNIST, CIFAR-10, ImageNet-100) | MIT | Hugging Face |
| Pesos oficiales de Liu et al. | no disponible | no aplica | Clasificacion de imagenes | no disponible | no disponible en la informacion proporcionada |
| AlexNet original (torchvision) | ~60 M | no aplica | Clasificacion ImageNet-1k | BSD-3 | torchvision |
| ResNet-18 (torchvision) | ~11,7 M | no aplica | Clasificacion ImageNet-1k | BSD-3 | torchvision |

La comparacion con los pesos oficiales del articulo no es posible con los datos disponibles; frente a las implementaciones de referencia de torchvision, este repositorio se distingue por su proposito de reproduccion cientifica y por el esquema de bandas DCT, no por su rendimiento en clasificacion.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo clasifica imagenes de los tres datasets citados y no admite entradas fuera de ese dominio.
- Las precisiones pueden desviarse unas decimas de punto porcentual respecto al informe original por la semilla 0 y el reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion independiente por terceros.
- No se documentan sesgos, pero los datasets (MNIST, CIFAR-10, ImageNet-100) arrastran los sesgos habituales de sus fuentes.
- Riesgo de alucinacion no aplica; el riesgo real es de sobreinterpretacion de los resultados de reproduccion.
- La licencia MIT permite uso comercial, pero el valor practico del artefacto es de investigacion, no de producto.
- El formato `.pt` en fp16 exige PyTorch y conversion a `float()` al cargar, segun el ejemplo de la model card; no hay pesos en safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Hanyuuuu/spectral-tensor-repro
- Codigo y informe de la reproduccion: https://github.com/JuanerW/spectral-tensor-repro
- Articulo de referencia: Liu et al., *Spectral Tensor Layers for Communication-Free Distributed Deep Learning* (sin URL directa en la informacion proporcionada)
