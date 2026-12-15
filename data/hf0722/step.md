# HF0722/STEP

## Resumen

STEP (STrataEdge-Pspnet), tambien denominado StrataEdge-PSP, es un modelo de segmentacion semantica de imagenes desarrollado por el usuario HF0722. Combina un backbone DINOv3 ViT-S/16 preentrenado con LVD-1689M y un decodificador PSPNet (piramide de pooling) al que se anaden dos mejoras propias: fusion ponderada por posicion de las capas 3, 6 y 9 de DINOv3 con inyeccion residual en la capa 12 (Strata), y supervision de bordes con una perdida auxiliar de soft Dice sobre primer plano que reduce el stride de salida de 16 a 4 (Edge).

El modelo se entrena y evalua sobre PASCAL VOC2012 (1.464 imagenes de train y 1.449 de val) y sobre VOC+SBD trainaug (10.582 imagenes), manteniendo el backbone congelado y entrenando unicamente unos 3,99 millones de parametros del decodificador. Su relevancia radica en que demuestra que un decodificador ligero sobre un backbone ViT de gran escala puede alcanzar mIoU en torno a 85% en VOC con muy poco coste de entrenamiento, y en que publica una comparativa sistematica de variantes (base, fusion, borde, Dice, LoRA, adaptacion parcial).

El repositorio tiene un tamano de 0,2 GB y contiene exclusivamente los pesos de los decodificadores y adaptadores en formato `.pt`; el backbone DINOv3 no se distribuye por restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 (backbone congelado) + decodificador PSPNet con fusion multi-capa (Strata) y rama de borde (Edge) |
| Parametros totales | No disponible (el backbone DINOv3 ViT-S/16 no se incluye en el repositorio; el decodificador entrenable es de aproximadamente 3,99 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de segmentacion de imagenes, sin capacidades linguisticas) |
| Licencia | other (licencia personalizada; el backbone DINOv3 esta sujeto a la licencia de DINOv3 y no se redistribuye) |
| Formato de pesos | `.pt` (PyTorch, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ViT-S/16 de DINOv3 preentrenado sobre LVD-1689M, que se mantiene congelado durante todo el entrenamiento. Sobre las representaciones del backbone se aplica un decodificador PSPNet con dos modificaciones: la fusion Strata, que combina de forma ponderada por posicion las caracteristicas de las capas 3, 6 y 9 e inyecta el resultado de forma residual en la capa 12; y el modulo Edge, que anade una rama de supervision de bordes junto con una perdida auxiliar de soft Dice sobre la region de primer plano, y reduce el stride de salida de 16 a 4 para refinar los contornos de los objetos segmentados.

El entrenamiento se realiza en dos protocolos: VOC train con 1.464 imagenes y VOC+SBD trainaug con 10.582 imagenes. Solo se optimizan los aproximadamente 3,99 millones de parametros del decodificador. El repositorio incluye variantes adicionales: adaptacion con seis rondas extra de aumentacion, ajuste fino de los dos ultimos bloques del backbone, LoRA de rango 8 en las matrices Q/V de las dos ultimas capas y una cabeza de presencia de clases a nivel de imagen.

## Capacidades

- Segmentacion semantica de imagenes con 21 clases de PASCAL VOC (incluida la clase de fondo).
- Fusion multi-escala de caracteristicas del backbone ViT mediante el modulo Strata.
- Refinamiento de contornos mediante la rama de borde y la perdida auxiliar de soft Dice.
- Prediccion de presencia de clases a nivel de imagen mediante la cabeza `voc_presence.pt`.
- Evaluacion multi-vista (diez vistas) y a escala completa de imagen.
- Adaptacion eficiente con LoRA (rango 8) y ajuste fino parcial del backbone.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Segmentacion de escenas en investigacion academica: el modelo sirve como referencia reproducible para comparar decodificadores ligeros sobre backbones ViT congelados en PASCAL VOC, gracias a la bateria de variantes publicadas (base, fusion, borde, Dice, LoRA).
- Prototipado de pipelines de vision por computador: al requerir solo el entrenamiento de unos 3,99 millones de parametros, permite iterar rapidamente sobre el decodificador sin reentrenar el backbone.
- Extraccion de mascaras de objetos para anotacion asistida: las predicciones con stride 4 y supervision de bordes facilitan la generacion de mascaras preliminares que luego se revisan manualmente.
- Analisis de bordes y contornos en imagenes: la rama Edge y la mejora documentada de mIoU en la banda de borde (de 54,84 a 61,13 en VOC a escala unica) lo hacen adecuado para tareas donde la precision del contorno es critica.
- Filtrado previo de imagenes por presencia de clases: la cabeza `voc_presence.pt` permite descartar imagenes sin las clases de interes antes de ejecutar la segmentacion completa.
- Base para experimentos de adaptacion eficiente: las variantes LoRA y de ajuste parcial de bloques sirven como punto de partida para estudiar tecnicas de fine-tuning de bajo coste en segmentacion semantica.
- Evaluacion comparativa de backbones: al mantener el backbone congelado y variar solo el decodificador, el modelo facilita aislar el efecto del diseno del decodificador frente al del backbone.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU en %, sobre PASCAL VOC2012):

