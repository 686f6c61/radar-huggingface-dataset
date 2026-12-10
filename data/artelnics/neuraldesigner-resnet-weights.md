# Artelnics/neuraldesigner-resnet-weights

## Resumen

`Artelnics/neuraldesigner-resnet-weights` es un repositorio de pesos preentrenados de ResNet-18 y ResNet-50 en formato safetensors, publicados por Artelnics (desarrolladores de Neural Designer, una plataforma de aprendizaje automatico). No se trata de un modelo de lenguaje: son los pesos de clasificacion de imagenes de ImageNet-1K que la aplicacion Neural Designer descarga bajo demanda cuando el usuario selecciona una red preentrenada en el panel de red neuronal. El repositorio existe para que la aplicacion pueda obtener los ficheros automaticamente, sin que el usuario tenga que localizarlos, convertirlos o instalarlos a mano.

Los pesos son exactamente los que distribuye torchvision (`ResNet18_Weights.IMAGENET1K_V1` y `ResNet50_Weights.IMAGENET1K_V1`), entrenados por el equipo de PyTorch sobre ImageNet-1K. El repositorio simplemente los reempaqueta como safetensors con los nombres de tensor de torchvision, omitiendo los contadores `num_batches_tracked`. Neural Designer los carga con OpenNN mediante la funcion `load_resnet_safetensors`, remapeando la disposicion de kernels de OIHW a la de OpenNN y conservando escala, desplazamiento y estadisticas de las capas de normalizacion por lotes.

