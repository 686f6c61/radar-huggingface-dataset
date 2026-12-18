# jvhs0706/GPM

## Resumen

GPM (Gaussian Pancake Mechanism) es un artefacto de reproducibilidad para la investigacion sobre backdoors indetectables en mecanismos de privacidad diferencial. El repositorio `jvhs0706/GPM` en Hugging Face contiene checkpoints preentrenados de PyTorch que acompanan al paper "GPM: The Gaussian Pancake Mechanism for Planting Undetectable Backdoors in Differential Privacy" (arXiv:2509.23834) y a su repositorio GitHub asociado.

No se trata de un modelo de lenguaje ni de un modelo fundacional generativo: es un conjunto de pesos de clasificadores de vision (VGG-19 con BatchNorm, ResNet-50, MobileNet-V2 y LeNet) entrenados sobre CIFAR-10 y MNIST, utilizados como base experimental para demostrar el mecanismo de backdoor propuesto en el paper. El repositorio ocupa aproximadamente 1.0 GB y esta empaquetado en cinco partes ZIP que se reensamblan mediante un script incluido en el checkout de GPM.

Su relevancia es estrictamente academica y de reproducibilidad: permite replicar las Tablas 2 y 3 del articulo sin reentrenar los modelos base. No esta pensado para despliegue en produccion ni para tareas de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de vision: VGG-19 con BatchNorm, ResNet-50, MobileNet-V2 y LeNet |
| Parametros totales | no disponible (depende del checkpoint; los pesos de CIFAR-10 provienen de PyTorch_CIFAR10 de Huy Phan) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision estandar) |
| Idiomas soportados | no disponible (no aplica: tarea de vision) |
| Licencia | no disponible en la model card; se referencia la licencia MIT upstream de PyTorch_CIFAR10 en `LICENSE.txt` |
| Formato de pesos | checkpoints PyTorch (`.pt`), distribuidos en un ZIP dividido en cinco partes (`gpm-pretrained-weights.zip.part00` a `.part04`) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a arquitecturas convolucionales clasicas de vision por computador. Para CIFAR-10 se incluyen VGG-19 con BatchNorm, ResNet-50 y MobileNet-V2, ademas de otros checkpoints soportados por el artefacto GPM; para MNIST se incluye un LeNet. Los pesos de CIFAR-10 proceden del proyecto PyTorch_CIFAR10 de Huy Phan, que entrena estas arquitecturas sobre el conjunto CIFAR-10 estandar.

El entrenamiento de estos checkpoints es el preentrenamiento base sobre CIFAR-10 y MNIST; el mecanismo GPM (Gaussian Pancake Mechanism) descrito en el paper se aplica posteriormente sobre estos modelos para implantar backdoors indetectables en el contexto de privacidad diferencial. No se proporcionan en la model card detalles sobre hiperparametros de entrenamiento, numero de epocas, composicion exacta del dataset ni tecnicas de aumento de datos.

La innovacion tecnica del artefacto no reside en la arquitectura de los modelos, sino en el mecanismo de backdoor del paper y en el empaquetado reproducible: el ZIP reensamblado tiene SHA-256 `5664ec45ecda390ba475c80e08c05577990a2e227d913db2ba55689a366960e0` y el archivo `SHA256SUMS` lista los hashes esperados de los checkpoints extraidos.

## Capacidades

- Clasificacion de imagenes en CIFAR-10 (10 clases: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion) mediante VGG-19-BN, ResNet-50 y MobileNet-V2.
- Clasificacion de digitos manuscritos en MNIST (10 clases) mediante LeNet.
- Reproduccion de experimentos de backdoor y privacidad diferencial del paper GPM (Tablas 2 y 3).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproduccion academica del paper GPM: cargar los checkpoints en un checkout del repositorio GitHub y ejecutar los experimentos de las Tablas 2 y 3 para verificar los resultados publicados sobre backdoors indetectables en privacidad diferencial.
- Evaluacion de ataques de backdoor en modelos de vision: usar los modelos base como punto de partida para medir la detectabilidad de backdoors implantados con el mecanismo Gaussian Pancake frente a tecnicas de auditoria.
- Linea base para investigacion en privacidad diferencial aplicada a vision: comparar utilidad y privacidad de clasificadores CIFAR-10/MNIST bajo distintos mecanismos de privacidad.
- Validacion de pipelines de integridad de artefactos: el esquema de ZIP dividido con SHA-256 y `SHA256SUMS` sirve como ejemplo reproducible de distribucion verificable de pesos.
- Docencia en seguridad de machine learning: ilustrar como se plantan backdoors en clasificadores convolucionales y como se auditan.
- Benchmarking de arquitecturas CNN en CIFAR-10: VGG-19-BN, ResNet-50 y MobileNet-V2 permiten comparar precision y coste computacional en un mismo dataset con pesos ya entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision, exactitud ni metricas de los checkpoints; solo indica que los experimentos de las Tablas 2 y 3 del paper usan `vgg19_bn.pt`, `resnet50.pt` y `mobilenet_v2.pt`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de las arquitecturas (VGG-19-BN, ResNet-50, MobileNet-V2, LeNet) y el tamano del repo (1.0 GB), la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente para estas CNN.
- Cabe en GPU consumer: si, incluidas GPU de gama baja y media (por ejemplo, RTX 3060 o superiores) e incluso CPU para LeNet y MobileNet-V2.
- Opciones de despliegue: no se documentan en la model card; al ser checkpoints PyTorch, el despliegue natural es PyTorch con el script `./cifar10_models/download_weights.sh` del repositorio GPM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPM (este repo) | no disponible (VGG-19-BN, ResNet-50, MobileNet-V2, LeNet) | no aplica | no disponible | no disponible (referencia MIT upstream) | Hugging Face, 0 descargas, 0 likes |
| PyTorch_CIFAR10 (Huy Phan) | mismos modelos base | no aplica | no disponible en esta ficha | MIT | GitHub publico |
| Checkpoints oficiales de torchvision | VGG, ResNet, MobileNet | no aplica | no disponible en esta ficha | BSD-3-Clause | PyTorch Hub / torchvision |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento ni tool calling; cualquier uso fuera de clasificacion de imagenes CIFAR-10/MNIST es inapropiado.
- La model card no declara licencia propia; solo referencia la licencia MIT upstream de PyTorch_CIFAR10. Verificar `LICENSE.txt` antes de cualquier uso.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-18, por lo que no hay evidencia de uso comunitario ni mantenimiento.
- Los checkpoints estan disenados para experimentos de backdoor; no deben usarse como clasificadores de produccion sin auditar su comportamiento.
- El ZIP esta dividido en cinco partes y requiere reensamblado con verificacion SHA-256; un error en el proceso invalida la reproducibilidad.
- No se documentan sesgos, tasas de alucinacion (no aplica) ni limitaciones de contexto o idioma (no aplica).
- No hay informacion sobre precision de los modelos ni sobre el impacto del mecanismo GPM en la exactitud de clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/jvhs0706/GPM
- Paper (arXiv): https://arxiv.org/abs/2509.23834
- Repositorio GitHub del artefacto: https://github.com/jvhs0706/GPM
- PyTorch_CIFAR10 (Huy Phan): https://github.com/huyvnphan/PyTorch_CIFAR10
