# Hanyuuuu/spectral-tensor-repro

## Resumen

`Hanyuuuu/spectral-tensor-repro` es un repositorio de pesos publicados en Hugging Face que reproduce los resultados del articulo de Liu et al., "Spectral Tensor Layers for Communication-Free Distributed Deep Learning". No es un modelo de lenguaje ni un modelo generativo: es un conjunto de `state_dict` de PyTorch para tareas de clasificacion de imagenes (MNIST, CIFAR-10 e ImageNet-100) que sirven como material de reproduccion experimental de una tecnica de aprendizaje distribuido.

El repositorio incluye dos familias de pesos. Por un lado, modelos MLP y CNN entrenados sobre MNIST y CIFAR-10 con distintas variantes: un modelo convencional (`full`) y variantes espectrales (`spectral` con bandas DCT b0-b3) donde se entrena una red independiente por cada banda de frecuencia de la transformada discreta del coseno. Por otro, pesos de AlexNet entrenados 60 epocas sobre ImageNet-100 con tres configuraciones: `full` (convencional), `spectral4` (una red por banda DCT) y `polyphase4` (control con la misma particion de datos pero sin DCT).

Su relevancia es acotada: no es un modelo desplegable en produccion, sino un artefacto de investigacion reproducible. El valor esta en permitir a otros grupos verificar los resultados del articulo sin reentrenar desde cero, con pesos en fp16, semilla 0 y codigo asociado en un repositorio de GitHub. El tamano del repositorio (1,6 GB) corresponde a la suma de todos los checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP, CNN y AlexNet (clasificacion de imagenes); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp16 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch en ficheros `.pt` (fp16) |

## Arquitectura y entrenamiento

Los pesos corresponden a tres arquitecturas de vision clasicas: perceptrones multicapa (MLP) y redes convolucionales (CNN) para MNIST y CIFAR-10, y AlexNet para ImageNet-100. La innovacion metodologica del articulo reproducido, las "spectral tensor layers", consiste en descomponer la senal de entrada o de activacion mediante la transformada discreta del coseno (DCT) en bandas de frecuencia y entrenar una red independiente por banda (`b0` a `b3`), de modo que cada subred procesa solo su banda espectral. La variante `polyphase4` actua como control: aplica la misma particion en cuatro subconjuntos sin usar DCT, para aislar el efecto de la descomposicion frecuencial frente al de la simple division de datos.

Segun la model card, los pesos de AlexNet se entrenaron durante 60 epocas sobre ImageNet-100 con el script `alexnet_spectral_colab.py --setting 2`, y los de MNIST/CIFAR-10 con `stn_experiments.py`. Todos los checkpoints son `state_dict` en fp16 con semilla 0. Los pesos `polyphase4` provienen de la ejecucion recogida en el informe, mientras que el resto procede de un reentrenamiento con semilla 0, por lo que sus precisiones pueden diferir del informe en unas decimas de punto porcentual. No se detallan en la informacion disponible el numero de tokens (no aplica), la composicion exacta de los datasets ni si hubo tecnicas de regularizacion o ajuste fino adicionales.

## Capacidades

- Clasificacion de imagenes en MNIST (digitos manuscritos, 10 clases), CIFAR-10 (10 clases) e ImageNet-100 (100 clases).
- Reproduccion experimental de un metodo de aprendizaje distribuido sin comunicacion entre nodos, mediante redes separadas por banda espectral.
- Carga directa de pesos con `torch.load` y `model.load_state_dict`, convirtiendo fp16 a fp32 en el momento de la carga.
- Comparacion controlada entre modelo convencional (`full`), variante espectral (`spectral`/`spectral4`) y control (`polyphase4`).
- No soporta generacion de texto, razonamiento, codigo, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion academica del articulo de Liu et al.: cargar los `state_dict` publicados y evaluar las precisiones sobre MNIST, CIFAR-10 e ImageNet-100 para verificar los numeros del informe sin reentrenar.
- Estudio de descomposicion espectral en redes neuronales: comparar `spectral4` frente a `polyphase4` y `full` en AlexNet/ImageNet-100 para medir cuanto de la mejora atribuible a la DCT es realmente efecto de la particion de datos.
- Aprendizaje distribuido sin comunicacion: usar los pesos como punto de partida para experimentos donde cada nodo entrena una banda de frecuencia y no se sincronizan gradientes entre nodos.
- Docencia en vision por computador: emplear los checkpoints de MNIST y CIFAR-10 como ejemplo practico de MLP/CNN con particion espectral, con ficheros pequenos y carga sencilla en PyTorch.
- Linea base para experimentos de eficiencia: medir coste de entrenamiento y precision de una red por banda frente a una red unica en AlexNet/ImageNet-100.
- Validacion de pipelines de carga de checkpoints: probar scripts de evaluacion que cargan `state_dict` fp16 y los convierten a fp32 antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las precisiones de los pesos reentrenados con semilla 0 pueden diferir del informe en unas decimas de punto porcentual, pero no incluye cifras concretas de accuracy para MNIST, CIFAR-10 ni ImageNet-100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 1,6 GB en fp16, pero el peso de cada checkpoint individual (MLP, CNN o AlexNet) es muy inferior.
- GPU recomendadas: no disponible; AlexNet sobre ImageNet-100 es ligero y cabe en cualquier GPU consumer moderna (RTX 3060 o superior) con holgura.
- Cabe en GPU consumer: si, para los checkpoints de MNIST, CIFAR-10 y AlexNet/ImageNet-100, dado el tamano reducido de las arquitecturas.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `load_state_dict`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanyuuuu/spectral-tensor-repro | Pesos de reproduccion (MLP/CNN/AlexNet) | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| Pesos originales del articulo de Liu et al. | Pesos de reproduccion | no disponible | no aplica | no disponible | no disponible |
| Modelos AlexNet estandar (torchvision) | Clasificacion ImageNet | ~61 M | no aplica | BSD-3-Clause | torchvision |
| Modelos CNN para CIFAR-10/MNIST (referencia) | Clasificacion de imagenes | no disponible | no aplica | variable | repositorios publicos |

La comparativa es limitada porque este repositorio no es un modelo de proposito general, sino un artefacto de reproduccion con variantes metodologicas concretas (`full`, `spectral`, `polyphase4`) que no tienen equivalente directo en los modelos estandar de torchvision.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo: no debe evaluarse ni usarse como tal.
- Los pesos `full`, `spectral` y `spectral4` provienen de un reentrenamiento con semilla 0 distinto del informe, por lo que sus metricas pueden variar en decimas de punto porcentual respecto a las cifras publicadas.
- Solo se distribuyen pesos (`state_dict`), no codigo de entrenamiento ni de evaluacion; el codigo esta en un repositorio de GitHub externo y su disponibilidad y mantenimiento no estan garantizados.
- No se especifican hiperparametros de entrenamiento, composicion exacta de los datasets ni detalles del preprocesado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna; al ser pesos de investigacion, no hay soporte ni mantenimiento.
- Riesgo de alucinacion: no aplica (no es un modelo generativo); el riesgo relevante es de sobreajuste o de resultados no reproducibles si el codigo asociado cambia.

## Enlaces

- Hugging Face: https://huggingface.co/Hanyuuuu/spectral-tensor-repro
- Codigo y informe: https://github.com/JuanerW/spectral-tensor-repro
- Articulo de referencia: Liu et al., "Spectral Tensor Layers for Communication-Free Distributed Deep Learning" (no se proporciona URL directa en la informacion disponible)