La relevancia de este repositorio es instrumental: no aporta un modelo nuevo, sino un canal de distribucion reproducible y verificado por checksum para una dependencia interna de Neural Designer. Resulta util para quien quiera reproducir los pesos byte a byte con el script `tools/export_resnet_weights.py`, o para auditar que la aplicacion carga exactamente los pesos oficiales de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (red residual convolucional); variantes ResNet-18 y ResNet-50 (v1.5) |
| Parametros totales | no disponible en la informacion proporcionada (ResNet-18 ~11,7 M y ResNet-50 ~25,6 M segun la arquitectura estandar, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD 3-Clause (la de torchvision) |
| Formato de pesos | safetensors (`resnet18.safetensors`, `resnet50.safetensors`), `state_dict` con nombres de torchvision, tensores float32 |

## Arquitectura y entrenamiento

Se trata de dos redes residuales convolucionales estandar: ResNet-18 y ResNet-50 (v1.5), tal y como las define torchvision. Los ficheros contienen el `state_dict` completo con los nombres originales (`conv1.weight`, `bn1.running_mean`, `layer1.0.conv1.weight`, ..., `layer4.1.downsample.1.running_var`, `fc.weight`, `fc.bias`). Los valores son los originales sin convertir; solo se omiten los contadores enteros `num_batches_tracked`. El clasificador ImageNet (`fc`) se carga solo si el modelo destino tiene 1000 clases; en caso contrario se dimensiona una capa de clasificacion nueva para el conjunto de datos del usuario.

El entrenamiento no lo realizo Artelnics: los pesos proceden de los checkpoints oficiales de torchvision (`resnet18-f37072fd.pth` y `resnet50-0676ba61.pth`), entrenados por el equipo de PyTorch sobre ImageNet-1K. La model card no detalla el numero de tokens ni la composicion del dataset mas alla de ImageNet-1K, ni menciona RLHF, DPO ni tecnicas de alineacion (no aplicables a un clasificador). La innovacion tecnica del repositorio es de integracion: la carga en OpenNN remapea los kernels de convolucion de OIHW al layout de OpenNN, conserva escala, desplazamiento y estadisticas de las capas de normalizacion por lotes, suma los tres canales de la primera convolucion para imagenes en escala de grises, y aplica la normalizacion de entrada de ImageNet en la capa de escalado de la red en lugar de incorporarla a los pesos. Cargadas asi, las redes de OpenNN reproducen las salidas de torchvision con un error maximo de 3e-6 en probabilidad.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con las cabezas originales.
- Extraccion de caracteristicas visuales mediante el tronco convolucional (util para transfer learning).
- Ajuste fino con una nueva capa de clasificacion dimensionada al numero de clases del conjunto de datos del usuario.
- Soporte de imagenes en color y en escala de grises (los tres canales de la primera convolucion se suman en este ultimo caso).
- Verificacion de integridad por SHA-256 en cada descarga, con checksums compilados en el editor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision, no un modelo generativo.

## Casos de uso

- Clasificacion de imagenes en produccion con Neural Designer: al seleccionar "Network type: Pretrained network", la aplicacion descarga automaticamente el fichero correspondiente desde este repositorio y lo carga en OpenNN, sin intervencion manual del usuario.
- Transfer learning sobre dominios especificos: se carga el tronco de ResNet-18 o ResNet-50 y se sustituye la capa `fc` por una nueva dimensionada al numero de clases del dataset propio (por ejemplo, defectos de fabricacion o categorias medicas).
- Extraccion de caracteristicas para pipelines de vision: el tronco convolucional sirve como extractor congelado cuyas activaciones alimentan clasificadores ligeros o modelos de recuperacion por similitud.
- Reproducibilidad y auditoria: el script `tools/export_resnet_weights.py` regenera ambos ficheros byte a byte con los checksums de `SHA256SUMS.txt`, lo que permite verificar que la aplicacion carga exactamente los pesos oficiales de torchvision.
- Despliegue de referencia en OpenNN: sirve como caso de prueba para validar la implementacion de convoluciones y normalizacion por lotes de OpenNN contra torchvision (tolerancia de 3e-6 en probabilidad).
- Prototipado rapido de clasificadores de imagen sin GPU de altas prestaciones: ResNet-18 es lo bastante pequeno para iterar en equipos modestos antes de escalar a arquitecturas mayores.
- Integracion en aplicaciones de escritorio: el esquema de descarga bajo demanda con URL resuelta y verificacion de checksum es un patron reutilizable para distribuir pesos sin incluirlos en el instalador.

## Benchmarks y rendimiento

Resultados publicados en la model card (ImageNet-1K, top-1 / top-5):

| Fichero | Red | Origen | Top-1 | Top-5 |
|---|---|---|---|---|
| `resnet18.safetensors` | ResNet-18 | torchvision `ResNet18_Weights.IMAGENET1K_V1` | 69,758 % | 89,078 % |
| `resnet50.safetensors` | ResNet-50 (v1.5) | torchvision `ResNet50_Weights.IMAGENET1K_V1` | 76,130 % | 92,862 % |

No se han publicado en la informacion disponible otros benchmarks (latencia, throughput ni comparaciones con modelos alternativos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, los ficheros del repositorio ocupan 0,1 GB en total (ambos pesos en float32); la VRAM real dependera del tamano de lote y de las activaciones intermedias.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el tamano de los ficheros, es previsible que si, pero no se aporta dato verificado.
- Opciones de despliegue: la via documentada es Neural Designer con el backend OpenNN (`load_resnet_safetensors`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-18 (este repo) | no disponible | no aplica | 69,758 % | BSD 3-Clause | Hugging Face (Artelnics) |
| ResNet-50 (este repo) | no disponible | no aplica | 76,130 % | BSD 3-Clause | Hugging Face (Artelnics) |
| ResNet-18 / ResNet-50 originales de torchvision | no disponible | no aplica | mismos valores (mismo origen) | BSD 3-Clause | Checkpoints de torchvision |
| Otras familias de clasificadores de ImageNet (p. ej. EfficientNet, ConvNeXt) | no disponible | no aplica | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos alternativos, por lo que la comparativa cuantitativa con otras familias queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoria.
- Solo clasifica en las 1000 clases de ImageNet-1K con la cabeza original; para otras categorias hay que sustituir `fc` y reentrenar.
- Riesgo de sesgo heredado de ImageNet-1K: el conjunto de datos tiene desequilibrios conocidos de representacion por clase, cultura y geografia, que se trasladan a las predicciones.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet; no hay calibracion documentada.
- Los pesos estan fijados a una revision concreta del repositorio: si se reemplaza un fichero, hay que publicar una nueva build de Neural Designer con el nuevo checksum, o todas las descargas se rechazan como corruptas.
- La URL resuelta debe fijar un commit SHA o una etiqueta, nunca `main`; fijar `main` provoca fallos de checksum en cuanto aterriza un commit no relacionado.
- Restricciones de licencia: los pesos son BSD 3-Clause (los de torchvision). Las imagenes de ImageNet-1K estan sujetas a los terminos de acceso de ImageNet; los ficheros contienen parametros entrenados, no imagenes. Conviene mantener este repositorio separado de los datos o codigo propios de Neural Designer y de los pesos YOLO con licencia AGPL (`Artelnics/neuraldesigner-yolo-weights`) para que cada licencia quede clara.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Artelnics/neuraldesigner-resnet-weights
- Safetensors (formato): https://github.com/huggingface/safetensors
- Checkpoint oficial ResNet-18 de torchvision: https://download.pytorch.org/models/resnet18-f37072fd.pth
- Checkpoint oficial ResNet-50 de torchvision: https://download.pytorch.org/models/resnet50-0676ba61.pth
- Repositorio de pesos YOLO de Artelnics (mencionado en la model card): https://huggingface.co/Artelnics/neuraldesigner-yolo-weights