| Protocolo | Modelo | mIoU escala unica | mIoU diez vistas | mIoU diez vistas centrado |
|---|---|---:|---:|---:|
| VOC train (1.464) | base (cabeza PSP original) | 84,53 | 85,09 | 86,46 |
| VOC train (1.464) | dice (StrataEdge-PSP) | 84,68 | 85,64 | 86,38 |
| VOC train (1.464) | dice + guiado RGB | 85,02 | 85,45 | 86,24 |
| trainaug (10.582) | base | 83,25 | 83,61 | 83,92 |
| trainaug (10.582) | dice | 83,39 | 83,67 | 83,82 |
| trainaug (10.582) | dual (base+dice equiponderado) | 83,76 | 84,07 | 84,14 |

mIoU en banda de borde: VOC a escala unica pasa de 54,84 a 61,13; trainaug a escala unica pasa de 56,13 a 59,86.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,2 GB en pesos de decodificador, pero la inferencia requiere cargar el backbone DINOv3 ViT-S/16, por lo que el consumo real depende del backbone y del tamano de imagen de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el codigo de ejemplo usa `.cuda()`, por lo que se asume ejecucion en GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; al tratarse de un ViT-S/16, es plausible que quepa en GPU de consumo de gama media-alta, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load(..., weights_only=True)` y la clase `SegmentationHead` del proyecto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion semantica en la informacion proporcionada. Las unicas comparaciones publicadas son internas al propio proyecto (variantes base, fusion, borde, Dice, LoRA y adaptacion parcial sobre el mismo backbone DINOv3 ViT-S/16).

## Limitaciones y advertencias

- El backbone DINOv3 no se incluye en el repositorio por restricciones de licencia; es obligatorio obtenerlo de la fuente oficial y respetar sus terminos.
- La licencia es "other" (personalizada); no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que deben revisarse antes de cualquier despliegue productivo.
- El modelo esta entrenado exclusivamente sobre PASCAL VOC2012 y VOC+SBD; su generalizacion a otros dominios o conjuntos de clases no esta documentada.
- El numero de clases se limita a las 21 de PASCAL VOC (incluido el fondo); no se documenta soporte para otras taxonomias.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en imagenes fuera de distribucion.
- Los resultados en trainaug son inferiores a los de VOC train en todas las variantes (por ejemplo, 83,39 frente a 84,68 en mIoU de escala unica para la variante dice), lo que sugiere que el protocolo de entrenamiento influye de forma notable en el rendimiento final.
- El proyecto tiene un numero muy bajo de descargas (47) y ninguna valoracion, por lo que no existe validacion independiente de la comunidad.
- La fecha de creacion y actualizacion del repositorio figura como 2026-12-12, dato que debe verificarse en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/HF0722/STEP
- Repositorio GitHub del proyecto: https://github.com/RowanZhao07/STEP
- Resultado de busqueda web proporcionado (no relacionado con el modelo): https://crosschainriskframework.github.io/framework/20categories/20architecture/bridge-aggregation-protocols/
